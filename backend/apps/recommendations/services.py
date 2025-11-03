from apps.books.models import Book


class RecommendationService:
    """推荐服务"""
    
    @staticmethod
    def get_hot_recommendations(limit=6):
        """获取热门推荐"""
        return Book.objects.order_by('-borrow_count', '-view_count')[:limit]
    
    @staticmethod
    def get_new_recommendations(limit=6):
        """获取新书推荐"""
        return Book.objects.order_by('-created_at')[:limit]
    
    @staticmethod
    def get_related_recommendations(book_id, limit=6):
        """获取相关推荐"""
        try:
            book = Book.objects.get(id=book_id)
            
            # 同分类的图书，排除当前图书
            related_books = Book.objects.filter(
                category=book.category
            ).exclude(id=book_id).order_by('-borrow_count', '-view_count')[:limit]
            
            return related_books
        except Book.DoesNotExist:
            return Book.objects.none()