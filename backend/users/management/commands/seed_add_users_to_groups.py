from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from users.constants import OWNER_GROUP, DELIVERY_GROUP

User = get_user_model()


class Command(BaseCommand):
    help = "Assign users to groups"

    def handle(self, *args, **kwargs):
        assignments = {
          "user1@mail.com": OWNER_GROUP,
          "user2@mail.com": DELIVERY_GROUP,
        }

        for email, group_name in assignments.items():
            try:
                user = User.objects.get(email=email)
                group = Group.objects.get(name=group_name)

                # Si quieres un solo rol por usuario
                user.groups.clear()

                user.groups.add(group)

                self.stdout.write(
                    self.style.SUCCESS(
                        f"{email} assigned to {group_name}"
                    )
                )

            except User.DoesNotExist:
                self.stdout.write(
                    self.style.WARNING(
                        f"User not found: {email}"
                    )
                )

            except Group.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(
                        f"Group not found: {group_name}"
                    )
                )