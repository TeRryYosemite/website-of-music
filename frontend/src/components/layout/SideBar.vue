<template>
  <nav class="sidebar">
    <!-- Logo -->
    <RouterLink to="/" class="sidebar-logo">
      <div class="logo-icon">♪</div>
      <span class="logo-text">云间音乐</span>
    </RouterLink>

    <!-- 主导航 -->
    <div class="sidebar-section">
      <p class="sidebar-label">发现</p>
      <ul class="sidebar-nav">
        <li v-for="item in mainNav" :key="item.path">
          <RouterLink :to="item.path" class="nav-item" :class="{ active: $route.path === item.path }">
            <span class="nav-icon">{{ item.icon }}</span>
            <span>{{ item.label }}</span>
          </RouterLink>
        </li>
      </ul>
    </div>

    <!-- 用户歌单 / 登录提示 -->
    <div class="sidebar-section sidebar-bottom">
      <template v-if="userStore.isLoggedIn">
        <p class="sidebar-label">我的歌单</p>
        <RouterLink to="/profile" class="nav-item">
          <span class="nav-icon">👤</span>
          <span>{{ userStore.user?.username }}</span>
        </RouterLink>
      </template>
      <template v-else>
        <RouterLink to="/login" class="btn btn-primary sidebar-login-btn">
          登录账号
        </RouterLink>
      </template>
    </div>
  </nav>
</template>

<script setup>
import { useUserStore } from '../../store/user'

const userStore = useUserStore()

const mainNav = [
  { path: '/', label: '发现音乐', icon: '🏠' },
  { path: '/ranking', label: '排行榜', icon: '🏆' },
  { path: '/search', label: '搜索', icon: '🔍' },
  { path: '/profile', label: '我的收藏', icon: '❤️' },
]
</script>

<style scoped>
.sidebar {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: var(--space-lg);
  gap: var(--space-lg);
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: var(--space-sm) 0;
  text-decoration: none;
}

.logo-icon {
  width: 36px;
  height: 36px;
  background: var(--color-primary-light);
  color: #fff;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
}

.logo-text {
  font-size: 18px;
  font-weight: 700;
  color: var(--color-text-primary);
  font-family: var(--font-serif);
  letter-spacing: 0.1em;
}

.sidebar-section {
  display: flex;
  flex-direction: column;
  gap: var(--space-xs);
}

.sidebar-label {
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--color-text-muted);
  padding: 0 var(--space-sm);
  margin-bottom: var(--space-xs);
}

.sidebar-nav {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-sm);
  padding: 10px var(--space-sm);
  border-radius: var(--radius-sm);
  color: var(--color-text-secondary);
  font-size: 14px;
  font-weight: 500;
  transition: all var(--transition);
  text-decoration: none;
}

.nav-item:hover,
.nav-item.active {
  background: var(--color-surface);
  color: var(--color-text-primary);
}

.nav-item.active {
  background: var(--color-surface);
  color: var(--color-primary);
  box-shadow: var(--shadow-sm);
}

.nav-icon {
  font-size: 16px;
  width: 20px;
  text-align: center;
}

.sidebar-bottom {
  margin-top: auto;
}

.sidebar-login-btn {
  width: 100%;
  justify-content: center;
  font-size: 14px;
}
</style>
