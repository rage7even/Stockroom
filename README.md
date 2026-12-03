# Stockroom

**Lecture:** Friday, 13:00–16:00

**Group:** INFT3107 — Basics of Information Systems

**Team:** 1

**Project:** Stockroom — Inventory Management System

| Student ID | GitHub username | My contribution (assigned area) |
| --- | --- | --- |
| 24B031908 | [Aksunkar7](https://github.com/Aksunkar7) | Stock reservation, purchase receipts and API rules. |
| 24B032013 | [aSeidilda](https://github.com/aSeidilda) | Relational schema, constraints, catalogue data and chat indexes. |
| 24B031742 | [NdLT50](https://github.com/NdLT50) | Product search, purchasing screens, chat and sign-in flows. |
| 24B032021 | [Serik-Dias](https://github.com/Serik-Dias) | Quantity, receipt, notification and chat regression tests. |
| 24B031750 | [rage7even](https://github.com/rage7even) | GitHub integration, barcode scanning, language and recovery. |

Team members exchanged ZIP files through Telegram. The integration account published the combined changes. The table records the division of work. Historical commit pages identify the Git author.

[Contribution history](contribuitions.md) lists the commits by team responsibility and shows the recorded Git author for each entry.

## Try the live demo

[Open Stockroom on Render](https://stockroom-3494.onrender.com/#/) to try the application in your browser. Under **Explore the demo**, choose **Manager** or **Admin**, then click **Sign in**. If the service has been idle, the first load can take about a minute.

## What the system does

Stockroom is our course project for a small warehouse that sells phone accessories. We use Angular for the interface, Django for the API, and SQLite for the database. The app lets staff track products, reserve stock for customer orders, receive deliveries, and see who changed the stock.

- [User guide](docs/USER_GUIDE.md) for staff who work with products, orders, and deliveries.
- [Developer guide](docs/DEVELOPER_GUIDE.md) for contributors who run, change, test, or recover the app.
- [Windows and WSL quick start](docs/RUN_LOCAL.md) for the shared Python launcher and VS Code setup (in Russian).

## Run it on Windows

If you downloaded the project ZIP with the compiled frontend, extract it, run `setup.bat` once, and then run `start.bat`. For a source checkout, build Angular first using the steps below.

You need Git, Python 3.11 or newer, and Node.js 22.22.3 or later in the 22.x line (or 24.15.0 or later in the 24.x line). The setup also works with Python 3.11 from MSYS2 if `python` is on your PATH.

Open PowerShell and run these commands one at a time. Run `setup.bat` only after the Angular build succeeds.

```powershell
git clone https://github.com/rage7even/Stockroom.git
Set-Location Stockroom/frontend
npm.cmd ci
npm.cmd run build
Set-Location ..
.\setup.bat
.\start.bat
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). `setup.bat` creates a virtual environment, applies the database migrations, and fills an empty database with sample data. After that, run `start.bat` from the project folder whenever you need the app. Press **Ctrl+C** to stop it. Rebuild Angular after changing its source files.

| Role | Demo login |
| --- | --- |
| Manager | `manager@stockroom.local` |
| Sales | `sales@stockroom.local` |
| Admin | `admin@stockroom.local` |

On the local sign-in screen, choose a role under **Explore the demo**, then choose **Sign in**. The shortcut fills the fictional classroom credentials.

## End-term demo

| Component | Status | Reproduce it |
| --- | --- | --- |
| Five or more functions | Works | Find a product, reserve a sales order, cancel it to release stock, receive a delivery, inspect movement history, and review a physical count. |
| Multi-language | Works | Switch between English, Russian and Kazakh. Reload the page to check that the selected language persists. |
| Search | Works | In Products enter `BAS-C65W-WHT`. A fresh demo shows one charger, with 10 on hand, 6 reserved and 4 available. |
| Admin panel | Works | Sign in as Admin and open **Staff & access**. Staff changes require a reason and create an audit entry. |

[Project aim, objectives, competitor analysis, SWOT and diagrams](docs/ENDTERM.md) · [Demo screenshots and testing evidence](docs/ENDTERM_CHECKS.md) · [AI use](AI_USAGE.md)

**Project layout.** [src](src/) contains the Python launcher used by the Windows and command-line entry points. [frontend/src](frontend/src/) contains the Angular interface, [backend](backend/) contains Django, and [seed](seed/) contains a catalogue that can be imported into a demo database. Docker Compose reads local options from `.env`. For that route, copy [.env.example](.env.example) if you want to override the defaults.

### Add staff accounts

Sign in as Admin and use **Staff & access → Add employee**. Enter the login email, name, role, initial password and reason. Administrators can change roles, deactivate and reactivate accounts, and review the audit trail; previous sessions are revoked and accounts are retained to preserve order history. Django admin staff records are read-only, so use the audited application workflow. Managers can submit physical counts in **Stock counts** for a second warehouse employee to review; direct emergency corrections require Admin.

## Classroom demo on Render Free

Use the existing Docker web service on the **Free** plan. Select branch `stockroom-study-improvements`, Dockerfile `./Dockerfile`, and health check path `/api/health`. Leave the Docker command at its default. On startup the app migrates its SQLite database and seeds demo users, products, orders, and purchasing examples. Use fictional data only. Render can reset local data after idle shutdowns, restarts and redeploys. Open the site a minute before presenting so it has time to wake up. See [Render Free limits](https://render.com/docs/free).

## Try an order

1. Sign in as Manager and find `BAS-C65W-WHT` in **Products**. On a fresh database it has 10 units on the shelf, 6 reserved, and 4 available.
2. In **Orders**, try to confirm an order for 5 units. The API rejects it because only 4 are available.
3. Confirm an order for 4 units. The shelf count stays at 10 and the available count drops to 0.
4. Cancel the new order. The reserve is released and the available count goes back to 4. Check **History** for the reserve and release entries.

Angular sends requests under `/api`. Django checks the session and stock, updates SQLite, and returns JSON that Angular uses to refresh the page. For frontend development, run Django on port 8000 and `npm.cmd start` from `frontend` in another terminal. The Angular dev server on port 4200 forwards `/api` to Django.

## Tests

From the project folder, with `setup.bat` already run:

```powershell
$stockroomPython = '.\.venv\Scripts\python.exe'
if (-not (Test-Path $stockroomPython)) { $stockroomPython = '.\.venv\bin\python.exe' }
& $stockroomPython backend\manage.py test inventory --noinput
```

The [QA report](qa/TEST_REPORT.md) describes the automated checks. The [manual checklist](qa/manual_checks.csv) covers the browser flows.

## Week 12 purchasing demo

Sign in as Manager and open **Suppliers**, **Purchase orders** and **Purchase receiving**. The [user guide](docs/USER_GUIDE.md#buy-from-a-supplier) covers the complete flow. To add a sample supplier and a 10-unit purchase on a demo database, run `backend/manage.py seed_week12` using the same Python interpreter as the test command, after `seed` and `seed_week11`.

## Week 13 outbound verification, purchase chat and password recovery

After applying the migrations and running `seed` and `seed_week11`, run `python backend/manage.py seed_week13` locally to prepare the sample outbound order and supplier account. The Render demo runs these commands automatically. For optional recovery emails on Render, configure `RESEND_API_KEY`, `STOCKROOM_EMAIL_FROM` and the temporary `STOCKROOM_DEMO_SETUP_KEY` in the service environment.

## Database backups

The live database is `backend/stockroom.db`. When the server starts and once an hour while it runs, it checks whether a daily backup is due. It keeps up to 30 snapshots in `backend/backups`. Keep a copy on a separate drive if you need to recover after losing the computer. The live database and backups stay out of Git. The checked-in `database/demo.db` contains fictional data used by the HTTP checks.

To restore a snapshot, stop the server and close anything else using the database. From the project folder, use the `$stockroomPython` variable from the tests section and substitute the real backup filename:

```powershell
& $stockroomPython integration\restore.py 'backend\backups\stockroom-EXAMPLE.db' --server-stopped
```

The restore script validates the snapshot and saves a copy of the current database before replacing it. Run `backend/manage.py migrate` with the same Python interpreter before restarting, then sign in again.
