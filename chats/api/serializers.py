from rest_framework.serializers import ModelSerializer
from chats.models import Message, Group

class GroupSerializer(ModelSerializer):
    class Meta:
        model = Group
        fields = "__all__"
        read_only_fields = ["created_by", "created_at", "updated_at"]

class MessageSerializer(ModelSerializer):
    class Meta:
        model = Message
        fields = "__all__"