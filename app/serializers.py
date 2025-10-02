from rest_framework import serializers
from .models import Chat_history

class ChatHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Chat_history
        fields = '__all__'