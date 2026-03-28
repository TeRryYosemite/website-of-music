<template>
  <div class="playlist-view" v-if="playlist">
    <!-- 歌单头部 -->
    <div class="playlist-hero">
      <img class="hero-cover" :src="playlist.coverImgUrl" :alt="playlist.name" />
      <div class="hero-info">
        <span class="hero-tag">歌单</span>
        <h1 class="hero-title">{{ playlist.name }}</h1>
        <p class="hero-sub">
          <img class="creator-avatar" :src="playlist.creator?.avatarUrl" />
          <span>{{ playlist.creator?.nickname }}</span>
          <span class="hero-dot">·</span>
          <span>{{ playlist.trackCount }} 首歌曲</span>
        </p>
        <p class="hero-desc" v-if="playlist.description">{{ playlist.description }}</p>
        <div class="hero-btns">
          <button class="btn btn-primary" @click="playAll">▶ 播放全部</button>
        </div>
      </div>
    </div>

    <!-- 歌曲列表 -->
    <div class="song-list-section">
      <div v-if="loading">
        <div v-for="i in 10" :key="i" class="skeleton" style="height:60px;margin-bottom:8px;border-radius:8px" />
      </div>
      <div v-else>
        <SongItem
          v-for="(song, idx) in songs"
          :key="song.id"
          :song="song"
          :index="idx + 1"
        />
      </div>
    </div>
  </div>

  <!-- 加载中 -->
  <div v-else class="loading-state">
    <div class="skeleton" style="height:240px;border-radius:16px" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getPlaylistDetail } from '../api/music'
import SongItem from '../components/music/SongItem.vue'
import { usePlayerStore } from '../store/player'

const route = useRoute()
const player = usePlayerStore()

const playlist = ref(null)
const songs = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await getPlaylistDetail(route.params.id)
    playlist.value = data?.playlist || null
    songs.value = data?.playlist?.tracks || []
  } finally {
    loading.value = false
  }
})

function playAll() {
  if (songs.value.length) {
    player.playSong({
      id: songs.value[0].id,
      song_name: songs.value[0].name,
      artist: songs.value[0].ar?.map((a) => a.name).join(' / '),
      cover_url: songs.value[0].al?.picUrl,
    })
  }
}
</script>

<style scoped>
.playlist-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.playlist-hero {
  display: flex;
  gap: var(--space-xl);
  align-items: flex-start;
  padding: var(--space-xl);
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
}

.hero-cover {
  width: 200px;
  height: 200px;
  border-radius: var(--radius-lg);
  object-fit: cover;
  box-shadow: var(--shadow-md);
  flex-shrink: 0;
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
  color: var(--color-primary-light);
  text-transform: uppercase;
  letter-spacing: 0.1em;
}

.hero-title {
  font-size: 28px;
  font-weight: 700;
  line-height: 1.3;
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
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
