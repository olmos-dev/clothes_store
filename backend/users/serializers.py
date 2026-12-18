from djoser.serializers import UserCreatePasswordRetypeSerializer, UserSerializer


class CustomUserCreateSerializer(UserCreatePasswordRetypeSerializer):

    class Meta(UserCreatePasswordRetypeSerializer.Meta):
        fields = ("email","password")
                
class CustomUserSerializer(UserSerializer):
    """Return the optional address in Djoser user responses."""

    class Meta(UserSerializer.Meta):
        fields = UserSerializer.Meta.fields + (
            "address",
            "phone",
            "first_name",
            "last_name",
            "date_joined",
            "last_login"
        )