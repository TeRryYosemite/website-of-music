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
  </div>
</template>

<script setup>
import SideBar from './SideBar.vue'
import MusicPlayer from './MusicPlayer.vue'
import { useUserStore } from '../../store/user'
import { onMounted } from 'vue'

const userStore = useUserStore()

onMounted(() => {
  // 应用加载时静默拉取用户信息
  userStore.fetchProfile()
})
</script>
