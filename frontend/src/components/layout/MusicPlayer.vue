<template>
  <div class="player player-glass" v-if="player.currentSong">
    <!-- 隐藏的 audio 元素 -->
    <audio
      ref="audioRef"
      :src="player.currentUrl"
      @timeupdate="onTimeUpdate"
      @loadedmetadata="onLoadedMetadata"
      @ended="onEnded"
      @canplay="onCanPlay"
    />

    <!-- 歌曲信息区 -->
    <div class="player-info">
      <!-- 带有旋转动画的封面，点击展开歌词 -->
      <div class="cover-wrapper" :class="{ 'is-playing': player.isPlaying }" @click="toggleDetail" title="展开歌词详情">
        <img
          class="player-cover"
          :src="player.currentSong.cover_url || player.currentSong.al?.picUrl || '/img/cd_tou.png'"
          :alt="player.currentSong.song_name || player.currentSong.name"
          crossorigin="anonymous"
        />
        <!-- 中心黑轴 -->
        <div class="cover-hole"></div>
      </div>
      <div class="player-meta">
        <p class="player-title">{{ player.currentSong.song_name || player.currentSong.name }}</p>
        <p class="player-artist">{{ player.currentSong.artist || player.currentSong.ar?.[0]?.name }}</p>
      </div>
    </div>

    <!-- 核心控制区 -->
    <div class="player-controls">
      <div class="controls-btns">
        <button class="ctrl-btn" @click="player.togglePlayMode()" :title="modeLabel">
          <svg v-if="player.playMode === 'sequence'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 1l4 4-4 4"></path><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><path d="M7 23l-4-4 4-4"></path><path d="M21 13v2a4 4 0 0 1-4 4H3"></path></svg>
          <svg v-else-if="player.playMode === 'repeat'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 1l4 4-4 4"></path><path d="M3 11V9a4 4 0 0 1 4-4h14"></path><path d="M7 23l-4-4 4-4"></path><path d="M21 13v2a4 4 0 0 1-4 4H3"></path><text x="10" y="16" font-size="8" fill="currentColor" stroke="none">1</text></svg>
          <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 3h5v5"></path><path d="M4 20L21 3"></path><path d="M21 16v5h-5"></path><path d="M15 15l6 6"></path><path d="M4 4l5 5"></path></svg>
        </button>

        <button class="ctrl-btn" @click="player.prevSong()" :disabled="!player.hasPrev" title="上一首">
          <svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 6h2v12H6zm3.5 6l8.5 6V6z"/></svg>
        </button>
        
        <button class="ctrl-btn play-btn" @click="player.togglePlay()" :title="player.isPlaying ? '暂停' : '播放'">
          <!-- 暂停图标 (两竖) -->
          <svg v-if="player.isPlaying" viewBox="0 0 24 24" fill="currentColor" width="24" height="24"><path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/></svg>
          <!-- 播放图标 (三角) -->
          <svg v-else viewBox="0 0 24 24" fill="currentColor" width="24" height="24" style="margin-left: 3px;"><path d="M8 5v14l11-7z"/></svg>
        </button>

        <button class="ctrl-btn" @click="player.nextSong()" :disabled="!player.hasNext" title="下一首">
          <svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 18l8.5-6L6 6v12zM16 6v12h2V6h-2z"/></svg>
        </button>

        <button 
          class="ctrl-btn" 
          :class="{ liked: currentSongLiked }" 
          @click="handleToggleLike" 
          :title="currentSongLiked ? '从我喜欢的音乐中移除' : '添加到我喜欢的音乐'"
        >
          <svg v-if="currentSongLiked" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
          <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
        </button>

        <button class="ctrl-btn" @click="handleAddToPlaylist" title="添加到歌单">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 5v14M5 12h14"></path></svg>
        </button>
      </div>

      <!-- 进度条区 -->
      <div class="progress-bar-wrap">
        <span class="time-label">{{ formatTime(player.currentTime) }}</span>
        <div class="progress-bar" @mousedown="onProgressMouseDown" @mousemove="onProgressMouseMove" @mouseup="onProgressMouseUp" @mouseleave="onProgressMouseUp" ref="progressRef">
          <div class="progress-bar-bg">
            <div class="progress-bar-fill" :style="{ width: progressPercent + '%' }">
              <div class="progress-thumb" />
            </div>
          </div>
        </div>
        <span class="time-label">{{ formatTime(player.duration) }}</span>
      </div>
    </div>

    <!-- 音量与其他 -->
    <div class="player-extra">
      <div class="volume-wrap">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18">
          <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
          <path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path>
        </svg>
        <div class="volume-slider-container" @mousedown="onVolMouseDown" @mousemove="onVolMouseMove" @mouseup="onVolMouseUp" @mouseleave="onVolMouseUp" ref="volRef">
          <div class="volume-bar-bg">
            <div class="volume-bar-fill" :style="{ width: (player.volume * 100) + '%' }">
              <div class="volume-thumb" />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- 无歌曲时的空状态 -->
  <div class="player player-empty player-glass" v-else>
    <p class="player-hint serif-text">♪ 让音符在空气中静静流淌...</p>
  </div>

  <!-- 独立的全屏歌词详情层 —— 传送到 body 以脱离 overflow:hidden 父级 -->
  <Teleport to="body">
  <transition name="slide-up">
    <div class="lyric-overlay" v-if="isDetailShow && player.currentSong" @click.self="toggleDetail">
      <!-- 背景模糊 -->
      <div class="lyric-bg" :style="{ backgroundImage: `url(${player.currentSong.cover_url || player.currentSong.al?.picUrl})` }"></div>
      <div class="lyric-bg-mask" @click="toggleDetail"></div>

      <!-- 顶部功能栏 -->
      <div class="lyric-header">
        <button class="close-btn" @click.stop="toggleDetail" title="收起/关闭">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 9l-7 7-7-7"></path></svg>
          <span style="font-size:14px; margin-left:8px; line-height: 24px;">收起界面</span>
        </button>
      </div>

      <!-- 核心内容区 -->
      <div class="lyric-content" @click.self="toggleDetail">
        <!-- 左侧：巨型黑胶唱片 -->
        <div class="lyric-left">
          <div class="big-record" :class="{ 'is-playing': player.isPlaying }">
            <img :src="player.currentSong.cover_url || player.currentSong.al?.picUrl || '/img/cd_tou.png'" loading="lazy" crossorigin="anonymous" />
            <div class="big-hole"></div>
          </div>
          <div class="song-meta serif-text">
            <h2>{{ player.currentSong.song_name || player.currentSong.name }}</h2>
            <p>{{ player.currentSong.artist || player.currentSong.ar?.[0]?.name }}</p>
          </div>
        </div>

        <!-- 右侧：歌词区（含自定义滑块） -->
        <div class="lyric-area" @wheel.prevent="onLyricWheel">
          <!-- 歌词文字区 -->
          <div class="lyric-right" ref="lyricWrapRef">
            <div class="lyric-scroll" :style="{ transform: `translateY(${lyricOffset}px)` }">
              <template v-if="parsedLyrics.length > 0">
                <p 
                  v-for="(line, idx) in parsedLyrics" 
                  :key="idx"
                  class="lyric-line serif-text"
                  :class="{ 'active': activeLyricIndex === idx }"
                >
                  {{ line.text }}
                </p>
              </template>
              <template v-else>
                <p class="lyric-line serif-text active" style="opacity: 0.8;">
                   {{ isLyricLoading ? '正在连接声波...' : (lyricError || '此曲暂无歌词...') }}
                </p>
              </template>
            </div>
          </div>

          <!-- 自定义竖向滑块 -->
          <div 
            class="lyric-scrollbar" 
            ref="scrollbarRef"
            v-if="parsedLyrics.length > 0"
            @mousedown.stop="onScrollbarTrackClick"
          >
            <div 
              class="lyric-scrollbar-thumb"
              :style="{ top: thumbTop + 'px', height: thumbHeight + 'px' }"
              @mousedown.stop="onThumbDragStart"
            ></div>
          </div>
        </div>
      </div>
    </div>
  </transition>
  </Teleport>
