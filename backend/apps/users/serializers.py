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
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'avatar', 'bio', 'date_joined')
        read_only_fields = ('id', 'date_joined')


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """自定义 JWT 登录序列化器，登录响应中附带用户信息"""
    def validate(self, attrs):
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

    class Meta:
        model = Playlist
        fields = ('id', 'name', 'description', 'cover_url', 'is_public', 'song_count', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')

    def get_song_count(self, obj):
        return obj.songs.count()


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
        fields = ('id', 'song_id', 'song_name', 'artist', 'cover_url', 'played_at')
        read_only_fields = ('id', 'played_at')
