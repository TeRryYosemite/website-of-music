"""
用户模块序列化器
"""
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import User, UserLikedSong, Playlist, PlaylistSong, PlayHistory


class RegisterSerializer(serializers.ModelSerializer):
    """用户注册序列化器"""
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True, label='确认密码')

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password': '两次输入的密码不一致'})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserSerializer(serializers.ModelSerializer):
    """用户基本信息序列化器"""
    avatar = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'avatar', 'bio', 'date_joined', 'is_superuser')
        read_only_fields = ('id', 'date_joined', 'is_superuser')
    
    def get_avatar(self, obj):
        """返回头像完整URL"""
        if obj.avatar:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.avatar.url)
            return obj.avatar.url
        return None
    
    def update(self, instance, validated_data):
        """更新用户信息，处理头像上传"""
        # 从 request.FILES 中获取头像文件
        request = self.context.get('request')
        if request and 'avatar' in request.FILES:
            instance.avatar = request.FILES['avatar']
        
        # 更新其他字段
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        instance.save()
        return instance
    
    def validate_avatar_file(self, value):
        """验证头像文件（用于update时）"""
        if value:
            # 验证文件大小（2MB）
            if value.size > 2 * 1024 * 1024:
                raise serializers.ValidationError('头像文件大小不能超过 2MB')
            
            # 验证文件类型
            valid_types = ['image/jpeg', 'image/png', 'image/jpg', 'image/gif']
            if value.content_type not in valid_types:
                raise serializers.ValidationError('头像只支持 JPG、PNG、GIF 格式')
        
        return value


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """自定义 JWT 登录序列化器，登录响应中附带用户信息"""
    def validate(self, attrs):
        # 在调用父类验证前，我们先检查如果密码正确但 is_active=False 的情况，给出更明确的封禁提示
        username = attrs.get(self.username_field)
        password = attrs.get('password')
        if username and password:
            user = User.objects.filter(**{self.username_field: username}).first()
            if user and user.check_password(password):
                if not user.is_active:
                    from rest_framework.exceptions import AuthenticationFailed
                    raise AuthenticationFailed('该账号已被系统封禁')

        data = super().validate(attrs)
        # 在 token 响应中额外附带用户信息
        data['user'] = UserSerializer(self.user).data
        return data


class UserLikedSongSerializer(serializers.ModelSerializer):
    """喜欢歌曲序列化器"""
    class Meta:
        model = UserLikedSong
        fields = ('id', 'song_id', 'song_name', 'artist', 'album', 'duration', 'cover_url', 'created_at')
        read_only_fields = ('id', 'created_at')


class PlaylistSerializer(serializers.ModelSerializer):
    """歌单序列化器"""
    song_count = serializers.SerializerMethodField()
    cover = serializers.ImageField(required=False, allow_null=True, write_only=True)
    cover_url = serializers.SerializerMethodField()

    class Meta:
        model = Playlist
        fields = ('id', 'name', 'description', 'cover', 'cover_url', 'is_public', 'song_count', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')

    def get_song_count(self, obj):
        return obj.songs.count()
    
    def get_cover_url(self, obj):
        """返回封面完整URL"""
        if obj.cover:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.cover.url)
            return obj.cover.url
        return obj.cover_url or ''
    
    def validate_cover(self, value):
        """验证封面文件"""
        if value:
            # 验证文件大小（2MB）
            if value.size > 2 * 1024 * 1024:
                raise serializers.ValidationError('封面文件大小不能超过 2MB')
            
            # 验证文件类型
            valid_types = ['image/jpeg', 'image/png', 'image/jpg']
            if value.content_type not in valid_types:
                raise serializers.ValidationError('封面只支持 JPG、PNG 格式')
        
        return value


class PlaylistSongSerializer(serializers.ModelSerializer):
    """歌单中歌曲序列化器"""
    class Meta:
        model = PlaylistSong
        fields = ('id', 'song_id', 'song_name', 'artist', 'album', 'duration', 'cover_url', 'added_at')
        read_only_fields = ('id', 'added_at')


class PlayHistorySerializer(serializers.ModelSerializer):
    """播放历史序列化器"""
    class Meta:
        model = PlayHistory
        fields = ('id', 'song_id', 'song_name', 'artist', 'album', 'duration', 'cover_url', 'played_at')
        read_only_fields = ('id', 'played_at')


class AdminUserManageSerializer(serializers.ModelSerializer):
    """管理员专用的用户管理序列化器"""
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'bio', 'date_joined', 'is_active', 'is_staff', 'is_superuser')
        read_only_fields = ('id', 'date_joined', 'username')

