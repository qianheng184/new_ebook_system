from rest_framework import serializers


class ChatSerializer(serializers.Serializer):
    """对话序列化器"""
    
    question = serializers.CharField(max_length=500)
    session_id = serializers.CharField(max_length=100, required=False)