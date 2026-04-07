/**
 * Pinia - 音乐播放器状态管理
 */
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { getSongUrl } from '../api/music'
import { addPlayHistory } from '../api/user'

export const usePlayerStore = defineStore('player', () => {
  // 当前播放列表
  const playlist = ref([])
  // 当前播放歌曲索引
  const currentIndex = ref(-1)
  // 播放状态
  const isPlaying = ref(false)
  // 音量 0-1
  const volume = ref(0.8)
  // 播放进度（秒）
  const currentTime = ref(0)
  // 总时长（秒）
  const duration = ref(0)
  // 播放模式：sequence / shuffle / repeat
  const playMode = ref('sequence')
  // 当前歌曲播放 URL
  const currentUrl = ref('')

  // 计算属性
  const currentSong = computed(() =>
    currentIndex.value >= 0 ? playlist.value[currentIndex.value] : null
  )
  const hasPrev = computed(() => currentIndex.value > 0)
  const hasNext = computed(() => currentIndex.value < playlist.value.length - 1)

  // 播放指定歌曲（添加到列表并播放）
  async function playSong(song) {
    // 检查是否已在列表中
    const existIdx = playlist.value.findIndex((s) => s.id === song.id)
    if (existIdx >= 0) {
      currentIndex.value = existIdx
    } else {
      playlist.value.push(song)
      currentIndex.value = playlist.value.length - 1
    }
    await loadCurrentUrl()
    isPlaying.value = true
    // 记录播放历史到后端
    recordHistory(song)
  }

  // 将整个歌曲列表加入播放队列，从指定位置开始播放
  async function playList(songList, startIndex = 0) {
    if (!songList || songList.length === 0) return
    // 替换当前播放队列
    playlist.value = songList.map(s => ({
      id: s.id,
      song_name: s.song_name || s.name,
      artist: s.artist || (s.ar || s.artists)?.map(a => a.name).join(' / ') || '',
      album: s.album || (s.al || s.album_obj)?.name || '',
      cover_url: s.cover_url || (s.al || s.album_obj)?.picUrl || '/img/cd_tou.png',
      duration: s.duration || s.dt || 0,
    }))
    currentIndex.value = startIndex
    await loadCurrentUrl()
    isPlaying.value = true
    // 记录播放历史
    recordHistory(playlist.value[startIndex])
  }

  // 记录播放历史（静默发送，不影响播放）
  function recordHistory(song) {
    if (!song || !song.id) return
    addPlayHistory({
      song_id: song.id,
      song_name: song.song_name || song.name || '',
      artist: song.artist || '',
      album: song.album || '',
      duration: song.duration || 0,
      cover_url: song.cover_url || '',
    }).catch(() => {
      // 未登录或请求失败时静默忽略
    })
  }

  // 加载当前歌曲 URL
  async function loadCurrentUrl() {
    if (!currentSong.value) return
    try {
      const { data } = await getSongUrl(currentSong.value.id)
      const urlInfo = data.data?.[0]
      currentUrl.value = urlInfo?.url || ''
      if (!currentUrl.value) {
        alert(`这首歌 (${currentSong.value.song_name || '...'}) 是 VIP 或因版权等限制暂时找不到播放源。`)
      }
    } catch {
      currentUrl.value = ''
    }
  }

  // 上一首
  async function prevSong() {
    if (hasPrev.value) {
      currentIndex.value--
      await loadCurrentUrl()
      isPlaying.value = true
      recordHistory(currentSong.value)
    }
  }

  // 下一首
  async function nextSong() {
    if (playMode.value === 'shuffle') {
      const idx = Math.floor(Math.random() * playlist.value.length)
      currentIndex.value = idx
    } else if (hasNext.value) {
      currentIndex.value++
    } else if (playMode.value === 'sequence') {
      // 序列模式播到最末，跳回第一首
      currentIndex.value = 0
    } else {
      // 其他模式下已是最后一首，不做任何处理
      isPlaying.value = false
      return
    }
    await loadCurrentUrl()
    isPlaying.value = true
    recordHistory(currentSong.value)
  }

  // 切换播放/暂停
  function togglePlay() {
    if (currentSong.value) {
      isPlaying.value = !isPlaying.value
    }
  }

  // 切换播放模式
  function togglePlayMode() {
    const modes = ['sequence', 'repeat', 'shuffle']
    const idx = modes.indexOf(playMode.value)
    playMode.value = modes[(idx + 1) % modes.length]
  }

  return {
    playlist, currentIndex, isPlaying, volume,
    currentTime, duration, playMode, currentUrl,
    currentSong, hasPrev, hasNext,
    playSong, playList, prevSong, nextSong, togglePlay, togglePlayMode,
  }
})
