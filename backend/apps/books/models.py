from django.db import models
from apps.categories.models import Category


class Book(models.Model):
    # 基本信息
    title = models.CharField(max_length=200, verbose_name='书名')
    author = models.CharField(max_length=100, verbose_name='作者')
    isbn = models.CharField(max_length=13, unique=True, verbose_name='ISBN')
    publisher = models.CharField(max_length=100, verbose_name='出版社')
    publish_year = models.IntegerField(verbose_name='出版年份')
    
    # 分类和封面
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, verbose_name='分类')
    cover = models.ImageField(upload_to='covers/', blank=True, null=True, verbose_name='封面')
    description = models.TextField(blank=True, verbose_name='简介')
    
    # 库存信息
    stock_total = models.IntegerField(default=1, verbose_name='库存总数')
    stock_available = models.IntegerField(default=1, verbose_name='可借数量')
    
    # 统计信息
    borrow_count = models.IntegerField(default=0, verbose_name='借阅次数')
    view_count = models.IntegerField(default=0, verbose_name='浏览次数')
    
    # 时间戳
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    # 状态
    STATUS_CHOICES = [
        ('available', '可借阅'),
        ('unavailable', '已借出'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available', verbose_name='状态')
    
    class Meta:
        verbose_name = '图书'
        verbose_name_plural = '图书'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        # 自动更新状态
        if self.stock_available > 0:
            self.status = 'available'
        else:
            self.status = 'unavailable'
        super().save(*args, **kwargs)