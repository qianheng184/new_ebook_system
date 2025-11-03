from django.urls import path
from . import views

urlpatterns = [
    path('stats/', views.dashboard_stats, name='dashboard-stats'),
    path('trends/', views.visit_trends, name='visit-trends'),
    path('hot-books/', views.hot_books, name='hot-books'),
    path('category-distribution/', views.category_distribution, name='category-distribution'),
]
