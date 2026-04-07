<template>
  <div class="song-item" @dblclick="handlePlay">
    <span class="song-index">{{ index }}</span>
    <img class="song-cover" :src="(song.al || song.album)?.picUrl || '/img/cd_tou.png'" :alt="song.name" loading="lazy" />
    <div class="song-info">
      <p class="song-name">{{ song.name }}</p>
      <p class="song-artist">{{ (song.ar || song.artists)?.map(a => a.name).join(' / ') }}</p>
    </div>
    <p class="song-album">{{ (song.al || song.album)?.name }}</p>
    <span class="song-duration">{{ formatTime(song.dt || song.duration) }}</span>
    <div class="song-actions">
      <button 
        class="song-like-btn" 
        :class="{ liked: liked }" 
        @click.stop="handleToggleLike" 
        :title="liked ? '从我喜欢的音乐中移除' : '添加到我喜欢的音乐'"
      >
        {{ liked ? '❤️' : '🤍' }}
      </button>
      <button 
        class="song-add-btn" 
        @click.stop="handleAddToPlaylist" 
        title="添加到歌单"
      >
        +
      </button>
      <button v-if="showRemoveBtn" class="song-remove-btn" @click.stop="$emit('remove-from-playlist', song.id)" title="从歌单移除">
        ✕
      </button>
      <button class="song-play-btn" @click.stop="handlePlay" title="播放">▶</button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { usePlayerStore } from '../../store/player'
import { useLike } from '../../composables/useLike'
import { usePlaylist } from '../../composables/usePlaylist'

const props = defineProps({
  song: { type: Object, required: true },
  index: { type: Number, default: 0 },
  showRemoveBtn: { type: Boolean, default: false },
})

defineEmits(['remove-from-playlist'])

const player = usePlayerStore()
const { isLiked, toggleLike } = useLike()
const { openAddToPlaylist } = usePlaylist()

const liked = computed(() => isLiked(props.song.id))

function handlePlay() {
  player.playSong({
    id: props.song.id,
    name: props.song.name,
    artist: (props.song.ar || props.song.artists)?.map((a) => a.name).join(' / '),
    album: (props.song.al || props.song.album)?.name || '',
    cover_url: (props.song.al || props.song.album)?.picUrl || '/img/cd_tou.png',
    duration: props.song.dt || props.song.duration,
  })
}

async function handleToggleLike() {
  await toggleLike({
    id: props.song.id,
    name: props.song.name,
    ar: props.song.ar || props.song.artists,
    al: props.song.al || props.song.album,
    dt: props.song.dt || props.song.duration,
  })
}

function handleAddToPlaylist() {
  openAddToPlaylist({
    id: props.song.id,
    name: props.song.name,
    ar: props.song.ar || props.song.artists,
    al: props.song.al || props.song.album,
    dt: props.song.dt || props.song.duration,
    cover_url: (props.song.al || props.song.album)?.picUrl,
  })
}

function formatTime(ms) {
  if (!ms) return '--:--'
  const sec = Math.floor(ms / 1000)
  const m = Math.floor(sec / 60)
  const s = (sec % 60).toString().padStart(2, '0')
  return `${m}:${s}`
}
</script>

<style scoped>
.song-item {
  display: flex;
  align-items: center;
  gap: var(--space-md);
  padding: 10px var(--space-md);
  border-radius: var(--radius-sm);
  transition: background var(--transition);
  cursor: pointer;
}

.song-item:hover {
  background: var(--color-surface);
}

.song-item:hover .song-actions {
  opacity: 1;
}

.song-item:hover .song-index {
  opacity: 0;
}

.song-index {
  width: 24px;
  text-align: center;
  font-size: 13px;
  color: var(--color-text-muted);
  flex-shrink: 0;
  transition: opacity var(--transition);
}

.song-cover {
  width: 40px;
  height: 40px;
  border-radius: var(--radius-sm);
  object-fit: cover;
  flex-shrink: 0;
}

.song-info {
  flex: 1;
  min-width: 0;
}

.song-name {
  font-size: 14px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.song-artist {
  font-size: 12px;
  color: var(--color-text-secondary);
  margin-top: 2px;
}

.song-album {
  flex: 0 0 160px;
  font-size: 13px;
  color: var(--color-text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.song-duration {
  font-size: 13px;
  color: var(--color-text-muted);
  flex-shrink: 0;
  width: 40px;
  text-align: right;
}

.song-actions {
  display: flex;
  gap: 8px;
  opacity: 0;
  transition: opacity var(--transition);
}

.song-like-btn {
  width: 28px;
  height: 28px;
  background: transparent;
  border: 1px solid var(--color-border);
  border-radius: 50%;
  font-size: 14px;
  transition: all var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.song-like-btn.liked {
  background: rgba(236, 65, 65, 0.1);
  border-color: #ec4141;
  opacity: 1 !important;
}

.song-like-btn:hover {
  transform: scale(1.1);
}

.song-add-btn {
  width: 28px;
  height: 28px;
  background: transparent;
  border: 1px solid var(--color-border);
  border-radius: 50%;
  font-size: 18px;
  font-weight: bold;
  color: var(--color-text-secondary);
  transition: all var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  line-height: 1;
}

.song-add-btn:hover {
  background: var(--color-primary);
  color: #fff;
  border-color: var(--color-primary);
  transform: scale(1.1);
}

.song-play-btn {
  width: 28px;
  height: 28px;
  background: var(--color-primary);
  color: #fff;
  border-radius: 50%;
  font-size: 12px;
  transition: all var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.song-play-btn:hover {
  transform: scale(1.1);
}

.song-remove-btn {
  width: 28px;
  height: 28px;
  background: transparent;
  color: var(--color-text-secondary);
  border: 1px solid var(--color-border);
  border-radius: 50%;
  font-size: 14px;
  transition: all var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.song-remove-btn:hover {
  background: #dc3545;
  color: #fff;
  border-color: #dc3545;
  transform: scale(1.1);
}
</style>
