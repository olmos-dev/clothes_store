from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group
from users.constants import OWNER_GROUP, DELIVERY_GROUP


class Command(BaseCommand):
    help = "Create default roles"
    
    def handle(self, *args, **kwargs):
      Group.objects.get_or_create(name=OWNER_GROUP)
      Group.objects.get_or_create(name=DELIVERY_GROUP)

      self.stdout.write(
        self.style.SUCCESS("Roles created successfully")
      )