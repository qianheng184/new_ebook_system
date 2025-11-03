from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import LibraryConfig
from .serializers import LibraryConfigSerializer
from .utils import test_ai_connection


@api_view(['GET', 'PUT'])
def library_config(request):
    """获取或更新图书馆配置"""
    
    # 获取或创建配置
    config, created = LibraryConfig.objects.get_or_create(id=1)
    
    if request.method == 'GET':
        serializer = LibraryConfigSerializer(config)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = LibraryConfigSerializer(config, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def test_ai_connection_view(request):
    """测试AI连接"""
    api_key = request.data.get('api_key')
    model = request.data.get('model', 'gpt-3.5-turbo')
    
    if not api_key:
        return Response({'error': 'API Key不能为空'}, status=status.HTTP_400_BAD_REQUEST)
    
    result = test_ai_connection(api_key, model)
    return Response(result)