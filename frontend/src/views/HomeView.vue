<template>
  <div class="original-home-view">
    <!-- Header -->
    <header id="page-top" class="original-header">
      <video autoplay muted loop id="header-video" class="hero-video">
        <source src="/video/1.mp4" type="video/mp4" />
      </video>
      <div class="wrap-header">
        <div class="container">
          <div class="intro-text">
            <div class="intro-lead-in">Welcome To Our Studio!</div>
            <div class="intro-heading">It's Nice To Meet You</div>
          </div>
         
        </div>
      </div>
    </header>

    <!-- Gradient Line -->
    <div class="gradient-line clearfix">
      <div style="background: #F69087;"></div>
      <div style="background: #85CCB1;"></div>
      <div style="background: #966b20;"></div>
      <div style="background: #85A9B3;"></div>
      <div style="background: #B0CB7A;"></div>
    </div>

    <!-- Content -->
    <div id="page-content" class="index-page">
      <div class="container">
        
        <!-- Team (贴) Container - 旋转卡片走马灯 -->
        <div class="team">
          <h2>贴</h2>
          <div class="carousel-wrapper">
            <div class="carousel-track" :style="carouselStyle">
              <!-- 为无缝循环，复制一份卡片 -->
              <div 
                v-for="(card, idx) in carouselCards" 
                :key="idx"
                class="carousel-card"
                :class="{ 'is-loading': card.loading }"
                @click="handleCardPlay(card)"
              >
                <div class="card-inner">
                  <div class="card-front">
                    <img :src="card.img" :alt="card.title" />
                    <div class="card-overlay">
                      <div class="card-play-icon">▶</div>
                    </div>
                  </div>
                  <div class="card-back">
                    <h3>{{ card.title }}</h3>
                    <span class="card-artist">{{ card.artist }}</span>
                    <div class="card-lyrics">
                      <p v-for="(line, i) in card.lyricsShort" :key="i">{{ line }}</p>
                    </div>
                    <div class="card-play-hint">🎵 点击播放</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Main Body: Left 8 / Right 4 -->
        <div class="row">
          <div id="main-content" class="col-md-8">
            <article>
              <div class="art-header">
                <h2>音乐派对 · 2026 未来纪元</h2>
                <div class="info">By <a href="#">Admin</a> August 20, 2026 - 999+ Comments</div>
              </div>
              <div class="art-content row">
                <div class="col-md-5">
                  <a href="#"><img src="/img/主2.jpg" /></a>
                </div>
                <div class="col-md-7">
                  <p>欢迎来到2026「回响之夜」未来音乐派对！当复古合成器碰撞全息电子视听流，这一夜的节拍将接管你的每一寸脉搏跳动，用光电视觉撕裂所有感官边界。丢掉你身上的沉闷枷锁，不管你是迷恋赛博朋克的电音狂徒，还是忠于街头嘻哈的游击诗人，这里只有最纯粹的节奏释放与颅内高潮。与上万名炽热灵魂在这片广阔声场中野性冲撞吧，别做旁观者，共同点燃属于2026的最狂热火花！</p>
                  <a href="#" class="btn btn-3 f-right">更多</a>
                </div>
              </div>
            </article>

            <!-- 每周榜单 - 点击跳转排行榜 -->
            <article>
              <div class="art-header">
                <h2>每周榜单</h2>
                <div class="info">By <a href="#">Admin</a> June 12, 2024 - 0 Comments</div>
              </div>
              <div class="art-content row">
                <div class="col-md-5 img-grid">
                  <a href="#" @click.prevent="goToRanking"><img src="/img/飙升榜.jpg" /></a>
                  <a href="#" @click.prevent="goToRanking"><img src="/img/新歌榜.jpg"/></a>
                  <a href="#" @click.prevent="goToRanking"><img src="/img/原创榜.jpg"/></a>
                  <a href="#" @click.prevent="goToRanking"><img src="/img/新歌榜.jpg"/></a>
                </div>
                <div class="col-md-7">
                  <p>欢迎来到我们音乐网站的榜单模块！在这里，您可以发现最热门、最受欢迎的音乐，了解当前音乐界的趋势和流行。通过我们精心策划的榜单，您可以轻松掌握各种音乐类型的排名情况，包括流行、摇滚、电子、嘻哈、爵士等等。无论您喜欢哪种类型的音乐，我们都有对应的榜单供您选择。</p>
                  <a href="#" class="btn btn-3 f-right" @click.prevent="goToRanking">更多</a>
                </div>
              </div>
            </article>

            <article>
              <div class="art-header">
                <h2>音乐专题</h2>
                <div class="info">By <a href="#">Admin</a> June 12, 2024 - 0 Comments</div>
              </div>
              <div class="art-content row">
                <div class="col-md-5">
                  <a href="#"><img src="/img/音乐专题.jpg" /></a>
                </div>
                <div class="col-md-7">
                  <p>在这里，您可以深入了解各种音乐主题，探索不同音乐风格、流派以及相关的文化、历史和背景信息。无论您对于古典音乐、流行音乐、世界音乐还是实验音乐感兴趣，我们都有专门的专题内容供您探索。此外，我们还将为您介绍不同地区、不同文化背景下的独特音乐风格，让您可以通过音乐感受世界各地的多样性。</p>
                  <a href="#" class="btn btn-3 f-right">更多</a>
                </div>
              </div>
            </article>

            <div class="event team">
              <h2>2026 银河星光音乐节</h2>
              <div class="row">
                <div class="col-md-6">
                  <div class="event-date">
                    <strong style="font-size: 28px;">22，23</strong><br/>
                    <span style="font-size: 22px;">Dec.</span><br/>
                    <span>2026</span>
                  </div>
                  <div class="event-text">
                    <h5>我们正式向你发出跨越引力的狂欢邀约！2026年度「银河星光」超大型户外音乐节即将降临。今年我们将引入全球顶尖演出阵容与沉浸式声场矩阵引擎，将摇滚的粗粝、流行的浪漫、爵士的慵懒、电子乐的爆裂极限解构再造。这里不仅能提供无懈可击的高品质 Live 演出，更是自由意志与多元审美碰撞相拥的乌托邦。别错过年末这场震撼星轨的超级音乐盛事，快来锁定你的专属入场券！</h5>
                  </div>
                </div>
                <div class="col-md-6">
                  <img src="/img/音乐节目单.jpg" />
                </div>
              </div>
            </div>
          </div>

          <div id="sidebar" class="col-md-4">
            <div class="widget wid-vid">
              <div class="heading"><h4>Popular MV</h4></div>
              <div class="content" style="background:#000; border-radius:4px; overflow:hidden; min-height: 200px;">
                <video controls preload="auto" width="100%" src="/video/1.mp4" style="display:block; max-width:100%; border-radius:4px;">
                  Your browser does not support the video tag.
                </video>
              </div>
            </div>

            <!-- 热门标签 - 点击搜索对应风格歌曲 -->
            <div class="widget wid-tags">
              <div class="heading"><h4>热门标签</h4></div>
              <div class="content clearfix">
                <a 
                  v-for="tag in musicTags" 
                  :key="tag" 
                  href="#"
                  :class="{ 'tag-active': activeTag === tag }"
                  @click.prevent="handleTagClick(tag)"
                >{{ tag }}</a>
              </div>
              <!-- 标签搜索结果 -->
              <div v-if="activeTag" class="tag-results">
                <div class="tag-results-header">
                  <h5>{{ activeTag }} · 热门歌曲</h5>
                  <button class="tag-close" @click="activeTag = ''; tagSongs = []">✕</button>
                </div>
                <div v-if="tagLoading" class="tag-loading">
                  <div class="tag-spinner"></div>
                  <span>搜索中...</span>
                </div>
                <div v-else-if="tagSongs.length" class="tag-songs-list">
                  <div 
                    v-for="(song, idx) in tagSongs" 
                    :key="song.id" 
                    class="tag-song-item"
                    @click="playTagSong(song)"
                  >
                    <span class="tag-song-idx">{{ idx + 1 }}</span>
                    <img 
                      class="tag-song-cover" 
                      :src="song.al?.picUrl || '/img/cd_tou.png'" 
                      loading="lazy"
                    />
                    <div class="tag-song-info">
                      <p class="tag-song-name">{{ song.name }}</p>
                      <p class="tag-song-artist">{{ song.ar?.map(a => a.name).join(' / ') }}</p>
                    </div>
                    <span class="tag-song-dur">{{ formatTime(song.dt) }}</span>
                  </div>
                </div>
                <div v-else class="tag-empty">暂无结果</div>
              </div>
            </div>

            <div class="widget wid-posts">
              <div class="content">
                <ul class="nav-tabs">
                  <li :class="{active: activeTab === 'most'}" @click="activeTab = 'most'">新碟上架</li>
                  <li :class="{active: activeTab === 'popular'}" @click="activeTab = 'popular'">Popular</li>
                  <li :class="{active: activeTab === 'recent'}" @click="activeTab = 'recent'">主播电台</li>
                  <li :class="{active: activeTab === 'random'}" @click="activeTab = 'random'">入驻歌手</li>
                </ul>
                <div class="tab-content" style="position: relative; min-height: 200px;">
                  <!-- Loading Overlay -->
                  <div v-if="tabLoading" class="tab-loading-overlay">
                    <div class="tag-spinner"></div>
                  </div>
                  
                  <div v-show="activeTab === 'most'">
                    <div class="post" v-for="item in tabData.most" :key="item.id" @click.prevent="playDynamicSong(item)" style="cursor: pointer;">
                      <img :src="item.img" style="object-fit: cover; border-radius: 4px; transition: transform 0.2s; flex-shrink: 0;" />
                      <div class="wrapper" style="overflow: hidden; flex: 1; min-width: 0;">
                        <h5><a href="#" @click.prevent>{{ item.title }}</a></h5>
                        <p style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">{{ item.desc }}</p>
                      </div>
                    </div>
                  </div>
                  <div v-show="activeTab === 'popular'">
                    <div class="post" v-for="item in tabData.popular" :key="item.id" @click.prevent="playDynamicSong(item)" style="cursor: pointer;">
                      <img :src="item.img" style="object-fit: cover; border-radius: 4px; transition: transform 0.2s; flex-shrink: 0;" />
                      <div class="wrapper" style="overflow: hidden; flex: 1; min-width: 0;">
                        <h5><a href="#" @click.prevent>{{ item.title }}</a></h5>
                        <p style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">{{ item.desc }}</p>
                      </div>
                    </div>
                  </div>
                  <div v-show="activeTab === 'recent'">
                    <div class="post" v-for="item in tabData.recent" :key="item.id" @click.prevent="playDynamicSong(item)" style="cursor: pointer;">
                      <img :src="item.img" style="object-fit: cover; border-radius: 4px; transition: transform 0.2s; flex-shrink: 0;" />
                      <div class="wrapper" style="overflow: hidden; flex: 1; min-width: 0;">
                        <h5><a href="#" @click.prevent>{{ item.title }}</a></h5>
                        <p style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">{{ item.desc }}</p>
                      </div>
                    </div>
                  </div>
                  <div v-show="activeTab === 'random'">
                    <div class="post" v-for="item in tabData.random" :key="item.id" @click.prevent="playDynamicSong(item)" style="cursor: pointer;">
                      <img :src="item.img" style="object-fit: cover; border-radius: 4px; transition: transform 0.2s; flex-shrink: 0;" />
                      <div class="wrapper" style="overflow: hidden; flex: 1; min-width: 0;">
                        <h5><a href="#" @click.prevent>{{ item.title }}</a></h5>
                        <p style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">{{ item.desc }}</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <div class="widget wid-gallery">
              <div class="heading"><h4>小碎片</h4></div>
              <div class="gallery-scroll-container">
                <div class="gallery-column scroll-up">
                  <div class="scroll-inner">
                    <img src="/music.images/3.jpg" />
                    <img src="/music.images/6.jpeg" />
                    <img src="/music.images/9.jpeg" />
                    <img src="/music.images/3.jpg" />
                    <img src="/music.images/6.jpeg" />
                    <img src="/music.images/9.jpeg" />
                  </div>
                </div>
                <div class="gallery-column scroll-down">
                  <div class="scroll-inner">
                    <img src="/music.images/4.jpeg" />
                    <img src="/music.images/7.jpeg" />
                    <img src="/music.images/10.png" />
                    <img src="/music.images/4.jpeg" />
                    <img src="/music.images/7.jpeg" />
                    <img src="/music.images/10.png" />
                  </div>
                </div>
                <div class="gallery-column scroll-up slow">
                  <div class="scroll-inner">
                    <img src="/music.images/5.png" />
                    <img src="/music.images/8.png" />
                    <img src="/music.images/11.jpeg" />
                    <img src="/music.images/5.png" />
                    <img src="/music.images/8.png" />
                    <img src="/music.images/11.jpeg" />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import { useRouter } from 'vue-router'
