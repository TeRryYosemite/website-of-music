"""
用户模块路由
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from . import views

urlpatterns = [
    # 认证
    path('register/', views.RegisterView.as_view(), name='user-register'),
    path('login/', views.LoginView.as_view(), name='user-login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('profile/', views.ProfileView.as_view(), name='user-profile'),
    # 喜欢的歌曲
    path('liked-songs/', views.LikedSongListView.as_view(), name='liked-songs'),
    path('liked-songs/<int:song_id>/', views.LikedSongDeleteView.as_view(), name='liked-song-delete'),
    # 用户歌单
    path('playlists/', views.PlaylistListView.as_view(), name='playlists'),
    path('playlists/<int:pk>/', views.PlaylistDetailView.as_view(), name='playlist-detail'),
    path('playlists/<int:pk>/songs/', views.PlaylistSongsView.as_view(), name='playlist-songs'),
    path('playlists/<int:pk>/songs/<int:song_id>/', views.PlaylistSongDeleteView.as_view(), name='playlist-song-delete'),
    # 播放历史
    path('history/', views.PlayHistoryView.as_view(), name='play-history'),
    path('history/<int:pk>/', views.PlayHistoryDeleteView.as_view(), name='play-history-delete'),
]
