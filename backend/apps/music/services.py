"""
网易云音乐 API 代理服务
封装所有对 NeteaseCloudMusicApi 的 HTTP 调用，统一处理错误和缓存
"""
import httpx
from pathlib import Path
from django.conf import settings
from django.core.cache import cache

# NeteaseCloudMusicApi 服务地址
BASE_URL = settings.NETEASE_API_BASE

# Cookie 文件路径（由 manage.py netease_login 命令生成）
COOKIE_FILE = Path(settings.BASE_DIR) / 'netease_cookie.txt'


def _get_cookie() -> str:
    """
    获取网易云音乐 Cookie
    优先级：.env 环境变量 > netease_cookie.txt 文件
    """
    # 优先从 settings（.env 环境变量）读取
    env_cookie = getattr(settings, 'NETEASE_COOKIE', '')
    if env_cookie:
        return env_cookie

    # 其次从 cookie 文件读取（manage.py netease_login 生成）
    if COOKIE_FILE.exists():
        cookie = COOKIE_FILE.read_text(encoding='utf-8').strip()
        if cookie:
            return cookie

    return ''


def _get(path: str, params: dict = None, cache_key: str = None, cache_ttl: int = 300) -> dict:
    """
    通用 GET 请求，支持 Redis 缓存
    :param path: API 路径（不含 base url）
    :param params: 查询参数
    :param cache_key: Redis 缓存键（为 None 则不缓存）
    :param cache_ttl: 缓存时间（秒）
    """
    # 如果有缓存 key，先读缓存
    if cache_key:
        cached = cache.get(cache_key)
        if cached is not None:
            return cached

    try:
        url = f"{BASE_URL}{path}"
        # 合并请求参数
        request_params = params.copy() if params else {}

        # 如果有网易云 Cookie，自动附加到请求中
        # NeteaseCloudMusicApi 支持通过 cookie 查询参数传递登录凭证
        cookie = _get_cookie()
        if cookie:
            request_params['cookie'] = cookie

        with httpx.Client(timeout=10.0) as client:
            response = client.get(url, params=request_params)
            response.raise_for_status()
            data = response.json()

        # 写入缓存
        if cache_key and data.get('code') == 200:
            cache.set(cache_key, data, cache_ttl)

        return data
    except httpx.TimeoutException:
        return {'code': 500, 'message': '请求超时，请稍后重试'}
    except httpx.HTTPError as e:
        return {'code': 500, 'message': f'网络请求失败：{str(e)}'}


# ---- 搜索 ----

def search(keywords: str, search_type: int = 1, limit: int = 30, offset: int = 0) -> dict:
    """
    搜索接口（旧版，部分关键词可能无结果）
    :param search_type: 1=单曲 10=专辑 100=歌手 1000=歌单
    """
    return _get('/search', params={
        'keywords': keywords,
        'type': search_type,
        'limit': limit,
        'offset': offset,
    })


def cloudsearch(keywords: str, search_type: int = 1, limit: int = 30, offset: int = 0) -> dict:
    """
    云搜索接口（推荐使用，返回完整歌曲信息含封面和时长）
    :param search_type: 1=单曲 10=专辑 100=歌手 1000=歌单
    """
    return _get('/cloudsearch', params={
        'keywords': keywords,
        'type': search_type,
        'limit': limit,
        'offset': offset,
    })


def search_hot() -> dict:
    """热搜榜"""
    return _get('/search/hot/detail', cache_key='search:hot', cache_ttl=600)


def search_suggest(keywords: str) -> dict:
    """搜索建议"""
    return _get('/search/suggest', params={'keywords': keywords})


# ---- 歌曲 ----

def song_detail(ids: str) -> dict:
    """
    歌曲详情（支持批量，ids 用逗号分隔）
    缓存 24 小时
    """
    cache_key = f'song:detail:{ids}'
    return _get('/song/detail', params={'ids': ids}, cache_key=cache_key, cache_ttl=86400)


def song_url(song_id: int) -> dict:
    """
    获取歌曲播放 URL (使用 v1 接口和 standard level 以获取更多合法URL)
    缓存 10 分钟
    """
    cache_key = f'song:url:v1:{song_id}'
    return _get('/song/url/v1', params={'id': song_id, 'level': 'exhigh'}, cache_key=cache_key, cache_ttl=600)


def song_lyric(song_id: int) -> dict:
    """
    获取歌词（LRC 格式）
    歌词几乎不变，缓存 7 天
    """
    cache_key = f'song:lyric:{song_id}'
    return _get('/lyric', params={'id': song_id}, cache_key=cache_key, cache_ttl=604800)


# ---- 推荐 ----

def banner() -> dict:
    """首页 Banner 轮播图，缓存 1 小时"""
    return _get('/banner', params={'type': 0}, cache_key='banner', cache_ttl=3600)


def personalized(limit: int = 10) -> dict:
    """推荐歌单，缓存 30 分钟"""
    return _get('/personalized', params={'limit': limit}, cache_key='personalized', cache_ttl=1800)


def personalized_new_song(limit: int = 10) -> dict:
    """推荐新歌"""
    return _get('/personalized/newsong', params={'limit': limit}, cache_key='personalized:newsong', cache_ttl=1800)


