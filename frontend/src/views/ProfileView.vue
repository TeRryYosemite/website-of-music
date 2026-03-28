<template>
  <div class="profile-view">
    <div class="profile-header" v-if="userStore.user">
      <div class="avatar-wrap">
        <img
          class="user-avatar"
          :src="userStore.user.avatar || 'https://via.placeholder.com/100?text=头像'"
          :alt="userStore.user.username"
        />
      </div>
      <div>
        <h1 class="user-name">{{ userStore.user.username }}</h1>
        <p class="user-email">{{ userStore.user.email }}</p>
        <p class="user-bio" v-if="userStore.user.bio">{{ userStore.user.bio }}</p>
      </div>
      <button class="btn btn-ghost logout-btn" @click="handleLogout">退出登录</button>
    </div>

    <!-- 我喜欢的 -->
    <section class="section">
      <h2 class="section-title" style="margin-bottom:16px">❤️ 我喜欢的音乐</h2>
      <p class="empty-hint" v-if="!likedSongs.length">还没有收藏的歌曲，去发现音乐吧～</p>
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
    </section>

    <!-- 我的歌单 -->
    <section class="section">
      <div class="section-header">
        <h2 class="section-title">🎵 我的歌单</h2>
        <button class="btn btn-primary" style="font-size:13px;padding:8px 16px" @click="showCreateModal = true">
          + 新建歌单
        </button>
      </div>
      <p class="empty-hint" v-if="!playlists.length">还没有歌单，创建一个吧～</p>
      <div class="grid-4" v-else>
        <PlaylistCard v-for="p in playlists" :key="p.id" :playlist="{ ...p, picUrl: p.cover_url }" />
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../store/user'
import { getLikedSongs, getUserPlaylists } from '../api/user'
import SongItem from '../components/music/SongItem.vue'
import PlaylistCard from '../components/music/PlaylistCard.vue'

const userStore = useUserStore()
const router = useRouter()

const likedSongs = ref([])
const playlists = ref([])
const showCreateModal = ref(false)

onMounted(async () => {
  const [likedRes, playlistRes] = await Promise.allSettled([
    getLikedSongs(),
    getUserPlaylists(),
  ])
  if (likedRes.status === 'fulfilled') likedSongs.value = likedRes.value.data?.results || likedRes.value.data || []
  if (playlistRes.status === 'fulfilled') playlists.value = playlistRes.value.data?.results || playlistRes.value.data || []
})

function handleLogout() {
  userStore.logout()
  router.push('/')
}
</script>

<style scoped>
.profile-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.profile-header {
  display: flex;
  align-items: center;
  gap: var(--space-xl);
  padding: var(--space-xl);
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
}

.avatar-wrap {
  flex-shrink: 0;
}

.user-avatar {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid var(--color-primary);
}

.user-name {
  font-size: 24px;
  font-weight: 700;
}

.user-email {
  font-size: 14px;
  color: var(--color-text-secondary);
  margin-top: 4px;
}

.user-bio {
  font-size: 13px;
  color: var(--color-text-muted);
  margin-top: 8px;
}

.logout-btn {
  margin-left: auto;
}

.section {
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
}

.empty-hint {
  color: var(--color-text-muted);
  font-size: 14px;
  padding: var(--space-lg) 0;
}
</style>
