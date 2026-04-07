<template>
  <div class="recent-play-view">
    <!-- 页面头部 -->
    <div class="page-hero">
      <div class="hero-cover" :class="{ 'has-image': latestCover }">
        <img 
          v-if="latestCover" 
          class="cover-image" 
          :src="latestCover" 
          alt="最近播放"
          @error="latestCover = ''"
        />
        <div v-else class="clock-icon">🕐</div>
      </div>
      <div class="hero-info">
        <span class="hero-tag">播放记录</span>
        <h1 class="hero-title">最近播放</h1>
        <p class="hero-sub">
          <img 
            class="creator-avatar" 
            :src="userStore.user?.avatar || 'https://via.placeholder.com/24'" 
            :alt="userStore.user?.username"
          />
          <span>{{ userStore.user?.username }}</span>
          <span class="hero-dot">·</span>
          <span>{{ songs.length }} 首歌曲</span>
        </p>
        <p class="hero-desc">你最近播放过的歌曲都在这里</p>
        <div class="hero-btns">
          <button class="btn btn-primary" @click="playAll" :disabled="!songs.length">
            ▶ 播放全部
          </button>
          <button class="btn btn-outline btn-danger" @click="handleClearAll" :disabled="!songs.length">
            🗑️ 清空记录
          </button>
        </div>
      </div>
    </div>

    <!-- 歌曲列表表头 -->
    <div v-if="!loading && songs.length" class="song-list-header">
      <span class="col-index">#</span>
      <span class="col-title">标题</span>
      <span class="col-album">专辑</span>
      <span class="col-time">播放时间</span>
      <span class="col-duration">时长</span>
      <span class="col-actions">操作</span>
    </div>

    <!-- 歌曲列表 -->
    <div class="song-list-section">
      <div v-if="loading" class="loading-state">
        <div v-for="i in 10" :key="i" class="skeleton" style="height:60px;margin-bottom:8px;border-radius:8px" />
      </div>
      <div v-else-if="!songs.length" class="empty-state">
        <div class="empty-icon">🎵</div>
        <p class="empty-text">还没有播放记录</p>
        <p class="empty-hint">去发现音乐，开始你的音乐之旅吧</p>
        <button class="btn btn-primary" @click="$router.push('/')">去发现音乐</button>
      </div>
      <TransitionGroup v-else name="list" tag="div">
        <div
          v-for="(song, idx) in songs"
          :key="song.id"
          class="history-item"
          @dblclick="handlePlay(song)"
        >
          <span class="col-index item-index">{{ idx + 1 }}</span>
          <div class="item-main">
            <img 
              class="item-cover" 
              :src="song.cover_url || '/img/cd_tou.png'" 
              :alt="song.song_name"
              loading="lazy"
            />
            <div class="item-info">
              <p class="item-name">{{ song.song_name }}</p>
              <p class="item-artist">{{ song.artist || '未知歌手' }}</p>
            </div>
          </div>
          <span class="col-album item-album">{{ song.album || '-' }}</span>
          <span class="col-time item-time">{{ formatPlayedAt(song.played_at) }}</span>
          <span class="col-duration item-duration">{{ formatDuration(song.duration) }}</span>
          <div class="col-actions item-actions">
            <button class="action-btn play-btn" @click.stop="handlePlay(song)" title="播放">
              ▶
            </button>
            <button class="action-btn delete-btn" @click.stop="handleDelete(song, idx)" title="删除此记录">
              ✕
            </button>
          </div>
        </div>
      </TransitionGroup>
    </div>

    <!-- 确认清空弹窗 -->
    <Teleport to="body">
      <Transition name="modal">
        <div v-if="showClearConfirm" class="modal-overlay" @click.self="showClearConfirm = false">
          <div class="modal-content">
            <h3 class="modal-title">确认清空</h3>
            <p class="modal-desc">确定要清空全部播放记录吗？此操作不可撤销。</p>
            <div class="modal-btns">
              <button class="btn btn-outline" @click="showClearConfirm = false">取消</button>
              <button class="btn btn-danger" @click="confirmClearAll">确认清空</button>
            </div>
          </div>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useUserStore } from '../store/user'
import { usePlayerStore } from '../store/player'
import { getPlayHistory, clearPlayHistory, deletePlayHistoryItem } from '../api/user'

const userStore = useUserStore()
const player = usePlayerStore()

const songs = ref([])
const loading = ref(true)
const latestCover = ref('')
const showClearConfirm = ref(false)

onMounted(async () => {
  await loadHistory()
})

