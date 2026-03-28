<template>
  <div class="ranking-view fade-in">
    <!-- 顶部文艺标题 -->
    <header class="ranking-header">
      <h1 class="serif-text page-title">风云雅鉴</h1>
      <p class="subtitle">记录每一瞬回荡在云端的共鸣与波澜</p>
    </header>

    <div class="ranking-layout" v-if="toplists.length">
      <!-- 左侧：犹如古籍目录般的榜单导航 -->
      <aside class="sidebar-nav">
        <!-- 官方榜区 -->
        <h3 class="serif-text nav-group-title">云端特色</h3>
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
              <span class="nav-name serif-text">{{ item.name }}</span>
              <span class="nav-update">{{ item.updateFrequency }}</span>
            </div>
          </li>
        </ul>

        <!-- 全球榜区 -->
        <h3 class="serif-text nav-group-title" style="margin-top: 30px;">环球合音</h3>
        <ul class="nav-list">
          <li
            v-for="item in globalLists"
            :key="item.id"
            class="nav-item"
            :class="{ active: activeId === item.id }"
            @click="selectToplist(item)"
          >
            <!-- 在全球榜单这里只用文字+小横线，彰显极简 -->
            <div class="nav-info-global">
              <span class="nav-name">{{ item.name }}</span>
            </div>
          </li>
        </ul>
      </aside>

      <!-- 右侧：榜单画廊与详情 -->
      <main class="ranking-main" v-if="activeItem">
        <!-- 动态画廊头图 -->
        <div class="hero-board card">
          <div class="hero-bg" :style="{ backgroundImage: `url(${activeItem.coverImgUrl})` }"></div>
          <div class="hero-glass">
            <img :src="activeItem.coverImgUrl" class="hero-cover" crossorigin="anonymous" />
            <div class="hero-text">
              <h2 class="serif-text">{{ activeItem.name }}</h2>
              <div class="hero-meta">
                <span>更新：{{ activeItem.updateFrequency }}</span>
                <span v-if="activeItem.trackUpdateTime"> · {{ new Date(activeItem.trackUpdateTime).toLocaleDateString() }}</span>
              </div>
              <p class="hero-desc serif-text">{{ activeItem.description || '万籁有声，琴心剑胆，在这里寻觅最深刻的旋律。' }}</p>
              <button class="btn btn-primary play-all-btn" @click="playAll">
                <svg viewBox="0 0 24 24" fill="currentColor" width="16" height="16" style="margin-right: 6px;"><path d="M8 5v14l11-7z"/></svg>
                倾听全卷
              </button>
            </div>
          </div>
        </div>

        <div v-if="loadingSongs" class="loading-state">
          <div class="loader-ripple"></div>
          <p class="serif-text">正在翻阅音谱...</p>
        </div>

        <div v-else-if="songs.length" class="songs-container fade-in">
          <!-- 新花样：前三甲特殊荣誉卡片陈列 -->
          <div class="top-three-podium">
            <div 
              v-for="(song, idx) in topThreeSongs" 
              :key="song.id" 
              class="podium-card"
              :class="'rank-' + (idx + 1)"
              @click="playSong(song)"
            >
              <div class="podium-rank serif-text">NO.{{ idx + 1 }}</div>
              <div class="podium-cover-wrap">
                <img :src="song.al?.picUrl || '/img/cd_tou.png'" loading="lazy" />
                <div class="podium-play"><svg viewBox="0 0 24 24" fill="currentColor" width="24" height="24"><path d="M8 5v14l11-7z"/></svg></div>
              </div>
              <div class="podium-info">
                <div class="p-name">{{ song.name }}</div>
                <div class="p-artist">{{ (song.ar || song.artists)?.map(a => a.name).join(' / ') }}</div>
              </div>
            </div>
          </div>

          <div class="list-divider">
            <span class="serif-text">其余佳作</span>
            <div class="line"></div>
          </div>

          <!-- 余下歌曲常规列表 -->
          <div class="rest-songs">
            <SongItem v-for="(song, idx) in restSongs" :key="song.id" :song="song" :index="idx + 4" />
          </div>
        </div>
      </main>
    </div>

    <!-- 加载骨架 -->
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
    // 同时也尝试获取歌单描述
    if (data?.playlist?.description) {
      activeItem.value.description = data.playlist.description
    }
  } finally {
    loadingSongs.value = false
  }
}

