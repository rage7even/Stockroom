from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("inventory", "0013_warehouse_indexes")]
    operations = [
        migrations.RunSQL(
            "CREATE TRIGGER audit_no_update BEFORE UPDATE ON inventory_auditevent BEGIN SELECT RAISE(ABORT,'Audit is append-only'); END;",
            "DROP TRIGGER audit_no_update;",
        ),
        migrations.RunSQL(
            "CREATE TRIGGER audit_no_delete BEFORE DELETE ON inventory_auditevent BEGIN SELECT RAISE(ABORT,'Audit is append-only'); END;",
            "DROP TRIGGER audit_no_delete;",
        ),
    ]