async function loadHistory() {
  loading.value = true
  try {
    const { data } = await getPlayHistory()
    songs.value = data?.results || data || []
    // 获取最新播放歌曲的封面
    if (songs.value.length > 0) {
      latestCover.value = songs.value[0].cover_url || ''
    }
  } catch (error) {
    console.error('加载播放历史失败:', error)
  } finally {
    loading.value = false
  }
}

// 播放单曲
function handlePlay(song) {
  player.playSong({
    id: song.song_id,
    song_name: song.song_name,
    artist: song.artist || '',
    album: song.album || '',
    cover_url: song.cover_url || '',
    duration: song.duration || 0,
  })
}

// 播放全部
function playAll() {
  if (songs.value.length) {
    const formatted = songs.value.map(s => ({
      id: s.song_id,
      song_name: s.song_name,
      artist: s.artist || '',
      album: s.album || '',
      cover_url: s.cover_url || '',
      duration: s.duration || 0,
    }))
    player.playList(formatted)
  }
}

// 删除单条记录
async function handleDelete(song, idx) {
  try {
    await deletePlayHistoryItem(song.id)
    songs.value.splice(idx, 1)
    // 更新封面
    if (songs.value.length > 0) {
      latestCover.value = songs.value[0].cover_url || ''
    } else {
      latestCover.value = ''
    }
  } catch (error) {
    console.error('删除失败:', error)
  }
}

// 清空确认
function handleClearAll() {
  showClearConfirm.value = true
}

// 确认清空
async function confirmClearAll() {
  try {
    await clearPlayHistory()
    songs.value = []
    latestCover.value = ''
    showClearConfirm.value = false
  } catch (error) {
    console.error('清空失败:', error)
  }
}

// 格式化歌曲时长（毫秒 → m:ss）
function formatDuration(ms) {
  if (!ms) return '--:--'
  const sec = Math.floor(ms / 1000)
  const m = Math.floor(sec / 60)
  const s = (sec % 60).toString().padStart(2, '0')
  return `${m}:${s}`
}

// 格式化播放时间（相对时间）
function formatPlayedAt(dateStr) {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  const now = new Date()
  const diffMs = now - date
  const diffMin = Math.floor(diffMs / 60000)
  const diffHour = Math.floor(diffMs / 3600000)
  const diffDay = Math.floor(diffMs / 86400000)

  if (diffMin < 1) return '刚刚'
  if (diffMin < 60) return `${diffMin} 分钟前`
  if (diffHour < 24) return `${diffHour} 小时前`
  if (diffDay < 7) return `${diffDay} 天前`
  // 超过7天，显示具体日期
  const month = (date.getMonth() + 1).toString().padStart(2, '0')
  const day = date.getDate().toString().padStart(2, '0')
  return `${month}-${day}`
}
</script>

<style scoped>
.recent-play-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

/* ---- 页面头部 Hero ---- */
.page-hero {
  display: flex;
  gap: var(--space-xl);
  align-items: flex-start;
  padding: var(--space-xl);
  background: linear-gradient(135deg, rgba(96, 165, 250, 0.12), rgba(139, 92, 246, 0.08));
  border-radius: var(--radius-lg);
  border: 1px solid rgba(96, 165, 250, 0.2);
}

