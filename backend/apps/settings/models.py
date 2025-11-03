from django.db import models


class LibraryConfig(models.Model):
    # 基本信息
    name = models.CharField(max_length=100, verbose_name='图书馆名称')
    logo = models.ImageField(upload_to='logos/', blank=True, null=True, verbose_name='Logo')
    
    # 联系方式
    contact_phone = models.CharField(max_length=20, blank=True, verbose_name='联系电话')
    contact_email = models.EmailField(blank=True, verbose_name='联系邮箱')
    address = models.CharField(max_length=200, blank=True, verbose_name='地址')
    opening_hours = models.TextField(blank=True, verbose_name='开放时间')
    
    # 系统参数
    borrow_days = models.IntegerField(default=30, verbose_name='借阅天数')
    max_borrow_books = models.IntegerField(default=5, verbose_name='最大借阅数量')
    
    # AI配置
    ai_enabled = models.BooleanField(default=False, verbose_name='启用AI问答')
    openai_api_key = models.CharField(max_length=200, blank=True, verbose_name='OpenAI API Key')
    openai_model = models.CharField(max_length=50, default='gpt-3.5-turbo', verbose_name='AI模型')
    ai_temperature = models.FloatField(default=0.7, verbose_name='AI温度参数')
    
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '图书馆配置'
        verbose_name_plural = '图书馆配置'

    def __str__(self):
        return self.name