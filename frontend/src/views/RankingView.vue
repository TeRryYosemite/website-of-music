<template>
  <div class="ranking-view fade-in">
    <!-- 顶部标题 -->
    <header class="ranking-header">
      <h1 class="page-title">排行榜</h1>
      <p class="subtitle">探索最受欢迎的音乐与最新趋势</p>
    </header>

    <div class="ranking-layout" v-if="toplists.length">
      <!-- 左侧：榜单导航 -->
      <aside class="sidebar-nav">
        <!-- 官方榜区 -->
        <h3 class="nav-group-title">官方榜</h3>
        <ul class="nav-list">
          <li
            v-for="item in officialLists"
            :key="item.id"
            class="nav-item"
            :class="{ active: activeId === item.id }"
            @click="selectToplist(item)"
          >
            <div class="img-wrap">
              <img :src="item.coverImgUrl" :alt="item.name" loading="lazy" />
              <div class="img-mask"></div>
            </div>
            <div class="nav-info">
              <span class="nav-name">{{ item.name }}</span>
              <span class="nav-update">{{ item.updateFrequency }}</span>
            </div>
          </li>
        </ul>

        <!-- 全球榜区 -->
        <h3 class="nav-group-title" style="margin-top: 30px;">全球榜</h3>
        <ul class="nav-list global-list">
          <li
            v-for="item in globalLists"
            :key="item.id"
            class="nav-item global-item"
            :class="{ active: activeId === item.id }"
            @click="selectToplist(item)"
          >
            <span class="nav-name">{{ item.name }}</span>
          </li>
        </ul>
      </aside>

      <!-- 右侧：榜单详情与歌曲列表 -->
      <main class="ranking-main" v-if="activeItem">
        <!-- 头图区 -->
        <div class="hero-board">
          <div class="hero-bg" :style="{ backgroundImage: `url(${activeItem.coverImgUrl})` }"></div>
          <div class="hero-glass">
            <img :src="activeItem.coverImgUrl" class="hero-cover" crossorigin="anonymous" />
            <div class="hero-text">
              <h2>{{ activeItem.name }}</h2>
              <div class="hero-meta">
                <span>更新时间：{{ activeItem.updateFrequency }}</span>
                <span v-if="activeItem.trackUpdateTime"> · {{ new Date(activeItem.trackUpdateTime).toLocaleDateString() }}</span>
              </div>
              <p class="hero-desc">{{ activeItem.description || '发现流行趋势，聆听热门好歌。' }}</p>
              <button class="btn btn-primary play-all-btn" @click="playAll">
                <svg viewBox="0 0 24 24" fill="currentColor" width="20" height="20" style="margin-right: 6px;"><path d="M8 5v14l11-7z"/></svg>
                播放全部
              </button>
            </div>
          </div>
        </div>

        <div v-if="loadingSongs" class="loading-state">
          <div class="loader-spinner"></div>
          <p>正在加载...</p>
        </div>

        <div v-else-if="songs.length" class="songs-container fade-in">
          <!-- 前三名卡片 -->
          <div class="top-three-podium">
            <div 
              v-for="(song, idx) in topThreeSongs" 
              :key="song.id" 
              class="podium-card"
              :class="'rank-' + (idx + 1)"
              @click="playSong(song)"
            >
              <div class="podium-rank">{{ idx + 1 }}</div>
              <div class="podium-cover-wrap">
                <img :src="song.al?.picUrl || '/img/cd_tou.png'" loading="lazy" />
                <div class="podium-play"><svg viewBox="0 0 24 24" fill="currentColor" width="28" height="28"><path d="M8 5v14l11-7z"/></svg></div>
              </div>
              <div class="podium-info">
                <div class="p-name" :title="song.name">{{ song.name }}</div>
                <div class="p-artist" :title="(song.ar || song.artists)?.map(a => a.name).join(' / ')">{{ (song.ar || song.artists)?.map(a => a.name).join(' / ') }}</div>
              </div>
            </div>
          </div>

          <div class="list-divider">
            <span>歌曲列表</span>
            <div class="line"></div>
          </div>

          <!-- 常规列表 -->
          <div class="rest-songs">
            <SongItem v-for="(song, idx) in restSongs" :key="song.id" :song="song" :index="idx + 4" />
          </div>
        </div>
      </main>
    </div>

    <!-- 加载骨架屏 -->
    <div v-else class="skeleton-layout">
      <div class="sk-left skeleton"></div>
      <div class="sk-right skeleton"></div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getToplist, getPlaylistDetail } from '../api/music'
