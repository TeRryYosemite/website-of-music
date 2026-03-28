/**
 * Pinia - 用户状态管理
 */
import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { login, register, getProfile } from '../api/user'

export const useUserStore = defineStore('user', () => {
  // 状态
  const user = ref(null)
  const accessToken = ref(localStorage.getItem('access_token') || null)
  const refreshTokenVal = ref(localStorage.getItem('refresh_token') || null)

  // 计算属性
  const isLoggedIn = computed(() => !!accessToken.value)

  // 登录
  async function doLogin(credentials) {
    const { data } = await login(credentials)
    accessToken.value = data.access
    refreshTokenVal.value = data.refresh
    user.value = data.user
    localStorage.setItem('access_token', data.access)
    localStorage.setItem('refresh_token', data.refresh)
    return data
  }

  // 注册
  async function doRegister(payload) {
    const { data } = await register(payload)
    return data
  }

  // 获取当前用户信息
  async function fetchProfile() {
    if (!isLoggedIn.value) return
    try {
      const { data } = await getProfile()
      user.value = data
    } catch {
      // 静默失败
    }
  }

  // 退出登录
  function logout() {
    user.value = null
    accessToken.value = null
    refreshTokenVal.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }

  return {
    user, accessToken, isLoggedIn,
    doLogin, doRegister, fetchProfile, logout,
  }
})
