from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("incidents", "0001_initial")]

    operations = [
        migrations.AlterModelOptions(
            name="incident",
            options={
                "ordering": ["-created_at", "-pk"],
                "permissions": [("delete_any_incident", "Can delete any incident in the application")],
            },
        ),
    ]
