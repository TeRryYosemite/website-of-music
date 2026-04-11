"""
用户模块视图
"""
import random
import logging
from django.core.cache import cache
from django.core.mail import send_mail
from django.conf import settings
from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import User, UserLikedSong, Playlist, PlaylistSong, PlayHistory
from .serializers import (
    RegisterSerializer, UserSerializer, CustomTokenObtainPairSerializer,
    UserLikedSongSerializer, PlaylistSerializer, PlaylistSongSerializer,
    PlayHistorySerializer, AdminUserManageSerializer,
)

logger = logging.getLogger(__name__)


class SendEmailCodeView(APIView):
    """发送注册验证码 POST /api/users/send-code/"""
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email', '').strip()
        if not email:
            return Response({'detail': '请填写邮箱地址'}, status=status.HTTP_400_BAD_REQUEST)

        # 检查邮箱是否已被注册
        if User.objects.filter(email=email).exists():
            return Response({'detail': '该邮箱已被注册，请直接登录'}, status=status.HTTP_400_BAD_REQUEST)

        # 防刻刷：60秒内同一邮箱只能发一次
        throttle_key = f'send_code_throttle_{email}'
        if cache.get(throttle_key):
            return Response({'detail': '请勿频繁操作，60秒后再试'}, status=status.HTTP_429_TOO_MANY_REQUESTS)

        # 生成 6 位数字验证码
        code = str(random.randint(100000, 999999))
        expire = getattr(settings, 'EMAIL_VERIFY_CODE_EXPIRE', 300)
        cache.set(f'email_code_{email}', code, expire)
        cache.set(throttle_key, '1', 60)  # 60秒防刻刷

        try:
            send_mail(
                subject='音纪 — 注册验证码',
                message=f'你好！你的验证码是：{code}，有效期 {expire // 60} 分钟。如非本人操作请忽略此邮件。',
                html_message=f'''
                <div style="font-family:sans-serif;max-width:520px;margin:40px auto;background:#f8f9fa;border-radius:16px;overflow:hidden;">
                    <div style="background:linear-gradient(135deg,#2b6bff,#845ef7);padding:32px;text-align:center;">
                        <div style="font-size:36px;">&#9835;</div>
                        <h1 style="color:#fff;font-size:22px;margin:12px 0 4px;">音纪注册验证</h1>
                        <p style="color:rgba(255,255,255,0.8);font-size:14px;">Music Platform</p>
                    </div>
                    <div style="padding:32px;">
                        <p style="color:#333;font-size:15px;">Hi！欢迎加入音纪，你的验证码是：</p>
                        <div style="background:#fff;border:2px dashed #2b6bff;border-radius:12px;padding:24px;text-align:center;margin:20px 0;">
                            <span style="font-size:40px;font-weight:800;letter-spacing:8px;color:#2b6bff;">{code}</span>
                        </div>
                        <p style="color:#777;font-size:13px;">验证码有效期为 <strong>{expire // 60} 分钟</strong>，请勿泄露给他人。</p>
                        <p style="color:#aaa;font-size:12px;。">如非本人操作，请忽略此邮件。</p>
                    </div>
                </div>
                ''',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )
            return Response({'detail': '验证码已发送，请查收邮箱'}, status=status.HTTP_200_OK)
        except Exception as e:
            logger.error(f'发送验证码失败: {e}')
            cache.delete(f'email_code_{email}')
            cache.delete(throttle_key)
            return Response({'detail': '邮件发送失败，请稍后重试'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ForgotPasswordSendCodeView(APIView):
    """忘记密码 — 发送重置验证码 POST /api/users/forgot-password/"""
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email', '').strip()
        if not email:
            return Response({'detail': '请填写邮箱地址'}, status=status.HTTP_400_BAD_REQUEST)

        # 检查邮箱是否存在
        if not User.objects.filter(email=email).exists():
            return Response({'detail': '该邮箱尚未注册，请先注册账号'}, status=status.HTTP_400_BAD_REQUEST)

        # 60 秒防刷限制
        throttle_key = f'reset_code_throttle_{email}'
        if cache.get(throttle_key):
            return Response({'detail': '请勿频繁操作，60秒后再试'}, status=status.HTTP_429_TOO_MANY_REQUESTS)

        # 生成 6 位验证码，存入 cache（独立 key，与注册码区分）
        code = str(random.randint(100000, 999999))
        expire = getattr(settings, 'EMAIL_VERIFY_CODE_EXPIRE', 300)
        cache.set(f'reset_code_{email}', code, expire)
        cache.set(throttle_key, '1', 60)

        try:
            send_mail(
                subject='音纪 — 密码重置验证码',
                message=f'你好！你的密码重置验证码是：{code}，有效期 {expire // 60} 分钟。如非本人操作请忽略此邮件。',
                html_message=f'''
                <div style="font-family:sans-serif;max-width:520px;margin:40px auto;background:#f8f9fa;border-radius:16px;overflow:hidden;">
                    <div style="background:linear-gradient(135deg,#ff6b6b,#ff8e53);padding:32px;text-align:center;">
                        <div style="font-size:36px;">🔑</div>
                        <h1 style="color:#fff;font-size:22px;margin:12px 0 4px;">密码重置验证</h1>
                        <p style="color:rgba(255,255,255,0.8);font-size:14px;">Music Platform</p>
                    </div>
                    <div style="padding:32px;">
                        <p style="color:#333;font-size:15px;">Hi！你正在重置音纪账号密码，验证码是：</p>
                        <div style="background:#fff;border:2px dashed #ff6b6b;border-radius:12px;padding:24px;text-align:center;margin:20px 0;">
                            <span style="font-size:40px;font-weight:800;letter-spacing:8px;color:#ff6b6b;">{code}</span>
                        </div>
                        <p style="color:#777;font-size:13px;">验证码有效期为 <strong>{expire // 60} 分钟</strong>，请勿泄露给他人。</p>
                        <p style="color:#aaa;font-size:12px;">如非本人操作，请忽略此邮件，你的账号密码不会被修改。</p>
                    </div>
                </div>
                ''',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )
            return Response({'detail': '重置验证码已发送，请查收邮箱'}, status=status.HTTP_200_OK)
        except Exception as e:
            logger.error(f'发送重置验证码失败: {e}')
            cache.delete(f'reset_code_{email}')
            cache.delete(throttle_key)
            return Response({'detail': '邮件发送失败，请稍后重试'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ResetPasswordView(APIView):
    """忘记密码 — 校验验证码并重置密码 POST /api/users/reset-password/"""
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email', '').strip()
        code = request.data.get('code', '').strip()
        new_password = request.data.get('new_password', '').strip()

        if not all([email, code, new_password]):
            return Response({'detail': '请填写完整信息'}, status=status.HTTP_400_BAD_REQUEST)

        if len(new_password) < 6:
            return Response({'detail': '密码长度不能少于 6 位'}, status=status.HTTP_400_BAD_REQUEST)

        # 校验验证码
        cached_code = cache.get(f'reset_code_{email}')
        if not cached_code:
            return Response({'detail': '验证码已过期，请重新获取'}, status=status.HTTP_400_BAD_REQUEST)
        if code != cached_code:
            return Response({'detail': '验证码错误'}, status=status.HTTP_400_BAD_REQUEST)

        # 查找用户并更新密码
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'detail': '用户不存在'}, status=status.HTTP_404_NOT_FOUND)

        user.set_password(new_password)
        user.save()

        # 重置成功后删除验证码缓存
        cache.delete(f'reset_code_{email}')
        cache.delete(f'reset_code_throttle_{email}')

        return Response({'detail': '密码重置成功，请使用新密码登录'}, status=status.HTTP_200_OK)


class RegisterView(generics.CreateAPIView):
    """用户注册接口 POST /api/users/register/"""
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        email = request.data.get('email', '').strip()
        code = request.data.get('code', '').strip()

        # 验证验证码
        cached_code = cache.get(f'email_code_{email}')
        if not cached_code:
            return Response({'detail': '验证码已过期，请重新获取'}, status=status.HTTP_400_BAD_REQUEST)
        if code != cached_code:
            return Response({'detail': '验证码错误'}, status=status.HTTP_400_BAD_REQUEST)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        # 验证成功后删除缓存中的验证码
        cache.delete(f'email_code_{email}')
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
        from django.utils import timezone
        import datetime
        # 自动删除一周前的最近播放，避免造成数据库压力过大
        one_week_ago = timezone.now() - datetime.timedelta(days=7)
        PlayHistory.objects.filter(user=self.request.user, played_at__lt=one_week_ago).delete()
        
        return PlayHistory.objects.filter(user=self.request.user)[:100]

    def perform_create(self, serializer):
        from django.utils import timezone
        import datetime
        # 同一首歌只保留最新一条：先删除旧记录再创建新的
        song_id = serializer.validated_data.get('song_id')
        if song_id:
            PlayHistory.objects.filter(user=self.request.user, song_id=song_id).delete()
            
        # 每次添加新记录时，也顺便清理一周前的数据
        one_week_ago = timezone.now() - datetime.timedelta(days=7)
        PlayHistory.objects.filter(user=self.request.user, played_at__lt=one_week_ago).delete()
        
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


# -------- 管理员接口 --------

class AdminUserListView(generics.ListAPIView):
    """获取所有用户信息（仅管理员） GET /api/users/admin/users/"""
    from rest_framework.permissions import IsAdminUser
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = AdminUserManageSerializer
    permission_classes = [IsAdminUser]


class AdminUserDetailView(generics.RetrieveUpdateDestroyAPIView):
    """编辑/删除特定用户（仅管理员） GET/PUT/DELETE /api/users/admin/users/<pk>/"""
    from rest_framework.permissions import IsAdminUser
    queryset = User.objects.all()
    serializer_class = AdminUserManageSerializer
    permission_classes = [IsAdminUser]

    def perform_destroy(self, instance):
        from rest_framework.exceptions import PermissionDenied
        if instance.username == '读书成诗':
            raise PermissionDenied("此最高管理员账号不可被删除")
        if instance == self.request.user:
            raise PermissionDenied("不能进行自杀式删除")
        super().perform_destroy(instance)

    def perform_update(self, serializer):
        from rest_framework.exceptions import PermissionDenied
        instance = self.get_object()
        new_is_superuser = serializer.validated_data.get('is_superuser')
        new_is_active = serializer.validated_data.get('is_active')
        
        # 降级判断：原本是 superuser，现在被设置为 False
        if instance.is_superuser and new_is_superuser is False:
            if instance.username == '读书成诗':
                raise PermissionDenied("系统最高级管理员不可被降权")
            if instance == self.request.user:
                raise PermissionDenied("管理员不能撤销自身的管理权限")
                
        # 封禁判断：原本活跃，修改为不活跃
        if instance.is_active and new_is_active is False:
            if instance.username == '读书成诗':
                raise PermissionDenied("系统最高级管理员不可被封禁")
            if instance == self.request.user:
                raise PermissionDenied("不能封禁自身账号")
                
        serializer.save()


class AdminDashboardStatsView(APIView):
    """获取后台系统大盘数据（仅管理员） GET /api/users/admin/stats/"""
    from rest_framework.permissions import IsAdminUser
    permission_classes = [IsAdminUser]

    def get(self, request):
        from .models import User, Playlist, UserLikedSong, PlayHistory
        from django.utils import timezone
        import datetime
        now = timezone.now()
        start_of_week = now - datetime.timedelta(days=7)
        
        total_users = User.objects.count()
        new_users_week = User.objects.filter(date_joined__gte=start_of_week).count()
        
        total_playlists = Playlist.objects.count()
        total_liked_songs = UserLikedSong.objects.count()
        total_plays = PlayHistory.objects.count()
        
        return Response({
            'total_users': total_users,
            'new_users_week': new_users_week,
            'total_playlists': total_playlists,
            'total_liked_songs': total_liked_songs,
            'total_plays': total_plays
        })
