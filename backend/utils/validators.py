from django.core.exceptions import ValidationError
from django.core.validators import EmailValidator
import re


def validate_isbn(value):
    """验证ISBN格式"""
    # 移除连字符
    isbn = value.replace('-', '').replace(' ', '')
    
    # ISBN-10或ISBN-13
    if len(isbn) not in [10, 13]:
        raise ValidationError('ISBN必须是10位或13位')
    
    if not isbn.isdigit():
        raise ValidationError('ISBN只能包含数字')
    
    return True


def validate_phone_number(value):
    """验证手机号格式"""
    pattern = r'^1[3-9]\d{9}$'
    if not re.match(pattern, value):
        raise ValidationError('手机号格式不正确')
    
    return True


def validate_year(value):
    """验证年份"""
    if value < 1000 or value > 9999:
        raise ValidationError('年份格式不正确')
    
    return True
