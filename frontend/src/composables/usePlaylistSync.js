/**
 * 歌单同步 Composable
 * 用于在不同组件间同步歌单列表更新
 */
import { ref } from 'vue'

// 全局歌单列表
const playlists = ref([])

// 更新事件监听器
const listeners = new Set()

export function usePlaylistSync() {
  // 设置歌单列表
  function setPlaylists(newPlaylists) {
    playlists.value = newPlaylists
    notifyListeners()
  }

  // 添加歌单
  function addPlaylist(playlist) {
    playlists.value.unshift(playlist)
    notifyListeners()
  }

  // 更新歌单
  function updatePlaylist(updatedPlaylist) {
    const index = playlists.value.findIndex(p => p.id === updatedPlaylist.id)
    if (index !== -1) {
      playlists.value[index] = updatedPlaylist
      notifyListeners()
    }
  }

  // 删除歌单
  function removePlaylist(playlistId) {
    playlists.value = playlists.value.filter(p => p.id !== playlistId)
    notifyListeners()
  }

  // 注册监听器
  function onPlaylistsChange(callback) {
    listeners.add(callback)
    // 返回取消监听的函数
    return () => listeners.delete(callback)
  }

  // 通知所有监听器
  function notifyListeners() {
    listeners.forEach(callback => callback(playlists.value))
  }

  return {
    playlists,
    setPlaylists,
    addPlaylist,
    updatePlaylist,
    removePlaylist,
    onPlaylistsChange,
  }
}
