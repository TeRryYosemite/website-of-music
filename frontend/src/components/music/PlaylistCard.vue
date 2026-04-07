<template>
  <div class="playlist-card">
    <div class="cover-wrap" @click="goToPlaylist">
      <img
        class="cover"
        :src="playlist.picUrl || playlist.coverImgUrl || playlist.cover_url || '/img/cd_tou.png'"
        :alt="playlist.name"
        loading="lazy"
        @error="handleImageError"
      />
      <div class="cover-overlay">
        <span class="play-count" v-if="playlist.playCount">
          ▶ {{ formatCount(playlist.playCount) }}
        </span>
        <span class="song-count" v-else-if="playlist.song_count !== undefined">
          {{ playlist.song_count }} 首
        </span>
      </div>
      <button class="play-btn-overlay" @click.stop="handlePlay">▶</button>
    </div>
    <div class="card-footer">
      <p class="card-name" @click="goToPlaylist">{{ playlist.name }}</p>
      <button 
        v-if="editable" 
        class="edit-btn" 
        @click.stop="$emit('edit', playlist)"
        title="编辑歌单"
      >
        ⚙️
      </button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  playlist: { type: Object, required: true },
  editable: { type: Boolean, default: false },
})

const emit = defineEmits(['edit'])
const router = useRouter()

function formatCount(n) {
  if (n >= 100000000) return (n / 100000000).toFixed(1) + '亿'
  if (n >= 10000) return (n / 10000).toFixed(0) + '万'
  return n
}

function goToPlaylist() {
  // 如果是用户自己的歌单，跳转到自定义歌单详情页
  if (props.editable) {
    router.push({
      name: 'my-playlist',
      params: { 
        id: props.playlist.id,
        playlist: props.playlist // 通过 params 传递歌单信息
      }
    })
  } else {
    router.push({
      name: 'playlist',
      params: { id: props.playlist.id }
    })
  }
}

function handlePlay() {
  // TODO: 后续添加一键播放整个歌单功能
}

function handleImageError(event) {
  // 图片加载失败时使用默认图片
  event.target.src = '/img/cd_tou.png'
}
</script>

<style scoped>
.playlist-card {
  cursor: pointer;
  display: flex;
  flex-direction: column;
  gap: var(--space-sm);
}

.cover-wrap {
  position: relative;
  border-radius: var(--radius-md);
  overflow: hidden;
  aspect-ratio: 1;
  background: var(--color-surface);
}

.cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.playlist-card:hover .cover {
  transform: scale(1.04);
}

.cover-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  padding: 8px 10px;
  background: linear-gradient(to bottom, rgba(0,0,0,0.35), transparent);
  display: flex;
  justify-content: flex-end;
}

.play-count,
.song-count {
  font-size: 11px;
  color: rgba(255,255,255,0.9);
  font-weight: 500;
}

.play-btn-overlay {
  position: absolute;
  bottom: 10px;
  right: 10px;
  width: 36px;
  height: 36px;
  background: var(--color-primary);
  color: #fff;
  border-radius: 50%;
  font-size: 14px;
  opacity: 0;
  transform: translateY(6px);
  transition: all var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
}

.playlist-card:hover .play-btn-overlay {
  opacity: 1;
  transform: translateY(0);
}

.card-footer {
  display: flex;
  align-items: flex-start;
  gap: 8px;
}

.card-name {
  flex: 1;
  font-size: 13px;
  color: var(--color-text-secondary);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  line-height: 1.4;
  cursor: pointer;
}

.card-name:hover {
  color: var(--color-text);
}

.edit-btn {
  flex-shrink: 0;
  width: 24px;
  height: 24px;
  background: transparent;
  border: 1px solid var(--color-border);
  border-radius: 50%;
  font-size: 12px;
  opacity: 0;
  transition: all var(--transition);
  display: flex;
  align-items: center;
  justify-content: center;
}

.playlist-card:hover .edit-btn {
  opacity: 1;
}

.edit-btn:hover {
  background: var(--color-surface);
  border-color: var(--color-primary);
  transform: scale(1.1);
}
</style>
