<template>
  <div class="auth-page">
    <div class="auth-card">
      <!-- 顶部图标 + 标题 -->
      <div class="auth-logo">
        {{ step === 'success' ? '✓' : '🔑' }}
      </div>
      <h1 class="auth-title">
        {{ step === 'email' ? '找回密码' : step === 'reset' ? '重置密码' : '重置成功' }}
      </h1>
      <p class="auth-sub">
        {{ step === 'email' ? '请输入注册时使用的邮箱地址' : step === 'reset' ? '请填写验证码和新密码' : '密码已重置，快去登录体验吧' }}
      </p>

      <!-- 步骤 1：输入邮箱并发送验证码 -->
      <form v-if="step === 'email'" class="auth-form" @submit.prevent="handleSendCode">
        <div class="form-group">
          <label class="form-label">注册邮箱</label>
          <input
            id="forgot-email"
            v-model="email"
            class="input"
            type="email"
            placeholder="请输入你的注册邮箱"
            required
            autocomplete="email"
          />
        </div>

        <p class="form-error" v-if="error">{{ error }}</p>

        <button
          class="btn btn-primary auth-submit"
          type="submit"
          :disabled="sending || countdown > 0"
        >
          <span v-if="sending" class="btn-spinner"></span>
          {{ sending ? '发送中...' : countdown > 0 ? `重新发送 (${countdown}s)` : '发送验证码' }}
        </button>
      </form>

      <!-- 步骤 2：填写验证码 + 新密码 -->
      <form v-else-if="step === 'reset'" class="auth-form" @submit.prevent="handleReset">
        <div class="form-group">
          <label class="form-label">邮箱</label>
          <input
            class="input input-disabled"
            type="email"
            :value="email"
            disabled
          />
        </div>

        <!-- 验证码行（含重新发送） -->
        <div class="form-group">
          <label class="form-label">验证码</label>
          <div class="code-row">
            <input
              id="forgot-code"
              v-model="code"
              class="input"
              type="text"
              maxlength="6"
              placeholder="请输入 6 位验证码"
              required
              autocomplete="one-time-code"
            />
            <button
              type="button"
              class="btn btn-ghost resend-btn"
              :disabled="countdown > 0 || sending"
              @click="handleSendCode"
            >
              {{ countdown > 0 ? `${countdown}s` : '重新发送' }}
            </button>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">新密码</label>
          <div class="pw-wrap">
            <input
              id="forgot-new-password"
              v-model="newPassword"
              class="input"
              :type="showPw ? 'text' : 'password'"
              placeholder="至少 6 位"
              required
              minlength="6"
              autocomplete="new-password"
            />
            <button type="button" class="pw-toggle" @click="showPw = !showPw">
              {{ showPw ? '🙈' : '👁' }}
            </button>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">确认新密码</label>
          <div class="pw-wrap">
            <input
              id="forgot-confirm-password"
              v-model="confirmPassword"
              class="input"
              :type="showConfirmPw ? 'text' : 'password'"
              placeholder="再次输入新密码"
              required
              autocomplete="new-password"
            />
            <button type="button" class="pw-toggle" @click="showConfirmPw = !showConfirmPw">
              {{ showConfirmPw ? '🙈' : '👁' }}
            </button>
          </div>
        </div>

        <p class="form-error" v-if="error">{{ error }}</p>

        <button class="btn btn-primary auth-submit" type="submit" :disabled="loading">
          <span v-if="loading" class="btn-spinner"></span>
          {{ loading ? '重置中...' : '确认重置密码' }}
        </button>
      </form>

      <!-- 步骤 3：成功 -->
      <div v-else class="success-block">
        <p class="success-msg">你的密码已成功重置，现在可以使用新密码登录音纪了 🎵</p>
        <RouterLink to="/login" class="btn btn-primary auth-submit" style="text-decoration:none;display:flex;justify-content:center;">
          前往登录
        </RouterLink>
      </div>

      <!-- 底部链接 -->
      <p class="auth-footer" v-if="step !== 'success'">
        想起密码了？
        <RouterLink to="/login" class="auth-link">返回登录</RouterLink>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

