<template>
  <div class="profile-view">
    <div class="profile-header" v-if="userStore.user">
      <div class="avatar-wrap">
        <img
          class="user-avatar"
          :src="userStore.user.avatar || 'https://via.placeholder.com/100?text=头像'"
          :alt="userStore.user.username"
        />
        <button class="edit-avatar-btn" @click="showEditProfile = true" title="编辑资料">
          ✏️
        </button>
      </div>
      <div class="user-info-section">
        <h1 class="user-name">{{ userStore.user.username }}</h1>
        <p class="user-email">{{ userStore.user.email }}</p>
        <p class="user-bio" v-if="userStore.user.bio">{{ userStore.user.bio }}</p>
        <div class="user-stats">
          <span class="stat-item">❤️ {{ likedSongs.length }} 首喜欢</span>
          <span class="stat-item">🎵 {{ playlists.length }} 个歌单</span>
        </div>
      </div>
      <button class="btn btn-ghost logout-btn" @click="handleLogout">退出登录</button>
    </div>

    <!-- 我喜欢的 -->
    <section class="section">
      <div class="section-header">
        <h2 class="section-title">❤️ 我喜欢的音乐</h2>
        <span class="song-count">{{ likedSongs.length }} 首</span>
      </div>
      <p class="empty-hint" v-if="!likedSongs.length">还没有收藏的歌曲，去发现音乐吧～</p>
      <div class="song-list" v-else>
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
        <PlaylistCard 
          v-for="p in playlists" 
          :key="p.id" 
          :playlist="{ ...p, picUrl: p.cover_url }" 
          :editable="true"
          @edit="handleEditPlaylist"
        />
      </div>
    </section>

    <!-- 创建歌单模态框 -->
    <CreatePlaylistModal v-model="showCreateModal" @created="handlePlaylistCreated" />
    
    <!-- 编辑歌单模态框 -->
    <EditPlaylistModal 
      v-model="showEditModal" 
      :playlist="editingPlaylist"
      @updated="handlePlaylistUpdated"
      @deleted="handlePlaylistDeleted"
    />

    <!-- 编辑个人资料模态框 -->
    <EditProfileModal 
      v-model="showEditProfile"
      @updated="handleProfileUpdated"
    />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../store/user'
import { useLike } from '../composables/useLike'
import { usePlaylistSync } from '../composables/usePlaylistSync'
import { getLikedSongs, getUserPlaylists } from '../api/user'
import SongItem from '../components/music/SongItem.vue'
import PlaylistCard from '../components/music/PlaylistCard.vue'
import CreatePlaylistModal from '../components/modals/CreatePlaylistModal.vue'
import EditPlaylistModal from '../components/modals/EditPlaylistModal.vue'
import EditProfileModal from '../components/modals/EditProfileModal.vue'

const userStore = useUserStore()
const router = useRouter()
const { initLikedSongs } = useLike()
const { addPlaylist, updatePlaylist, removePlaylist } = usePlaylistSync()

const likedSongs = ref([])
const playlists = ref([])
const showCreateModal = ref(false)
const showEditModal = ref(false)
const showEditProfile = ref(false)
const editingPlaylist = ref(null)

onMounted(async () => {
  await initLikedSongs() // 初始化喜欢列表缓存
  await loadData()
})

async function loadData() {
  const [likedRes, playlistRes] = await Promise.allSettled([
    getLikedSongs(),
    getUserPlaylists(),
  ])
  if (likedRes.status === 'fulfilled') likedSongs.value = likedRes.value.data?.results || likedRes.value.data || []
  if (playlistRes.status === 'fulfilled') playlists.value = playlistRes.value.data?.results || playlistRes.value.data || []
}

function handlePlaylistCreated(playlist) {
  playlists.value.unshift(playlist)
  addPlaylist(playlist) // 同步到侧边栏
}

function handleEditPlaylist(playlist) {
  editingPlaylist.value = playlist
  showEditModal.value = true
}

function handlePlaylistUpdated(updatedPlaylist) {
  const index = playlists.value.findIndex(p => p.id === updatedPlaylist.id)
  if (index !== -1) {
    playlists.value[index] = updatedPlaylist
  }
  updatePlaylist(updatedPlaylist) // 同步到侧边栏
}

function handlePlaylistDeleted(playlistId) {
  playlists.value = playlists.value.filter(p => p.id !== playlistId)
  removePlaylist(playlistId) // 同步到侧边栏
}

function handleProfileUpdated() {
  // 个人资料已在 store 中更新，无需额外操作
}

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
  position: relative;
}

.user-avatar {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid var(--color-primary);
}

.edit-avatar-btn {
  position: absolute;
  bottom: 0;
  right: 0;
  width: 28px;
  height: 28px;
  background: var(--color-primary);
  color: #fff;
  border: 2px solid var(--color-bg);
  border-radius: 50%;
  font-size: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all var(--transition);
}

.edit-avatar-btn:hover {
  transform: scale(1.1);
  background: var(--color-accent);
}

.user-info-section {
  flex: 1;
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

.user-stats {
  display: flex;
  gap: var(--space-lg);
  margin-top: 12px;
}

.stat-item {
  font-size: 13px;
  color: var(--color-text-secondary);
  font-weight: 500;
}

.logout-btn {
  margin-left: auto;
}

.section {
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.song-count {
  font-size: 13px;
  color: var(--color-text-muted);
}

.song-list {
  display: flex;
  flex-direction: column;
}

.empty-hint {
  color: var(--color-text-muted);
  font-size: 14px;
  padding: var(--space-lg) 0;
}
</style>
