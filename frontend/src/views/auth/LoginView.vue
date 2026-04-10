<template>
  <div class="auth-page">
    <div class="auth-card">
      <div class="auth-logo">♪</div>
      <h1 class="auth-title">登录音纪</h1>
      <p class="auth-sub">欢迎回来，请登录您的账号</p>

      <form class="auth-form" @submit.prevent="handleLogin">
        <div class="form-group">
          <label class="form-label">用户名</label>
          <input
            id="login-username"
            v-model="form.username"
            class="input"
            type="text"
            placeholder="请输入用户名"
            required
          />
        </div>
        <div class="form-group">
          <label class="form-label">密码</label>
          <input
            id="login-password"
            v-model="form.password"
            class="input"
            type="password"
            placeholder="请输入密码"
            required
          />
        </div>

        <p class="form-error" v-if="error">{{ error }}</p>

        <button class="btn btn-primary auth-submit" type="submit" :disabled="loading">
          {{ loading ? '登录中...' : '登录' }}
        </button>
      </form>

      <p class="auth-footer">
        <RouterLink to="/forgot-password" class="auth-link forgot-link">忘记密码？</RouterLink>
      </p>
      <p class="auth-footer">
        还没有账号？
        <RouterLink to="/register" class="auth-link">立即注册</RouterLink>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '../../store/user'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const form = ref({ username: '', password: '' })
const loading = ref(false)
const error = ref('')

async function handleLogin() {
  loading.value = true
  error.value = ''
  try {
    await userStore.doLogin(form.value)
    const redirect = route.query.redirect || '/'
    router.push(redirect)
  } catch (e) {
    error.value = e.response?.data?.detail || '登录失败，请检查用户名或密码'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(ellipse at 50% 0%, rgba(138, 154, 134, 0.15) 0%, var(--color-bg) 70%);
  padding: var(--space-xl);
}

.auth-card {
  width: 100%;
  max-width: 400px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: var(--space-xl);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-md);
  box-shadow: var(--shadow-md);
}

.auth-logo {
  width: 56px;
  height: 56px;
  background: var(--color-primary-light);
  color: var(--color-surface);
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  box-shadow: var(--shadow-glow);
}

.auth-title {
  font-size: 24px;
  font-weight: 700;
}

.auth-sub {
  font-size: 14px;
  color: var(--color-text-secondary);
  margin-top: -8px;
}

.auth-form {
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
  margin-top: var(--space-sm);
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-label {
  font-size: 13px;
  font-weight: 500;
  color: var(--color-text-secondary);
}

.form-error {
  color: var(--color-accent);
  font-size: 13px;
  text-align: center;
}

.auth-submit {
  width: 100%;
  justify-content: center;
  padding: 12px;
  font-size: 15px;
  margin-top: var(--space-sm);
}

.auth-footer {
  font-size: 14px;
  color: var(--color-text-muted);
  margin-top: var(--space-sm);
}

.auth-link {
  color: var(--color-primary-light);
  font-weight: 500;
}
.auth-link:hover {
  text-decoration: underline;
}

.forgot-link {
  color: var(--color-text-secondary);
  font-size: 13px;
}
.forgot-link:hover {
  color: var(--color-primary-light);
}
</style>
