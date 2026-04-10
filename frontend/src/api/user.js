/**
 * 用户相关 API 接口
 */
import api from './index'

// 认证
export const register = (data) => api.post('/users/register/', data)
export const login = (data) => api.post('/users/login/', data)
export const refreshToken = (refresh) => api.post('/users/token/refresh/', { refresh })
export const sendEmailCode = (email) => api.post('/users/send-code/', { email })

// 用户信息
export const getProfile = () => api.get('/users/profile/')
export const updateProfile = (data) => {
  // 如果是 FormData，让浏览器自动设置 Content-Type
  const config = data instanceof FormData ? {
    headers: { 'Content-Type': 'multipart/form-data' }
  } : {}
  return api.put('/users/profile/', data, config)
}

// 喜欢的歌曲
export const getLikedSongs = () => api.get('/users/liked-songs/')
export const addLikedSong = (data) => api.post('/users/liked-songs/', data)
export const removeLikedSong = (songId) => api.delete(`/users/liked-songs/${songId}/`)

// 用户歌单
export const getUserPlaylists = () => api.get('/users/playlists/')
export const createPlaylist = (data) => {
  // 如果是 FormData，让浏览器自动设置 Content-Type
  const config = data instanceof FormData ? {
    headers: { 'Content-Type': 'multipart/form-data' }
  } : {}
  return api.post('/users/playlists/', data, config)
}
export const updatePlaylist = (id, data) => {
  // 如果是 FormData，让浏览器自动设置 Content-Type
  const config = data instanceof FormData ? {
    headers: { 'Content-Type': 'multipart/form-data' }
  } : {}
  return api.put(`/users/playlists/${id}/`, data, config)
}
export const deletePlaylist = (id) => api.delete(`/users/playlists/${id}/`)
export const getPlaylistSongs = (id) => api.get(`/users/playlists/${id}/songs/`)
export const addSongToPlaylist = (id, data) => api.post(`/users/playlists/${id}/songs/`, data)
export const removeSongFromPlaylist = (id, songId) => api.delete(`/users/playlists/${id}/songs/${songId}/`)

// 播放历史
export const getPlayHistory = () => api.get('/users/history/')
export const addPlayHistory = (data) => api.post('/users/history/', data)
export const clearPlayHistory = () => api.delete('/users/history/')
export const deletePlayHistoryItem = (id) => api.delete(`/users/history/${id}/`)

// 后台管理
export const adminGetUsers = () => api.get('/users/admin/users/')
export const adminDeleteUser = (id) => api.delete(`/users/admin/users/${id}/`)
export const adminUpdateUser = (id, data) => api.put(`/users/admin/users/${id}/`, data)
export const adminGetStats = () => api.get('/users/admin/stats/')
