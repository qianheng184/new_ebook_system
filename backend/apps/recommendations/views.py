from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .services import RecommendationService
from apps.books.serializers import BookSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def hot_recommendations(request):
    """热门推荐"""
    limit = int(request.query_params.get('limit', 6))
    books = RecommendationService.get_hot_recommendations(limit)
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def new_recommendations(request):
    """新书推荐"""
    limit = int(request.query_params.get('limit', 6))
    books = RecommendationService.get_new_recommendations(limit)
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def related_recommendations(request):
    """相关推荐"""
    book_id = request.query_params.get('book_id')
    if not book_id:
        return Response({'error': 'book_id参数必填'}, status=400)
    
    limit = int(request.query_params.get('limit', 6))
    books = RecommendationService.get_related_recommendations(book_id, limit)
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)