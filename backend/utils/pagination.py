from rest_framework.pagination import PageNumberPagination


class StandardResultsSetPagination(PageNumberPagination):
    """通用分页器"""
    
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class LargeResultsSetPagination(PageNumberPagination):
    """大数据集分页器"""
    
    page_size = 50
    page_size_query_param = 'page_size'
    max_page_size = 200