import SongItem from '../components/music/SongItem.vue'
import { usePlayerStore } from '../store/player'

const toplists = ref([])
const activeId = ref(null)
const activeItem = ref(null)
const songs = ref([])
const loadingSongs = ref(false)
const player = usePlayerStore()

// 区分官方和全球榜
const officialLists = computed(() => toplists.value.slice(0, 4))
const globalLists = computed(() => toplists.value.slice(4))

// 区分前三名和剩下的
const topThreeSongs = computed(() => songs.value.slice(0, 3))
const restSongs = computed(() => songs.value.slice(3))

onMounted(async () => {
  const { data } = await getToplist()
  toplists.value = data?.list || []
  if (toplists.value.length) {
    selectToplist(toplists.value[0])
  }
})

async function selectToplist(item) {
  if (activeId.value === item.id) return
  activeId.value = item.id
  activeItem.value = item
  loadingSongs.value = true
  songs.value = [] // clear previous
  try {
    const { data } = await getPlaylistDetail(item.id)
    songs.value = data?.playlist?.tracks || []
    if (data?.playlist?.description) {
      activeItem.value.description = data.playlist.description
    }
  } finally {
    loadingSongs.value = false
  }
}

function playSong(song) {
  // 点击前三甲单曲时，也将整个榜单加入队列，从该曲开始播放
  const idx = songs.value.findIndex(s => s.id === song.id)
  if (idx >= 0) {
    player.playList(songs.value, idx)
  } else {
    player.playSong({
      id: song.id,
      song_name: song.name,
      artist: (song.ar || song.artists)?.map((a) => a.name).join(' / '),
      cover_url: (song.al || song.album)?.picUrl || '/img/cd_tou.png',
      duration: song.dt || song.duration,
    })
  }
}

function playAll() {
  if (songs.value.length) {
    player.playList(songs.value)
  }
}
</script>

