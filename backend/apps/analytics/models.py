from django.db import models


class VisitLog(models.Model):
    page = models.CharField(max_length=50, verbose_name='页面路径')
    ip = models.GenericIPAddressField(verbose_name='IP地址')
    user_agent = models.TextField(blank=True, verbose_name='浏览器信息')
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name='访问时间', db_index=True)
    
    class Meta:
        verbose_name = '访问日志'
        verbose_name_plural = '访问日志'
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.page} - {self.timestamp}"