import { usePlayerStore } from '../store/player'
import { cloudsearch } from '../api/music'

const router = useRouter()
const player = usePlayerStore()

// ===================== 「贴」旋转走马灯 =====================

// 卡片数据：每张卡片对应一首歌曲
const stickerCards = ref([
  {
    title: '收藏',
    artist: '呆呆破',
    img: '/img/主1.jpg',
    searchKey: '收藏 呆呆破',
    loading: false,
    lyricsShort: ['夜 再黑我都不会疲倦', '看着两张照片 记忆的碎片', '灿 烂都显得贪得无厌', '爱 是一场浩大的冒险'],
  },
  {
    title: '给我一个理由忘记',
    artist: 'A-Lin',
    img: '/img/主4.jpg',
    searchKey: '给我一个理由忘记 A-Lin',
    loading: false,
    lyricsShort: ['雨都停了 这片天灰什么呢', '我还记得 你说我们要快乐', '给我一个理由忘记 那么爱我的你', '那最痛的距离 是你不在身边'],
  },
  {
    title: '泪桥',
    artist: '火鸡',
    img: '/img/主8.jpg',
    searchKey: '泪桥 火鸡',
    loading: false,
    lyricsShort: ['无心过问你的心理我的吻', '厌倦我的亏欠代替你所爱的人', '寂寞的人总是习惯寂寞的安稳', '眼泪狂奔滴落在我的脸庞'],
  },
  {
    title: 'Yosemite',
    artist: 'Travis Scott',
    img: '/img/主6.jpg',
    searchKey: 'Yosemite Travis Scott',
    loading: false,
    lyricsShort: ['Ice on my neck, flawless baguettes', 'Hop off a jet, barely get rest', 'Shine like the sun, you truly blessed', 'In the Clearport like I Uber the jets'],
  },
])

