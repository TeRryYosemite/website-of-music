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
    <button class="song-play-btn" @click.stop="handlePlay" title="播放">▶</button>
  </div>
</template>

<script setup>
import { usePlayerStore } from '../../store/player'

const props = defineProps({
  song: { type: Object, required: true },
  index: { type: Number, default: 0 },
})

const player = usePlayerStore()

function handlePlay() {
  player.playSong({
    id: props.song.id,
    song_name: props.song.name,
    artist: (props.song.ar || props.song.artists)?.map((a) => a.name).join(' / '),
    cover_url: (props.song.al || props.song.album)?.picUrl || '/img/cd_tou.png',
    duration: props.song.dt || props.song.duration,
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

.song-item:hover .song-play-btn {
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

.song-play-btn {
  width: 28px;
  height: 28px;
  background: var(--color-primary);
  color: #fff;
  border-radius: 50%;
  font-size: 12px;
  opacity: 0;
  transition: opacity var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
</style>
