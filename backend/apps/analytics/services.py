from datetime import datetime, timedelta
from django.db.models import Count, Q
from .models import VisitLog
from apps.books.models import Book
from apps.borrowing.models import BorrowRecord


class AnalyticsService:
    """数据分析服务"""
    
    @staticmethod
    def get_core_stats():
        """获取核心统计数据"""
        today = datetime.now().date()
        
        return {
            'total_books': Book.objects.count(),
            'total_categories': Book.objects.values('category').distinct().count(),
            'today_visits': VisitLog.objects.filter(timestamp__date=today).count(),
            'total_borrows': BorrowRecord.objects.count(),
            'active_borrows': BorrowRecord.objects.filter(status='borrowed').count(),
            'new_books_7days': Book.objects.filter(created_at__date__gte=today - timedelta(days=7)).count()
        }
    
    @staticmethod
    def get_visit_trends(days=7):
        """获取访问趋势"""
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=days-1)
        
        trends = []
        current_date = start_date
        
        while current_date <= end_date:
            visits = VisitLog.objects.filter(timestamp__date=current_date).count()
            borrows = BorrowRecord.objects.filter(borrow_date__date=current_date).count()
            
            trends.append({
                'date': current_date.strftime('%Y-%m-%d'),
                'visits': visits,
                'borrows': borrows
            })
            
            current_date += timedelta(days=1)
        
        return trends
    
    @staticmethod
    def get_hot_books(limit=10):
        """获取热门图书排行"""
        return Book.objects.annotate(
            total_views=Count('view_count'),
            total_borrows=Count('borrow_count')
        ).order_by('-borrow_count', '-view_count')[:limit]

    @staticmethod
    def get_category_distribution():
        """获取分类分布（用于数据大屏饼图）"""
        from apps.categories.models import Category
        # 统计每个分类下的图书数量
        data = (
            Book.objects
            .values('category__name')
            .annotate(count=Count('id'))
            .order_by('-count')
        )
        # 映射为 echarts 需要的 {name, value}
        return [
            {
                'name': item['category__name'] or '未分类',
                'value': item['count']
            }
            for item in data
        ]
