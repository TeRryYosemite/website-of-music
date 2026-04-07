/**
 * "我喜欢的音乐" 功能 Composable
 * 用于管理用户收藏的歌曲
 */
import { ref } from 'vue'
import { addLikedSong, removeLikedSong, getLikedSongs } from '../api/user'
import { useUserStore } from '../store/user'

// 全局喜欢列表缓存（存储歌曲 ID）
const likedSongIds = ref(new Set())
let isInitialized = false

// 最新喜欢歌曲的封面
const latestLikedCover = ref('')

// 封面更新监听器
const coverListeners = new Set()

export function useLike() {
  const userStore = useUserStore()

  // 初始化喜欢列表
  async function initLikedSongs() {
    if (isInitialized || !userStore.isLoggedIn) return
    
    try {
      const { data } = await getLikedSongs()
      const songs = data?.results || data || []
      likedSongIds.value = new Set(songs.map(s => s.song_id))
      // 更新最新封面
      if (songs.length > 0) {
        latestLikedCover.value = songs[0].cover_url
        notifyCoverListeners()
      }
      isInitialized = true
    } catch (error) {
      console.error('加载喜欢列表失败:', error)
    }
  }

  // 检查歌曲是否在"我喜欢的音乐"中
  function isLiked(songId) {
    return likedSongIds.value.has(songId)
  }

  // 切换喜欢状态（添加/移除到"我喜欢的音乐"）
  async function toggleLike(song) {
    if (!userStore.isLoggedIn) {
      alert('请先登录才能收藏歌曲')
      return false
    }

    const songId = song.id
    const liked = isLiked(songId)

    try {
      if (liked) {
        // 从"我喜欢的音乐"中移除
        await removeLikedSong(songId)
        likedSongIds.value.delete(songId)
        // 如果删除的是最新的歌曲，需要重新加载封面
        await refreshLatestCover()
        return false
      } else {
        // 添加到"我喜欢的音乐"
        const coverUrl = song.cover_url || (song.al || song.album)?.picUrl || ''
        await addLikedSong({
          song_id: songId,
          song_name: song.name || song.song_name,
          artist: song.artist || (song.ar || song.artists)?.map(a => a.name).join(' / ') || '',
          album: song.album || (song.al || song.album)?.name || '',
          duration: song.duration || song.dt || 0,
          cover_url: coverUrl,
        })
        likedSongIds.value.add(songId)
        // 更新最新封面（新添加的歌曲成为最新的）
        latestLikedCover.value = coverUrl
        notifyCoverListeners()
        return true
      }
    } catch (error) {
      console.error('操作失败:', error)
      alert('操作失败，请重试')
      return liked
    }
  }

  // 刷新最新封面
  async function refreshLatestCover() {
    try {
      const { data } = await getLikedSongs()
      const songs = data?.results || data || []
      if (songs.length > 0) {
        latestLikedCover.value = songs[0].cover_url
      } else {
        latestLikedCover.value = ''
      }
      notifyCoverListeners()
    } catch (error) {
      console.error('刷新封面失败:', error)
    }
  }

  // 注册封面更新监听器
  function onCoverChange(callback) {
    coverListeners.add(callback)
    // 返回取消监听的函数
    return () => coverListeners.delete(callback)
  }

  // 通知所有监听器
  function notifyCoverListeners() {
    coverListeners.forEach(callback => callback(latestLikedCover.value))
  }

  // 重置（用于登出）
  function resetLikedSongs() {
    likedSongIds.value.clear()
    latestLikedCover.value = ''
    isInitialized = false
    notifyCoverListeners()
  }

  return {
    likedSongIds,
    latestLikedCover,
    isLiked,
    toggleLike,
    initLikedSongs,
    resetLikedSongs,
    onCoverChange,
    refreshLatestCover,
  }
}
