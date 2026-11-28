from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("incidents", "0003_reduce_description_minimum")]

    operations = [
        migrations.AlterField(
            model_name="incident",
            name="description",
            field=models.TextField(max_length=5000),
        ),
    ]
