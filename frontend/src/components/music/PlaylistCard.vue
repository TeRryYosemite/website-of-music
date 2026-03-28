<template>
  <div class="playlist-card" @click="$router.push(`/playlist/${playlist.id}`)">
    <div class="cover-wrap">
      <img
        class="cover"
        :src="playlist.picUrl || playlist.coverImgUrl"
        :alt="playlist.name"
        loading="lazy"
      />
      <div class="cover-overlay">
        <span class="play-count" v-if="playlist.playCount">
          ▶ {{ formatCount(playlist.playCount) }}
        </span>
      </div>
      <button class="play-btn-overlay" @click.stop="handlePlay">▶</button>
    </div>
    <p class="card-name">{{ playlist.name }}</p>
  </div>
</template>

<script setup>
const props = defineProps({
  playlist: { type: Object, required: true },
})

function formatCount(n) {
  if (n >= 100000000) return (n / 100000000).toFixed(1) + '亿'
  if (n >= 10000) return (n / 10000).toFixed(0) + '万'
  return n
}

function handlePlay() {
  // TODO: 后续添加一键播放整个歌单功能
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

.play-count {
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

.card-name {
  font-size: 13px;
  color: var(--color-text-secondary);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  line-height: 1.4;
}
</style>
