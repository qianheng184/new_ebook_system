from .models import VisitLog


class VisitLogMiddleware:
    """访问日志中间件"""
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # 只记录读者网站的页面访问，排除API请求
        if not request.path.startswith('/api/') and not request.path.startswith('/admin/'):
            VisitLog.objects.create(
                page=request.path,
                ip=self.get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )
        
        response = self.get_response(request)
        return response
    
    def get_client_ip(self, request):
        """获取客户端IP"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip