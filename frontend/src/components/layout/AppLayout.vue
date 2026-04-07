<template>
  <div class="app-layout">
    <!-- 侧边栏 -->
    <aside class="app-sidebar">
      <SideBar />
    </aside>

    <!-- 主内容区 -->
    <main class="app-main">
      <RouterView v-slot="{ Component }">
        <Transition name="fade" mode="out-in">
          <component :is="Component" :key="$route.path" />
        </Transition>
      </RouterView>
    </main>

    <!-- 底部播放器 -->
    <footer class="app-player">
      <MusicPlayer />
    </footer>

    <!-- 全局添加到歌单模态框 -->
    <AddToPlaylistModal 
      v-model="showAddToPlaylistModal" 
      :song="currentSong"
      @added="handleSongAdded"
    />
  </div>
</template>

<script setup>
import SideBar from './SideBar.vue'
import MusicPlayer from './MusicPlayer.vue'
import AddToPlaylistModal from '../modals/AddToPlaylistModal.vue'
import { useUserStore } from '../../store/user'
import { usePlaylist } from '../../composables/usePlaylist'
import { onMounted } from 'vue'

const userStore = useUserStore()
const { currentSong, showAddToPlaylistModal } = usePlaylist()

onMounted(() => {
  // 应用加载时静默拉取用户信息
  userStore.fetchProfile()
})

function handleSongAdded(playlist) {
  console.log('歌曲已添加到歌单:', playlist.name)
}
</script>
