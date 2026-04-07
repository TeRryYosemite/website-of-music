<template>
  <div class="playlist-view" v-if="playlist">
    <!-- 歌单头部 -->
    <div class="playlist-hero">
      <img 
        class="hero-cover" 
        :src="playlist.cover_url || '/img/cd_tou.png'" 
        :alt="playlist.name"
        @error="handleImageError"
      />
      <div class="hero-info">
        <span class="hero-tag">我的歌单</span>
        <h1 class="hero-title">{{ playlist.name }}</h1>
        <p class="hero-sub">
          <img 
            class="creator-avatar" 
            :src="userStore.user?.avatar || 'https://via.placeholder.com/24'" 
            :alt="userStore.user?.username"
          />
          <span>{{ userStore.user?.username }}</span>
          <span class="hero-dot">·</span>
          <span>{{ songs.length }} 首歌曲</span>
          <span class="hero-dot">·</span>
          <span>{{ playlist.is_public ? '公开' : '私密' }}</span>
        </p>
        <p class="hero-desc" v-if="playlist.description">{{ playlist.description }}</p>
        <div class="hero-btns">
          <button class="btn btn-primary" @click="playAll" :disabled="!songs.length">
            ▶ 播放全部
          </button>
          <button class="btn btn-ghost" @click="handleEdit">
            ⚙️ 编辑歌单
          </button>
        </div>
      </div>
    </div>

    <!-- 歌曲列表 -->
    <div class="song-list-section">
      <div v-if="loading" class="loading-state">
        <div v-for="i in 10" :key="i" class="skeleton" style="height:60px;margin-bottom:8px;border-radius:8px" />
      </div>
      <div v-else-if="!songs.length" class="empty-state">
        <p>歌单还是空的，快去添加歌曲吧～</p>
        <button class="btn btn-primary" @click="$router.push('/')">去发现音乐</button>
      </div>
      <div v-else>
        <SongItem
          v-for="(song, idx) in songs"
          :key="song.id"
          :song="{
            id: song.song_id,
            name: song.song_name,
            ar: [{ name: song.artist }],
            al: { picUrl: song.cover_url, name: song.album },
            dt: song.duration,
          }"
          :index="idx + 1"
          :showRemoveBtn="true"
          @remove-from-playlist="handleRemoveSong"
        />
      </div>
    </div>

    <!-- 编辑歌单模态框 -->
    <EditPlaylistModal 
      v-model="showEditModal" 
      :playlist="playlist"
      @updated="handlePlaylistUpdated"
      @deleted="handlePlaylistDeleted"
    />
  </div>

  <!-- 加载中 -->
  <div v-else-if="loading" class="loading-state">
    <div class="skeleton" style="height:240px;border-radius:16px" />
  </div>

  <!-- 未找到 -->
  <div v-else class="error-state">
    <p>歌单不存在或已被删除</p>
    <button class="btn btn-primary" @click="$router.push('/profile')">返回个人中心</button>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '../store/user'
import { usePlayerStore } from '../store/player'
import { getPlaylistSongs, removeSongFromPlaylist } from '../api/user'
import { updatePlaylist } from '../api/user'
import SongItem from '../components/music/SongItem.vue'
import EditPlaylistModal from '../components/modals/EditPlaylistModal.vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const player = usePlayerStore()

const playlist = ref(null)
const songs = ref([])
const loading = ref(true)
const showEditModal = ref(false)

onMounted(async () => {
  await loadPlaylist()
})

async function loadPlaylist() {
  loading.value = true
  try {
    // 从路由参数获取歌单信息（通过 state 传递）
    if (route.params.playlist) {
      playlist.value = route.params.playlist
    }
    
    // 加载歌单歌曲
    const { data } = await getPlaylistSongs(route.params.id)
    songs.value = data?.results || data || []
    
    // 如果没有通过 state 传递歌单信息，从歌曲数据推断
    if (!playlist.value && songs.value.length > 0) {
      // 这里可以添加一个 API 来获取歌单基本信息
      playlist.value = {
        id: route.params.id,
        name: '我的歌单',
        description: '',
        cover_url: songs.value[0]?.cover_url || '',
        is_public: true,
      }
    }
  } catch (error) {
    console.error('加载歌单失败:', error)
    playlist.value = null
  } finally {
    loading.value = false
  }
}

function playAll() {
  if (songs.value.length) {
    // 将后端格式转换为播放器格式
    const formatted = songs.value.map(s => ({
      id: s.song_id,
      song_name: s.song_name,
      artist: s.artist,
      cover_url: s.cover_url,
      duration: s.duration,
    }))
    player.playList(formatted)
  }
}

function handleEdit() {
  showEditModal.value = true
}

function handlePlaylistUpdated(updatedPlaylist) {
  playlist.value = { ...playlist.value, ...updatedPlaylist }
}

function handlePlaylistDeleted() {
  router.push('/profile')
}

async function handleRemoveSong(songId) {
  if (!confirm('确定要从歌单中移除这首歌吗？')) return
  
  try {
    await removeSongFromPlaylist(playlist.value.id, songId)
    songs.value = songs.value.filter(s => s.song_id !== songId)
  } catch (error) {
    console.error('移除失败:', error)
    alert('移除失败，请重试')
  }
}

function handleImageError(event) {
  // 图片加载失败时使用默认图片
  event.target.src = '/img/cd_tou.png'
}
</script>

<style scoped>
.playlist-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.playlist-hero {
  display: flex;
  gap: var(--space-xl);
  align-items: flex-start;
  padding: var(--space-xl);
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
}

.hero-cover {
  width: 200px;
  height: 200px;
  border-radius: var(--radius-lg);
  object-fit: cover;
  box-shadow: var(--shadow-md);
  flex-shrink: 0;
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
  max-width: 600px;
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
.empty-state,
.error-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--space-xl) 0;
  gap: var(--space-lg);
  color: var(--color-text-muted);
}

.empty-state p,
.error-state p {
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
