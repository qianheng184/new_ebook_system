from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Q
from django.http import HttpResponse
import pandas as pd
import csv

from .models import Book
from .serializers import BookSerializer, BookImportSerializer
from apps.categories.models import Category


class BookViewSet(viewsets.ModelViewSet):
    """图书视图集"""
    
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    def get_permissions(self):
        # 开放读者侧只读接口，其它默认需认证
        if getattr(self, 'action', None) in [
            'list', 'retrieve', 'increment_view_count', 'search', 'categories'
        ]:
            return [AllowAny()]
        return [IsAuthenticated()]
    
    def get_queryset(self):
        queryset = Book.objects.all()
        
        # 搜索过滤
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(author__icontains=search) |
                Q(isbn__icontains=search)
            )
        
        # 分类过滤
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category_id=category)
        
        # 状态过滤
        status = self.request.query_params.get('status', None)
        if status:
            queryset = queryset.filter(status=status)
        
        # 年份范围过滤（用于读者搜索页）
        year_min = self.request.query_params.get('year_min')
        year_max = self.request.query_params.get('year_max')
        if year_min:
            try:
                queryset = queryset.filter(publish_year__gte=int(year_min))
            except ValueError:
                pass
        if year_max:
            try:
                queryset = queryset.filter(publish_year__lte=int(year_max))
            except ValueError:
                pass

        # 排序
        ordering = self.request.query_params.get('ordering', '-created_at')
        if ordering:
            queryset = queryset.order_by(ordering)
        
        return queryset
    
    @action(detail=False, methods=['post'], url_path='import')
    def import_books(self, request):
        """批量导入图书"""
        serializer = BookImportSerializer(data=request.data)
        
        if serializer.is_valid():
            file = serializer.validated_data['file']
            
            try:
                # 读取CSV文件
                df = pd.read_csv(file)
                
                success_count = 0
                failed_count = 0
                errors = []
                
                for index, row in df.iterrows():
                    try:
                        # 检查必需字段
                        if not row.get('书名') or not row.get('作者') or not row.get('ISBN'):
                            errors.append({
                                'row': index + 2,  # +2因为第一行是标题，索引从0开始
                                'message': '缺少必需字段：书名、作者或ISBN'
                            })
                            failed_count += 1
                            continue
                        
                        # 检查ISBN是否重复
                        if Book.objects.filter(isbn=row['ISBN']).exists():
                            errors.append({
                                'row': index + 2,
                                'message': f'ISBN {row["ISBN"]} 已存在'
                            })
                            failed_count += 1
                            continue
                        
                        # 处理分类
                        category = None
                        if row.get('分类'):
                            category, created = Category.objects.get_or_create(
                                name=row['分类']
                            )
                        
                        # 创建图书
                        book = Book.objects.create(
                            title=row['书名'],
                            author=row['作者'],
                            isbn=row['ISBN'],
                            publisher=row.get('出版社', ''),
                            publish_year=int(row.get('出版年份', 0)) if row.get('出版年份') else 0,
                            category=category,
                            description=row.get('简介', ''),
                            stock_total=int(row.get('库存数量', 1)),
                            stock_available=int(row.get('库存数量', 1)),
                        )
                        
                        success_count += 1
                        
                    except Exception as e:
                        errors.append({
                            'row': index + 2,
                            'message': str(e)
                        })
                        failed_count += 1
                
                return Response({
                    'success_count': success_count,
                    'failed_count': failed_count,
                    'errors': errors
                })
                
            except Exception as e:
                return Response({
                    'error': '文件处理失败',
                    'message': str(e)
                }, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def increment_view_count(self, request, pk=None):
        """增加浏览次数"""
        book = self.get_object()
        book.view_count += 1
        book.save()
        return Response({'view_count': book.view_count})

    @action(detail=False, methods=['get'], url_path='search', permission_classes=[AllowAny])
    def search(self, request):
        """按关键词搜索图书（兼容前端/books/search/?q=xxx）"""
        keyword = request.query_params.get('q', '')
        queryset = Book.objects.all()
        # 关键词
        if keyword:
            queryset = queryset.filter(
                Q(title__icontains=keyword) |
                Q(author__icontains=keyword) |
                Q(isbn__icontains=keyword)
            )
        # 分类
        category = request.query_params.get('category')
        if category:
            queryset = queryset.filter(category_id=category)
        # 状态
        status_param = request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param)
        # 年份范围
        year_min = request.query_params.get('year_min')
        year_max = request.query_params.get('year_max')
        if year_min:
            try:
                queryset = queryset.filter(publish_year__gte=int(year_min))
            except ValueError:
                pass
        if year_max:
            try:
                queryset = queryset.filter(publish_year__lte=int(year_max))
            except ValueError:
                pass
        # 排序
        ordering = request.query_params.get('ordering')
        if ordering:
            queryset = queryset.order_by(ordering)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = BookSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = BookSerializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='categories', permission_classes=[AllowAny])
    def categories(self, request):
        """返回分类树（兼容前端/books/categories/）"""
        from apps.categories.serializers import CategorySerializer
        top_categories = Category.objects.filter(parent__isnull=True).prefetch_related('children')
        serializer = CategorySerializer(top_categories, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'], url_path='import-sample', permission_classes=[IsAuthenticated])
    def import_sample(self, request):
        """一键导入示例数据（读取database/init-data/sample-books.csv）"""
        try:
            from django.conf import settings
            import pandas as pd
            from pathlib import Path

            sample_path = Path(settings.BASE_DIR).parent / 'database' / 'init-data' / 'sample-books.csv'
            if not sample_path.exists():
                return Response({'error': '示例数据文件不存在'}, status=status.HTTP_404_NOT_FOUND)

            df = pd.read_csv(sample_path, encoding='utf-8')
            success_count = 0
            failed_count = 0
            for _, row in df.iterrows():
                try:
                    if not row.get('书名') or not row.get('作者') or not row.get('ISBN'):
                        failed_count += 1
                        continue
                    if Book.objects.filter(isbn=row['ISBN']).exists():
                        failed_count += 1
                        continue
                    category = None
                    if row.get('分类'):
                        category, _ = Category.objects.get_or_create(name=row['分类'])
                    Book.objects.create(
                        title=row['书名'],
                        author=row['作者'],
                        isbn=row['ISBN'],
                        publisher=row.get('出版社', ''),
                        publish_year=int(row.get('出版年份', 0)) if row.get('出版年份') else 0,
                        category=category,
                        description=row.get('简介', ''),
                        stock_total=int(row.get('库存数量', 1)),
                        stock_available=int(row.get('库存数量', 1)),
                    )
                    success_count += 1
                except Exception:
                    failed_count += 1
            return Response({'success_count': success_count, 'failed_count': failed_count})
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
