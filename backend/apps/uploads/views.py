from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import os
from django.core.files.storage import default_storage
from django.conf import settings


@api_view(['POST'])
def upload_cover(request):
    """上传图书封面"""
    file = request.FILES.get('file')
    
    if not file:
        return Response({'error': '文件不能为空'}, status=status.HTTP_400_BAD_REQUEST)
    
    # 验证文件类型
    allowed_types = ['image/jpeg', 'image/png', 'image/gif']
    if file.content_type not in allowed_types:
        return Response({'error': '只支持JPEG、PNG、GIF格式的图片'}, status=status.HTTP_400_BAD_REQUEST)
    
    # 验证文件大小（最大5MB）
    if file.size > 5 * 1024 * 1024:
        return Response({'error': '文件大小不能超过5MB'}, status=status.HTTP_400_BAD_REQUEST)
    
    # 保存文件
    file_path = default_storage.save(f'covers/{file.name}', file)
    file_url = f'{settings.MEDIA_URL}{file_path}'
    
    return Response({'url': file_url})