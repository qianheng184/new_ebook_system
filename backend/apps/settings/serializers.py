from rest_framework import serializers
from .models import LibraryConfig


class LibraryConfigSerializer(serializers.ModelSerializer):
    """图书馆配置序列化器"""
    
    class Meta:
        model = LibraryConfig
        fields = '__all__'
        read_only_fields = ['updated_at']