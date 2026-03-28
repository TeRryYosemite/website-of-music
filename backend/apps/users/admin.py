from django.contrib import admin
from .models import User, UserLikedSong, Playlist, PlaylistSong, PlayHistory


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'date_joined', 'is_active')
    search_fields = ('username', 'email')


@admin.register(UserLikedSong)
class UserLikedSongAdmin(admin.ModelAdmin):
    list_display = ('user', 'song_name', 'artist', 'created_at')


@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'is_public', 'created_at')


@admin.register(PlayHistory)
class PlayHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'song_name', 'artist', 'played_at')
