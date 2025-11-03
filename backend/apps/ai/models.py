from django.db import models


class ChatHistory(models.Model):
    session_id = models.CharField(max_length=100, verbose_name='会话ID', db_index=True)
    question = models.TextField(verbose_name='用户问题')
    answer = models.TextField(verbose_name='AI回答')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        verbose_name = '对话历史'
        verbose_name_plural = '对话历史'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.session_id} - {self.question[:50]}..."