// 走马灯：将原始卡片复制一份实现无缝滚动
const carouselCards = computed(() => [...stickerCards.value, ...stickerCards.value])

// 走马灯动画控制
const carouselOffset = ref(0)
const isPaused = ref(false)
let animFrame = null
const cardWidth = 280 + 20 // 卡片宽度 + gap
const totalWidth = computed(() => stickerCards.value.length * cardWidth)

const carouselStyle = computed(() => ({
  transform: `translateX(${-carouselOffset.value}px)`,
}))

function animateCarousel() {
  if (!isPaused.value) {
    carouselOffset.value += 0.5 // 滚动速度
    // 当偏移超过原始卡片总宽度时，重置到起点（无缝循环）
    if (carouselOffset.value >= totalWidth.value) {
      carouselOffset.value = 0
    }
  }
  animFrame = requestAnimationFrame(animateCarousel)
}

onMounted(() => {
  animFrame = requestAnimationFrame(animateCarousel)
})

onBeforeUnmount(() => {
  if (animFrame) cancelAnimationFrame(animFrame)
})

// 点击卡片搜索并播放对应歌曲
async function handleCardPlay(card) {
  if (card.loading) return
  // 在原始数组中找到对应卡片并设置 loading
  const original = stickerCards.value.find(c => c.searchKey === card.searchKey)
  if (original) original.loading = true
  
  try {
    const { data } = await cloudsearch(card.searchKey, 1, 5, 0)
    const songs = data?.result?.songs || []
    if (songs.length > 0) {
      const song = songs[0]
      player.playSong({
        id: song.id,
        name: song.name,
        song_name: song.name,
        artist: song.ar?.map(a => a.name).join(' / ') || card.artist,
        album: song.al?.name || '',
        cover_url: song.al?.picUrl || card.img,
        duration: song.dt || 0,
      })
    } else {
      alert(`未找到「${card.title}」相关歌曲`)
    }
  } catch (err) {
    console.error('搜索歌曲失败:', err)
  } finally {
    if (original) original.loading = false
  }
}


