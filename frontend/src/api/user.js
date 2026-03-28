/**
 * 用户相关 API 接口
 */
import api from './index'

// 认证
export const register = (data) => api.post('/users/register/', data)
export const login = (data) => api.post('/users/login/', data)
export const refreshToken = (refresh) => api.post('/users/token/refresh/', { refresh })

// 用户信息
export const getProfile = () => api.get('/users/profile/')
export const updateProfile = (data) => api.put('/users/profile/', data)

// 喜欢的歌曲
export const getLikedSongs = () => api.get('/users/liked-songs/')
export const addLikedSong = (data) => api.post('/users/liked-songs/', data)
export const removeLikedSong = (songId) => api.delete(`/users/liked-songs/${songId}/`)

// 用户歌单
export const getUserPlaylists = () => api.get('/users/playlists/')
export const createPlaylist = (data) => api.post('/users/playlists/', data)
export const updatePlaylist = (id, data) => api.put(`/users/playlists/${id}/`, data)
export const deletePlaylist = (id) => api.delete(`/users/playlists/${id}/`)
export const getPlaylistSongs = (id) => api.get(`/users/playlists/${id}/songs/`)
export const addSongToPlaylist = (id, data) => api.post(`/users/playlists/${id}/songs/`, data)
export const removeSongFromPlaylist = (id, songId) => api.delete(`/users/playlists/${id}/songs/${songId}/`)

// 播放历史
export const getPlayHistory = () => api.get('/users/history/')
export const addPlayHistory = (data) => api.post('/users/history/', data)