</template>

<script setup>
import { ref, computed, watch, nextTick } from 'vue'
import { usePlayerStore } from '../../store/player'
import { useLike } from '../../composables/useLike'
import { usePlaylist } from '../../composables/usePlaylist'
import { getSongLyric } from '../../api/music'

const player = usePlayerStore()
const { isLiked, toggleLike } = useLike()
const { openAddToPlaylist } = usePlaylist()

const audioRef = ref(null)
const progressRef = ref(null)
const volRef = ref(null)
const lyricWrapRef = ref(null)

let isDraggingProgress = false
let isDraggingVol = false

const isDetailShow = ref(false)
const parsedLyrics = ref([])
const activeLyricIndex = ref(0)
const lyricOffset = ref(0)
const isLyricLoading = ref(false)
const lyricError = ref('')

// 滑块相关状态
const scrollbarRef = ref(null)
const thumbHeight = ref(40)
const thumbTop = ref(0)
let isDraggingThumb = false
let dragStartY = 0
let dragStartOffset = 0
let userScrollResumeTimer = null
const isUserControlling = ref(false)

// 当前歌曲是否在"我喜欢的音乐"中
const currentSongLiked = computed(() => {
  return player.currentSong ? isLiked(player.currentSong.id) : false
})

// 切换当前歌曲的喜欢状态
async function handleToggleLike() {
  if (!player.currentSong) return
  await toggleLike({
    id: player.currentSong.id,
    name: player.currentSong.song_name || player.currentSong.name,
    ar: player.currentSong.ar || [{ name: player.currentSong.artist }],
    al: { 
      picUrl: player.currentSong.cover_url,
      name: player.currentSong.album || ''
    },
    dt: player.currentSong.duration || player.currentSong.dt,
  })
}

