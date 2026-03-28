<template>
  <div class="artist-view" v-if="artist">
    <!-- 歌手头部 -->
    <div class="artist-hero" :style="heroStyle">
      <div class="artist-hero-content">
        <img class="artist-avatar" :src="artist.picUrl" :alt="artist.name" />
        <div>
          <h1 class="artist-name">{{ artist.name }}</h1>
          <p class="artist-alias" v-if="artist.alias?.length">{{ artist.alias.join(' / ') }}</p>
          <p class="artist-fans">{{ formatCount(artist.fansCount) }} 粉丝</p>
        </div>
      </div>
    </div>

    <!-- 热门歌曲 -->
    <section class="section">
      <h2 class="section-title" style="margin-bottom:16px">热门歌曲</h2>
      <SongItem v-for="(song, idx) in hotSongs" :key="song.id" :song="song" :index="idx + 1" />
    </section>
  </div>

  <div v-else>
    <div class="skeleton" style="height:280px;border-radius:16px;margin-bottom:24px" />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getArtistDetail } from '../api/music'
import SongItem from '../components/music/SongItem.vue'

const route = useRoute()
const artist = ref(null)
const hotSongs = ref([])

onMounted(async () => {
  const { data } = await getArtistDetail(route.params.id)
  artist.value = data?.artist || null
  hotSongs.value = data?.hotSongs || []
})

const heroStyle = computed(() => ({
  backgroundImage: artist.value?.picUrl
    ? `linear-gradient(to bottom, rgba(250, 249, 246, 0.2) 0%, var(--color-bg) 100%), url(${artist.value.picUrl})`
    : '',
  backgroundSize: 'cover',
  backgroundPosition: 'center top',
}))

function formatCount(n) {
  if (!n) return '0'
  if (n >= 100000000) return (n / 100000000).toFixed(1) + '亿'
  if (n >= 10000) return (n / 10000).toFixed(0) + '万'
  return n
}
</script>

<style scoped>
.artist-view {
  display: flex;
  flex-direction: column;
  gap: var(--space-xl);
}

.artist-hero {
  height: 280px;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: flex-end;
  padding: var(--space-xl);
  overflow: hidden;
  position: relative;
}

.artist-hero-content {
  display: flex;
  align-items: center;
  gap: var(--space-xl);
  position: relative;
  z-index: 1;
}

.artist-avatar {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid var(--color-primary);
  box-shadow: var(--shadow-glow);
}

.artist-name {
  font-size: 36px;
  font-weight: 800;
}

.artist-alias {
  font-size: 14px;
  color: var(--color-text-secondary);
  margin-top: 4px;
}

.artist-fans {
  font-size: 13px;
  color: var(--color-text-muted);
  margin-top: 8px;
}

.section {
  display: flex;
  flex-direction: column;
}
</style>
