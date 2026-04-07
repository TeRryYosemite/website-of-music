"""
自定义用户模型
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """扩展 Django 内置用户模型"""

    # 用户头像（存储本地文件或链接）
    avatar = models.ImageField(verbose_name='头像', upload_to='avatars/', blank=True, null=True)
    # 个人简介
    bio = models.CharField(verbose_name='个人简介', max_length=200, blank=True, default='')
    # 注册时间（继承自 AbstractUser 的 date_joined）

    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户'
        db_table = 'users'

    def __str__(self):
        return self.username


class UserLikedSong(models.Model):
    """用户喜欢的歌曲"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='liked_songs', verbose_name='用户')
    song_id = models.BigIntegerField(verbose_name='网易云歌曲ID')
    song_name = models.CharField(max_length=200, verbose_name='歌曲名')
    artist = models.CharField(max_length=200, verbose_name='歌手', blank=True)
    album = models.CharField(max_length=200, verbose_name='专辑', blank=True)
    duration = models.IntegerField(verbose_name='时长(毫秒)', default=0)
    cover_url = models.URLField(verbose_name='封面', blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='收藏时间')

    class Meta:
        verbose_name = '喜欢的歌曲'
        verbose_name_plural = '喜欢的歌曲'
        db_table = 'user_liked_songs'
        unique_together = ('user', 'song_id')  # 同一首歌不能重复收藏

    def __str__(self):
        return f"{self.user.username} 喜欢 {self.song_name}"


class Playlist(models.Model):
    """用户自建歌单"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='playlists', verbose_name='创建者')
    name = models.CharField(max_length=200, verbose_name='歌单名')
    description = models.TextField(verbose_name='描述', blank=True, default='')
    cover = models.ImageField(verbose_name='封面', upload_to='playlist_covers/', blank=True, null=True)
    cover_url = models.URLField(verbose_name='封面链接', blank=True, default='')  # 兼容旧数据
    is_public = models.BooleanField(verbose_name='是否公开', default=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '歌单'
        verbose_name_plural = '歌单'
        db_table = 'playlists'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} 的歌单：{self.name}"
    
    @property
    def get_cover_url(self):
        """获取封面URL，优先使用上传的文件"""
        if self.cover:
            return self.cover.url
        return self.cover_url or ''


class PlaylistSong(models.Model):
    """歌单中的歌曲"""
    playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE, related_name='songs', verbose_name='歌单')
    song_id = models.BigIntegerField(verbose_name='网易云歌曲ID')
    song_name = models.CharField(max_length=200, verbose_name='歌曲名')
    artist = models.CharField(max_length=200, verbose_name='歌手', blank=True)
    album = models.CharField(max_length=200, verbose_name='专辑', blank=True)
    duration = models.IntegerField(verbose_name='时长(毫秒)', default=0)
    cover_url = models.URLField(verbose_name='封面', blank=True)
    added_at = models.DateTimeField(auto_now_add=True, verbose_name='加入时间')

    class Meta:
        verbose_name = '歌单歌曲'
        verbose_name_plural = '歌单歌曲'
        db_table = 'playlist_songs'
        unique_together = ('playlist', 'song_id')

    def __str__(self):
        return f"{self.playlist.name} - {self.song_name}"


class PlayHistory(models.Model):
    """用户播放历史"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='play_history', verbose_name='用户')
    song_id = models.BigIntegerField(verbose_name='网易云歌曲ID')
    song_name = models.CharField(max_length=200, verbose_name='歌曲名')
    artist = models.CharField(max_length=200, verbose_name='歌手', blank=True)
    album = models.CharField(max_length=200, verbose_name='专辑', blank=True, default='')
    duration = models.IntegerField(verbose_name='时长(毫秒)', default=0)
    cover_url = models.URLField(verbose_name='封面', blank=True)
    played_at = models.DateTimeField(auto_now_add=True, verbose_name='播放时间')

    class Meta:
        verbose_name = '播放历史'
        verbose_name_plural = '播放历史'
        db_table = 'play_history'
        ordering = ['-played_at']

    def __str__(self):
        return f"{self.user.username} 播放了 {self.song_name}"
