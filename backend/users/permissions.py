from rest_framework.permissions import BasePermission, SAFE_METHODS
from .constants import OWNER_GROUP, DELIVERY_GROUP

class IsOwnerOrReadOnly(BasePermission):
  """
  - Anonymous users: No access.
  - Authenticated users (owner, delivery, customer): Read-only access (GET, HEAD, OPTIONS).
  - Owner only: Full write access (create, update, delete).
  """
  def has_permission(self, request, view):
    if not request.user.is_authenticated:
      return False
        
    if request.method in SAFE_METHODS:
      return True
    
    return request.user.groups.filter(name=OWNER_GROUP).exists()
  
class IsOwnerOnly(BasePermission):
  def has_permission(self, request, view):
    return(
      request.user.is_authenticathed
      and request.user.groups.filter(name=OWNER_GROUP).exists()
    )
    
class IsDeliveryOnly(BasePermission):
  def has_permission(self, request, view):
    return(
      request.user.is_authenticathed
      and request.user.groups.filter(name=DELIVERY_GROUP).exists()
    )
    
class IsCustomerOnly(BasePermission):
    def has_permission(self, request, view):
      return (
          request.user.is_authenticated
          and not request.user.groups.exists()
      )