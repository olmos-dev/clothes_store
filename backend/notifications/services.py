from .models import Notification


def create_notification(recipient,notification_type,title,sender=None,message="",data=None):
  return Notification.objects.create(
    recipient=recipient,
    sender=sender,
    notification_type=notification_type,
    title=title,
    message=message,
    data=data if data is not None else {},
  )