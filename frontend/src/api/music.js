/**
 * 音乐相关 API 接口
 */
import api from './index'

// 首页
export const getBanner = () => api.get('/music/banner/')
export const getPersonalized = (limit = 10) => api.get('/music/personalized/', { params: { limit } })
export const getPersonalizedNewSong = (limit = 10) => api.get('/music/personalized/newsong/', { params: { limit } })
export const getPersonalFm = () => {
  const token = localStorage.getItem('access_token')
  return api.get('/music/personal_fm/', { params: { timestamp: Date.now(), token } })
}

// 搜索
export const search = (keywords, type = 1, limit = 30, offset = 0) =>
  api.get('/music/search/', { params: { keywords, type, limit, offset } })
export const cloudsearch = (keywords, type = 1, limit = 30, offset = 0) =>
  api.get('/music/cloudsearch/', { params: { keywords, type, limit, offset } })
export const getSearchHot = () => api.get('/music/search/hot/')
export const getSearchSuggest = (keywords) => api.get('/music/search/suggest/', { params: { keywords } })

// 歌曲
export const getSongDetail = (ids) => api.get('/music/song/detail/', { params: { ids } })
export const getSongUrl = (id) => api.get('/music/song/url/', { params: { id } })
export const getSongLyric = (id) => api.get('/music/song/lyric/', { params: { id } })

// 排行榜
export const getToplist = () => api.get('/music/toplist/')
export const getTopSong = (type = 0) => api.get('/music/top/song/', { params: { type } })

// 歌单
export const getTopPlaylist = (params = {}) => api.get('/music/top/playlist/', { params })
export const getPlaylistCatlist = () => api.get('/music/playlist/catlist/')
export const getPlaylistDetail = (id) => api.get('/music/playlist/detail/', { params: { id } })

// 歌手
export const getArtistDetail = (id) => api.get('/music/artist/', { params: { id } })
export const getArtistList = (params = {}) => api.get('/music/artist/list/', { params })
export const getArtistTopSong = (id) => api.get('/music/artist/top/song/', { params: { id } })

// 专辑
export const getAlbumDetail = (id) => api.get('/music/album/', { params: { id } })

// 评论
export const getSongComments = (id, limit = 20, offset = 0) =>
  api.get('/music/comment/music/', { params: { id, limit, offset } })

// MV
export const getTopMV = (limit = 20, offset = 0) => api.get('/music/top/mv/', { params: { limit, offset } })

