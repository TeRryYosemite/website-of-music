<template>
  <nav class="sidebar">
    <!-- Logo -->
    <RouterLink to="/" class="sidebar-logo">
      <div class="logo-icon">♪</div>
      <span class="logo-text">音纪</span>
    </RouterLink>

    <!-- 主导航 -->
    <div class="sidebar-section">
      <p class="sidebar-label">发现</p>
      <ul class="sidebar-nav">
        <li>
          <RouterLink to="/" class="nav-item" :class="{ active: $route.path === '/' }">
            <span class="nav-icon">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>
            </span>
            <span>发现音乐</span>
          </RouterLink>
        </li>
        <li>
          <RouterLink to="/personal-fm" class="nav-item" :class="{ active: $route.path === '/personal-fm' }">
            <span class="nav-icon">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2" ry="2"></rect><circle cx="8" cy="12" r="3"></circle><circle cx="16" cy="12" r="3"></circle><line x1="8" y1="12" x2="16" y2="12"></line></svg>
            </span>
            <span>私人 FM</span>
          </RouterLink>
        </li>
        <li>
          <RouterLink to="/ranking" class="nav-item" :class="{ active: $route.path === '/ranking' }">
            <span class="nav-icon">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
            </span>
            <span>排行榜</span>
          </RouterLink>
        </li>
        <li>
          <RouterLink to="/search" class="nav-item" :class="{ active: $route.path === '/search' }">
            <span class="nav-icon">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
            </span>
            <span>搜索</span>
          </RouterLink>
        </li>
      </ul>
    </div>

    <!-- 我的音乐 -->
    <div class="sidebar-section" v-if="userStore.isLoggedIn">
      <p class="sidebar-label">我的音乐</p>
      <ul class="sidebar-nav">
        <li>
          <RouterLink to="/my-favorites" class="nav-item" :class="{ active: $route.path === '/my-favorites' }">
            <span class="nav-icon">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
            </span>
            <span>我的收藏</span>
          </RouterLink>
        </li>
        <li>
          <RouterLink to="/recent-play" class="nav-item" :class="{ active: $route.path === '/recent-play' }">
            <span class="nav-icon">
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
            </span>
            <span>最近播放</span>
          </RouterLink>
        </li>
      </ul>
    </div>

    <!-- 系统管理 -->
    <div class="sidebar-section" v-if="userStore.isLoggedIn && userStore.user?.is_superuser">
      <p class="sidebar-label">系统</p>
      <ul class="sidebar-nav">
        <li>
          <RouterLink to="/admin" class="nav-item" :class="{ active: $route.path === '/admin' }">
            <span class="nav-icon">
              <!-- 一些设置图标 -->
              <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
            </span>
            <span>后台管理</span>
          </RouterLink>
        </li>
      </ul>
    </div>

    <!-- 创建的歌单 -->
    <div class="sidebar-section sidebar-playlists" v-if="userStore.isLoggedIn">
      <div class="section-header">
        <p class="sidebar-label">创建的歌单</p>
        <button class="add-btn" @click="showCreateModal = true" title="新建歌单">+</button>
        <button class="toggle-btn" @click="toggleCreatedPlaylists">
          <svg class="chevron-icon" :class="{ active: showCreatedPlaylists }" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
      </div>
      <ul class="sidebar-nav playlist-list" v-show="showCreatedPlaylists">
        <li>
          <RouterLink to="/my-liked-songs" class="nav-item playlist-item" :class="{ active: $route.path === '/my-liked-songs' }">
            <img 
              class="playlist-cover" 
              :src="likedSongsCover || '/img/cd_tou.png'" 
              alt="我喜欢的音乐"
              @error="handleLikedCoverError"
            />
            <span class="playlist-name">我喜欢的音乐</span>
          </RouterLink>
        </li>
        <li v-for="playlist in createdPlaylists" :key="playlist.id">
          <RouterLink 
            :to="{ name: 'my-playlist', params: { id: playlist.id } }" 
            class="nav-item playlist-item"
            :class="{ active: $route.params.id == playlist.id }"
          >
            <img 
              class="playlist-cover" 
              :src="playlist.cover_url || '/img/cd_tou.png'" 
              :alt="playlist.name"
              @error="handleImageError"
            />
            <span class="playlist-name">{{ playlist.name }}</span>
          </RouterLink>
        </li>
        <li v-if="!createdPlaylists.length" class="empty-hint">
          <span>还没有创建歌单</span>
        </li>
      </ul>
    </div>

    <!-- 收藏的歌单 -->
    <div class="sidebar-section sidebar-playlists" v-if="userStore.isLoggedIn">
      <div class="section-header">
        <p class="sidebar-label">收藏的歌单</p>
        <button class="toggle-btn" @click="toggleCollectedPlaylists">
          <svg class="chevron-icon" :class="{ active: showCollectedPlaylists }" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
      </div>
      <ul class="sidebar-nav playlist-list" v-show="showCollectedPlaylists">
        <li v-if="!collectedPlaylists.length" class="empty-hint">
          <span>还没有收藏歌单</span>
        </li>
        <li v-for="playlist in collectedPlaylists" :key="playlist.id">
          <RouterLink 
            :to="{ name: 'playlist', params: { id: playlist.id } }" 
            class="nav-item playlist-item"
          >
            <img class="playlist-cover" :src="playlist.cover_url || '/img/cd_tou.png'" :alt="playlist.name" />
            <span class="playlist-name">{{ playlist.name }}</span>
          </RouterLink>
        </li>
      </ul>
    </div>

    <!-- 用户信息 / 登录提示 / 主题切换 -->
    <div class="sidebar-section sidebar-bottom">
      <div class="bottom-actions">
        <template v-if="userStore.isLoggedIn">
          <div class="user-section" @click="showEditProfile = true" title="点击编辑资料">
            <img 
              class="user-avatar" 
              :src="userStore.user?.avatar || 'https://via.placeholder.com/32'" 
              :alt="userStore.user?.username"
            />
            <span class="user-name">{{ userStore.user?.username }}</span>
          </div>
          <button class="logout-btn" @click.stop="handleLogout" title="退出登录">
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><polyline points="16 17 21 12 16 7"></polyline><line x1="21" y1="12" x2="9" y2="12"></line></svg>
          </button>
        </template>
        <template v-else>
          <RouterLink to="/login" class="btn btn-primary sidebar-login-btn">
            登录账号
          </RouterLink>
        </template>
        <button class="theme-btn" @click="toggleTheme" title="切换昼夜模式">
          {{ isDark ? '🌙' : '☀️' }}
        </button>
      </div>
    </div>

    <!-- 创建歌单模态框 -->
    <CreatePlaylistModal v-model="showCreateModal" @created="handlePlaylistCreated" />
    
    <!-- 编辑个人资料模态框 -->
    <EditProfileModal v-model="showEditProfile" @updated="handleProfileUpdated" />
  </nav>
