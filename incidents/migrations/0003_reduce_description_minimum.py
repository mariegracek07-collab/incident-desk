import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("incidents", "0002_incident_delete_any_permission")]

    operations = [
        migrations.AlterField(
            model_name="incident",
            name="description",
            field=models.TextField(
                max_length=5000,
                validators=[django.core.validators.MinLengthValidator(3)],
            ),
        ),
    ]
