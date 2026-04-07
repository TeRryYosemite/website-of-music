<template>
  <div class="liked-songs-view">
    <!-- 页面头部 -->
    <div class="page-hero">
      <div class="hero-cover" :class="{ 'has-image': latestCover }">
        <img 
          v-if="latestCover" 
          class="cover-image" 
          :src="latestCover" 
          alt="最新喜欢的歌曲"
          @error="handleImageError"
        />
        <div v-else class="heart-icon">❤️</div>
      </div>
      <div class="hero-info">
        <span class="hero-tag">特别歌单</span>
        <h1 class="hero-title">我喜欢的音乐</h1>
        <p class="hero-sub">
          <img 
            class="creator-avatar" 
            :src="userStore.user?.avatar || 'https://via.placeholder.com/24'" 
            :alt="userStore.user?.username"
          />
          <span>{{ userStore.user?.username }}</span>
          <span class="hero-dot">·</span>
          <span>{{ displayedSongs.length }} 首歌曲</span>
        </p>
        <p class="hero-desc">你收藏的所有喜欢的歌曲都在这里</p>
        <div class="hero-btns">
          <button class="btn btn-primary" @click="playAll" :disabled="!displayedSongs.length">
            ▶ 播放全部
          </button>
        </div>
      </div>
    </div>

    <!-- 歌曲列表 -->
    <div class="song-list-section">
      <div v-if="loading" class="loading-state">
        <div v-for="i in 10" :key="i" class="skeleton" style="height:60px;margin-bottom:8px;border-radius:8px" />
      </div>
      <div v-else-if="!displayedSongs.length" class="empty-state">
        <p>还没有收藏的歌曲，去发现音乐吧～</p>
        <button class="btn btn-primary" @click="$router.push('/')">去发现音乐</button>
      </div>
      <div v-else>
        <SongItem
          v-for="(song, idx) in displayedSongs"
          :key="song.id"
          :song="{
            id: song.song_id,
            name: song.song_name,
            ar: [{ name: song.artist }],
            al: { picUrl: song.cover_url, name: song.album },
            dt: song.duration,
          }"
          :index="idx + 1"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useUserStore } from '../store/user'
import { usePlayerStore } from '../store/player'
import { useLike } from '../composables/useLike'
import { getLikedSongs } from '../api/user'
import SongItem from '../components/music/SongItem.vue'

const userStore = useUserStore()
const player = usePlayerStore()
const { likedSongIds, latestLikedCover, onCoverChange } = useLike()

const songs = ref([])
const loading = ref(true)
const latestCover = ref(latestLikedCover.value)

// 动态过滤已收藏的歌曲，实现热更新
const displayedSongs = computed(() => {
  return songs.value.filter(song => likedSongIds.value.has(song.song_id))
})

let unsubscribeCover = null

onMounted(async () => {
  await loadSongs()
  
  // 订阅封面更新
  unsubscribeCover = onCoverChange((newCover) => {
    latestCover.value = newCover
  })
})

onUnmounted(() => {
  if (unsubscribeCover) {
    unsubscribeCover()
  }
})

async function loadSongs() {
  loading.value = true
  try {
    const { data } = await getLikedSongs()
    songs.value = data?.results || data || []
    // 获取最新添加歌曲的封面
    if (songs.value.length > 0) {
      latestCover.value = songs.value[0].cover_url
    } else {
      latestCover.value = ''
    }
  } catch (error) {
    console.error('加载失败:', error)
  } finally {
    loading.value = false
  }
}

function playAll() {
  if (displayedSongs.value.length) {
    // 将后端格式转换为播放器格式
    const formatted = displayedSongs.value.map(s => ({
      id: s.song_id,
      song_name: s.song_name,
      artist: s.artist,
      cover_url: s.cover_url,
      duration: s.duration,
    }))
    player.playList(formatted)
  }
}

function handleImageError(event) {
  // 图片加载失败时显示爱心图标
  event.target.style.display = 'none'
  latestCover.value = ''
}
</script>

<style scoped>
.liked-songs-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.page-hero {
  display: flex;
  gap: var(--space-xl);
  align-items: flex-start;
  padding: var(--space-xl);
  background: linear-gradient(135deg, rgba(236, 65, 65, 0.1), rgba(236, 65, 65, 0.05));
  border-radius: var(--radius-lg);
  border: 1px solid rgba(236, 65, 65, 0.2);
}

.hero-cover {
  width: 200px;
  height: 200px;
  border-radius: var(--radius-lg);
  background: linear-gradient(135deg, #ec4141, #d43535);
  box-shadow: var(--shadow-md);
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
}

.hero-cover.has-image {
  background: var(--color-surface);
}

.cover-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.heart-icon {
  font-size: 80px;
  filter: drop-shadow(0 4px 8px rgba(0,0,0,0.2));
}

.hero-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
}

.hero-tag {
  font-size: 12px;
  font-weight: 600;
  color: var(--color-primary);
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

.hero-title {
  font-size: 28px;
  font-weight: 700;
  line-height: 1.3;
}

.hero-sub {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  font-size: 14px;
  color: var(--color-text-secondary);
}

.creator-avatar {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  object-fit: cover;
}

.hero-dot {
  color: var(--color-text-muted);
}

.hero-desc {
  font-size: 13px;
  color: var(--color-text-secondary);
  line-height: 1.6;
}

.hero-btns {
  display: flex;
  gap: var(--space-md);
  margin-top: var(--space-sm);
}

.song-list-section {
  display: flex;
  flex-direction: column;
}

.loading-state,
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-xl) 0;
  gap: var(--space-lg);
  color: var(--color-text-muted);
}

.empty-state p {
  font-size: 14px;
}

.skeleton {
  background: linear-gradient(90deg, var(--color-surface) 25%, var(--color-border) 50%, var(--color-surface) 75%);
  background-size: 200% 100%;
  animation: loading 1.5s ease-in-out infinite;
}

@keyframes loading {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
</style>
