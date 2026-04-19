# Generated for voltage-only energy readings.

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("monitor", "0001_initial"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="energydata",
            name="power",
        ),
        migrations.RemoveField(
            model_name="energydata",
            name="energy",
        ),
    ]
