<template>
  <div class="search-view fade-in">
    <!-- 头部极简搜索区 -->
    <header class="search-header">
      <h1 class="serif-text page-title">寻音觅迹</h1>
      <p class="subtitle">在浩瀚的旋律之中，遇见触动你灵魂的声音</p>
      
      <div class="search-bar-wrap">
        <div class="elegant-input-wrapper">
          <input
            id="search-input"
            v-model="keyword"
            class="input search-input serif-text"
            placeholder="— 轻敲歌手、曲目，或是一段心情 —"
            @keyup.enter="doSearch"
            @input="onInput"
            autofocus
            autocomplete="off"
          />
          <button v-show="keyword" class="clear-btn" @click="keyword = ''; suggests = []; hasSearched = false">
            <svg viewBox="0 0 24 24" fill="none" class="clear-icon" stroke="currentColor" stroke-width="1.5">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
          <!-- 底部流动线条特效 -->
          <span class="focus-border"></span>
        </div>
      </div>

      <!-- 悬浮搜索建议 -->
      <transition name="dropdown">
        <ul class="suggest-list" v-if="suggests.length && !hasSearched">
          <li
            v-for="(item, idx) in suggests"
            :key="item.keyword"
            class="suggest-item serif-text"
            @click="keyword = item.keyword; doSearch()"
          >
            <span class="suggest-num">{{ String(idx + 1).padStart(2, '0') }}</span>
            <span class="suggest-text">{{ item.keyword }}</span>
          </li>
        </ul>
      </transition>
    </header>

    <!-- 主体内容区 -->
    <main class="search-main">
      <!-- 热搜榜（未搜索时显示）-->
      <transition name="fade" mode="out-in">
        <section v-if="!hasSearched" class="hot-section">
          <div class="section-heading">
            <h2 class="serif-text tracking-wide">时下灵感榜单</h2>
            <div class="divider"></div>
          </div>
          
          <div class="hot-grid">
            <div
              v-for="(item, idx) in hotList"
              :key="item.searchWord"
              class="hot-item card"
              @click="keyword = item.searchWord; doSearch()"
            >
              <div class="hot-rank serif-text" :class="{ 'is-top': idx < 3 }">
                {{ String(idx + 1).padStart(2, '0') }}
              </div>
              <div class="hot-info">
                <span class="hot-word">{{ item.searchWord }}</span>
                <span class="hot-desc" v-if="item.content">{{ item.content }}</span>
              </div>
              <!-- 如果有 iconType，原 API 可能会有热度图标，这里简化处理 -->
              <div class="hot-score" v-if="item.score">{{ item.score }}</div>
            </div>
          </div>
        </section>

        <!-- 搜索结果区 -->
        <section v-else class="result-section">
          <!-- 文艺风 Tab -->
          <nav class="tab-bar serif-text">
            <span
              v-for="tab in tabs"
              :key="tab.type"
              class="tab-item"
              :class="{ active: activeTab === tab.type }"
              @click="activeTab = tab.type; doSearch()"
            >
              {{ tab.label }}
              <i class="indicator"></i>
            </span>
          </nav>

          <!-- 加载中 -->
          <div v-if="loading" class="loading-state serif-text">
            <div class="loader-ripple"></div>
            <p>正在浩瀚乐库中为您打捞...</p>
          </div>

          <!-- 歌曲结果 -->
          <div v-else-if="activeTab === 1 && songs.length" class="result-fade">
            <SongItem v-for="(song, idx) in songs" :key="song.id" :song="song" :index="idx + 1" />
          </div>

          <!-- 歌单结果 -->
          <div v-else-if="activeTab === 1000 && playlists.length" class="grid-4 result-fade">
            <PlaylistCard v-for="p in playlists" :key="p.id" :playlist="p" />
          </div>

          <!-- 空状态 -->
          <div v-else class="empty-state">
            <p class="serif-text">风止处，未寻得回音。</p>
            <span class="empty-desc">换个词语再试一次吧，或许会有不同的邂逅。</span>
          </div>
        </section>
      </transition>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { search, getSearchHot, getSearchSuggest, getSongDetail } from '../api/music'
import SongItem from '../components/music/SongItem.vue'
import PlaylistCard from '../components/music/PlaylistCard.vue'

const keyword = ref('')
const hasSearched = ref(false)
const loading = ref(false)
const songs = ref([])
const playlists = ref([])
const hotList = ref([])
const suggests = ref([])
const activeTab = ref(1)
let debounceTimer = null

