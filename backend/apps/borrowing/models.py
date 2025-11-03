from django.db import models
from django.utils import timezone
from apps.books.models import Book


class BorrowRecord(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name='图书')
    reader_name = models.CharField(max_length=50, verbose_name='读者姓名')
    reader_contact = models.CharField(max_length=20, verbose_name='联系方式')
    borrow_date = models.DateTimeField(auto_now_add=True, verbose_name='借阅日期')
    due_date = models.DateTimeField(verbose_name='应还日期')  # 借阅时+30天
    return_date = models.DateTimeField(null=True, blank=True, verbose_name='实际归还日期')
    
    STATUS_CHOICES = [
        ('borrowed', '借出'),
        ('returned', '已还'),
        ('overdue', '逾期'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='borrowed', verbose_name='状态')
    
    class Meta:
        verbose_name = '借阅记录'
        verbose_name_plural = '借阅记录'
        ordering = ['-borrow_date']

    def __str__(self):
        return f"{self.reader_name} - {self.book.title}"
    
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        
        # 如果是新记录，更新图书库存和借阅次数
        if is_new:
            self.book.stock_available -= 1
            self.book.borrow_count += 1
            self.book.save()
        else:
            # 如果是归还操作
            old_status = BorrowRecord.objects.filter(pk=self.pk).values_list('status', flat=True).first()
            if old_status != 'returned' and self.status == 'returned':
                self.return_date = timezone.now()
                self.book.stock_available += 1
                self.book.save()
        
        super().save(*args, **kwargs)