function playSong(song) {
  player.playSong({
    id: song.id,
    song_name: song.name,
    artist: (song.ar || song.artists)?.map((a) => a.name).join(' / '),
    cover_url: (song.al || song.album)?.picUrl || '/img/cd_tou.png',
    duration: song.dt || song.duration,
  })
}

function playAll() {
  if (songs.value.length) {
    playSong(songs.value[0])
    // 理想情况下这里应该把整个列表推入播放器队列
  }
}
</script>

<style scoped>
.fade-in {
  animation: fadeIn 0.8s ease backwards;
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
  padding: 20px 0;
}

/* --- 头部标题 --- */
.ranking-header {
  text-align: center;
  margin-bottom: 40px;
}
.page-title {
  font-size: 40px;
  color: var(--color-text-primary);
  letter-spacing: 6px;
  margin-bottom: 12px;
}
.subtitle {
  font-size: 14px;
  color: var(--color-text-muted);
  letter-spacing: 2px;
}

/* --- 布局 --- */
.ranking-layout {
  display: flex;
  gap: 40px;
  align-items: flex-start;
}

/* --- 左侧目录栏 --- */
.sidebar-nav {
  width: 240px;
  flex-shrink: 0;
  position: sticky;
  top: 20px;
  max-height: calc(100vh - 120px);
  overflow-y: auto;
  padding-right: 20px;
}

/* 自定义滚动条使之美观 */
.sidebar-nav::-webkit-scrollbar { width: 4px; }
.sidebar-nav::-webkit-scrollbar-thumb { background: rgba(0,0,0,0.1); border-radius: 4px; }

.nav-group-title {
  font-size: 18px;
  color: var(--color-text-primary);
  margin-bottom: 16px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--color-border);
  letter-spacing: 2px;
}

.nav-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  padding: 8px;
  border-radius: var(--radius-sm);
  transition: all 0.3s ease;
}
.nav-item:hover {
  background: var(--color-surface);
  transform: translateX(4px);
}
.nav-item.active {
  background: var(--color-primary-light);
  transform: translateX(4px);
}
.nav-item.active * {
  color: var(--color-primary-dark);
}

.img-wrap {
  width: 50px;
  height: 50px;
  position: relative;
  border-radius: var(--radius-sm);
  overflow: hidden;
  box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}
.img-wrap img { width: 100%; height: 100%; object-fit: cover; }
.img-mask {
  position: absolute; inset: 0; background: linear-gradient(to top, rgba(0,0,0,0.2), transparent);
}

.nav-info { display: flex; flex-direction: column; }
.nav-name { font-size: 15px; font-weight: 500; color: var(--color-text-primary); transition: color 0.3s; }
.nav-update { font-size: 11px; color: var(--color-text-muted); margin-top: 4px; }

/* 全球榜特殊极简文字态 */
.nav-info-global {
  padding: 4px 0;
  position: relative;
}
.nav-info-global::before {
  content: '';
  position: absolute; left: -10px; top: 50%; width: 4px; height: 4px; border-radius: 50%; background: var(--color-border);
  transition: all 0.3s;
}
.nav-item:hover .nav-info-global::before,
.nav-item.active .nav-info-global::before {
  background: var(--color-primary);
  transform: scale(1.5);
}

/* --- 右侧内容区 --- */
.ranking-main {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 30px;
}