const tabs = [
  { label: '聆听·单曲', type: 1 },
  { label: '沉浸·歌单', type: 1000 },
]

onMounted(() => {
  // 拉取热搜榜
  getSearchHot().then(({ data }) => {
    hotList.value = data?.data || []
  })
})

async function doSearch() {
  if (!keyword.value.trim()) return
  hasSearched.value = true
  suggests.value = [] // 收起建议
  loading.value = true
  try {
    const { data } = await search(keyword.value, activeTab.value, 30)
    if (activeTab.value === 1) {
      const basicSongs = data?.result?.songs || []
      if (basicSongs.length > 0) {
        // 因原生搜索接口(type=1)不返回图片与时长(返回结构残缺)，二次拉取详情补全
        const ids = basicSongs.map(s => s.id).join(',')
        const { data: detailData } = await getSongDetail(ids)
        // 获得包含 al.picUrl, dt 的完全体
        songs.value = detailData?.songs || basicSongs 
      } else {
        songs.value = []
      }
    } else if (activeTab.value === 1000) {
      playlists.value = data?.result?.playlists || []
    }
  } catch (error) {
    console.error("搜索异常", error)
  } finally {
    loading.value = false
  }
}

function fetchSuggest(kw) {
  if (!kw || hasSearched.value) {
    suggests.value = []
    return
  }
  getSearchSuggest(kw).then(({ data }) => {
    suggests.value = data?.result?.allMatch || []
  })
}

function onInput() {
  hasSearched.value = false
  clearTimeout(debounceTimer)
  debounceTimer = setTimeout(() => {
    fetchSuggest(keyword.value)
  }, 400)
}
</script>

<style scoped>
/* 整个容器及渐入动画 */
.search-view {
  display: flex;
  flex-direction: column;
  min-height: 80vh;
  margin: 0 auto;
  max-width: 1100px;
  width: 100%;
}