// 添加当前歌曲到歌单
function handleAddToPlaylist() {
  if (!player.currentSong) return
  openAddToPlaylist({
    id: player.currentSong.id,
    name: player.currentSong.song_name || player.currentSong.name,
    ar: player.currentSong.ar || [{ name: player.currentSong.artist }],
    al: { 
      picUrl: player.currentSong.cover_url,
      name: player.currentSong.album || ''
    },
    dt: player.currentSong.duration || player.currentSong.dt,
    cover_url: player.currentSong.cover_url,
  })
}

// 进度与状态
const progressPercent = computed(() => {
  if (!player.duration) return 0
  return (player.currentTime / player.duration) * 100
})

const modeLabel = computed(() => {
  const map = { sequence: '顺序循环', repeat: '单曲沉浸', shuffle: '随机漫游' }
  return map[player.playMode]
})

// === 监听与事件 ===
watch(() => player.isPlaying, (val) => {
  if (!audioRef.value) return
  if (val) {
    audioRef.value.play().catch((e) => {
      if (e.name === 'NotAllowedError') {
        // 浏览器策略拦截，用户需手动点击播放
        console.warn('[播放器] 浏览器拦截自动播放。')
        player.isPlaying = false
      }
      // AbortError 等其他错误是正常的，交由 onCanPlay 处理，不改变 isPlaying
    })
  } else {
    audioRef.value.pause()
  }
})

function onTimeUpdate() {
  if (isDraggingProgress) return // 拖拽时不因为播放器的更新而跳动
  player.currentTime = audioRef.value?.currentTime || 0
  
  if (isDetailShow.value && parsedLyrics.value.length > 0) {
    updateLyricScroll()
  }
}

// 解析常规 LRC 或纯文本歌词
function parseLyricStr(lrc) {
  if (typeof lrc !== 'string') return []
  const lines = lrc.split(/\r?\n/)
  const result = []
  let hasValidTimestamps = false
  
  for (const line of lines) {
    const rawLine = line.trim()
    if (!rawLine) continue
    
    // 检查是否有常规 lrc 时间戳 [00:15.33] 或者 [00:15]
    const matches = Array.from(rawLine.matchAll(/\[(\d{2,}):(\d{2})(?:\.(\d+))?\]/g))
    
    if (matches.length > 0) {
      hasValidTimestamps = true
      const text = rawLine.replace(/\[\d{2,}:\d{2}(?:\.\d+)?\]/g, '').trim()
      // 哪怕 text 为空也应视为间奏断句，保留时间信息（避免滚动跳跃）
      for (const match of matches) {
        if (!match) continue
        const min = parseInt(match[1]) || 0
        const sec = parseInt(match[2]) || 0
        let msStr = match[3] || '0'
        msStr = msStr.padEnd(3, '0').slice(0, 3)
        const ms = parseInt(msStr) || 0
        const time = min * 60 + sec + ms / 1000
        result.push({ time, text: text || '...' })
      }
    } else {
      // 尝试解析 yrc（例如：[16210,3460](16210,670,0)还(...)没 ）
      const yrcMatch = rawLine.match(/^\[(\d+),\d+\](.*)/)
      if (yrcMatch) {
         hasValidTimestamps = true
         const time = parseInt(yrcMatch[1]) / 1000
         // 粗略过滤掉括号属性，仅提取逐字的汉字部分
         const text = yrcMatch[2].replace(/\(\d+,\d+,\d+\)/g, '').trim()
         result.push({ time, text: text || '...' })
      } else if (!hasValidTimestamps) {
         // 当尚未遇到任何有效时间戳，视为无时间戳文本（Meta信息或全篇纯文本）
         // 赋予一个极小的时间使其置顶显示
         result.push({ time: 0, text: rawLine })
      }
    }
  }

  // 兜底：如果完全没有时间戳，给每一行造一个假时间戳以保证能当普通文本刷出来
  if (!hasValidTimestamps && result.length > 0) {
    return result.map((item, index) => ({
      time: index * 2, // 每两秒滚动一行纯文本
      text: item.text
    }))
  }
  
  return result.sort((a, b) => a.time - b.time)
}

