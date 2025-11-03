from django.urls import path
from . import views

urlpatterns = [
    path('hot/', views.hot_recommendations, name='hot-recommendations'),
    path('new/', views.new_recommendations, name='new-recommendations'),
    path('related/', views.related_recommendations, name='related-recommendations'),
]