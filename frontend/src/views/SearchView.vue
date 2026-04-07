<template>
  <div class="search-view fade-in">
    <!-- 头部搜索区 -->
    <header class="search-header">
      <div class="search-bar-wrap">
        <div class="animated-search-wrapper" :class="{ 'is-expanded': keyword }">
          <div class="search-icon-box">
            <svg
              xmlns="http://www.w3.org/2000/svg"
              id="Isolation_Mode"
              data-name="Isolation Mode"
              viewBox="0 0 24 24"
              width="22"
              height="22"
              class="search-icon"
            >
              <path
                d="M18.9,16.776A10.539,10.539,0,1,0,16.776,18.9l5.1,5.1L24,21.88ZM10.5,18A7.5,7.5,0,1,1,18,10.5,7.507,7.507,0,0,1,10.5,18Z"
              ></path>
            </svg>
          </div>
          <input
            id="search-input"
            v-model="keyword"
            class="input search-input"
            placeholder="搜索音乐、歌手、歌单"
            @keyup.enter="doSearch"
            @input="onInput"
            autofocus
            autocomplete="off"
          />
          <button v-show="keyword" class="clear-btn" @click="keyword = ''; suggests = []; hasSearched = false">
            <svg viewBox="0 0 24 24" fill="none" class="clear-icon" stroke="currentColor" stroke-width="2">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
        </div>

        <!-- 悬浮搜索建议 -->
        <transition name="dropdown">
          <ul class="suggest-list" v-if="suggests.length && !hasSearched">
            <li
              v-for="(item, idx) in suggests"
              :key="item.keyword"
              class="suggest-item"
              @click="keyword = item.keyword; doSearch()"
            >
              <svg viewBox="0 0 24 24" fill="none" class="item-icon" stroke="currentColor" stroke-width="2">
                <circle cx="11" cy="11" r="8"></circle>
                <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
              </svg>
              <span class="suggest-text">{{ item.keyword }}</span>
            </li>
          </ul>
        </transition>
      </div>
    </header>

    <!-- 主体内容区 -->
    <main class="search-main">
      <!-- 热搜榜（未搜索时显示）-->
      <transition name="fade" mode="out-in">
        <section v-if="!hasSearched" class="hot-section">
          <h2 class="section-title">热搜榜</h2>
          
          <div class="hot-grid">
            <div
              v-for="(item, idx) in hotList"
              :key="item.searchWord"
              class="hot-item"
              @click="keyword = item.searchWord; doSearch()"
            >
              <div class="hot-rank" :class="{ 'is-top': idx < 3 }">
                {{ idx + 1 }}
              </div>
              <div class="hot-info">
                <div class="hot-word-wrap">
                  <span class="hot-word" :class="{ 'is-top-word': idx < 3 }">{{ item.searchWord }}</span>
                  <span class="hot-score" v-if="item.score">{{ item.score }}</span>
                </div>
                <span class="hot-desc" v-if="item.content">{{ item.content }}</span>
              </div>
            </div>
          </div>
        </section>

        <!-- 搜索结果区 -->
        <section v-else class="result-section">
          <!-- 导航 Tab -->
          <nav class="tab-bar">
            <span
              v-for="tab in tabs"
              :key="tab.type"
              class="tab-item"
              :class="{ active: activeTab === tab.type }"
              @click="activeTab = tab.type; doSearch()"
            >
              {{ tab.label }}
            </span>
          </nav>

          <!-- 加载中 -->
          <div v-if="loading" class="loading-state">
            <div class="loader-spinner"></div>
            <p>加载中...</p>
          </div>

          <!-- 歌曲结果 -->
          <div v-else-if="activeTab === 1 && songs.length" class="result-fade song-list-container">
            <SongItem v-for="(song, idx) in songs" :key="song.id" :song="song" :index="idx + 1" />
          </div>

          <!-- 歌单结果 -->
          <div v-else-if="activeTab === 1000 && playlists.length" class="grid-4 result-fade">
            <PlaylistCard v-for="p in playlists" :key="p.id" :playlist="p" />
          </div>

          <!-- 空状态 -->
          <div v-else class="empty-state">
            <p>很抱歉，未能找到相关搜索结果！</p>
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
  { label: '单曲', type: 1 },
  { label: '歌单', type: 1000 },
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
  margin: 0 auto;
  max-width: 1000px;
  width: 100%;
  padding: 40px 20px;
}

