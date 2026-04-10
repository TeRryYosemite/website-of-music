<template>
  <div class="auth-page">
    <div class="auth-card">
      <div class="auth-logo">♪</div>
      <h1 class="auth-title">创建账号</h1>
      <p class="auth-sub">加入音纪，发现好听的声音</p>

      <form class="auth-form" @submit.prevent="handleRegister">
        <!-- 用户名 -->
        <div class="form-group">
          <label class="form-label">用户名</label>
          <input id="reg-username" v-model="form.username" class="input" type="text" placeholder="设置用户名" required />
        </div>

        <!-- 邮箱 + 发送验证码 -->
        <div class="form-group">
          <label class="form-label">QQ 邮箱</label>
          <div class="input-with-btn">
            <input
              id="reg-email"
              v-model="form.email"
              class="input"
              type="email"
              placeholder="请输入 QQ 邮箱（如 123456@qq.com）"
              required
              @change="codeSent = false"
            />
            <button
              type="button"
              class="send-code-btn"
              :disabled="sendingCode || countdown > 0 || !form.email"
              @click="handleSendCode"
            >
              <span v-if="countdown > 0">{{ countdown }}s 后重发</span>
              <span v-else-if="sendingCode">发送中...</span>
              <span v-else>获取验证码</span>
            </button>
          </div>
        </div>

        <!-- 验证码 -->
        <div class="form-group">
          <label class="form-label">
            邮箱验证码
            <span class="code-sent-badge" v-if="codeSent">已发送至 {{ form.email }}</span>
          </label>
          <input
            id="reg-code"
            v-model="form.code"
            class="input code-input"
            type="text"
            maxlength="6"
            inputmode="numeric"
            pattern="[0-9]*"
            placeholder="请输入 6 位验证码"
            required
          />
        </div>

        <!-- 密码 -->
        <div class="form-group">
          <label class="form-label">密码</label>
          <input id="reg-password" v-model="form.password" class="input" type="password" placeholder="设置密码（至少8位）" required />
        </div>

        <!-- 确认密码 -->
        <div class="form-group">
          <label class="form-label">确认密码</label>
          <div class="input-wrap">
            <input id="reg-password2" v-model="form.password2" class="input" type="password" placeholder="再次输入密码" required />
            <span class="match-icon" v-if="form.password2">
              {{ form.password === form.password2 ? '✅' : '❌' }}
            </span>
          </div>
        </div>

        <p class="form-error" v-if="error">{{ error }}</p>
        <p class="form-success" v-if="success">🎉 注册成功！正在跳转登录...</p>

        <button class="btn btn-primary auth-submit" type="submit" :disabled="loading || !codeSent">
          {{ loading ? '注册中...' : '立即注册' }}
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
import { sendEmailCode } from '../../api/user'

const router = useRouter()
const userStore = useUserStore()

const form = ref({ username: '', email: '', code: '', password: '', password2: '' })
const loading = ref(false)
const error = ref('')
const success = ref(false)
const sendingCode = ref(false)
const codeSent = ref(false)
const countdown = ref(0)

let countdownTimer = null

async function handleSendCode() {
  if (!form.value.email) {
    error.value = '请先填写邮箱地址'
    return
  }
  sendingCode.value = true
  error.value = ''
  try {
    await sendEmailCode(form.value.email)
    codeSent.value = true
    // 开始 60 秒倒计时
    countdown.value = 60
    clearInterval(countdownTimer)
    countdownTimer = setInterval(() => {
      countdown.value--
      if (countdown.value <= 0) clearInterval(countdownTimer)
    }, 1000)
  } catch (e) {
    error.value = e.response?.data?.detail || '验证码发送失败，请重试'
  } finally {
    sendingCode.value = false
  }
}

async function handleRegister() {
  if (form.value.password !== form.value.password2) {
    error.value = '两次密码不一致'
    return
  }
  if (!form.value.code) {
    error.value = '请输入邮箱验证码'
    return
  }
  loading.value = true
  error.value = ''
  try {
    await userStore.doRegister(form.value)
    success.value = true
    clearInterval(countdownTimer)
    setTimeout(() => router.push('/login'), 1800)
  } catch (e) {
    const data = e.response?.data
    error.value = data?.detail || data?.username?.[0] || data?.email?.[0] || data?.password?.[0] || '注册失败，请重试'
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
  background: radial-gradient(ellipse at 50% 0%, rgba(43, 107, 255, 0.1) 0%, var(--color-bg) 70%);
  padding: var(--space-xl);
}

.auth-card {
  width: 100%;
  max-width: 440px;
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

/* 邮箱行：输入框 + 按钮 */
.input-with-btn {
  display: flex;
  gap: 8px;
}

.input-with-btn .input {
  flex: 1;
  min-width: 0;
}

.send-code-btn {
  flex-shrink: 0;
  padding: 0 16px;
  height: 44px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--color-primary);
  background: transparent;
  color: var(--color-primary);
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  white-space: nowrap;
}

.send-code-btn:hover:not(:disabled) {
  background: var(--color-primary);
  color: #fff;
}

.send-code-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  border-color: var(--color-border);
  color: var(--color-text-muted);
}

/* 验证码输入框 */
.code-input {
  letter-spacing: 6px;
  font-size: 20px;
  font-weight: 700;
  text-align: center;
  font-variant-numeric: tabular-nums;
}

.code-input::placeholder {
  letter-spacing: normal;
  font-size: 14px;
  font-weight: 400;
  text-align: left;
}

/* label 内的已发送 badge */
.code-sent-badge {
  display: inline-block;
  margin-left: 8px;
  padding: 2px 8px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 500;
  background: rgba(16, 185, 129, 0.12);
  color: #10b981;
  vertical-align: middle;
}

/* 密码匹配图标 */
.input-wrap {
  position: relative;
}

.match-icon {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 16px;
  pointer-events: none;
}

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
