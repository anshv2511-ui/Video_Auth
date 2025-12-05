from django.urls import path
from . import views

app_name = 'videos'

urlpatterns = [
    path('', views.video_list_view, name='video_list'),
    path('upload/', views.upload_video_view, name='upload_video'),
    path('<int:video_id>/', views.video_detail_view, name='video_detail'),
    path('<int:video_id>/delete/', views.delete_video_view, name='delete_video'),
    path('api/stats/', views.video_stats_api, name='video_stats_api'),
]