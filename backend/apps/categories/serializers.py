from rest_framework import serializers
from .models import Category


class CategorySerializer(serializers.ModelSerializer):
    """分类序列化器"""
    
    children = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'parent', 'order', 'children', 'created_at']
    
    def get_children(self, obj):
        """获取子分类"""
        children = obj.children.all()
        return CategorySerializer(children, many=True).data if children.exists() else []