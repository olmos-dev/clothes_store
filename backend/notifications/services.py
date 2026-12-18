from django.conf import settings
from django.utils import timezone
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from .models import Notification


EMAIL_TEMPLATES = {
  Notification.NotificationType.ORDER_CREATED: "emails/order_created.html",
  Notification.NotificationType.ORDER_CONFIRMED: "emails/order_confirmed.html",
  Notification.NotificationType.ORDER_ASSIGNED: "emails/order_assigned.html",
  Notification.NotificationType.ORDER_DELIVERED: "emails/order_delivered.html",
  Notification.NotificationType.ORDER_CANCELLED: "emails/order_cancelled.html",
  Notification.NotificationType.ORDER_RETURNED: "emails/order_returned.html",
  Notification.NotificationType.DELIVERY_DATE_UPDATED: "emails/delivery_date_updated.html",
  Notification.NotificationType.LOW_STOCK: "emails/low_stock.html",
  Notification.NotificationType.OUT_OF_STOCK: "emails/out_of_stock.html",
}

def get_email_template(notification_type):
  
  template = EMAIL_TEMPLATES.get(notification_type)
  
  if not template:
    raise ValueError(f"Does not exist this template: {notification_type}")
  
  return template

#NOTIFICATIONS DATABASE
def create_notification(recipient,notification_type,title,sender=None,message="",data=None):
  return Notification.objects.create(
    recipient=recipient,
    sender=sender,
    notification_type=notification_type,
    title=title,
    message=message,
    data=data if data is not None else {},
  )
  
#NOTIFICATIONS EMAIL - SMTP
def send_order_notify(
  recipient = None, 
  order = None,
  notification_type = "", 
  title="",
  message="",
  id = 0,
):
  
  template_path = get_email_template(notification_type)
  
  context = {
    "recipient": f"{getattr(recipient, 'first_name', '')} {getattr(recipient, 'last_name', '')}".strip(),
    "title": title,
    "message": message,
    "folio": getattr(order, "folio", None),
    "total": getattr(order, "total", None),
    "id": id,
    "created_at":getattr(order, "created_at", timezone.now()),
    "first_name_customer": order.customer.first_name or "",
    "last_name_customer": order.customer.last_name or "",
    "address_customer": getattr(order.customer, "address", None),
    "phone_customer": getattr(order.customer, "phone", None),
    "delivery_date": getattr(order, "delivery_date", None),
    "order":order,
  }

  html_content = render_to_string(
    template_path,
    context
  )
  
  email = EmailMessage(
    subject=title,
    body=html_content,
    from_email=settings.DEFAULT_FROM_EMAIL,
    to=[recipient.email],
  )

  email.content_subtype = "html"

  email.send(fail_silently=False)