<style scoped>
.fade-in {
  animation: fadeIn 0.6s ease backwards;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.ranking-view {
  display: flex;
  flex-direction: column;
  max-width: 1200px;
  margin: 0 auto;
  padding: 30px;
}

/* --- 头部标题 --- */
.ranking-header {
  margin-bottom: 40px;
}
.page-title {
  font-size: 36px;
  font-weight: 800;
  color: var(--color-text-primary);
  margin-bottom: 8px;
  letter-spacing: -0.5px;
}
.subtitle {
  font-size: 15px;
  color: var(--color-text-muted);
}

/* --- 布局 --- */
.ranking-layout {
  display: flex;
  gap: 40px;
  align-items: flex-start;
}

/* --- 左侧目录栏 --- */
.sidebar-nav {
  width: 260px;
  flex-shrink: 0;
  position: sticky;
  top: 20px;
  max-height: calc(100vh - 120px);
  overflow-y: auto;
  padding-right: 16px;
}

.sidebar-nav::-webkit-scrollbar { width: 4px; }
.sidebar-nav::-webkit-scrollbar-thumb { background: var(--color-border); border-radius: 4px; }

.nav-group-title {
  font-size: 14px;
  font-weight: 700;
  color: var(--color-text-muted);
  margin-bottom: 16px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.nav-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  padding: 10px;
  border-radius: var(--radius-md);
  transition: all 0.2s ease;
}
.nav-item:hover {
  background: var(--color-surface);
}
.nav-item.active {
  background: var(--color-surface-2);
}

.img-wrap {
  width: 48px;
  height: 48px;
  position: relative;
  border-radius: var(--radius-sm);
  overflow: hidden;
  flex-shrink: 0;
}
.img-wrap img { width: 100%; height: 100%; object-fit: cover; }
.img-mask {
  position: absolute; inset: 0; background: rgba(0,0,0,0.05);
}

.nav-info { display: flex; flex-direction: column; flex: 1; min-width: 0; }
.nav-name { 
  font-size: 14px; 
  font-weight: 600; 
  color: var(--color-text-primary); 
  white-space: nowrap; 
  overflow: hidden; 
  text-overflow: ellipsis;
}
.nav-update { font-size: 12px; color: var(--color-text-muted); margin-top: 4px; }

/* 全球榜简约列表 */
.global-list { gap: 4px; }
.global-item { padding: 12px 16px; }

/* --- 右侧内容区 --- */
.ranking-main {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 40px;
}

/* 画廊头图 */
.hero-board {
  position: relative;
  border-radius: var(--radius-lg);
  overflow: hidden;
  background: var(--color-surface);
  box-shadow: var(--shadow-sm);
}
.hero-bg {
  position: absolute; inset: -20px; background-size: cover; background-position: center;
  filter: blur(40px) brightness(0.8); opacity: 0.4; z-index: 1;
}
.hero-glass {
  position: relative; z-index: 2; display: flex; padding: 40px;
  background: linear-gradient(to right, var(--color-surface), transparent);
  gap: 30px; align-items: flex-end;
}
.hero-cover {
  width: 220px; height: 220px; border-radius: var(--radius-md); box-shadow: var(--shadow-md);
  object-fit: cover;
}
.hero-text { flex: 1; display: flex; flex-direction: column; justify-content: flex-end; height: 220px; }
.hero-text h2 { font-size: 48px; font-weight: 800; color: var(--color-text-primary); margin-bottom: 12px; line-height: 1.1; letter-spacing: -1px; }
.hero-meta { font-size: 14px; font-weight: 500; color: var(--color-text-secondary); margin-bottom: 16px; }
.hero-desc { font-size: 14px; color: var(--color-text-muted); margin-bottom: 24px; display: -webkit-box; -webkit-line-clamp: 2; line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; max-width: 600px; }
.play-all-btn { 
  align-self: flex-start;
  padding: 12px 32px; 
  font-size: 15px; 
  font-weight: 700;
  border-radius: var(--radius-full);
}

/* 加载状态 */
.loading-state {
  display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 100px 0; color: var(--color-text-muted);
}
.loader-spinner {
  width: 32px; height: 32px; border: 3px solid var(--color-border); border-top-color: var(--color-primary); border-radius: 50%;
  margin-bottom: 16px; animation: spin 0.8s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

/* --- 前三名优胜卡片 --- */
.top-three-podium {
  display: flex;
  gap: 20px;
  margin-bottom: 40px;
}
.podium-card {
  flex: 1;
  background: var(--color-surface);
  border-radius: var(--radius-md);
  padding: 24px 20px;
  text-align: center;
  position: relative;
  cursor: pointer;
  box-shadow: var(--shadow-sm);
  transition: all 0.3s ease;
  min-width: 0;
  border: 1px solid transparent;
}
.podium-card:hover { transform: translateY(-4px); box-shadow: var(--shadow-md); border-color: var(--color-border); }

.rank-1 .podium-rank { color: #f59e0b; font-size: 32px; }
.rank-2 .podium-rank { color: #9ca3af; }
.rank-3 .podium-rank { color: #b45309; }

.podium-rank {
  font-size: 24px; font-weight: 900; color: var(--color-border); margin-bottom: 16px;
}
.podium-cover-wrap {
  width: 120px; height: 120px; margin: 0 auto 20px; border-radius: var(--radius-sm); position: relative; overflow: hidden;
  box-shadow: var(--shadow-sm);
}
.podium-cover-wrap img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.3s; }
.podium-play {
  position: absolute; inset: 0; background: rgba(0,0,0,0.3); display: flex; align-items: center; justify-content: center;
  color: #fff; opacity: 0; transition: opacity 0.2s; backdrop-filter: blur(2px); -webkit-backdrop-filter: blur(2px);
}
.podium-card:hover .podium-cover-wrap img { transform: scale(1.05); }
.podium-card:hover .podium-play { opacity: 1; }

.p-name { font-size: 16px; font-weight: 700; color: var(--color-text-primary); margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;}
.p-artist { font-size: 13px; color: var(--color-text-secondary); white-space: nowrap; overflow: hidden; text-overflow: ellipsis;}

/* 分界线 */
.list-divider { display: flex; align-items: center; gap: 20px; margin-bottom: 24px; color: var(--color-text-muted); font-size: 14px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; }
.list-divider .line { flex: 1; height: 1px; background: var(--color-border); }

/* --- 骨架屏 --- */
.skeleton-layout { display: flex; gap: 40px; margin-top: 20px; }
.sk-left { width: 260px; height: 80vh; border-radius: var(--radius-md); }
.sk-right { flex: 1; height: 80vh; border-radius: var(--radius-lg); }
</style>
