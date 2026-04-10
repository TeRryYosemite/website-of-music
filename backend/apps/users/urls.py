"""
用户模块路由
"""
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from . import views

urlpatterns = [
    # 认证
    path('send-code/', views.SendEmailCodeView.as_view(), name='send-email-code'),
    path('register/', views.RegisterView.as_view(), name='user-register'),
    path('login/', views.LoginView.as_view(), name='user-login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('profile/', views.ProfileView.as_view(), name='user-profile'),
    # 忘记密码
    path('forgot-password/', views.ForgotPasswordSendCodeView.as_view(), name='forgot-password'),
    path('reset-password/', views.ResetPasswordView.as_view(), name='reset-password'),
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
    # 管理员后台
    path('admin/users/', views.AdminUserListView.as_view(), name='admin-user-list'),
    path('admin/users/<int:pk>/', views.AdminUserDetailView.as_view(), name='admin-user-detail'),
    path('admin/stats/', views.AdminDashboardStatsView.as_view(), name='admin-dashboard-stats'),
]