// ===================== 热门标签搜索 =====================

const musicTags = ['流行', '古典', '电子', '嘻哈', '摇滚', '蓝调', '民谣', 'R&B', '冥想', '重金属', '朋克', '爵士']
const activeTag = ref('')
const tagSongs = ref([])
const tagLoading = ref(false)

async function handleTagClick(tag) {
  if (activeTag.value === tag) {
    // 再次点击同一个标签则关闭
    activeTag.value = ''
    tagSongs.value = []
    return
  }
  activeTag.value = tag
  tagLoading.value = true
  tagSongs.value = []
  try {
    const { data } = await cloudsearch(tag, 1, 10, 0)
    tagSongs.value = data?.result?.songs || []
  } catch (err) {
    console.error('搜索标签歌曲失败:', err)
  } finally {
    tagLoading.value = false
  }
}

function playTagSong(song) {
  player.playSong({
    id: song.id,
    name: song.name,
    song_name: song.name,
    artist: song.ar?.map(a => a.name).join(' / ') || '',
    album: song.al?.name || '',
    cover_url: song.al?.picUrl || '/img/cd_tou.png',
    duration: song.dt || 0,
  })
}

function formatTime(ms) {
  if (!ms) return '--:--'
  const sec = Math.floor(ms / 1000)
  const m = Math.floor(sec / 60)
  const s = (sec % 60).toString().padStart(2, '0')
  return `${m}:${s}`
}