/* 画廊头图 */
.hero-board {
  position: relative;
  overflow: hidden;
  border-radius: var(--radius-md);
  box-shadow: 0 10px 30px rgba(0,0,0,0.06);
}
.hero-bg {
  position: absolute; inset: -20px; background-size: cover; background-position: center;
  filter: blur(20px) saturate(150%); opacity: 0.2; z-index: 1;
}
.hero-glass {
  position: relative; z-index: 2; display: flex; padding: 40px;
  background: linear-gradient(135deg, rgba(255,255,255,0.7), rgba(255,255,255,0.3));
  backdrop-filter: blur(10px);
  gap: 30px; align-items: center;
}
.hero-cover {
  width: 160px; height: 160px; border-radius: 4px; box-shadow: 0 15px 35px rgba(0,0,0,0.15);
  object-fit: cover;
}
.hero-text { flex: 1; }
.hero-text h2 { font-size: 32px; color: var(--color-text-primary); margin-bottom: 12px; }
.hero-meta { font-size: 13px; color: var(--color-text-muted); margin-bottom: 16px; font-family: monospace; }
.hero-desc { font-size: 14px; line-height: 1.8; color: var(--color-text-secondary); margin-bottom: 24px; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.play-all-btn { padding: 10px 24px; font-size: 14px; letter-spacing: 2px; }

/* 优美的加载动画 */
.loading-state {
  display: flex; flex-direction: column; align-items: center; padding: 80px 0; color: var(--color-text-muted);
}
.loader-ripple {
  width: 40px; height: 40px; border: 2px solid var(--color-primary-light); border-radius: 50%;
  margin-bottom: 20px; animation: ripple 1.5s linear infinite;
}
@keyframes ripple {
  0% { transform: scale(0.8); opacity: 1; }
  100% { transform: scale(2); opacity: 0; }
}

/* --- 新花样：前三甲特殊荣誉展示 --- */
.top-three-podium {
  display: flex;
  gap: 20px;
  margin-bottom: 40px;
}
.podium-card {
  flex: 1;
  background: var(--color-surface);
  border-radius: var(--radius-sm);
  padding: 20px;
  text-align: center;
  position: relative;
  cursor: pointer;
  border-top: 4px solid transparent;
  box-shadow: 0 4px 15px rgba(0,0,0,0.02);
  transition: all 0.4s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.podium-card:hover { transform: translateY(-8px); box-shadow: 0 15px 30px rgba(0,0,0,0.08); }

/* 为前三名赋予不同灵魂底色 */
.rank-1 { border-top-color: #ffd700; background: linear-gradient(180deg, rgba(255,215,0,0.05) 0%, var(--color-surface) 100%); }
.rank-2 { border-top-color: #c0c0c0; background: linear-gradient(180deg, rgba(192,192,192,0.05) 0%, var(--color-surface) 100%); }
.rank-3 { border-top-color: #cd7f32; background: linear-gradient(180deg, rgba(205,127,50,0.05) 0%, var(--color-surface) 100%); }

.podium-rank {
  font-size: 24px; font-weight: 700; color: var(--color-border); margin-bottom: 16px; font-style: italic; letter-spacing: 1px;
}
.podium-cover-wrap {
  width: 100px; height: 100px; margin: 0 auto 16px; border-radius: 50%; position: relative; overflow: hidden;
  box-shadow: 0 8px 20px rgba(0,0,0,0.1);
}
.podium-cover-wrap img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.5s; }
.podium-play {
  position: absolute; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center;
  color: #fff; opacity: 0; transition: opacity 0.3s;
}
.podium-card:hover .podium-cover-wrap img { transform: scale(1.1) rotate(5deg); }
.podium-card:hover .podium-play { opacity: 1; }

.p-name { font-size: 15px; font-weight: 600; color: var(--color-text-primary); margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;}
.p-artist { font-size: 12px; color: var(--color-text-secondary); white-space: nowrap; overflow: hidden; text-overflow: ellipsis;}

/* 分界线 */
.list-divider { display: flex; align-items: center; gap: 16px; margin-bottom: 20px; color: var(--color-text-muted); }
.list-divider .line { flex: 1; height: 1px; background: var(--color-border); }

/* --- 骨架屏 --- */
.skeleton-layout { display: flex; gap: 40px; }
.sk-left { width: 240px; height: 80vh; border-radius: 8px; }
.sk-right { flex: 1; height: 80vh; border-radius: 8px; }
</style>
