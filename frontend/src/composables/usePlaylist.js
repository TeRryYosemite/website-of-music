/**
 * 歌单管理 Composable
 * 提供全局的添加到歌单功能
 */
import { ref } from 'vue'

// 全局状态：当前要添加到歌单的歌曲
const currentSong = ref(null)
const showAddToPlaylistModal = ref(false)

export function usePlaylist() {
  // 打开添加到歌单模态框
  function openAddToPlaylist(song) {
    currentSong.value = song
    showAddToPlaylistModal.value = true
  }

  // 关闭添加到歌单模态框
  function closeAddToPlaylist() {
    showAddToPlaylistModal.value = false
    setTimeout(() => {
      currentSong.value = null
    }, 300)
  }

  return {
    currentSong,
    showAddToPlaylistModal,
    openAddToPlaylist,
    closeAddToPlaylist,
  }
}
