from django.urls import path
from . import views

urlpatterns = [
    path('cover/', views.upload_cover, name='upload-cover'),
]