.fade-in {
  animation: fadeIn 0.4s ease backwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

/* --- 头部搜索区 --- */
.search-header {
  display: flex;
  justify-content: center;
  margin-bottom: 40px;
}

.search-bar-wrap {
  width: 100%;
  max-width: 500px;
  position: relative;
  z-index: 10;
}

.animated-search-wrapper {
  margin: 0 auto;
  padding: 5px;
  overflow: hidden;
  width: 60px;
  height: 60px;
  background-color: var(--color-primary); 
  box-shadow: 2px 2px 20px rgba(0, 0, 0, 0.15);
  border-radius: 999px;
  display: flex;
  align-items: center;
  transition: width 0.4s cubic-bezier(0.2, 0.8, 0.2, 1);
}

/* 展开的状态 */
.animated-search-wrapper:hover,
.animated-search-wrapper:focus-within,
.animated-search-wrapper.is-expanded {
  width: 320px;
}

/* 图标容器，保证居中对齐 */
.search-icon-box {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 50px;
  height: 50px;
  flex-shrink: 0;
  fill: #fff;
}

.search-icon {
  width: 22px;
  height: 22px;
}

/* 输入框区域 */
.search-input {
  outline: none;
  font-size: 18px;
  background: transparent;
  width: 100%;
  color: #fff;
  font-weight: normal;
  border: none;
  padding: 0 16px 0 8px;
  opacity: 0; 
  transition: opacity 0.3s ease;
}

/* 只有在拉伸后才显示输入光标及预置文本 */
.animated-search-wrapper:hover .search-input,
.animated-search-wrapper:focus-within .search-input,
.animated-search-wrapper.is-expanded .search-input {
  opacity: 1;
}

.search-input::placeholder {
  color: rgba(255, 255, 255, 0.7);
}

/* 清除按钮靠右放置 */
.clear-btn {
  background: transparent;
  border: none;
  color: rgba(255, 255, 255, 0.7);
  cursor: pointer;
  padding: 8px;
  margin-right: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: color 0.3s;
  flex-shrink: 0;
}

.clear-btn:hover {
  color: #fff;
}

.clear-icon {
  width: 18px;
  height: 18px;
}

/* 下拉建议列表 */
.suggest-list {
  position: absolute;
  top: calc(100% + 8px);
  left: 0;
  width: 100%;
  background: var(--color-surface);
  box-shadow: var(--shadow-md);
  border-radius: var(--radius-md);
  padding: 8px 0;
  border: 1px solid var(--color-border);
  z-index: 20;
}

.suggest-item {
  padding: 10px 20px;
  font-size: 14px;
  color: var(--color-text-primary);
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 12px;
  transition: background 0.2s ease;
}

.suggest-item:hover {
  background: var(--color-surface-2);
}

.item-icon {
  width: 16px;
  height: 16px;
  color: var(--color-text-muted);
}

/* 动效 */
.dropdown-enter-active, .dropdown-leave-active { transition: all 0.2s ease; }
.dropdown-enter-from, .dropdown-leave-to { opacity: 0; transform: translateY(-10px); }

/* --- 主体内容区 --- */
.search-main {
  flex: 1;
}

/* 热搜榜 */
.hot-section {
  animation: fadeIn 0.4s ease;
}

.section-title {
  font-size: 18px;
  font-weight: bold;
  color: var(--color-text-primary);
  margin-bottom: 20px;
}

.hot-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  row-gap: 24px;
  column-gap: 40px;
}

.hot-item {
  display: flex;
  align-items: center;
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition: background 0.2s;
  padding: 8px;
  margin: -8px;
}

.hot-item:hover {
  background: var(--color-surface-2);
}

.hot-rank {
  font-size: 18px;
  font-weight: 500;
  color: var(--color-text-muted);
  width: 32px;
  text-align: center;
  margin-right: 12px;
}

.hot-rank.is-top {
  color: #ec4141; /* 网易云红 */
}

.hot-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.hot-word-wrap {
  display: flex;
  align-items: center;
  gap: 8px;
}

.hot-word {
  font-size: 15px;
  color: var(--color-text-primary);
}

.hot-word.is-top-word {
  font-weight: bold;
}

.hot-score {
  font-size: 12px;
  color: var(--color-text-muted);
  font-weight: normal;
}

.hot-desc {
  font-size: 12px;
  color: var(--color-text-muted);
  display: -webkit-box;
  -webkit-line-clamp: 1;
  line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

/* --- 结果区 --- */
.result-section {
  padding-top: 10px;
}

.tab-bar {
  display: flex;
  gap: 32px;
  margin-bottom: 24px;
  border-bottom: 1px solid var(--color-border);
}

.tab-item {
  font-size: 15px;
  color: var(--color-text-secondary);
  cursor: pointer;
  padding-bottom: 12px;
  position: relative;
  transition: color 0.3s;
}

.tab-item:hover {
  color: var(--color-text-primary);
}

.tab-item.active {
  color: var(--color-primary);
  font-weight: bold;
}

.tab-item.active::after {
  content: '';
  position: absolute;
  bottom: -1px;
  left: 10%;
  width: 80%;
  height: 3px;
  background: var(--color-primary);
  border-radius: 3px;
}

/* 歌曲列表样式继承，稍微收一点间距 */
.song-list-container {
  display: flex;
  flex-direction: column;
}

/* 加载动画 */
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 80px 0;
  color: var(--color-text-muted);
  gap: 16px;
}

.loader-spinner {
  width: 30px;
  height: 30px;
  border: 3px solid var(--color-border);
  border-top-color: var(--color-primary);
  border-radius: 50%;
  animation: spinner 0.8s linear infinite;
}

@keyframes spinner {
  to { transform: rotate(360deg); }
}

.result-fade {
  animation: fadeIn 0.4s ease;
}

/* 空状态 */
.empty-state {
  text-align: center;
  padding: 100px 0;
}

.empty-state p {
  font-size: 18px;
  color: var(--color-text-primary);
  margin-bottom: 8px;
}

.empty-desc {
  font-size: 13px;
  color: var(--color-text-muted);
}

/* 淡入淡出容器过渡 */
.fade-enter-active, .fade-leave-active { transition: opacity 0.3s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }
</style>