async function fetchLyrics(id) {
  if (!id) {
    lyricError.value = "本地音源或获取失败，缺少歌曲编号"
    return
  }
  parsedLyrics.value = []
  lyricError.value = ''
  isLyricLoading.value = true
  
  try {
    let lyricRoot = null
    // 1. 尝试首选代理接口 (Django)
    try {
      const { data } = await getSongLyric(id)
      lyricRoot = data?.data || data
    } catch (e) {
      console.warn("[MusicPlayer] 后端代理接口获取失败，尝试直连 3000 端口...", e)
    }

    // 2. 备用直连：如果你本地开了网易云 Node 服务在 3000
    if (!lyricRoot || !lyricRoot.lrc) {
      try {
        const res = await fetch(`http://localhost:3000/lyric?id=${id}`)
        if (res.ok) lyricRoot = await res.json()
      } catch (err) {
        console.warn("[MusicPlayer] 直连 3000 端口也失败了", err)
      }
    }
    
    // 3. 终极分析与展示
    if (!lyricRoot) {
      lyricError.value = "所有接口均未响应（请确认后端与 NeteaseCloudMusicApi 正常运行）"
      return
    }

    if (lyricRoot?.nolyric) {
      lyricError.value = "这是纯音乐，请尽情享受旋律 ♪"
      return
    }

    const validLyric = lyricRoot?.lrc?.lyric || lyricRoot?.tlyric?.lyric || lyricRoot?.yrc?.lyric

    if (validLyric) {
      parsedLyrics.value = parseLyricStr(validLyric)
      if (parsedLyrics.value.length === 0) {
        lyricError.value = "获取到内容但被识别为纯文本（无时间戳）"
      }
    } else {
      lyricError.value = "暂未收录该歌曲的歌词信息"
    }
  } catch(e) {
    lyricError.value = "歌词渲染管线异常"
    console.error(`[MusicPlayer] 终极排错：`, e)
  } finally {
    isLyricLoading.value = false
  }
}

function updateLyricScroll() {
  const time = player.currentTime
  let idx = parsedLyrics.value.findIndex(l => l.time > time) - 1
  if (idx < 0 && parsedLyrics.value.length > 0 && time >= parsedLyrics.value[0].time) {
     idx = 0
  } 
  if (idx === -2) idx = parsedLyrics.value.length - 1
  
  if (idx !== activeLyricIndex.value) {
    activeLyricIndex.value = Math.max(0, idx)
    if (!isUserControlling.value) {
      applyLyricOffset(activeLyricIndex.value)
    }
  }
}

// 根据行号计算并应用 offset
function applyLyricOffset(idx) {
  lyricOffset.value = -(idx * 60) + 180
  updateThumbPosition(idx)
}

// 更新滑块位置
function updateThumbPosition(idx) {
  if (!scrollbarRef.value || !parsedLyrics.value.length) return
  const total = parsedLyrics.value.length
  const barH = scrollbarRef.value.clientHeight
  // 滑块高度：至少 30px，最多占 1/3
  thumbHeight.value = Math.max(30, Math.min(barH / 3, barH / total * 5))
  // 滑块位置
  const usable = barH - thumbHeight.value
  thumbTop.value = Math.round((idx / Math.max(1, total - 1)) * usable)
}

// 点击滑轨跳转
function onScrollbarTrackClick(e) {
  if (!scrollbarRef.value || !parsedLyrics.value.length) return
  const rect = scrollbarRef.value.getBoundingClientRect()
  const ratio = Math.max(0, Math.min(1, (e.clientY - rect.top) / rect.height))
  const targetIdx = Math.round(ratio * (parsedLyrics.value.length - 1))
  jumpToLyricIdx(targetIdx)
}