.fade-in {
  animation: fadeIn 0.8s ease backwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

/* --- 头部极简搜索区 --- */
.search-header {
  text-align: center;
  padding: 80px 20px 60px;
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.page-title {
  font-size: 48px;
  color: var(--color-text-primary);
  margin-bottom: 24px;
  letter-spacing: 8px;
  font-weight: 400;
}

.subtitle {
  font-size: 14px;
  color: var(--color-text-muted);
  letter-spacing: 4px;
  margin-bottom: 60px;
  text-transform: uppercase;
}

/* 搜索框 - 纯净留白底纹字风 */
.search-bar-wrap {
  width: 100%;
  max-width: 720px;
  position: relative;
  z-index: 10;
}

.elegant-input-wrapper {
  position: relative;
  width: 100%;
}

.search-input {
  width: 100%;
  border: none;
  background: transparent;
  padding: 16px 40px;
  font-size: 28px;
  color: var(--color-text-primary);
  text-align: center;
  border-bottom: 1px solid rgba(0,0,0,0.1);
  transition: all 0.4s ease;
}

.search-input:focus {
  outline: none;
  border-bottom: 1px solid transparent; /* 由 focus-border 接管 */
}

.search-input::placeholder {
  color: #c4c4c4;
  font-weight: 300;
  font-style: italic;
  font-size: 22px;
}

/* 底部发散下划线特效 */
.focus-border {
  position: absolute;
  bottom: 0;
  left: 50%;
  width: 0;
  height: 2px;
  background-color: var(--color-primary);
  transition: width 0.6s cubic-bezier(0.2, 1, 0.3, 1), left 0.6s cubic-bezier(0.2, 1, 0.3, 1);
}

.search-input:focus ~ .focus-border {
  width: 100%;
  left: 0;
}

.clear-btn {
  position: absolute;
  right: 10px;
  top: 50%;
  transform: translateY(-50%);
  background: transparent;
  border: none;
  color: var(--color-text-muted);
  cursor: pointer;
  padding: 10px;
  transition: color 0.3s, transform 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
}
.clear-btn:hover {
  color: var(--color-primary);
  transform: translateY(-50%) rotate(90deg);
}

.clear-icon {
  width: 24px;
  height: 24px;
}

/* 下拉建议列表 - 纸质阅读感 */
.suggest-list {
  position: absolute;
  top: calc(100% + 16px);
  left: 5%;
  width: 90%;
  background: var(--color-surface);
  box-shadow: 0 30px 60px rgba(0,0,0,0.06);
  border-radius: 4px;
  padding: 16px 0;
  border: 1px solid rgba(0,0,0,0.03);
  text-align: left;
  z-index: 20;
}
.suggest-item {
  padding: 14px 32px;
  font-size: 16px;
  color: var(--color-text-secondary);
  cursor: pointer;
  display: flex;
  align-items: center;
  transition: all 0.3s ease;
}
.suggest-item:hover {
  background: var(--color-surface-2);
  color: var(--color-primary);
}
.suggest-num {
  font-family: 'Times New Roman', Times, serif;
  font-style: italic;
  color: var(--color-border);
  font-size: 14px;
  margin-right: 20px;
  transition: color 0.3s;
}
.suggest-item:hover .suggest-num {
  color: var(--color-primary-light);
}

/* 动效 */
.dropdown-enter-active, .dropdown-leave-active { transition: all 0.4s cubic-bezier(0.2, 0.8, 0.2, 1); }
.dropdown-enter-from, .dropdown-leave-to { opacity: 0; transform: translateY(-15px) scale(0.98); }

/* --- 榜单区 --- */
.search-main {
  flex: 1;
  padding: 0 20px 40px;
}

.hot-section {
  animation: fadeIn 0.6s ease;
}

.section-heading {
  display: flex;
  align-items: center;
  margin-bottom: 30px;
}
.section-heading h2 {
  font-size: 22px;
  color: var(--color-text-primary);
  margin-right: 20px;
}
.divider {
  flex: 1;
  height: 1px;
  background: linear-gradient(90deg, var(--color-border), transparent);
}
.tracking-wide { letter-spacing: 2px; }

/* 瀑布流/网格排版 */
.hot-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
}

.hot-item {
  display: flex;
  align-items: center;
  padding: 20px;
  border-radius: var(--radius-sm);
  background: transparent;
  border: 1px solid var(--color-border);
  transition: all 0.3s ease;
  cursor: pointer;
}
.hot-item:hover {
  background: var(--color-surface);
  transform: translateY(-2px);
  border-color: rgba(0,0,0,0.1);
  box-shadow: 0 8px 24px rgba(0,0,0,0.04);
}

.hot-rank {
  font-size: 28px;
  font-style: italic;
  font-weight: 300;
  color: var(--color-border);
  width: 40px;
  margin-right: 16px;
  text-align: left;
  transition: color 0.3s;
}
.hot-rank.is-top {
  color: var(--color-primary);
  font-weight: 500;
}

.hot-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.hot-word {
  font-size: 16px;
  font-weight: 500;
  color: var(--color-text-primary);
}
.hot-desc {
  font-size: 13px;
  color: var(--color-text-muted);
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.hot-score {
  font-size: 12px;
  color: var(--color-text-muted);
  opacity: 0.6;
}

/* --- 结果区 --- */
.result-section {
  padding-top: 20px;
}

.tab-bar {
  display: flex;
  justify-content: center;
  gap: 40px;
  margin-bottom: 40px;
}
.tab-item {
  font-size: 18px;
  color: var(--color-text-muted);
  cursor: pointer;
  position: relative;
  padding-bottom: 8px;
  transition: color 0.3s;
}
.tab-item:hover { color: var(--color-text-primary); }
.tab-item.active {
  color: var(--color-primary);
  font-weight: 700;
}
.indicator {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%) scaleX(0);
  width: 20px;
  height: 2px;
  background: var(--color-primary);
  transition: transform 0.3s ease;
}
.tab-item.active .indicator {
  transform: translateX(-50%) scaleX(1);
}

/* 优美的加载动画 */
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 80px 0;
  color: var(--color-text-muted);
}
.loader-ripple {
  width: 40px;
  height: 40px;
  border: 2px solid var(--color-primary-light);
  border-radius: 50%;
  margin-bottom: 20px;
  animation: ripple 1.5s linear infinite;
}
@keyframes ripple {
  0% { transform: scale(0.8); opacity: 1; }
  100% { transform: scale(2); opacity: 0; }
}

.result-fade {
  animation: fadeIn 0.6s ease;
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 80px 0;
}
.empty-state p {
  font-size: 24px;
  color: var(--color-text-primary);
  margin-bottom: 12px;
}
.empty-desc {
  font-size: 14px;
  color: var(--color-text-muted);
}

/* 淡入淡出容器过渡 */
.fade-enter-active, .fade-leave-active { transition: opacity 0.4s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }
</style>
