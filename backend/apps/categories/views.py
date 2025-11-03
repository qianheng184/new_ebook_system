from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Category
from .serializers import CategorySerializer


class CategoryViewSet(viewsets.ModelViewSet):
    """分类视图集"""
    
    queryset = Category.objects.filter(parent__isnull=True)  # 只返回顶级分类
    serializer_class = CategorySerializer
    
    def get_queryset(self):
        """获取分类树"""
        return Category.objects.filter(parent__isnull=True).prefetch_related('children')

    def get_permissions(self):
        # 列表/详情公开，其它操作需认证
        if getattr(self, 'action', None) in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]
