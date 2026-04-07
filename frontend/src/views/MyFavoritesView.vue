<template>
  <div class="favorites-view">
    <h1 class="page-title">我的收藏</h1>
    
    <div class="favorites-tabs">
      <button 
        class="tab-btn" 
        :class="{ active: activeTab === 'songs' }"
        @click="activeTab = 'songs'"
      >
        歌曲 ({{ likedSongs.length }})
      </button>
      <button 
        class="tab-btn" 
        :class="{ active: activeTab === 'playlists' }"
        @click="activeTab = 'playlists'"
      >
        歌单 ({{ playlists.length }})
      </button>
    </div>

    <!-- 收藏的歌曲 -->
    <div v-if="activeTab === 'songs'" class="tab-content">
      <div v-if="loading" class="loading-state">
        <div v-for="i in 5" :key="i" class="skeleton" style="height:60px;margin-bottom:8px;border-radius:8px" />
      </div>
      <div v-else-if="!likedSongs.length" class="empty-state">
        <p>还没有收藏的歌曲</p>
        <button class="btn btn-primary" @click="$router.push('/')">去发现音乐</button>
      </div>
      <div v-else>
        <SongItem
          v-for="(song, idx) in likedSongs"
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

    <!-- 收藏的歌单 -->
    <div v-if="activeTab === 'playlists'" class="tab-content">
      <div v-if="loading" class="loading-state">
        <div class="skeleton" style="height:200px;border-radius:12px" />
      </div>
      <div v-else-if="!playlists.length" class="empty-state">
        <p>还没有创建歌单</p>
        <button class="btn btn-primary" @click="$router.push('/profile')">去创建歌单</button>
      </div>
      <div v-else class="grid-4">
        <PlaylistCard 
          v-for="p in playlists" 
          :key="p.id" 
          :playlist="{ ...p, picUrl: p.cover_url }" 
          :editable="true"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getLikedSongs, getUserPlaylists } from '../api/user'
import SongItem from '../components/music/SongItem.vue'
import PlaylistCard from '../components/music/PlaylistCard.vue'

const activeTab = ref('songs')
const likedSongs = ref([])
const playlists = ref([])
const loading = ref(true)

onMounted(async () => {
  await loadData()
})

async function loadData() {
  loading.value = true
  try {
    const [likedRes, playlistRes] = await Promise.allSettled([
      getLikedSongs(),
      getUserPlaylists(),
    ])
    if (likedRes.status === 'fulfilled') likedSongs.value = likedRes.value.data?.results || likedRes.value.data || []
    if (playlistRes.status === 'fulfilled') playlists.value = playlistRes.value.data?.results || playlistRes.value.data || []
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.favorites-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.page-title {
  font-size: 32px;
  font-weight: 700;
}

.favorites-tabs {
  display: flex;
  gap: var(--space-md);
  border-bottom: 2px solid var(--color-border);
}

.tab-btn {
  padding: 12px 24px;
  background: transparent;
  border: none;
  font-size: 15px;
  font-weight: 500;
  color: var(--color-text-secondary);
  cursor: pointer;
  position: relative;
  transition: all var(--transition);
}

.tab-btn:hover {
  color: var(--color-text);
}

.tab-btn.active {
  color: var(--color-primary);
}

.tab-btn.active::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  right: 0;
  height: 2px;
  background: var(--color-primary);
}

.tab-content {
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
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
