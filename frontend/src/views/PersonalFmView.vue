<template>
  <div class="personal-fm-view">
    <div v-if="loading && !currentSong" class="loading-state">
      <div class="loading-ring"></div>
      <p>正在为您连接私人调频...</p>
    </div>

    <div v-else-if="currentSong" class="fm-content">
      <!-- FM 大封面显示 类似专注模式 -->
      <div class="fm-cover-wrap" :class="{ 'is-playing': playerStore.isPlaying }">
        <img
          class="fm-blur-bg"
          :src="currentSong.cover_url || '/img/cd_tou.png'"
          alt="background"
        />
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
          <h1 class="song-title">{{ currentSong.song_name }}</h1>
          <p class="song-artist">{{ currentSong.artist }}</p>
        </div>

        <div class="fm-controls">
          <button class="action-btn" @click="toggleLike" :title="isSongLiked ? '取消喜欢' : '喜欢'">
            <svg v-if="isSongLiked" viewBox="0 0 24 24" fill="#ec4141" stroke="none" width="28" height="28">
              <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
            </svg>
            <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="28" height="28">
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

          <button class="action-btn" @click="nextFmSong" title="下一首 / 听不惯">
            <svg viewBox="0 0 24 24" fill="currentColor" width="28" height="28">
              <path d="M6 18l8.5-6L6 6v12zM16 6v12h2V6h-2z"/>
            </svg>
          </button>
        </div>
      </div>
    </div>

    <div v-else class="error-state">
      <p>FM 信号获取失败，请确保您已登录网易云账号。</p>
      <button class="retry-btn" @click="loadPersonalFm">重试</button>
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
  height: calc(100vh - 150px); /* 留出底部播放器空间 */
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  background: var(--color-bg);
}

.loading-state, .error-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
  color: var(--color-text-sub);
}

.loading-ring {
  width: 40px;
  height: 40px;
  border: 3px solid var(--color-border);
  border-top-color: var(--color-primary);
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin { 100% { transform: rotate(360deg); } }

.retry-btn {
  padding: 8px 24px;
  border-radius: 20px;
  background: #e6f7ec;
  color: #2d7a4f;
  border: 1px solid #c6e9d0;
  cursor: pointer;
  transition: all 0.2s;
}

.retry-btn:hover {
  background: #d4f0df;
}


/* FM 内容区 */
.fm-content {
  width: 100%;
  max-width: 800px;
  display: flex;
  align-items: center;
  gap: 60px;
  padding: 40px;
}

.fm-cover-wrap {
  position: relative;
  width: 360px;
  height: 360px;
  flex-shrink: 0;
}

.fm-blur-bg {
  position: absolute;
  inset: -20px;
  width: calc(100% + 40px);
  height: calc(100% + 40px);
  object-fit: cover;
  filter: blur(40px);
  opacity: 0.2;
  border-radius: 20px;
  z-index: 0;
  transition: opacity 0.5s;
}

.fm-cover-container {
  position: absolute;
  inset: 0;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 20px 40px rgba(0,0,0,0.15);
  z-index: 1;
}

.fm-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s cubic-bezier(0.2, 0.8, 0.2, 1);
}

.fm-cover-wrap.is-playing .fm-cover {
  transform: scale(1.03);
}

.fm-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.song-meta h1 {
  font-size: 32px;
  font-weight: 700;
  color: var(--color-text);
  margin-bottom: 12px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.song-meta p {
  font-size: 18px;
  color: var(--color-text-sub);
}

.fm-controls {
  display: flex;
  align-items: center;
  gap: 20px;
}

.action-btn {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  border: 1px solid var(--color-border);
  background: var(--color-surface);
  color: var(--color-text);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
}

.action-btn:hover {
  background: var(--color-hover);
  transform: scale(1.05);
}

.action-btn.play-btn {
  width: 72px;
  height: 72px;
  background: #e6f7ec;
  color: #2d7a4f;
  border-color: #c6e9d0;
}

.action-btn.play-btn:hover {
  background: #34a853;
  color: white;
  border-color: #34a853;
  box-shadow: 0 8px 16px rgba(52, 168, 83, 0.3);
}

/* 适配移动端或小屏幕 */
@media (max-width: 800px) {
  .fm-content {
    flex-direction: column;
    gap: 30px;
    padding: 20px;
    text-align: center;
  }
  .fm-cover-wrap {
    width: 280px;
    height: 280px;
  }
  .fm-controls {
    justify-content: center;
  }
}
</style>
