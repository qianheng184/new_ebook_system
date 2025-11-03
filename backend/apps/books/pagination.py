from rest_framework.pagination import PageNumberPagination


class BookPagination(PageNumberPagination):
    """图书分页器"""
    
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100