.hero-cover {
  width: 200px;
  height: 200px;
  border-radius: var(--radius-lg);
  background: linear-gradient(135deg, #60a5fa, #8b5cf6);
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

.clock-icon {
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
  color: #60a5fa;
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

.hero-title {
  font-size: 28px;
  font-weight: 700;
  line-height: 1.3;
  margin: 0;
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

.btn {
  padding: 8px 20px;
  border-radius: var(--radius-sm);
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  border: none;
  transition: all 0.2s ease;
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-primary {
  background: var(--color-primary, #60a5fa);
  color: #fff;
}

.btn-primary:hover:not(:disabled) {
  filter: brightness(1.1);
  transform: translateY(-1px);
}

.btn-outline {
  background: transparent;
  border: 1px solid var(--color-border);
  color: var(--color-text-secondary);
}

.btn-outline:hover:not(:disabled) {
  background: var(--color-surface);
}

.btn-danger {
  background: #ef4444;
  color: #fff;
  border: none;
}

.btn-danger:hover:not(:disabled) {
  background: #dc2626;
}

.btn-outline.btn-danger {
  background: transparent;
  border: 1px solid rgba(239, 68, 68, 0.4);
  color: #ef4444;
}

.btn-outline.btn-danger:hover:not(:disabled) {
  background: rgba(239, 68, 68, 0.08);
}

/* ---- 列表表头 ---- */
.song-list-header {
  display: flex;
  align-items: center;
  padding: 8px 16px;
  font-size: 12px;
  font-weight: 500;
  color: var(--color-text-muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  border-bottom: 1px solid var(--color-border);
  gap: 12px;
}

.col-index { width: 32px; text-align: center; flex-shrink: 0; }
.col-title { flex: 1; min-width: 0; }
.col-album { flex: 0 0 160px; }
.col-time { flex: 0 0 100px; text-align: right; }
.col-duration { width: 50px; text-align: right; flex-shrink: 0; }
.col-actions { width: 72px; text-align: center; flex-shrink: 0; }

/* ---- 歌曲行 ---- */
.history-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px 16px;
  border-radius: var(--radius-sm);
  transition: background 0.2s ease;
  cursor: pointer;
}

.history-item:hover {
  background: var(--color-surface);
}

.history-item:hover .item-actions {
  opacity: 1;
}

.history-item:hover .item-index {
  opacity: 0;
}

.item-index {
  width: 32px;
  text-align: center;
  font-size: 13px;
  color: var(--color-text-muted);
  flex-shrink: 0;
  transition: opacity 0.2s;
}

.item-main {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 0;
}

.item-cover {
  width: 44px;
  height: 44px;
  border-radius: var(--radius-sm);
  object-fit: cover;
  flex-shrink: 0;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.item-info {
  flex: 1;
  min-width: 0;
}

.item-name {
  font-size: 14px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  margin: 0;
  color: var(--text-h);
}

.item-artist {
  font-size: 12px;
  color: var(--color-text-secondary);
  margin: 2px 0 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.item-album {
  font-size: 13px;
  color: var(--color-text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.item-time {
  font-size: 12px;
  color: var(--color-text-muted);
  text-align: right;
}

.item-duration {
  font-size: 13px;
  color: var(--color-text-muted);
  text-align: right;
  font-variant-numeric: tabular-nums;
}

.item-actions {
  display: flex;
  gap: 6px;
  opacity: 0;
  transition: opacity 0.2s;
  justify-content: center;
}

.action-btn {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  border: none;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
  font-size: 12px;
}

.play-btn {
  background: var(--color-primary, #60a5fa);
  color: #fff;
}

.play-btn:hover {
  transform: scale(1.15);
  filter: brightness(1.1);
}

.delete-btn {
  background: transparent;
  border: 1px solid var(--color-border);
  color: var(--color-text-muted);
  font-size: 11px;
}

.delete-btn:hover {
  background: rgba(239, 68, 68, 0.1);
  border-color: #ef4444;
  color: #ef4444;
  transform: scale(1.15);
}

/* ---- 空状态 ---- */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 80px 0;
  gap: 12px;
}

.empty-icon {
  font-size: 64px;
  opacity: 0.5;
  animation: float 3s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.empty-text {
  font-size: 18px;
  font-weight: 500;
  color: var(--text-h);
  margin: 0;
}

.empty-hint {
  font-size: 14px;
  color: var(--color-text-muted);
  margin: 0 0 8px;
}

/* ---- Loading ---- */
.loading-state {
  display: flex;
  flex-direction: column;
  padding: var(--space-xl) 0;
  gap: 8px;
}

.skeleton {
  background: linear-gradient(90deg, var(--color-surface) 25%, var(--color-border) 50%, var(--color-surface) 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s ease-in-out infinite;
}

@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

/* ---- 列表过渡动画 ---- */
.list-enter-active,
.list-leave-active {
  transition: all 0.35s ease;
}

.list-enter-from {
  opacity: 0;
  transform: translateX(-20px);
}

.list-leave-to {
  opacity: 0;
  transform: translateX(20px);
}

.list-move {
  transition: transform 0.35s ease;
}

/* ---- 确认弹窗 ---- */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
}

.modal-content {
  background: var(--bg, #fff);
  border-radius: var(--radius-lg);
  padding: 32px;
  width: 400px;
  max-width: 90vw;
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
  border: 1px solid var(--color-border);
}

.modal-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 12px;
  color: var(--text-h);
}

.modal-desc {
  font-size: 14px;
  color: var(--color-text-secondary);
  margin: 0 0 24px;
  line-height: 1.6;
}

.modal-btns {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
}

/* 弹窗过渡 */
.modal-enter-active,
.modal-leave-active {
  transition: opacity 0.25s ease;
}

.modal-enter-active .modal-content,
.modal-leave-active .modal-content {
  transition: transform 0.25s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-from .modal-content {
  transform: scale(0.9) translateY(20px);
}

.modal-leave-to .modal-content {
  transform: scale(0.95) translateY(10px);
}
</style>
