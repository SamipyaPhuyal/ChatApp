from rest_framework.serializers import ModelSerializer
from users.models import User

class RegistrationSerializer(ModelSerializer):
    class Meta:
        model=User
        fields=["username","password"]

    def create(self, validated_data):
        User.objects.create(
            username=validated_data["username"],
            password=validated_data["password"],
            email=validated_data.get("email",self.allow_null)
        )
        return User