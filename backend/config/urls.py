"""
URL configuration for library_system project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.accounts.urls')),
    path('api/books/', include('apps.books.urls')),
    path('api/categories/', include('apps.categories.urls')),
    path('api/borrows/', include('apps.borrowing.urls')),
    path('api/dashboard/', include('apps.dashboard.urls')),
    path('api/recommendations/', include('apps.recommendations.urls')),
    path('api/settings/', include('apps.settings.urls')),
    path('api/uploads/', include('apps.uploads.urls')),
    path('api/ai/', include('apps.ai.urls')),
]

# 开发环境下的媒体文件服务
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)