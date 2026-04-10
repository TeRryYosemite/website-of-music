/**
 * Vue Router 路由配置
 */
import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../store/user'

const routes = [
  {
    path: '/',
    component: () => import('../components/layout/AppLayout.vue'),
    children: [
      {
        path: '',
        name: 'home',
        component: () => import('../views/HomeView.vue'),
        meta: { title: '发现音乐' },
      },
      {
        path: 'search',
        name: 'search',
        component: () => import('../views/SearchView.vue'),
        meta: { title: '搜索' },
      },
      {
        path: 'personal-fm',
        name: 'personal-fm',
        component: () => import('../views/PersonalFmView.vue'),
        meta: { title: '私人 FM', requiresAuth: true },
      },
      {
        path: 'ranking',
        name: 'ranking',
        component: () => import('../views/RankingView.vue'),
        meta: { title: '排行榜' },
      },
      {
        path: 'playlist/:id',
        name: 'playlist',
        component: () => import('../views/PlaylistView.vue'),
        meta: { title: '歌单详情' },
      },
      {
        path: 'my-playlist/:id',
        name: 'my-playlist',
        component: () => import('../views/MyPlaylistView.vue'),
        meta: { title: '我的歌单', requiresAuth: true },
      },
      {
        path: 'my-liked-songs',
        name: 'my-liked-songs',
        component: () => import('../views/MyLikedSongsView.vue'),
        meta: { title: '我喜欢的音乐', requiresAuth: true },
      },
      {
        path: 'my-favorites',
        name: 'my-favorites',
        component: () => import('../views/MyFavoritesView.vue'),
        meta: { title: '我的收藏', requiresAuth: true },
      },
      {
        path: 'recent-play',
        name: 'recent-play',
        component: () => import('../views/RecentPlayView.vue'),
        meta: { title: '最近播放', requiresAuth: true },
      },
      {
        path: 'artist/:id',
        name: 'artist',
        component: () => import('../views/ArtistView.vue'),
        meta: { title: '歌手详情' },
      },
      {
        path: 'profile',
        name: 'profile',
        component: () => import('../views/ProfileView.vue'),
        meta: { title: '我的', requiresAuth: true },
      },
      {
        path: 'admin',
        name: 'admin',
        component: () => import('../views/AdminManageView.vue'),
        meta: { title: '后台管理', requiresAuth: true },
      },
    ],
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('../views/auth/LoginView.vue'),
    meta: { title: '登录', guestOnly: true },
  },
  {
    path: '/register',
    name: 'register',
    component: () => import('../views/auth/RegisterView.vue'),
    meta: { title: '注册', guestOnly: true },
  },
  {
    path: '/forgot-password',
    name: 'forgot-password',
    component: () => import('../views/auth/ForgotPasswordView.vue'),
    meta: { title: '找回密码' },
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/',
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

// 路由守卫
router.beforeEach((to) => {
  // 更新页面标题
  document.title = to.meta.title ? `${to.meta.title} - 音纪` : '音纪'

  const userStore = useUserStore()

  // 需要登录的页面
  if (to.meta.requiresAuth && !userStore.isLoggedIn) {
    return { name: 'login', query: { redirect: to.fullPath } }
  }

  // 已登录不能访问 login/register
  if (to.meta.guestOnly && userStore.isLoggedIn) {
    return { name: 'home' }
  }
})

export default router
