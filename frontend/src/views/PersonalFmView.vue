<template>
  <div class="personal-fm-view">
    <!-- 全屏动态模糊背景（沉浸式视觉体验） -->
    <div 
      class="fullscreen-blur-bg" 
      :style="currentSong?.cover_url ? `background-image: url(${currentSong.cover_url})` : ''"
      v-if="currentSong"
    ></div>
    <div class="bg-overlay"></div>

    <div v-if="loading && !currentSong" class="loading-state">
      <div class="loading-ring"></div>
      <p>正在为您连接私人调频...</p>
    </div>

    <div v-else-if="currentSong" class="fm-content glass-panel">
      <!-- FM 大封面显示 类似专注模式 -->
      <div class="fm-cover-wrap" :class="{ 'is-playing': playerStore.isPlaying }">
        <div class="fm-cover-shadow" :style="`background-image: url(${currentSong.cover_url || '/img/cd_tou.png'})`"></div>
        <div class="fm-cover-container">
          <img
            class="fm-cover"
            :src="currentSong.cover_url || '/img/cd_tou.png'"
            :alt="currentSong.song_name"
          />
        </div>
      </div>

      <div class="fm-info">
        <div class="song-meta">
          <span class="fm-badge">私人 FM</span>
          <h1 class="song-title">{{ currentSong.song_name }}</h1>
          <p class="song-artist">{{ currentSong.artist }}</p>
        </div>

        <div class="fm-controls">
          <button class="action-btn btn-like" @click="toggleLike" :title="isSongLiked ? '取消喜欢' : '喜欢'" :class="{ 'liked': isSongLiked }">
            <svg v-if="isSongLiked" viewBox="0 0 24 24" fill="currentColor" stroke="none" width="24" height="24">
              <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
            </svg>
            <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24">
              <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
            </svg>
          </button>

          <button class="action-btn play-btn" @click="playerStore.togglePlay()" :title="playerStore.isPlaying ? '暂停' : '播放'">
            <svg v-if="playerStore.isPlaying" viewBox="0 0 24 24" fill="currentColor" width="32" height="32">
              <path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/>
            </svg>
            <svg v-else viewBox="0 0 24 24" fill="currentColor" width="32" height="32" style="margin-left: 4px;">
              <path d="M8 5v14l11-7z"/>
            </svg>
          </button>

          <button class="action-btn btn-next" @click="nextFmSong" title="下一首 / 听不惯">
            <svg viewBox="0 0 24 24" fill="currentColor" width="24" height="24">
              <path d="M6 18l8.5-6L6 6v12zM16 6v12h2V6h-2z"/>
            </svg>
          </button>
        </div>
      </div>
    </div>

    <div v-else class="error-state glass-panel">
      <div class="error-icon">🔌</div>
      <p>FM 信号获取失败，请确保您已登录状态正常。</p>
      <button class="retry-btn" @click="loadPersonalFm">重新连接</button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { usePlayerStore } from '../store/player'
import { useUserStore } from '../store/user'
import { getPersonalFm } from '../api/music'
import { useLike } from '../composables/useLike'

const playerStore = usePlayerStore()
const userStore = useUserStore()
const { isLiked, toggleLike: baseToggleLike } = useLike()

const loading = ref(true)

// 当前歌曲直接取播放器当前歌曲，这样状态同步最好
const currentSong = computed(() => playerStore.currentSong)
const isSongLiked = computed(() => currentSong.value ? isLiked(currentSong.value.id) : false)