def personal_fm(timestamp: str = None) -> dict:
    """私人 FM"""
    params = {}
    if timestamp:
        params['timestamp'] = timestamp
    return _get('/personal_fm', params=params)


# ---- 排行榜 ----

def toplist() -> dict:
    """所有排行榜列表，缓存 1 小时"""
    return _get('/toplist', cache_key='toplist', cache_ttl=3600)


def top_song(area_type: int = 0) -> dict:
    """
    新歌速递
    :param area_type: 0=华语 7=欧美 16=日语 8=韩语
    """
    cache_key = f'top:song:{area_type}'
    return _get('/top/song', params={'type': area_type}, cache_key=cache_key, cache_ttl=3600)


def top_playlist(cat: str = '全部', limit: int = 30, offset: int = 0, order: str = 'hot') -> dict:
    """精品歌单列表"""
    return _get('/top/playlist', params={
        'cat': cat, 'limit': limit, 'offset': offset, 'order': order
    })


def playlist_catlist() -> dict:
    """歌单分类列表，缓存 1 天"""
    return _get('/playlist/catlist', cache_key='playlist:catlist', cache_ttl=86400)


# ---- 歌单 ----

def playlist_detail(playlist_id: int) -> dict:
    """歌单详情"""
    cache_key = f'playlist:detail:{playlist_id}'
    return _get('/playlist/detail', params={'id': playlist_id}, cache_key=cache_key, cache_ttl=300)


# ---- 歌手 ----

def artist_detail(artist_id: int) -> dict:
    """歌手详情及热门歌曲"""
    cache_key = f'artist:{artist_id}'
    return _get('/artists', params={'id': artist_id}, cache_key=cache_key, cache_ttl=3600)


def artist_list(art_type: int = 1, area: int = 7, initial: str = '', limit: int = 30, offset: int = 0) -> dict:
    """歌手分类列表"""
    return _get('/artist/list', params={
        'type': art_type, 'area': area, 'initial': initial,
        'limit': limit, 'offset': offset,
    })


def artist_top_song(artist_id: int) -> dict:
    """歌手热门50首"""
    cache_key = f'artist:topsong:{artist_id}'
    return _get('/artist/top/song', params={'id': artist_id}, cache_key=cache_key, cache_ttl=3600)


# ---- 专辑 ----

def album_detail(album_id: int) -> dict:
    """专辑详情"""
    cache_key = f'album:{album_id}'
    return _get('/album', params={'id': album_id}, cache_key=cache_key, cache_ttl=3600)


# ---- 评论 ----

def song_comments(song_id: int, limit: int = 20, offset: int = 0) -> dict:
    """歌曲评论"""
    return _get('/comment/music', params={'id': song_id, 'limit': limit, 'offset': offset})


# ---- MV ----

def mv_detail(mv_id: int) -> dict:
    """MV 详情"""
    cache_key = f'mv:{mv_id}'
    return _get('/mv/detail', params={'mvid': mv_id}, cache_key=cache_key, cache_ttl=3600)


def top_mv(limit: int = 20, offset: int = 0) -> dict:
    """MV 排行榜"""
    return _get('/top/mv', params={'limit': limit, 'offset': offset},
                cache_key='top:mv', cache_ttl=3600)


# ---- QR 扫码登录 ----

def qr_get_key() -> dict:
    """
    生成二维码 Key 及图片（base64），供前端展示扫码登录
    不附加已有 cookie，避免干扰登录流程
    """
    import time
    ts = int(time.time() * 1000)
    try:
        with httpx.Client(timeout=10.0) as client:
            key_resp = client.get(f'{BASE_URL}/login/qr/key', params={'timestamp': ts})
            key_data = key_resp.json()
            if key_data.get('code') != 200:
                return {'code': 500, 'message': '获取二维码Key失败'}
            key = key_data['data']['unikey']

            qr_resp = client.get(f'{BASE_URL}/login/qr/create', params={
                'key': key, 'qrimg': 'true', 'timestamp': ts
            })
            qr_data = qr_resp.json().get('data', {})
            return {
                'code': 200,
                'key': key,
                'qrimg': qr_data.get('qrimg', ''),
                'qrurl': qr_data.get('qrurl', ''),
            }
    except Exception as e:
        return {'code': 500, 'message': f'获取二维码失败：{e}'}


def qr_check(key: str) -> dict:
    """
    检查二维码扫码状态
    code: 800=已过期 801=等待扫码 802=已扫码待确认 803=登录成功
    登录成功时自动将 Cookie 写入 netease_cookie.txt（后续请求无需重启即可生效）
    """
    import time
    ts = int(time.time() * 1000)
    try:
        with httpx.Client(timeout=10.0) as client:
            result = client.get(f'{BASE_URL}/login/qr/check', params={
                'key': key, 'timestamp': ts
            }).json()
            code = result.get('code')

            if code == 803:
                cookie = result.get('cookie', '')
                if cookie:
                    COOKIE_FILE.write_text(cookie, encoding='utf-8')
                return {'code': 803, 'message': '登录成功', 'cookie_saved': bool(cookie)}

            return {'code': code, 'message': result.get('message', '')}
    except Exception as e:
        return {'code': 500, 'message': f'检查登录状态失败：{e}'}
