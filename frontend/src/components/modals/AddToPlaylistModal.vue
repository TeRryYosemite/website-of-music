<template>
  <Teleport to="body">
    <div class="modal-overlay" v-if="modelValue" @click="handleClose">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>添加到歌单</h3>
          <button class="close-btn" @click="handleClose">✕</button>
        </div>
        <div class="modal-body">
          <div class="song-preview">
            <img :src="song?.cover_url || song?.al?.picUrl || '/img/cd_tou.png'" :alt="song?.name" />
            <div class="song-info">
              <p class="song-name">{{ song?.name || song?.song_name }}</p>
              <p class="song-artist">{{ getSongArtist(song) }}</p>
            </div>
          </div>

          <div class="create-new-section">
            <button class="btn btn-primary btn-block" @click="showCreate = true">
              + 创建新歌单
            </button>
          </div>

          <div class="playlist-list">
            <p class="list-title">我的歌单</p>
            <div v-if="loading" class="loading-state">加载中...</div>
            <div v-else-if="!playlists.length" class="empty-state">
              还没有歌单，先创建一个吧
            </div>
            <div v-else class="playlist-items">
              <div
                v-for="playlist in playlists"
                :key="playlist.id"
                class="playlist-item"
                :class="{ disabled: isInPlaylist(playlist.id) }"
                @click="handleAddToPlaylist(playlist)"
              >
                <img :src="playlist.cover_url || '/img/cd_tou.png'" :alt="playlist.name" />
                <div class="playlist-info">
                  <p class="playlist-name">{{ playlist.name }}</p>
                  <p class="playlist-count">{{ playlist.song_count || 0 }} 首</p>
                </div>
                <span v-if="isInPlaylist(playlist.id)" class="check-icon">✓</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 嵌套的创建歌单模态框 -->
    <CreatePlaylistModal v-model="showCreate" @created="handlePlaylistCreated" />
  </Teleport>
</template>

<script setup>
import { ref, watch } from 'vue'
import { getUserPlaylists, addSongToPlaylist, getPlaylistSongs } from '../../api/user'
import CreatePlaylistModal from './CreatePlaylistModal.vue'

const props = defineProps({
  modelValue: { type: Boolean, default: false },
  song: { type: Object, default: null },
})

const emit = defineEmits(['update:modelValue', 'added'])

const playlists = ref([])
const loading = ref(false)
const showCreate = ref(false)
const playlistSongs = ref({}) // 存储每个歌单的歌曲ID列表

watch(() => props.modelValue, async (val) => {
  if (val) {
    await loadPlaylists()
  }
})

async function loadPlaylists() {
  loading.value = true
  try {
    const { data } = await getUserPlaylists()
    playlists.value = data?.results || data || []
    
    // 加载每个歌单的歌曲列表以检查是否已存在
    for (const playlist of playlists.value) {
      try {
        const { data: songs } = await getPlaylistSongs(playlist.id)
        playlistSongs.value[playlist.id] = (songs?.results || songs || []).map(s => s.song_id)
      } catch (error) {
        playlistSongs.value[playlist.id] = []
      }
    }
  } catch (error) {
    console.error('加载歌单失败:', error)
  } finally {
    loading.value = false
  }
}

function isInPlaylist(playlistId) {
  const songId = props.song?.id || props.song?.song_id
  return playlistSongs.value[playlistId]?.includes(songId)
}

async function handleAddToPlaylist(playlist) {
  if (isInPlaylist(playlist.id)) {
    alert('该歌曲已在此歌单中')
    return
  }

  try {
    await addSongToPlaylist(playlist.id, {
      song_id: props.song.id || props.song.song_id,
      song_name: props.song.name || props.song.song_name,
      artist: getSongArtist(props.song),
      album: (props.song.al || props.song.album)?.name || '',
      duration: props.song.dt || props.song.duration || 0,
      cover_url: props.song.cover_url || (props.song.al || props.song.album)?.picUrl || '',
    })
    
    // 更新本地缓存
    if (!playlistSongs.value[playlist.id]) {
      playlistSongs.value[playlist.id] = []
    }
    playlistSongs.value[playlist.id].push(props.song.id || props.song.song_id)
    
    emit('added', playlist)
    alert(`已添加到歌单「${playlist.name}」`)
  } catch (error) {
    console.error('添加失败:', error)
    alert('添加失败，请重试')
  }
}

function handlePlaylistCreated(playlist) {
  playlists.value.unshift(playlist)
  playlistSongs.value[playlist.id] = []
}

function getSongArtist(song) {
  if (song?.artist) return song.artist
  if (song?.ar) return song.ar.map(a => a.name).join(' / ')
  if (song?.artists) return song.artists.map(a => a.name).join(' / ')
  return '未知艺术家'
}

function handleClose() {
  emit('update:modelValue', false)
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.45);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-content {
  background: #f0faf4;
  border-radius: 16px;
  width: 90%;
  max-width: 480px;
  max-height: 80vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 60px rgba(52, 168, 83, 0.15), 0 4px 16px rgba(0,0,0,0.1);
  border: 1px solid #c6e9d0;
  animation: slideUp 0.3s ease;
}

@keyframes slideUp {
  from { 
    opacity: 0;
    transform: translateY(20px);
  }
  to { 
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-lg);
  border-bottom: 1px solid #c6e9d0;
  background: #e6f7ec;
  border-radius: 16px 16px 0 0;
  flex-shrink: 0;
}

.modal-header h3 {
  font-size: 18px;
  font-weight: 600;
  color: #2d7a4f;
}

.close-btn {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  border: none;
  background: #c6e9d0;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  line-height: 1;
  font-size: 16px;
  color: #2d7a4f;
  cursor: pointer;
  transition: all 0.2s ease;
}

.close-btn:hover {
  background: #34a853;
  color: white;
  transform: rotate(90deg);
}

.modal-body {
  padding: var(--space-lg);
  overflow-y: auto;
  flex: 1;
}

.song-preview {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: var(--color-surface);
  border-radius: var(--radius-md);
  margin-bottom: var(--space-lg);
}

.song-preview img {
  width: 50px;
  height: 50px;
  border-radius: var(--radius-sm);
  object-fit: cover;
}

.song-preview .song-info {
  flex: 1;
  min-width: 0;
}

.song-preview .song-name {
  font-size: 14px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.song-preview .song-artist {
  font-size: 12px;
  color: var(--color-text-secondary);
  margin-top: 2px;
}

.create-new-section {
  margin-bottom: var(--space-lg);
}

.btn-block {
  width: 100%;
}

.list-title {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 12px;
  color: var(--color-text);
}

.loading-state,
.empty-state {
  text-align: center;
  padding: var(--space-xl) 0;
  color: var(--color-text-muted);
  font-size: 14px;
}

.playlist-items {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.playlist-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all var(--transition);
  border: 1px solid var(--color-border);
}

.playlist-item:hover:not(.disabled) {
  background: var(--color-surface);
  border-color: var(--color-primary);
}

.playlist-item.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.playlist-item img {
  width: 45px;
  height: 45px;
  border-radius: var(--radius-sm);
  object-fit: cover;
}

.playlist-info {
  flex: 1;
  min-width: 0;
}

.playlist-name {
  font-size: 14px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.playlist-count {
  font-size: 12px;
  color: var(--color-text-secondary);
  margin-top: 2px;
}

.check-icon {
  color: var(--color-primary);
  font-size: 18px;
  font-weight: bold;
}
</style>