// 获取 FM 数据
const loadPersonalFm = async (isFirst = false) => {
  loading.value = true
  try {
    const res = await getPersonalFm()
    let rawSongs = []

    if (res?.data?.data) {
       rawSongs = res.data.data
    } else if (res?.data?.code === 200 && Array.isArray(res.data)) {
       rawSongs = res.data // 有些版本的 API 返回的数据结构不同
    } else {
       console.warn('后端返回了无数据结构或异常：', res?.data)
    }

    if (rawSongs && rawSongs.length > 0) {
      // 格式化歌曲
      const formatted = rawSongs.map(s => ({
        id: s.id,
        song_name: s.name,
        artist: (s.artists || s.ar || []).map(a => a.name).join(' / '),
        cover_url: (s.album || s.al || {}).picUrl,
        duration: s.duration || s.dt || 0,
      }))
      if (isFirst) {
        // 彻底接管当前全局播放器的列表
        playerStore.playList(formatted, 0)
      } else {
        // 将获取到的新 FM 歌曲无缝塞入全局播放器末尾，达到无限追加的效果
        playerStore.playlist.push(...formatted)
      }
    } else {
      alert('获取FM数据失败，可能需要登录网易云')
    }
  } catch (err) {
    console.error('Personal FM Error:', err)
    alert('网络繁忙，请稍后重试')
  } finally {
    loading.value = false
  }
}

// 手动点击下一首
const nextFmSong = () => {
   // 直接使用播放器自带的下一首切歌，原汁原味
   playerStore.nextSong()
}

const toggleLike = () => {
  if (currentSong.value) {
    baseToggleLike(currentSong.value)
  }
}

// 监听播放器的自然切歌进度
watch(() => playerStore.currentIndex, (newIdx) => {
  // 如果播到了播放列表的最末尾（由于每次加三首歌，只要跑到最后一首）
  // 就触发获取下一批补充进列表，无缝播放
  if (playerStore.playlist.length > 0 && newIdx >= playerStore.playlist.length - 1) {
     loadPersonalFm(false)
  }
})

onMounted(() => {
  // 核心魔法：由于用户是通过点击侧边栏菜单进入本组件的
  // 此时浏览器依然保留着有效"用户交互（User Gesture）"
  // 在异步请求（getPersonalFm）执行之前，先同步强刷一次 audio.play()
  // 这样能永远解锁这块音频上下文，防止后续数据回来太晚导致自动播放被拦截
  const globalAudio = document.querySelector('audio')
  if (globalAudio) {
    globalAudio.play().catch(() => {})
  }

  // 开始拉取 FM 歌单病全盘接管当前播放器
  loadPersonalFm(true)
})
</script>

<style scoped>
.personal-fm-view {
  width: 100%;
  height: calc(100vh - 150px);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  background: var(--color-bg);
}

.fullscreen-blur-bg {
  position: absolute;
  top: -20px;
  left: -20px;
  right: -20px;
  bottom: -20px;
  background-size: cover;
  background-position: center;
  filter: blur(60px) saturate(1.5) brightness(0.8);
  opacity: 0.15;
  transition: background-image 1.2s ease-in-out;
  z-index: 0;
}

.bg-overlay {
  position: absolute;
  inset: 0;
  background: radial-gradient(circle at center, transparent 0%, var(--color-bg) 100%);
  z-index: 1;
}

.loading-state, .error-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 20px;
  position: relative;
  z-index: 2;
  color: var(--color-text-sub);
}

.glass-panel {
  background: rgba(255, 255, 255, 0.4);
  backdrop-filter: blur(24px);
  -webkit-backdrop-filter: blur(24px);
  border: 1px solid rgba(255, 255, 255, 0.5);
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.08);
  border-radius: 36px;
  position: relative;
  z-index: 2;
}

/* 适配暗色模式 */
@media (prefers-color-scheme: dark) {
  .glass-panel {
    background: rgba(18, 18, 18, 0.75);
    border: 1px solid rgba(255, 255, 255, 0.05);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4);
  }
  .song-meta h1 {
    color: #ffffff;
  }
  .song-meta p {
    color: #adb5bd;
  }
  .action-btn {
    color: #f8f9fa;
  }
}

.error-state {
  padding: 40px 60px;
  border-radius: 24px;
}