// 拖拽滑块开始
function onThumbDragStart(e) {
  isDraggingThumb = true
  dragStartY = e.clientY
  dragStartOffset = thumbTop.value
  isUserControlling.value = true
  clearTimeout(userScrollResumeTimer)

  const onMove = (ev) => {
    if (!isDraggingThumb || !scrollbarRef.value) return
    const barH = scrollbarRef.value.clientHeight
    const usable = barH - thumbHeight.value
    const newTop = Math.max(0, Math.min(usable, dragStartOffset + ev.clientY - dragStartY))
    thumbTop.value = newTop
    // 根据滑块位置求行号
    const ratio = usable > 0 ? newTop / usable : 0
    const idx = Math.round(ratio * (parsedLyrics.value.length - 1))
    activeLyricIndex.value = idx
    lyricOffset.value = -(idx * 60) + 180
  }

  const onUp = () => {
    isDraggingThumb = false
    document.removeEventListener('mousemove', onMove)
    document.removeEventListener('mouseup', onUp)
    // 2秒后恢复自动跟随
    userScrollResumeTimer = setTimeout(() => {
      isUserControlling.value = false
    }, 2000)
  }

  document.addEventListener('mousemove', onMove)
  document.addEventListener('mouseup', onUp)
}

// 点击某行跳转
function jumpToLyricIdx(idx) {
  isUserControlling.value = true
  clearTimeout(userScrollResumeTimer)
  activeLyricIndex.value = idx
  applyLyricOffset(idx)
  userScrollResumeTimer = setTimeout(() => {
    isUserControlling.value = false
  }, 2000)
}

// 鼠标滚轮自由滑动歌词
function onLyricWheel(e) {
  if (!parsedLyrics.value.length) return
  isUserControlling.value = true
  clearTimeout(userScrollResumeTimer)

  // 直接把滚轮位移加到 offset 上，deltaY 向下为正，歌词要向上移（offset 变小）
  lyricOffset.value -= e.deltaY * 0.8

  // 同步更新高亮行（用 offset 反推当前在哪行）
  const idx = Math.round((180 - lyricOffset.value) / 60)
  const clamped = Math.max(0, Math.min(parsedLyrics.value.length - 1, idx))
  if (clamped !== activeLyricIndex.value) {
    activeLyricIndex.value = clamped
    updateThumbPosition(clamped)
  }

  // 2 秒后恢复自动跟随
  userScrollResumeTimer = setTimeout(() => {
    isUserControlling.value = false
  }, 2000)
}

function toggleDetail() {
  isDetailShow.value = !isDetailShow.value
  if (isDetailShow.value && !parsedLyrics.value.length) {
    fetchLyrics(player.currentSong?.id)
  }
  if (isDetailShow.value) {
    nextTick(() => updateLyricScroll())
  }
}

watch(() => player.currentUrl, (url) => {
  if (!audioRef.value || !url) return
  audioRef.value.load()
  if (player.isPlaying) {
    // 注意：load() 后立刻调用 play() 会收到 AbortError，这是完全正常的浏览器行为。
    // 不要将 AbortError 视为错误，交由下面的 onCanPlay 事件来完成真正的播放启动。
    audioRef.value.play().catch((e) => {
      if (e.name === 'NotAllowedError') {
        console.warn('[播放器] 浏览器拦截自动播放。')
        player.isPlaying = false
      }
      // AbortError 不干预，等 onCanPlay 触发后会自动续播
    })
  }
  // 切换歌曲时清空并且重新请求歌词
  if (isDetailShow.value) {
    fetchLyrics(player.currentSong?.id)
  } else {
    parsedLyrics.value = [] // clear buffer
  }
})

function onLoadedMetadata() {
  player.duration = audioRef.value?.duration || 0
}

function onEnded() {
  if (player.playMode === 'repeat') {
    audioRef.value.currentTime = 0
    audioRef.value.play()
  } else {
    player.nextSong()
  }
}

function onCanPlay() {
  // audio 库准备好可播放的时候自动播放，这是切没歌后自动续播的核心钩子
  if (player.isPlaying && audioRef.value) {
    audioRef.value.play().catch((e) => {
      if (e.name === 'NotAllowedError') {
        console.warn('[播放器] onCanPlay 拦截：请手动点击播放。')
        player.isPlaying = false
      }
      // AbortError 等其他错误正常，不干预
    })
  }
}

