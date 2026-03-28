<template>
  <div class="auth-page">
    <div class="auth-card">
      <div class="auth-logo">♪</div>
      <h1 class="auth-title">创建账号</h1>
      <p class="auth-sub">加入云间音乐，发现好听的声音</p>

      <form class="auth-form" @submit.prevent="handleRegister">
        <div class="form-group">
          <label class="form-label">用户名</label>
          <input id="reg-username" v-model="form.username" class="input" type="text" placeholder="设置用户名" required />
        </div>
        <div class="form-group">
          <label class="form-label">邮箱</label>
          <input id="reg-email" v-model="form.email" class="input" type="email" placeholder="输入邮箱" required />
        </div>
        <div class="form-group">
          <label class="form-label">密码</label>
          <input id="reg-password" v-model="form.password" class="input" type="password" placeholder="设置密码（至少8位）" required />
        </div>
        <div class="form-group">
          <label class="form-label">确认密码</label>
          <input id="reg-password2" v-model="form.password2" class="input" type="password" placeholder="再次输入密码" required />
        </div>

        <p class="form-error" v-if="error">{{ error }}</p>
        <p class="form-success" v-if="success">注册成功！正在跳转...</p>

        <button class="btn btn-primary auth-submit" type="submit" :disabled="loading">
          {{ loading ? '注册中...' : '注册' }}
        </button>
      </form>

      <p class="auth-footer">
        已有账号？
        <RouterLink to="/login" class="auth-link">立即登录</RouterLink>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../../store/user'

const router = useRouter()
const userStore = useUserStore()

const form = ref({ username: '', email: '', password: '', password2: '' })
const loading = ref(false)
const error = ref('')
const success = ref(false)

async function handleRegister() {
  if (form.value.password !== form.value.password2) {
    error.value = '两次密码不一致'
    return
  }
  loading.value = true
  error.value = ''
  try {
    await userStore.doRegister(form.value)
    success.value = true
    setTimeout(() => router.push('/login'), 1500)
  } catch (e) {
    const data = e.response?.data
    error.value = data?.username?.[0] || data?.email?.[0] || data?.password?.[0] || '注册失败，请重试'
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

.auth-title { font-size: 24px; font-weight: 700; }
.auth-sub { font-size: 14px; color: var(--color-text-secondary); margin-top: -8px; }

.auth-form {
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
  margin-top: var(--space-sm);
}

.form-group { display: flex; flex-direction: column; gap: 6px; }
.form-label { font-size: 13px; font-weight: 500; color: var(--color-text-secondary); }
.form-error { color: var(--color-accent); font-size: 13px; text-align: center; }
.form-success { color: #10b981; font-size: 13px; text-align: center; }

.auth-submit {
  width: 100%;
  justify-content: center;
  padding: 12px;
  font-size: 15px;
  margin-top: var(--space-sm);
}

.auth-footer { font-size: 14px; color: var(--color-text-muted); margin-top: var(--space-sm); }
.auth-link { color: var(--color-primary-light); font-weight: 500; }
.auth-link:hover { text-decoration: underline; }
</style>