// 步骤状态：'email' | 'reset' | 'success'
const step = ref('email')

const email = ref('')
const code = ref('')
const newPassword = ref('')
const confirmPassword = ref('')

const sending = ref(false)
const loading = ref(false)
const error = ref('')
const countdown = ref(0)

const showPw = ref(false)
const showConfirmPw = ref(false)

let countdownTimer = null

/** 启动倒计时 */
function startCountdown() {
  countdown.value = 60
  clearInterval(countdownTimer)
  countdownTimer = setInterval(() => {
    countdown.value--
    if (countdown.value <= 0) clearInterval(countdownTimer)
  }, 1000)
}

/** 发送/重新发送验证码 */
async function handleSendCode() {
  error.value = ''
  if (!email.value) {
    error.value = '请填写邮箱地址'
    return
  }
  sending.value = true
  try {
    await axios.post('/api/users/forgot-password/', { email: email.value })
    startCountdown()
    // 发送成功后进入步骤 2
    step.value = 'reset'
  } catch (e) {
    error.value = e.response?.data?.detail || '发送失败，请稍后重试'
  } finally {
    sending.value = false
  }
}

/** 提交重置密码 */
async function handleReset() {
  error.value = ''

  if (newPassword.value !== confirmPassword.value) {
    error.value = '两次密码输入不一致'
    return
  }
  if (newPassword.value.length < 6) {
    error.value = '密码长度不能少于 6 位'
    return
  }

  loading.value = true
  try {
    await axios.post('/api/users/reset-password/', {
      email: email.value,
      code: code.value,
      new_password: newPassword.value,
    })
    step.value = 'success'
  } catch (e) {
    error.value = e.response?.data?.detail || '重置失败，请检查验证码是否正确'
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
  animation: slideUp 0.35s ease;
}

@keyframes slideUp {
  from { opacity: 0; transform: translateY(20px); }
  to   { opacity: 1; transform: translateY(0); }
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
  text-align: center;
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
  animation: shake 0.3s ease;
}

@keyframes shake {
  0%, 100% { transform: translateX(0); }
  25% { transform: translateX(-4px); }
  75% { transform: translateX(4px); }
}

.input-disabled {
  opacity: 0.55;
  cursor: not-allowed;
}

/* 验证码行 */
.code-row {
  display: flex;
  gap: 10px;
  align-items: center;
}

.code-row .input {
  flex: 1;
  letter-spacing: 4px;
  font-weight: 600;
  font-size: 16px;
}

.resend-btn {
  flex-shrink: 0;
  padding: 0 14px;
  height: 42px;
  font-size: 13px;
  white-space: nowrap;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  color: var(--color-text-secondary);
  background: transparent;
  cursor: pointer;
  transition: all 0.2s;
}

.resend-btn:hover:not(:disabled) {
  border-color: var(--color-primary-light);
  color: var(--color-primary-light);
}

.resend-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* 密码输入框显示切换 */
.pw-wrap {
  position: relative;
}

.pw-wrap .input {
  width: 100%;
  padding-right: 44px;
}

.pw-toggle {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  cursor: pointer;
  font-size: 16px;
  color: var(--color-text-muted);
  transition: opacity 0.2s;
}

.pw-toggle:hover {
  opacity: 0.7;
}

/* 成功页 */
.success-block {
  width: 100%;
  display: flex;
  flex-direction: column;
  gap: var(--space-md);
  align-items: center;
}

.success-msg {
  color: var(--color-text-secondary);
  font-size: 14px;
  text-align: center;
  line-height: 1.7;
}

/* 提交按钮 */
.auth-submit {
  width: 100%;
  justify-content: center;
  padding: 12px;
  font-size: 15px;
  margin-top: var(--space-sm);
  gap: 8px;
}

/* loading 旋转动画 */
.btn-spinner {
  display: inline-block;
  width: 14px;
  height: 14px;
  border: 2px solid rgba(255, 255, 255, 0.4);
  border-top-color: #fff;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* 底部链接 */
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
</style>
