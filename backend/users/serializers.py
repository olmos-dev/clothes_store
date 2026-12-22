from djoser.serializers import UserCreatePasswordRetypeSerializer, UserSerializer
from rest_framework import serializers
from users.constants import OWNER_GROUP, DELIVERY_GROUP


class CustomUserCreateSerializer(UserCreatePasswordRetypeSerializer):

    class Meta(UserCreatePasswordRetypeSerializer.Meta):
        fields = ("email","password")
                
class CustomUserSerializer(UserSerializer):
    """Return the optional address in Djoser user responses."""
    role = serializers.SerializerMethodField()
    
    class Meta(UserSerializer.Meta):
        fields = UserSerializer.Meta.fields + (
            "address",
            "phone",
            "first_name",
            "last_name",
            "date_joined",
            "last_login",
            "role",
        )
        
    def get_role(self, obj):
        groups = {group.name for group in obj.groups.all()}
        
        if OWNER_GROUP in groups:
            return "owner"
        
        if DELIVERY_GROUP in groups:
            return "delivery"
        
        return "customer"