from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the Editor group: manage website content, no user management."

    def handle(self, *args, **options):
        group, _ = Group.objects.get_or_create(name="Editor")
        permissions = Permission.objects.filter(content_type__app_label="college")
        group.permissions.set(permissions)
        self.stdout.write(f"Editor group ready with {permissions.count()} permissions.")
