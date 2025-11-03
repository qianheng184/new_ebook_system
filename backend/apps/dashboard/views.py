from rest_framework.decorators import api_view
from rest_framework.response import Response
from apps.analytics.services import AnalyticsService


@api_view(['GET'])
def dashboard_stats(request):
    """获取数据大屏统计"""
    stats = AnalyticsService.get_core_stats()
    return Response(stats)


@api_view(['GET'])
def visit_trends(request):
    """获取访问趋势"""
    days = int(request.query_params.get('days', 7))
    trends = AnalyticsService.get_visit_trends(days)
    return Response(trends)


@api_view(['GET'])
def hot_books(request):
    """获取热门图书排行"""
    limit = int(request.query_params.get('limit', 10))
    books = AnalyticsService.get_hot_books(limit)
    
    from apps.books.serializers import BookSerializer
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def category_distribution(request):
    """获取图书分类分布"""
    dist = AnalyticsService.get_category_distribution()
    return Response(dist)
