"""
音乐模块视图 —— 代理 NeteaseCloudMusicApi
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions

from . import services


class BannerView(APIView):
    """首页 Banner GET /api/music/banner/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        data = services.banner()
        return Response(data)


class PersonalizedView(APIView):
    """推荐歌单 GET /api/music/personalized/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        limit = int(request.query_params.get('limit', 10))
        data = services.personalized(limit=limit)
        return Response(data)


class PersonalizedNewSongView(APIView):
    """推荐新歌 GET /api/music/personalized/newsong/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        limit = int(request.query_params.get('limit', 10))
        data = services.personalized_new_song(limit=limit)
        return Response(data)


class PersonalFmView(APIView):
    """私人 FM GET /api/music/personal_fm/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        timestamp = request.query_params.get('timestamp')
        data = services.personal_fm(timestamp=timestamp)
        return Response(data)


class SearchView(APIView):
    """搜索 GET /api/music/search/?keywords=xxx&type=1&limit=30&offset=0"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        keywords = request.query_params.get('keywords', '')
        search_type = int(request.query_params.get('type', 1))
        limit = int(request.query_params.get('limit', 30))
        offset = int(request.query_params.get('offset', 0))

        if not keywords:
            return Response({'code': 400, 'message': '请输入搜索关键词'}, status=400)

        data = services.search(keywords, search_type, limit, offset)
        return Response(data)


class CloudSearchView(APIView):
    """云搜索（推荐）GET /api/music/cloudsearch/?keywords=xxx&type=1&limit=30&offset=0"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        keywords = request.query_params.get('keywords', '')
        search_type = int(request.query_params.get('type', 1))
        limit = int(request.query_params.get('limit', 30))
        offset = int(request.query_params.get('offset', 0))

        if not keywords:
            return Response({'code': 400, 'message': '请输入搜索关键词'}, status=400)

        data = services.cloudsearch(keywords, search_type, limit, offset)
        return Response(data)


class SearchHotView(APIView):
    """热搜榜 GET /api/music/search/hot/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        data = services.search_hot()
        return Response(data)


class SearchSuggestView(APIView):
    """搜索建议 GET /api/music/search/suggest/?keywords=xxx"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        keywords = request.query_params.get('keywords', '')
        data = services.search_suggest(keywords)
        return Response(data)


class SongDetailView(APIView):
    """歌曲详情 GET /api/music/song/detail/?ids=186016"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        ids = request.query_params.get('ids', '')
        if not ids:
            return Response({'code': 400, 'message': '请提供歌曲ID'}, status=400)
        data = services.song_detail(ids)
        return Response(data)


class SongUrlView(APIView):
    """歌曲播放URL GET /api/music/song/url/?id=186016"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        song_id = request.query_params.get('id', '')
        if not song_id:
            return Response({'code': 400, 'message': '请提供歌曲ID'}, status=400)
        data = services.song_url(int(song_id))
        return Response(data)


class SongLyricView(APIView):
    """歌词 GET /api/music/song/lyric/?id=186016"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        song_id = request.query_params.get('id', '')
        if not song_id:
            return Response({'code': 400, 'message': '请提供歌曲ID'}, status=400)
        data = services.song_lyric(int(song_id))
        return Response(data)


class ToplistView(APIView):
    """排行榜列表 GET /api/music/toplist/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        data = services.toplist()
        return Response(data)


class TopSongView(APIView):
    """新歌速递 GET /api/music/top/song/?type=0"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        area_type = int(request.query_params.get('type', 0))
        data = services.top_song(area_type)
        return Response(data)


class TopPlaylistView(APIView):
    """精品歌单 GET /api/music/top/playlist/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        cat = request.query_params.get('cat', '全部')
        limit = int(request.query_params.get('limit', 30))
        offset = int(request.query_params.get('offset', 0))
        order = request.query_params.get('order', 'hot')
        data = services.top_playlist(cat, limit, offset, order)
        return Response(data)


class PlaylistCatlistView(APIView):
    """歌单分类 GET /api/music/playlist/catlist/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        data = services.playlist_catlist()
        return Response(data)


class PlaylistDetailView(APIView):
    """歌单详情 GET /api/music/playlist/detail/?id=xxx"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        playlist_id = request.query_params.get('id', '')
        if not playlist_id:
            return Response({'code': 400, 'message': '请提供歌单ID'}, status=400)
        data = services.playlist_detail(int(playlist_id))
        return Response(data)


class ArtistDetailView(APIView):
    """歌手详情 GET /api/music/artist/?id=6452"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        artist_id = request.query_params.get('id', '')
        if not artist_id:
            return Response({'code': 400, 'message': '请提供歌手ID'}, status=400)
        data = services.artist_detail(int(artist_id))
        return Response(data)


class ArtistListView(APIView):
    """歌手分类列表 GET /api/music/artist/list/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        art_type = int(request.query_params.get('type', 1))
        area = int(request.query_params.get('area', 7))
        initial = request.query_params.get('initial', '')
        limit = int(request.query_params.get('limit', 30))
        offset = int(request.query_params.get('offset', 0))
        data = services.artist_list(art_type, area, initial, limit, offset)
        return Response(data)


class ArtistTopSongView(APIView):
    """歌手热门歌曲 GET /api/music/artist/top/song/?id=6452"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        artist_id = request.query_params.get('id', '')
        if not artist_id:
            return Response({'code': 400, 'message': '请提供歌手ID'}, status=400)
        data = services.artist_top_song(int(artist_id))
        return Response(data)


class AlbumDetailView(APIView):
    """专辑详情 GET /api/music/album/?id=18905"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        album_id = request.query_params.get('id', '')
        if not album_id:
            return Response({'code': 400, 'message': '请提供专辑ID'}, status=400)
        data = services.album_detail(int(album_id))
        return Response(data)


class SongCommentsView(APIView):
    """歌曲评论 GET /api/music/comment/music/?id=186016"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        song_id = request.query_params.get('id', '')
        if not song_id:
            return Response({'code': 400, 'message': '请提供歌曲ID'}, status=400)
        limit = int(request.query_params.get('limit', 20))
        offset = int(request.query_params.get('offset', 0))
        data = services.song_comments(int(song_id), limit, offset)
        return Response(data)


class TopMVView(APIView):
    """MV 排行 GET /api/music/top/mv/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        limit = int(request.query_params.get('limit', 20))
        offset = int(request.query_params.get('offset', 0))
        data = services.top_mv(limit, offset)
        return Response(data)


class QrKeyView(APIView):
    """获取 QR 登录二维码 GET /api/music/qr/key/"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response(services.qr_get_key())


class QrStatusView(APIView):
    """检查 QR 登录状态 GET /api/music/qr/status/?key=xxx"""
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        key = request.query_params.get('key', '')
        if not key:
            return Response({'code': 400, 'message': '请提供key'}, status=400)
        return Response(services.qr_check(key))
