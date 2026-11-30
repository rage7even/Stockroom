"""Exercise release + real Waitress HTTP + backup restoration on disposable data."""
import json
from contextlib import closing
import os
from pathlib import Path
import secrets
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MANAGE = ROOT / "backend/manage.py"


def main():
    with tempfile.TemporaryDirectory(prefix="stockroom-release-") as folder:
        directory = Path(folder)
        database = directory / "stockroom.db"
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        env = {**os.environ, "DJANGO_SETTINGS_MODULE": "config.production", "DJANGO_SECRET_KEY": secrets.token_urlsafe(64),
               "STOCKROOM_DB": str(database), "STOCKROOM_ALLOWED_HOSTS": "127.0.0.1", "RENDER": "true",
               "RENDER_EXTERNAL_HOSTNAME": "127.0.0.1", "RENDER_EXTERNAL_URL": "https://127.0.0.1",
               "STOCKROOM_DISK_CONFIRMED": "true", "STOCKROOM_BOOTSTRAP_EMAIL": "smoke@example.com",
               "STOCKROOM_BOOTSTRAP_PASSWORD": secrets.token_urlsafe(30), "PORT": str(port)}

        def run(*args):
            result = subprocess.run([sys.executable, str(MANAGE), *args], cwd=ROOT, env=env, text=True, capture_output=True)
            if result.returncode:
                raise RuntimeError(result.stdout + result.stderr)
            return result.stdout

        run("release_production", "--prepare-only")
        run("release_production", "--prepare-only")
        with closing(sqlite3.connect(database)) as db:
            assert db.execute("SELECT count(*) FROM staff").fetchone()[0] == 1
            assert db.execute("SELECT count(*) FROM product").fetchone()[0] == 0
        run("check", "--deploy", "--fail-level", "WARNING")
        server = subprocess.Popen([sys.executable, str(MANAGE), "serve_production"], cwd=ROOT, env=env,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            endpoint = f"http://127.0.0.1:{port}"
            for _ in range(40):
                if server.poll() is not None:
                    raise RuntimeError("Production server exited during startup")
                try:
                    with urlopen(endpoint + "/api/health", timeout=1) as response:
                        assert json.load(response) == {"status": "ok"}
                    break
                except (URLError, TimeoutError):
                    time.sleep(0.25)
            else:
                raise RuntimeError("Production health check did not become ready")
            with urlopen(Request(endpoint + "/", headers={"X-Forwarded-Proto": "https"}), timeout=5) as response:
                assert b"app-root" in response.read()
                assert response.headers["X-Frame-Options"] == "DENY"
                assert "max-age=31536000" in response.headers["Strict-Transport-Security"]
            with urlopen(Request(endpoint + "/static/admin/css/base.css", headers={"X-Forwarded-Proto": "https"}), timeout=5) as response:
                assert response.status == 200
            try:
                urlopen(Request(endpoint + "/api/staff", headers={"X-Forwarded-Proto": "https"}), timeout=5)
                raise AssertionError("Anonymous staff access was allowed")
            except HTTPError as error:
                assert error.code == 403
        finally:
            server.terminate()
            server.wait(timeout=10)
        backup = sorted((directory / "backups").glob("stockroom-*.db"))[-1]
        restored = directory / "restored.db"
        result = subprocess.run([sys.executable, str(ROOT / "integration/restore.py"), str(backup),
                                 "--target", str(restored), "--server-stopped"], capture_output=True, text=True)
        assert result.returncode == 0, result.stderr
        with closing(sqlite3.connect(restored)) as db:
            assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
            assert not db.execute("PRAGMA foreign_key_check").fetchall()
            assert db.execute("SELECT count(*) FROM staff").fetchone()[0] == 1
            assert db.execute("SELECT count(*) FROM django_session").fetchone()[0] == 0
        print(json.dumps({"release_repeated": "passed", "no_demo_seed": "passed", "waitress_health": "passed",
                          "https_headers": "passed", "admin_static": "passed", "anonymous_staff_denied": "passed",
                          "backup_restore": "passed"}, indent=2))


if __name__ == "__main__":
    main()
