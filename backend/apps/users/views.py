"""
用户模块视图
"""
from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import User, UserLikedSong, Playlist, PlaylistSong, PlayHistory
from .serializers import (
    RegisterSerializer, UserSerializer, CustomTokenObtainPairSerializer,
    UserLikedSongSerializer, PlaylistSerializer, PlaylistSongSerializer,
    PlayHistorySerializer,
)


class RegisterView(generics.CreateAPIView):
    """用户注册接口 POST /api/users/register/"""
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {'message': '注册成功', 'user': UserSerializer(user).data},
            status=status.HTTP_201_CREATED
        )


class LoginView(TokenObtainPairView):
    """用户登录接口 POST /api/users/login/"""
    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = [permissions.AllowAny]


class ProfileView(generics.RetrieveUpdateAPIView):
    """获取/更新当前用户信息 GET/PUT /api/users/profile/"""
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
    
    def get_serializer_context(self):
        """传递request到序列化器"""
        context = super().get_serializer_context()
        context['request'] = self.request
        return context


# -------- 喜欢歌曲 --------

class LikedSongListView(generics.ListCreateAPIView):
    """获取/添加喜欢的歌曲 GET/POST /api/users/liked-songs/"""
    serializer_class = UserLikedSongSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # 按创建时间倒序排列，最新的在前面
        return UserLikedSong.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LikedSongDeleteView(generics.DestroyAPIView):
    """取消喜欢某首歌 DELETE /api/users/liked-songs/<song_id>/"""
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserLikedSong.objects.get(
            user=self.request.user,
            song_id=self.kwargs['song_id']
        )

    def destroy(self, request, *args, **kwargs):
        try:
            instance = self.get_object()
            instance.delete()
            return Response({'message': '已取消喜欢'}, status=status.HTTP_200_OK)
        except UserLikedSong.DoesNotExist:
            return Response({'message': '歌曲不在喜欢列表中'}, status=status.HTTP_404_NOT_FOUND)


# -------- 用户歌单 --------

class PlaylistListView(generics.ListCreateAPIView):
    """获取/创建用户歌单 GET/POST /api/users/playlists/"""
    serializer_class = PlaylistSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Playlist.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def get_serializer_context(self):
        """传递request到序列化器"""
        context = super().get_serializer_context()
        context['request'] = self.request
        return context


class PlaylistDetailView(generics.RetrieveUpdateDestroyAPIView):
    """歌单详情/编辑/删除 GET/PUT/DELETE /api/users/playlists/<pk>/"""
    serializer_class = PlaylistSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Playlist.objects.filter(user=self.request.user)
    
    def get_serializer_context(self):
        """传递request到序列化器"""
        context = super().get_serializer_context()
        context['request'] = self.request
        return context


class PlaylistSongsView(generics.ListCreateAPIView):
    """歌单内歌曲列表/添加歌曲 GET/POST /api/users/playlists/<pk>/songs/"""
    serializer_class = PlaylistSongSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        playlist = Playlist.objects.get(pk=self.kwargs['pk'], user=self.request.user)
        return PlaylistSong.objects.filter(playlist=playlist)

    def perform_create(self, serializer):
        playlist = Playlist.objects.get(pk=self.kwargs['pk'], user=self.request.user)
        serializer.save(playlist=playlist)


class PlaylistSongDeleteView(APIView):
    """从歌单中移除歌曲 DELETE /api/users/playlists/<pk>/songs/<song_id>/"""
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, pk, song_id):
        try:
            playlist = Playlist.objects.get(pk=pk, user=request.user)
            song = PlaylistSong.objects.get(playlist=playlist, song_id=song_id)
            song.delete()
            return Response({'message': '已从歌单移除'}, status=status.HTTP_200_OK)
        except (Playlist.DoesNotExist, PlaylistSong.DoesNotExist):
            return Response({'message': '未找到对应歌曲'}, status=status.HTTP_404_NOT_FOUND)


# -------- 播放历史 --------

class PlayHistoryView(generics.ListCreateAPIView):
    """获取/记录播放历史 GET/POST /api/users/history/"""
    serializer_class = PlayHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return PlayHistory.objects.filter(user=self.request.user)[:100]

    def perform_create(self, serializer):
        # 同一首歌只保留最新一条：先删除旧记录再创建新的
        song_id = serializer.validated_data.get('song_id')
        if song_id:
            PlayHistory.objects.filter(user=self.request.user, song_id=song_id).delete()
        serializer.save(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        """清空当前用户全部播放历史 DELETE /api/users/history/"""
        count, _ = PlayHistory.objects.filter(user=request.user).delete()
        return Response({'message': f'已清空 {count} 条播放记录'}, status=status.HTTP_200_OK)


class PlayHistoryDeleteView(APIView):
    """删除单条播放记录 DELETE /api/users/history/<id>/"""
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, pk):
        try:
            record = PlayHistory.objects.get(pk=pk, user=request.user)
            record.delete()
            return Response({'message': '已删除'}, status=status.HTTP_200_OK)
        except PlayHistory.DoesNotExist:
            return Response({'message': '记录不存在'}, status=status.HTTP_404_NOT_FOUND)
