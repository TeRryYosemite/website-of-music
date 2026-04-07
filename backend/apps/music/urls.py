"""
音乐模块路由
"""
from django.urls import path
from . import views

urlpatterns = [
    # 首页数据
    path('banner/', views.BannerView.as_view(), name='music-banner'),
    path('personalized/', views.PersonalizedView.as_view(), name='music-personalized'),
    path('personalized/newsong/', views.PersonalizedNewSongView.as_view(), name='music-personalized-newsong'),
    path('personal_fm/', views.PersonalFmView.as_view(), name='music-personal-fm'),
    # 搜索
    path('search/', views.SearchView.as_view(), name='music-search'),
    path('cloudsearch/', views.CloudSearchView.as_view(), name='music-cloudsearch'),
    path('search/hot/', views.SearchHotView.as_view(), name='music-search-hot'),
    path('search/suggest/', views.SearchSuggestView.as_view(), name='music-search-suggest'),
    # 歌曲
    path('song/detail/', views.SongDetailView.as_view(), name='song-detail'),
    path('song/url/', views.SongUrlView.as_view(), name='song-url'),
    path('song/lyric/', views.SongLyricView.as_view(), name='song-lyric'),
    # 排行榜
    path('toplist/', views.ToplistView.as_view(), name='toplist'),
    path('top/song/', views.TopSongView.as_view(), name='top-song'),
    # 歌单
    path('top/playlist/', views.TopPlaylistView.as_view(), name='top-playlist'),
    path('playlist/catlist/', views.PlaylistCatlistView.as_view(), name='playlist-catlist'),
    path('playlist/detail/', views.PlaylistDetailView.as_view(), name='playlist-detail'),
    # 歌手
    path('artist/', views.ArtistDetailView.as_view(), name='artist-detail'),
    path('artist/list/', views.ArtistListView.as_view(), name='artist-list'),
    path('artist/top/song/', views.ArtistTopSongView.as_view(), name='artist-top-song'),
    # 专辑
    path('album/', views.AlbumDetailView.as_view(), name='album-detail'),
    # 评论
    path('comment/music/', views.SongCommentsView.as_view(), name='song-comments'),
    # MV
    path('top/mv/', views.TopMVView.as_view(), name='top-mv'),
    # QR 扫码登录
    path('qr/key/', views.QrKeyView.as_view(), name='qr-key'),
    path('qr/status/', views.QrStatusView.as_view(), name='qr-status'),
]