.error-icon {
  font-size: 48px;
}

.loading-ring {
  width: 44px;
  height: 44px;
  border: 3px solid rgba(var(--color-primary-rgb, 43, 107, 255), 0.2);
  border-top-color: var(--color-primary);
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin { 100% { transform: rotate(360deg); } }

.retry-btn {
  padding: 10px 28px;
  border-radius: 24px;
  background: var(--color-primary);
  color: #fff;
  border: none;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s;
  box-shadow: 0 6px 12px rgba(var(--color-primary-rgb, 43, 107, 255), 0.3);
}

.retry-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 16px rgba(var(--color-primary-rgb, 43, 107, 255), 0.4);
}

/* FM 内容区 */
.fm-content {
  width: 100%;
  max-width: 900px;
  display: flex;
  align-items: center;
  gap: 80px;
  padding: 60px;
  margin: 0 20px;
}

.fm-cover-wrap {
  position: relative;
  width: 340px;
  height: 340px;
  flex-shrink: 0;
}

.fm-cover-shadow {
  position: absolute;
  inset: -10px;
  background-size: cover;
  background-position: center;
  filter: blur(24px) saturate(1.2);
  opacity: 0.6;
  border-radius: 20px;
  z-index: 0;
  transition: all 0.8s;
}

.fm-cover-container {
  position: absolute;
  inset: 0;
  border-radius: 24px;
  overflow: hidden;
  box-shadow: 0 8px 24px rgba(0,0,0,0.12);
  z-index: 1;
}

.fm-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.6s cubic-bezier(0.2, 0.8, 0.2, 1);
}

.fm-cover-wrap.is-playing .fm-cover {
  transform: scale(1.04);
}

.fm-cover-wrap.is-playing .fm-cover-shadow {
  opacity: 0.8;
  filter: blur(32px) saturate(1.4);
}

.fm-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.fm-badge {
  display: inline-block;
  padding: 6px 14px;
  border-radius: 20px;
  background: rgba(var(--color-primary-rgb, 43, 107, 255), 0.1);
  color: var(--color-primary);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 1px;
  margin-bottom: 24px;
}

.song-meta h1 {
  font-size: 34px;
  font-weight: 800;
  color: #212529; /* 强制黑色，对抗变量污染 */
  margin-bottom: 12px;
  line-height: 1.3;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.song-meta p {
  font-size: 18px;
  color: #868e96; /* 强制深灰色 */
  font-weight: 500;
}

.fm-controls {
  display: flex;
  align-items: center;
  gap: 24px;
}

.action-btn {
  width: 54px;
  height: 54px;
  border-radius: 50%;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  color: #495057; /* 强制图标也为深灰色/黑色 */
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.action-btn:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
  background: var(--color-hover);
}

.action-btn.btn-like.liked {
  color: #ec4141;
  background: rgba(236, 65, 65, 0.08);
  border-color: rgba(236, 65, 65, 0.2);
}

.action-btn.play-btn {
  width: 76px;
  height: 76px;
  background: var(--color-primary);
  color: #fff;
  border: none;
  box-shadow: 0 10px 24px rgba(var(--color-primary-rgb, 43, 107, 255), 0.35);
}

.action-btn.play-btn:hover {
  background: var(--color-primary-light);
  transform: translateY(-4px) scale(1.05);
  box-shadow: 0 14px 32px rgba(var(--color-primary-rgb, 43, 107, 255), 0.5);
}

/* 适配移动端或小屏幕 */
@media (max-width: 900px) {
  .fm-content {
    flex-direction: column;
    gap: 40px;
    padding: 40px 30px;
    text-align: center;
    border-radius: 28px;
  }
  .fm-cover-wrap {
    width: 280px;
    height: 280px;
  }
  .song-meta h1 {
    font-size: 28px;
  }
  .fm-controls {
    justify-content: center;
  }
}
</style>
