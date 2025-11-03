from django.urls import path
from . import views

urlpatterns = [
    path('config/', views.library_config, name='library-config'),
    path('test-ai/', views.test_ai_connection_view, name='test-ai'),
]