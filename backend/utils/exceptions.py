from rest_framework.exceptions import APIException
from rest_framework import status


class CustomAPIException(APIException):
    """自定义API异常"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = '请求错误'
    default_code = 'error'


class ResourceNotFoundException(APIException):
    """资源未找到异常"""
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = '资源未找到'
    default_code = 'not_found'


class PermissionDeniedException(APIException):
    """权限拒绝异常"""
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = '没有权限执行此操作'
    default_code = 'permission_denied'


class ValidationException(APIException):
    """验证异常"""
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = '数据验证失败'
    default_code = 'validation_error'
