/**
 * Pinia - 音乐播放器状态管理
 */
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { getSongUrl } from '../api/music'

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
  }

  // 加载当前歌曲 URL
  async function loadCurrentUrl() {
    if (!currentSong.value) return
    try {
      const { data } = await getSongUrl(currentSong.value.id)
      const urlInfo = data.data?.[0]
      currentUrl.value = urlInfo?.url || ''
    } catch {
      currentUrl.value = ''
    }
  }

  // 上一首
  function prevSong() {
    if (hasPrev.value) {
      currentIndex.value--
      loadCurrentUrl()
      isPlaying.value = true
    }
  }

  // 下一首
  function nextSong() {
    if (playMode.value === 'shuffle') {
      const idx = Math.floor(Math.random() * playlist.value.length)
      currentIndex.value = idx
    } else if (hasNext.value) {
      currentIndex.value++
    } else if (playMode.value === 'sequence') {
      currentIndex.value = 0
    }
    loadCurrentUrl()
    isPlaying.value = true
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
    playSong, prevSong, nextSong, togglePlay, togglePlayMode,
  }
})
