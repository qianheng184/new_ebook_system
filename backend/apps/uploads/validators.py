from django.core.exceptions import ValidationError


def validate_image_file(file):
    """验证图片文件"""
    allowed_types = ['image/jpeg', 'image/png', 'image/gif']
    max_size = 5 * 1024 * 1024  # 5MB
    
    # 验证文件类型
    if file.content_type not in allowed_types:
        raise ValidationError('只支持JPEG、PNG、GIF格式的图片')
    
    # 验证文件大小
    if file.size > max_size:
        raise ValidationError(f'文件大小不能超过{max_size / (1024 * 1024)}MB')
    
    return True


def validate_csv_file(file):
    """验证CSV文件"""
    if not file.name.endswith('.csv'):
        raise ValidationError('只支持CSV格式的文件')
    
    max_size = 10 * 1024 * 1024  # 10MB
    if file.size > max_size:
        raise ValidationError(f'文件大小不能超过{max_size / (1024 * 1024)}MB')
    
    return True