// === 自定义拖拽进度条 ===
function calculateProgress(e) {
  if (!progressRef.value || !player.duration) return
  const rect = progressRef.value.getBoundingClientRect()
  let ratio = (e.clientX - rect.left) / rect.width
  ratio = Math.max(0, Math.min(1, ratio))
  player.currentTime = ratio * player.duration
  if (audioRef.value) audioRef.value.currentTime = player.currentTime
}

function onProgressMouseDown(e) {
  isDraggingProgress = true
  calculateProgress(e)
}
function onProgressMouseMove(e) {
  if (isDraggingProgress) calculateProgress(e)
}
function onProgressMouseUp() {
  isDraggingProgress = false
}

// === 自定义拖拽音量条 ===
function calculateVolume(e) {
  if (!volRef.value) return
  const rect = volRef.value.getBoundingClientRect()
  let ratio = (e.clientX - rect.left) / rect.width
  ratio = Math.max(0, Math.min(1, ratio))
  player.volume = ratio
  if (audioRef.value) audioRef.value.volume = ratio
}

function onVolMouseDown(e) {
  isDraggingVol = true
  calculateVolume(e)
}
function onVolMouseMove(e) {
  if (isDraggingVol) calculateVolume(e)
}
function onVolMouseUp() {
  isDraggingVol = false
}

// === 工具函数 ===
function formatTime(seconds) {
  if (!seconds || isNaN(seconds)) return '00:00'
  const m = Math.floor(seconds / 60).toString().padStart(2, '0')
  const s = Math.floor(seconds % 60).toString().padStart(2, '0')
  return `${m}:${s}`
}
</script>

<style scoped>
/* 播放器主容器：毛玻璃与弥散阴影 */
.player {
  display: flex;
  align-items: center;
  gap: var(--space-xl);
  height: var(--player-height);
  padding: 0 40px;
  position: relative;
  z-index: 100;
  transition: all 0.3s ease;
}

.player-glass {
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(25px) saturate(180%);
  border-top: 1px solid rgba(0, 0, 0, 0.05);
  box-shadow: 0 -10px 40px rgba(0, 0, 0, 0.03);
}

.player-empty {
  justify-content: center;
}

.player-hint {
  color: var(--color-text-muted);
  font-size: 15px;
  letter-spacing: 2px;
}

/* --- 歌曲信息：旋转的黑胶唱片风 --- */
.player-info {
  display: flex;
  align-items: center;
  gap: 16px;
  min-width: 260px;
  flex: 0 0 auto;
}

.cover-wrapper {
  position: relative;
  width: 56px;
  height: 56px;
  border-radius: 50%;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  overflow: hidden;
  background: #111;
  animation: spin 12s linear infinite;
  animation-play-state: paused; /* 默认暂停 */
  display: flex;
  align-items: center;
  justify-content: center;
}
.cover-wrapper.is-playing {
  animation-play-state: running; /* 播放时旋转 */
}

/* 唱片旋转动画 */
@keyframes spin {
  100% { transform: rotate(360deg); }
}

.player-cover {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
  opacity: 0.9;
}
.cover-hole {
  position: absolute;
  width: 12px;
  height: 12px;
  background: rgba(255,255,255,0.9);
  border: 4px solid #111;
  border-radius: 50%;
  z-index: 2;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
}