// ===================== 每周榜单跳转 =====================

function goToRanking() {
  router.push({ name: 'ranking' })
}


// ===================== 侧边栏 Tab 数据 =====================

const activeTab = ref('most')
const tabLoading = ref(false)

const tabData = ref({
  most: [],
  popular: [],
  recent: [],
  random: []
})

// 映射函数：将 cloudsearch 得到的 song 转为统一格式
function mapSongToTabItem(song) {
  return {
    id: song.id,
    title: song.name,
    desc: song.ar?.map(a => a.name).join(' / ') || '未知歌手',
    img: song.al?.picUrl || '/img/cd_tou.png',
    rawSong: song
  }
}

async function fetchTabDynamicData() {
  tabLoading.value = true
  try {
    // 并发请求四个关键字，代表：新碟上架、Popular、主播电台、入驻歌手
    const [resMost, resPopular, resRecent, resRandom] = await Promise.allSettled([
      cloudsearch('2024 新音乐', 1, 4, 0),
      cloudsearch('热歌榜', 1, 4, 0),
      cloudsearch('电台 推荐', 1, 4, 0),
      cloudsearch('华语 男歌手', 1, 4, 0)
    ])

    if (resMost.status === 'fulfilled' && resMost.value.data?.result?.songs) {
      tabData.value.most = resMost.value.data.result.songs.map(mapSongToTabItem)
    }
    if (resPopular.status === 'fulfilled' && resPopular.value.data?.result?.songs) {
      tabData.value.popular = resPopular.value.data.result.songs.map(mapSongToTabItem)
    }
    if (resRecent.status === 'fulfilled' && resRecent.value.data?.result?.songs) {
      tabData.value.recent = resRecent.value.data.result.songs.map(mapSongToTabItem)
    }
    if (resRandom.status === 'fulfilled' && resRandom.value.data?.result?.songs) {
      tabData.value.random = resRandom.value.data.result.songs.map(mapSongToTabItem)
    }
  } catch (err) {
    console.error('获取侧边栏 Tab 数据失败', err)
  } finally {
    tabLoading.value = false
  }
}

function playDynamicSong(item) {
  if (!item.rawSong) return
  player.playSong({
    id: item.rawSong.id,
    name: item.rawSong.name,
    song_name: item.rawSong.name,
    artist: item.rawSong.ar?.map(a => a.name).join(' / ') || '',
    album: item.rawSong.al?.name || '',
    cover_url: item.rawSong.al?.picUrl || '/img/cd_tou.png',
    duration: item.rawSong.dt || 0,
  })
}

onMounted(() => {
  fetchTabDynamicData()
})
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css?family=Montserrat:400,700');
@import url('https://fonts.googleapis.com/css?family=Shadows+Into+Light');
@import url('https://fonts.googleapis.com/css?family=Roboto+Slab');

/* --------- 覆盖基础变量 --------- */
.original-home-view {
  font-family: "Roboto Slab", "Helvetica Neue", Helvetica, Arial, sans-serif;
  color: #333333;
  margin: calc(var(--space-xl) * -1); /* 兼容外层结构 */
  background: #ddd; /* 原版浅灰底色 */
}