</template>

<script setup>
import { ref, onMounted, watch, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../../store/user'
import { getUserPlaylists } from '../../api/user'
import { usePlaylistSync } from '../../composables/usePlaylistSync'
import { useLike } from '../../composables/useLike'
import CreatePlaylistModal from '../modals/CreatePlaylistModal.vue'
import EditProfileModal from '../modals/EditProfileModal.vue'
import { useTheme } from '../../composables/useTheme'

const router = useRouter()
const userStore = useUserStore()
const { isDark, toggleTheme } = useTheme()
const { playlists: syncedPlaylists, setPlaylists, onPlaylistsChange } = usePlaylistSync()
const { latestLikedCover, onCoverChange } = useLike()

const mainNav = [
  { path: '/', label: '发现音乐', icon: '🏠' },
  { path: '/ranking', label: '排行榜', icon: '🏆' },
  { path: '/search', label: '搜索', icon: '🔍' },
]

const createdPlaylists = ref([])
const collectedPlaylists = ref([])
const showCreatedPlaylists = ref(true)
const showCollectedPlaylists = ref(true)
const showCreateModal = ref(false)
const showEditProfile = ref(false)
const likedSongsCover = ref(latestLikedCover.value)

// 监听登录状态变化
watch(() => userStore.isLoggedIn, (isLoggedIn) => {
  if (isLoggedIn) {
    loadPlaylists()
    likedSongsCover.value = latestLikedCover.value
  } else {
    createdPlaylists.value = []
    collectedPlaylists.value = []
    likedSongsCover.value = ''
    setPlaylists([])
  }
})

// 监听歌单同步更新
let unsubscribe = null
let unsubscribeCover = null
onMounted(() => {
  if (userStore.isLoggedIn) {
    loadPlaylists()
    likedSongsCover.value = latestLikedCover.value
  }
  
  // 订阅歌单更新
  unsubscribe = onPlaylistsChange((newPlaylists) => {
    createdPlaylists.value = newPlaylists
  })
  
  // 订阅喜欢歌曲封面更新
  unsubscribeCover = onCoverChange((newCover) => {
    likedSongsCover.value = newCover
  })
})

onUnmounted(() => {
  // 取消订阅
  if (unsubscribe) {
    unsubscribe()
  }
  if (unsubscribeCover) {
    unsubscribeCover()
  }
})

async function loadPlaylists() {
  try {
    const { data } = await getUserPlaylists()
    const playlists = data?.results || data || []
    createdPlaylists.value = playlists
    setPlaylists(playlists)
    // 收藏的歌单功能待实现
    collectedPlaylists.value = []
  } catch (error) {
    console.error('加载歌单失败:', error)
  }
}

function toggleCreatedPlaylists() {
  showCreatedPlaylists.value = !showCreatedPlaylists.value
}

function toggleCollectedPlaylists() {
  showCollectedPlaylists.value = !showCollectedPlaylists.value
}

function handlePlaylistCreated() {
  // 创建成功后重新加载歌单列表
  loadPlaylists()
}

function handleProfileUpdated() {
  // 个人资料已在 store 中更新
}

function handleImageError(event) {
  // 图片加载失败时使用默认图片
  event.target.src = '/img/cd_tou.png'
}

function handleLikedCoverError(event) {
  // 喜欢的音乐封面加载失败时使用默认图片
  event.target.src = '/img/cd_tou.png'
}

function handleLogout() {
  if (confirm('确定要退出登录吗？')) {
    userStore.logout()
    router.push('/')
  }
}
</script>

<style scoped>
.sidebar {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: var(--space-lg);
  gap: var(--space-lg);
  overflow-y: auto;
  font-family: 'Kaiti', 'KaiTi', STKaiti, '楷体', serif;
  background-color: var(--sidebar-bg, #f2fafe); /* 设定为较清新的淡蓝色 */
}

@media (prefers-color-scheme: dark) {
  .sidebar {
    background-color: var(--sidebar-bg-dark, #161a1d);
  }
}

.sidebar::-webkit-scrollbar {
  width: 6px;
}

.sidebar::-webkit-scrollbar-thumb {
  background: var(--color-border);
  border-radius: 3px;
}

.sidebar::-webkit-scrollbar-thumb:hover {
  background: var(--color-text-muted);
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-sm) 0;
  text-decoration: none;
  flex-shrink: 0;
}

.logo-icon {
  width: 36px;
  height: 36px;
  background: var(--color-primary-light);
  color: #fff;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
}

.logo-text {
  font-size: 18px;
  font-weight: 700;
  color: var(--color-text-primary);
  font-family: var(--font-serif);
  letter-spacing: 0.1em;
}

.sidebar-section {
  display: flex;
  flex-direction: column;
  gap: var(--space-xs);
}

.sidebar-playlists {
  flex-shrink: 0;
}

.section-header {
  display: flex;
  align-items: center;
  gap: var(--space-xs);
  padding: 0 var(--space-sm);
  margin-bottom: var(--space-xs);
}

.sidebar-label {
  flex: 1;
  font-size: 14px;
  font-weight: bold;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--color-text-muted);
}

.add-btn,
.toggle-btn {
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  color: var(--color-text-muted);
  font-size: 16px;
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition: all 0.3s ease;
  flex-shrink: 0;
}

.chevron-icon {
  width: 16px;
  height: 16px;
  transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.chevron-icon.active {
  transform: rotate(-180deg);
}

.add-btn:hover,
.toggle-btn:hover {
  background: var(--color-surface);
  color: var(--color-text);
}

.sidebar-nav {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.playlist-list {
  max-height: 300px;
  overflow-y: auto;
}

.playlist-list::-webkit-scrollbar {
  width: 4px;
}

.playlist-list::-webkit-scrollbar-thumb {
  background: var(--color-border);
  border-radius: 2px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: 10px var(--space-sm);
  border-radius: var(--radius-sm);
  color: var(--color-text-secondary);
  font-size: 17px;
  font-weight: bold;
  transition: all var(--transition);
  text-decoration: none;
}

.nav-item:hover,
.nav-item.active {
  background: var(--color-surface);
  color: var(--color-text-primary);
}

.nav-item.active {
  background: var(--color-surface);
  color: var(--color-primary);
  box-shadow: var(--shadow-sm);
}

.nav-icon {
  font-size: 16px;
  width: 20px;
  text-align: center;
  flex-shrink: 0;
}

.playlist-item {
  padding: 8px var(--space-sm);
}

.playlist-cover {
  width: 32px;
  height: 32px;
  border-radius: var(--radius-sm);
  object-fit: cover;
  flex-shrink: 0;
}

.playlist-name {
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  font-size: 16px;
  font-weight: bold;
}

.empty-hint {
  padding: var(--space-sm);
  text-align: center;
  font-size: 12px;
  color: var(--color-text-muted);
}

.user-section {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: 12px var(--space-sm);
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: all var(--transition);
}

.user-section:hover {
  background: var(--color-surface);
}

.user-avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  object-fit: cover;
  flex-shrink: 0;
}

.user-name {
  flex: 1;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  font-size: 14px;
  font-weight: 500;
  color: var(--color-text-secondary);
}

.user-section:hover .user-name {
  color: var(--color-text);
}

.sidebar-bottom {
  margin-top: auto;
  flex-shrink: 0;
}

.bottom-actions {
  display: flex;
  align-items: center;
  gap: var(--space-xs);
}

.user-section, .sidebar-login-btn {
  flex: 1;
  min-width: 0;
}

.theme-btn {
  width: 36px;
  height: 36px;
  border-radius: var(--radius-sm);
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  color: var(--color-text-primary);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all var(--transition);
  font-size: 16px;
  flex-shrink: 0;
}
.theme-btn:hover {
  background: var(--color-surface-2);
}

.logout-btn {
  width: 36px;
  height: 36px;
  border-radius: var(--radius-sm);
  background: transparent;
  border: none;
  color: var(--color-text-secondary);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all var(--transition);
  flex-shrink: 0;
}

.logout-btn:hover {
  background: rgba(236, 65, 65, 0.1);
  color: var(--color-primary);
}

.sidebar-login-btn {
  width: 100%;
  justify-content: center;
  font-size: 14px;
}
</style>