.player-meta {
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.player-title {
  font-size: 15px;
  font-weight: 600;
  color: var(--color-text-primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 180px;
  margin-bottom: 4px;
}

.player-artist {
  font-size: 12px;
  color: var(--color-text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* --- 控制区：文艺SVG 图标组 --- */
.player-controls {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.controls-btns {
  display: flex;
  align-items: center;
  gap: 24px;
}

.ctrl-btn {
  background: none;
  border: none;
  color: var(--color-text-secondary);
  cursor: pointer;
  padding: 8px;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
}
.ctrl-btn svg {
  width: 20px;
  height: 20px;
}
.ctrl-btn:hover {
  color: var(--color-primary);
  transform: scale(1.1);
}
.ctrl-btn:disabled {
  opacity: 0.3;
  cursor: not-allowed;
  transform: none;
}

.ctrl-btn.liked {
  color: #ec4141;
}

.play-btn {
  width: 50px;
  height: 50px;
  background: var(--color-primary);
  color: #fff !important;
  border-radius: 50%;
  box-shadow: 0 8px 20px rgba(var(--color-primary-rgb, 212, 115, 105), 0.3);
  transition: all 0.4s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.play-btn:hover {
  background: var(--color-accent);
  box-shadow: 0 10px 25px rgba(var(--color-primary-rgb, 212, 115, 105), 0.4);
  transform: scale(1.08);
}
.play-btn svg { width: 24px; height: 24px; }

/* --- 进度条 --- */
.progress-bar-wrap {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  width: 100%;
  max-width: 600px;
}

.time-label {
  font-family: 'Times New Roman', Times, serif;
  font-size: 11px;
  color: var(--color-text-muted);
  width: 40px;
  text-align: center;
  flex-shrink: 0;
  letter-spacing: 1px;
}

.progress-bar {
  flex: 1;
  cursor: pointer;
  padding: 10px 0; /* 扩大热区 */
  position: relative;
}

.progress-bar-bg {
  height: 3px;
  background: rgba(0,0,0,0.06);
  border-radius: 2px;
  position: relative;
  transition: height 0.2s ease;
}

.progress-bar:hover .progress-bar-bg { height: 5px; }

.progress-bar-fill {
  height: 100%;
  background: var(--color-primary);
  border-radius: 2px;
  position: relative;
  /* 拖拽时为了跟随顺滑，不加宽度的 transition */
}

.progress-thumb {
  position: absolute;
  right: -5px;
  top: 50%;
  transform: translateY(-50%) scale(0);
  width: 10px;
  height: 10px;
  background: #fff;
  border: 2px solid var(--color-primary);
  border-radius: 50%;
  box-shadow: 0 2px 5px rgba(0,0,0,0.2);
  transition: transform 0.2s cubic-bezier(0.2, 0.8, 0.2, 1);
}

.progress-bar:hover .progress-thumb {
  transform: translateY(-50%) scale(1);
}

/* --- 音量与其他 --- */
.player-extra {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  min-width: 200px;
  gap: var(--space-md);
  flex: 0 0 auto;
}

.volume-wrap {
  display: flex;
  align-items: center;
  gap: 12px;
  color: var(--color-text-secondary);
}

.volume-slider-container {
  width: 90px;
  padding: 10px 0;
  cursor: pointer;
}

.volume-bar-bg {
  height: 3px;
  background: rgba(0,0,0,0.06);
  border-radius: 2px;
  position: relative;
  transition: height 0.2s ease;
}
.volume-slider-container:hover .volume-bar-bg { height: 5px; }

.volume-bar-fill {
  height: 100%;
  background: var(--color-text-secondary);
  border-radius: 2px;
  position: relative;
}

.volume-thumb {
  position: absolute;
  right: -5px;
  top: 50%;
  transform: translateY(-50%) scale(0);
  width: 10px;
  height: 10px;
  background: #fff;
  border-radius: 50%;
  box-shadow: 0 1px 4px rgba(0,0,0,0.2);
  transition: transform 0.2s ease;
}

.volume-slider-container:hover .volume-thumb,
.volume-slider-container:hover .volume-bar-fill {
  background: var(--color-primary);
}
.volume-slider-container:hover .volume-thumb {
  transform: translateY(-50%) scale(1);
}

/* 封面的 Hover 提示 */
.cover-wrapper {
  cursor: pointer;
  transition: box-shadow 0.3s ease;
}
.cover-wrapper:hover {
  box-shadow: 0 8px 24px rgba(0,0,0,0.3);
}
.cover-wrapper::after {
  content: '⛶';
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.5);
  border-radius: 50%;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  opacity: 0;
  transition: opacity 0.3s ease;
}
.cover-wrapper:hover::after {
  opacity: 1;
}
</style>

<!-- 歌词浮层的样式必须是非 scoped 的,因为 Teleport 到 body 后脱离了组件 scoped 范围 -->
<style>
/* === 全屏歌词遮罩面板样式 === */
.lyric-overlay {
  position: fixed;
  inset: 0;
  z-index: 9999;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: #222;
}

.lyric-bg {
  position: absolute;
  inset: -10%;
  background-size: cover;
  background-position: center;
  filter: blur(60px) brightness(0.7);
  opacity: 0.6;
  z-index: 1;
}

.lyric-bg-mask {
  position: absolute;
  inset: 0;
  background: rgba(0,0,0,0.4);
  z-index: 2;
}

.lyric-header {
  position: relative;
  z-index: 10;
  padding: 30px 40px;
  display: flex;
  justify-content: flex-start;
}

.close-btn {
  background: rgba(0,0,0,0.2);
  border: 1px solid rgba(255,255,255,0.1);
  color: #fff;
  cursor: pointer;
  padding: 8px 16px;
  border-radius: 20px;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
  display: flex;
  align-items: center;
}
.close-btn:hover {
  background: rgba(255,255,255,0.2);
  transform: translateY(-2px);
  border-color: rgba(255,255,255,0.3);
}
.close-btn svg {
  width: 24px;
  height: 24px;
  margin-top: -2px;
}

.lyric-content {
  position: relative;
  z-index: 10;
  flex: 1;
  display: flex;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
  padding-bottom: 120px;
}

/* 左侧大图信息 */
.lyric-left {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.big-record {
  width: 320px;
  height: 320px;
  border-radius: 50%;
  background: #000;
  box-shadow: 0 20px 50px rgba(0,0,0,0.5), inset 0 0 20px rgba(255,255,255,0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  animation: lyric-spin 20s linear infinite;
  animation-play-state: paused;
}
.big-record.is-playing {
  animation-play-state: running;
}
@keyframes lyric-spin {
  100% { transform: rotate(360deg); }
}
.big-record img {
  width: 70%;
  height: 70%;
  border-radius: 50%;
  object-fit: cover;
}
.big-hole {
  position: absolute;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #222;
  border: 4px solid #111;
  top: 50%; left: 50%; transform: translate(-50%, -50%);
}

.song-meta {
  margin-top: 40px;
  text-align: center;
  color: #fff;
}
.song-meta h2 {
  font-size: 32px;
  font-weight: 500;
  margin-bottom: 12px;
  letter-spacing: 2px;
}
.song-meta p {
  font-size: 16px;
  color: rgba(255,255,255,0.6);
  letter-spacing: 1px;
}

/* 歌词区容器（歌词文字 + 滑块） */
.lyric-area {
  flex: 1.2;
  display: flex;
  gap: 12px;
  height: 100%;
  overflow: hidden;
}

/* 右侧滚动歌词 */
.lyric-right {
  flex: 1;
  position: relative;
  overflow: hidden;
  height: 100%;
  mask-image: linear-gradient(to bottom, transparent 0%, black 15%, black 85%, transparent 100%);
  -webkit-mask-image: linear-gradient(to bottom, transparent 0%, black 15%, black 85%, transparent 100%);
}

.lyric-scroll {
  position: absolute;
  top: 0; left: 0; right: 0;
  padding: 0 40px;
  transition: transform 0.6s cubic-bezier(0.2, 0.8, 0.2, 1);
}

.lyric-line {
  font-size: 20px;
  color: rgba(255,255,255,0.3);
  margin: 0;
  line-height: 60px;
  min-height: 60px;
  transition: all 0.4s ease;
  letter-spacing: 1px;
  font-family: 'Noto Serif SC', 'Songti SC', serif;
}

.lyric-line.active {
  font-size: 26px;
  color: #fff;
  font-weight: 500;
  text-shadow: 0 2px 10px rgba(0,0,0,0.8);
}

/* 竖向自定义滑块 */
.lyric-scrollbar {
  width: 4px;
  flex-shrink: 0;
  height: 100%;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 4px;
  position: relative;
  cursor: pointer;
  transition: width 0.2s ease, background 0.2s ease;
  align-self: center;
}

.lyric-scrollbar:hover {
  width: 6px;
  background: rgba(255, 255, 255, 0.2);
}

.lyric-scrollbar-thumb {
  position: absolute;
  left: 0;
  right: 0;
  background: rgba(255, 255, 255, 0.6);
  border-radius: 4px;
  cursor: grab;
  transition: background 0.2s ease, left 0.2s ease, right 0.2s ease;
  min-height: 30px;
}

.lyric-scrollbar:hover .lyric-scrollbar-thumb {
  background: #fff;
}

.lyric-scrollbar-thumb:active {
  cursor: grabbing;
  background: #fff;
}


/* 上滑淡入动效 */
.slide-up-enter-active, .slide-up-leave-active {
  transition: all 0.5s cubic-bezier(0.2, 0.8, 0.2, 1);
}
.slide-up-enter-from, .slide-up-leave-to {
  opacity: 0;
  transform: translateY(100vh) scale(0.95) rotateX(20deg);
}
</style>