a {
  color: #FD4239;
  text-decoration: none;
  transition: all .2s ease-in-out;
}
a:hover { color: #9F0005; }
p { letter-spacing: 1px; }
h1, h2, h3, h4, h5 {
  font-family: Montserrat, "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-weight: 700;
  text-transform: uppercase;
  margin-top: 0;
}

.clearfix:after { content: '\0020'; display: block; clear: both; visibility: hidden; width: 0; height: 0; }
.f-right { float: right; }

/* --------- 布局网格仿真 (Bootstrap Grid) --------- */
.container {
  width: 100%;
  max-width: 1140px;
  margin: 0 auto;
  padding: 0 15px;
}
.row {
  display: flex;
  flex-wrap: wrap;
  margin: 0 -15px;
}
.col-md-3 { width: 25%; padding: 0 15px; }
.col-md-4 { width: 33.3333%; padding: 0 15px; }
.col-md-8 { width: 66.6666%; padding: 0 15px; }
.col-md-5 { width: 41.6666%; padding: 0 15px; }
.col-md-7 { width: 58.3333%; padding: 0 15px; }
.col-md-6 { width: 50%; padding: 0 15px; }
.col-xs-4 { width: 33.3333%; padding: 0 5px; }

/* --------- Header --------- */
#page-top {
  position: relative;
  height: 650px;
  overflow: hidden;
  text-align: center;
  color: #fff;
}
#header-video {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  z-index: 1;
}
.wrap-header {
  position: relative;
  z-index: 2;
  background-color: rgba(0,0,0,0.5);
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-direction: column;
}
.intro-text { padding-top: 100px; padding-bottom: 60px; }
.intro-lead-in {
  font-family: 'Shadows Into Light', cursive;
  font-size: 45px;
  font-style: italic;
  margin-bottom: 20px;
}
.intro-heading {
  font-family: 'Shadows Into Light', "Helvetica Neue", Helvetica, sans-serif;
  font-size: 50px;
  font-weight: 700;
}
.header-btns { margin-top: 30px; }
.btn {
  transition: all .2s; outline: none; text-decoration: none; border-radius: 6px; 
  padding: 10px 15px; font-weight: bold; margin: 10px; display: inline-block;
}
.btn-1 { background-color: #FD4239; color: #fff; border: 3px solid transparent; }
.btn-1:hover { border-color: #FD4239; background: transparent; color: #FD4239; }
.btn-2 { background-color: transparent; border: 3px solid #fff; color: #fff; }
.btn-2:hover { background: #fff; color: #333; border-color: transparent; }
.btn-3 { color: #fff; background-color: #FD4239; min-width: 110px; text-align: center; }
.btn-3:hover { background-color: #333; color: #fff; }

/* --------- 渐变线条 --------- */
.gradient-line div { float: left; height: 5px; width: 20%; }

/* --------- Content / Team --------- */
.index-page { padding: 70px 0; background: #ddd; }
.team, .event, article, .widget {
  background: url(/img/main-bg.jpg) repeat;
  color: #fff;
  border-radius: 4px;
  padding: 20px 30px;
  margin-bottom: 30px;
}
.team { text-align: center; }
.team h2 { margin-bottom: 30px; font-size: 45px; }

/* ===================== 走马灯卡片 ===================== */
.carousel-wrapper {
  overflow: hidden;
  position: relative;
  padding: 20px 0;
}

.carousel-wrapper::before,
.carousel-wrapper::after {
  content: '';
  position: absolute;
  top: 0;
  bottom: 0;
  width: 60px;
  z-index: 10;
  pointer-events: none;
}
.carousel-wrapper::before {
  left: 0;
  background: linear-gradient(to right, rgba(30,30,30,0.9), transparent);
}
.carousel-wrapper::after {
  right: 0;
  background: linear-gradient(to left, rgba(30,30,30,0.9), transparent);
}

.carousel-track {
  display: flex;
  gap: 20px;
  will-change: transform;
}

.carousel-card {
  width: 280px;
  height: 360px;
  flex-shrink: 0;
  perspective: 800px;
  cursor: pointer;
}

.card-inner {
  position: relative;
  width: 100%;
  height: 100%;
  transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
  transform-style: preserve-3d;
}

.carousel-card:hover .card-inner {
  transform: rotateY(180deg);
}

.card-front,
.card-back {
  position: absolute;
  inset: 0;
  backface-visibility: hidden;
  border-radius: 12px;
  overflow: hidden;
}

.card-front {
  z-index: 2;
}

.card-front img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.4s ease;
}

.carousel-card:hover .card-front img {
  transform: scale(1.05);
}

.card-overlay {
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.35);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s;
}

.carousel-card:hover .card-overlay {
  opacity: 1;
}

.card-play-icon {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: rgba(253, 66, 57, 0.9);
  color: #fff;
  font-size: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 20px rgba(253, 66, 57, 0.4);
  transition: transform 0.3s;
}

.carousel-card:hover .card-play-icon {
  transform: scale(1.1);
}

.card-back {
  transform: rotateY(180deg);
  background: linear-gradient(135deg, #1a1a2e, #16213e);
  padding: 24px 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  border: 1px solid rgba(253, 66, 57, 0.3);
}

.card-back h3 {
  font-family: 'Shadows Into Light', cursive;
  font-size: 22px;
  margin: 0 0 4px;
  color: #FD4239;
  text-transform: none;
}

.card-artist {
  font-size: 12px;
  color: #aaa;
  margin-bottom: 16px;
}

.card-lyrics {
  flex: 1;
  overflow: hidden;
}

.card-lyrics p {
  font-size: 12px;
  line-height: 1.8;
  color: #ccc;
  margin: 0;
}

.card-play-hint {
  font-size: 13px;
  color: #FD4239;
  margin-top: 12px;
  padding: 6px 16px;
  border: 1px solid rgba(253, 66, 57, 0.4);
  border-radius: 20px;
  transition: all 0.2s;
}

.carousel-card:hover .card-play-hint {
  background: #FD4239;
  color: #fff;
}

/* 加载中状态 */
.carousel-card.is-loading .card-inner {
  opacity: 0.6;
  pointer-events: none;
}

.carousel-card.is-loading .card-play-icon {
  animation: pulse-loading 1s ease-in-out infinite;
}

@keyframes pulse-loading {
  0%, 100% { transform: scale(1); opacity: 1; }
  50% { transform: scale(0.9); opacity: 0.5; }
}


/* --------- Article --------- */
article { padding: 10px 30px 20px; }
.art-header { padding: 5px 0px; border-bottom: 1px solid rgba(255,255,255,0.1); margin-bottom: 15px; }
.art-header h2 { font-size: 25px; margin-bottom: 5px; }
.art-header .info { margin: 5px 0 10px 0; font-size: 13px; color: #aaa; }
.art-header .info a { color: #FD4239; }
.art-content img { border-radius: 4px; display: block; width: 100%; margin-bottom: 15px; }

.img-grid { display: flex; flex-wrap: wrap; gap: 5px; }
.img-grid a { width: calc(50% - 5px); transition: transform 0.2s, box-shadow 0.2s; }
.img-grid a:hover { transform: translateY(-3px); box-shadow: 0 6px 20px rgba(0,0,0,0.3); }

/* --------- Widget / Sidebar --------- */
.widget { padding: 10px 20px; border-radius: 6px; }
.widget .heading { border-bottom: 1px solid #333; margin: 20px 0; padding-bottom: 10px; }
.widget .heading h4 { font-size: 20px; margin: 0; }
.widget .content { margin-top: 20px; }

/* ===== 热门标签样式 ===== */
.wid-tags a {
  display: inline-block; margin: 5px; background: #FD4239; color: #fff; 
  padding: 5px 10px; border: 1px solid transparent; transition: all .2s;
  cursor: pointer;
}
.wid-tags a:hover { background: #fff; color: #FD4239; border-color: #FD4239; }
.wid-tags a.tag-active {
  background: #fff;
  color: #FD4239;
  border-color: #FD4239;
  box-shadow: 0 0 8px rgba(253, 66, 57, 0.4);
}

/* 标签搜索结果 */
.tag-results {
  margin-top: 16px;
  background: rgba(0,0,0,0.3);
  border-radius: 8px;
  padding: 12px;
  animation: fadeSlideIn 0.3s ease;
}

@keyframes fadeSlideIn {
  from { opacity: 0; transform: translateY(-8px); }
  to { opacity: 1; transform: translateY(0); }
}

.tag-results-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.tag-results-header h5 {
  margin: 0;
  font-size: 14px;
  color: #FD4239;
  text-transform: none;
}

.tag-close {
  background: none;
  border: none;
  color: #aaa;
  font-size: 16px;
  cursor: pointer;
  padding: 4px 8px;
  border-radius: 4px;
  transition: all 0.2s;
}
.tag-close:hover {
  background: rgba(255,255,255,0.1);
  color: #fff;
}

.tag-loading {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 20px 0;
  color: #aaa;
  font-size: 13px;
}

.tag-spinner {
  width: 18px;
  height: 18px;
  border: 2px solid rgba(255,255,255,0.2);
  border-top-color: #FD4239;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin { to { transform: rotate(360deg); } }

.tag-songs-list {
  max-height: 400px;
  overflow-y: auto;
}

.tag-songs-list::-webkit-scrollbar { width: 4px; }
.tag-songs-list::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.2); border-radius: 4px; }

.tag-song-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 6px;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.2s;
}

.tag-song-item:hover {
  background: rgba(255,255,255,0.08);
}

.tag-song-idx {
  width: 20px;
  text-align: center;
  font-size: 12px;
  color: #888;
  flex-shrink: 0;
}

.tag-song-cover {
  width: 40px;
  height: 40px;
  border-radius: 4px;
  object-fit: cover;
  flex-shrink: 0;
}

.tag-song-info {
  flex: 1;
  min-width: 0;
}

.tag-song-name {
  font-size: 13px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  margin: 0;
  color: #eee;
}

.tag-song-artist {
  font-size: 11px;
  color: #888;
  margin: 2px 0 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.tag-song-dur {
  font-size: 12px;
  color: #888;
  flex-shrink: 0;
  font-variant-numeric: tabular-nums;
}

.tag-empty {
  text-align: center;
  padding: 20px;
  color: #888;
  font-size: 13px;
}


/* Tabs */
.nav-tabs {
  display: flex; list-style: none; padding: 0; margin: 0; border-bottom: 1px solid #333;
}
.nav-tabs li {
  padding: 10px; cursor: pointer; border-bottom: 2px solid transparent;
  font-size: 13px; color: #aaa;
}
.nav-tabs li.active { color: #fff; background: none; border-bottom-color: #FD4239; }
.wid-posts .post { margin-top: 15px; display: flex; align-items: center; border-bottom: 1px solid transparent; padding-bottom: 10px;}
.wid-posts .post:hover { border-bottom: 1px solid #F69087; }
.wid-posts img { width: 80px; height: 80px; object-fit: cover; margin-right: 15px; flex-shrink: 0; display: block; }
.wid-posts .wrapper h5 { font-size: 16px; margin: 0 0 5px 0; }
.wid-posts .wrapper h5 a { color: #fff; }
.wid-posts .wrapper p { font-size: 13px; color: #aaa; margin: 0; }

/* ===== 小碎片动态滚动 ===== */
.gallery-scroll-container {
  display: flex;
  gap: 8px;
  height: 380px;
  overflow: hidden;
  border-radius: 8px;
  margin-top: 16px;
  position: relative;
}

.gallery-scroll-container::before,
.gallery-scroll-container::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  height: 40px;
  z-index: 5;
  pointer-events: none;
}
.gallery-scroll-container::before {
  top: 0;
  background: linear-gradient(to bottom, rgba(30,30,30,0.95), transparent);
}
.gallery-scroll-container::after {
  bottom: 0;
  background: linear-gradient(to top, rgba(30,30,30,0.95), transparent);
}

.gallery-column {
  flex: 1;
  overflow: hidden;
  position: relative;
}

.scroll-inner {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.scroll-up .scroll-inner {
  animation: scrollUp 20s linear infinite;
}

.scroll-down .scroll-inner {
  animation: scrollDown 20s linear infinite;
}

.scroll-up.slow .scroll-inner {
  animation-duration: 25s;
}

/* hover 时暂停全部列滚动 */
.gallery-scroll-container:hover .scroll-inner {
  animation-play-state: paused;
}

.gallery-column img {
  width: 100%;
  display: block;
  border-radius: 6px;
  transition: transform 0.4s ease, filter 0.4s ease, box-shadow 0.4s ease;
  cursor: pointer;
}

.gallery-column img:hover {
  transform: scale(1.08);
  filter: brightness(1.2) saturate(1.2);
  box-shadow: 0 4px 20px rgba(253, 66, 57, 0.4);
  z-index: 10;
  position: relative;
}

@keyframes scrollUp {
  0% { transform: translateY(0); }
  100% { transform: translateY(-50%); }
}

@keyframes scrollDown {
  0% { transform: translateY(-50%); }
  100% { transform: translateY(0); }
}

.event-date { margin-bottom: 15px; line-height: 1; }
.event-text h5 {
  font-size: 16px; line-height: 1.6; font-weight: normal; color: #ccc;
  text-transform: none; text-align: left;
}

.tab-loading-overlay {
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(40,40,40,0.6);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 10;
  border-radius: 4px;
}
.post:hover img {
  transform: scale(1.05);
}
</style>
