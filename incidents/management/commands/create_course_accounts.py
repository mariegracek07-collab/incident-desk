import os

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction


class Command(BaseCommand):
    help = "Create the two course accounts from private environment variables."

    @transaction.atomic
    def handle(self, *args, **options):
        reporter_password = os.environ.get("INCIDENT_DESK_REPORTER_PASSWORD", "")
        admin_password = os.environ.get("INCIDENT_DESK_ADMIN_PASSWORD", "")
        if not reporter_password or not admin_password:
            raise CommandError(
                "Set INCIDENT_DESK_REPORTER_PASSWORD and INCIDENT_DESK_ADMIN_PASSWORD in the environment."
            )

        User = get_user_model()
        group, _ = Group.objects.get_or_create(name="Incident administrators")
        permissions = Permission.objects.filter(
            content_type__app_label="incidents",
            codename__in=("delete_incident", "delete_any_incident"),
        )
        if permissions.count() != 2:
            raise CommandError("Incident permissions are unavailable; run migrations before creating accounts.")
        group.permissions.set(permissions)

        reporter, _ = User.objects.get_or_create(username="Nazairefabsimple")
        reporter.is_active = True
        reporter.is_staff = False
        reporter.is_superuser = False
        reporter.set_password(reporter_password)
        reporter.save()

        admin_user, _ = User.objects.get_or_create(username="Nazairefabadmin")
        admin_user.is_active = True
        admin_user.is_staff = False
        admin_user.is_superuser = False
        admin_user.set_password(admin_password)
        admin_user.save()
        admin_user.groups.add(group)
        self.stdout.write(self.style.SUCCESS("Course accounts and least-privilege roles are ready."))
