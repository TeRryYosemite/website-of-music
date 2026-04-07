<template>
  <Teleport to="body">
    <div class="modal-overlay" v-if="modelValue" @click="handleClose">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>编辑个人资料</h3>
          <button class="close-btn" @click="handleClose">✕</button>
        </div>
        <form @submit.prevent="handleSubmit" class="modal-body">
          <!-- 头像上传区域 -->
          <div class="avatar-upload-section">
            <div class="avatar-preview-wrap">
              <img 
                class="avatar-preview" 
                :src="avatarPreview || 'https://via.placeholder.com/100?text=头像'" 
                :alt="form.username"
              />
              <div class="avatar-overlay" @click="triggerFileInput">
                <span class="upload-icon">📷</span>
                <span class="upload-text">点击上传</span>
              </div>
            </div>
            <input 
              ref="fileInput"
              type="file" 
              accept="image/jpeg,image/png,image/jpg,image/gif"
              @change="handleFileChange"
              style="display: none"
            />
            <div class="avatar-actions">
              <button type="button" class="btn btn-sm btn-ghost" @click="triggerFileInput">
                选择图片
              </button>
              <button 
                type="button" 
                class="btn btn-sm btn-ghost" 
                @click="removeAvatar"
                v-if="avatarFile || form.avatar"
              >
                移除头像
              </button>
            </div>
            <p class="avatar-hint">支持 JPG、PNG、GIF 格式，文件大小不超过 2MB</p>
          </div>

          <div class="form-group">
            <label>用户名</label>
            <input 
              v-model="form.username" 
              type="text" 
              placeholder="请输入用户名" 
              required 
              maxlength="30"
            />
          </div>

          <div class="form-group">
            <label>个人简介</label>
            <textarea 
              v-model="form.bio" 
              placeholder="介绍一下自己吧（可选）" 
              rows="3"
              maxlength="200"
            ></textarea>
            <p class="form-hint">{{ form.bio.length }}/200</p>
          </div>

          <div class="form-group">
            <label>邮箱</label>
            <input 
              v-model="form.email" 
              type="email" 
              placeholder="your@email.com"
              required
            />
          </div>

          <div class="modal-footer">
            <button type="button" class="btn btn-ghost" @click="handleClose">取消</button>
            <button type="submit" class="btn btn-primary" :disabled="loading">
              {{ loading ? '保存中...' : '保存' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import { ref, watch, computed } from 'vue'
import { useUserStore } from '../../store/user'
import { updateProfile } from '../../api/user'

const props = defineProps({
  modelValue: { type: Boolean, default: false },
})

const emit = defineEmits(['update:modelValue', 'updated'])

const userStore = useUserStore()

const form = ref({
  username: '',
  avatar: '',
  bio: '',
  email: '',
})

const fileInput = ref(null)
const avatarFile = ref(null)
const loading = ref(false)

// 头像预览
const avatarPreview = computed(() => {
  if (avatarFile.value) {
    return URL.createObjectURL(avatarFile.value)
  }
  return form.value.avatar || userStore.user?.avatar
})

watch(() => props.modelValue, (val) => {
  if (val && userStore.user) {
    form.value = {
      username: userStore.user.username || '',
      avatar: userStore.user.avatar || '',
      bio: userStore.user.bio || '',
      email: userStore.user.email || '',
    }
    avatarFile.value = null
  }
})

function triggerFileInput() {
  fileInput.value?.click()
}

function handleFileChange(event) {
  const file = event.target.files[0]
  if (!file) return

  // 验证文件类型
  const validTypes = ['image/jpeg', 'image/png', 'image/jpg', 'image/gif']
  if (!validTypes.includes(file.type)) {
    alert('请选择 JPG、PNG 或 GIF 格式的图片')
    return
  }

  // 验证文件大小（2MB）
  if (file.size > 2 * 1024 * 1024) {
    alert('图片大小不能超过 2MB')
    return
  }

  avatarFile.value = file
}

function removeAvatar() {
  avatarFile.value = null
  form.value.avatar = ''
  if (fileInput.value) {
    fileInput.value.value = ''
  }
}

function handleClose() {
  emit('update:modelValue', false)
  avatarFile.value = null
}

async function handleSubmit() {
  if (!form.value.username.trim() || !form.value.email.trim()) return
  
  loading.value = true
  try {
    // 创建 FormData 对象
    const formData = new FormData()
    formData.append('username', form.value.username)
    formData.append('email', form.value.email)
    formData.append('bio', form.value.bio)
    
    // 如果有新上传的头像文件
    if (avatarFile.value) {
      formData.append('avatar', avatarFile.value)
    }

    const { data } = await updateProfile(formData)
    
    // 更新 store 中的用户信息
    userStore.user = data
    emit('updated', data)
    handleClose()
    alert('个人资料更新成功！')
  } catch (error) {
    console.error('更新失败:', error)
    const errorMsg = error.response?.data?.message || error.response?.data?.error || '更新失败，请重试'
    alert(errorMsg)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.45);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  animation: fadeIn 0.2s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.modal-content {
  background: #f0faf4;
  border-radius: 16px;
  width: 90%;
  max-width: 520px;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 20px 60px rgba(52, 168, 83, 0.15), 0 4px 16px rgba(0,0,0,0.1);
  border: 1px solid #c6e9d0;
  animation: slideUp 0.3s ease;
}

@keyframes slideUp {
  from { 
    opacity: 0;
    transform: translateY(20px);
  }
  to { 
    opacity: 1;
    transform: translateY(0);
  }
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--space-lg);
  border-bottom: 1px solid #c6e9d0;
  background: #e6f7ec;
  border-radius: 16px 16px 0 0;
}

.modal-header h3 {
  font-size: 18px;
  font-weight: 600;
  color: #2d7a4f;
}

.close-btn {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  border: none;
  background: #c6e9d0;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  line-height: 1;
  font-size: 16px;
  color: #2d7a4f;
  cursor: pointer;
  transition: all 0.2s ease;
}

.close-btn:hover {
  background: #34a853;
  color: white;
  transform: rotate(90deg);
}

.modal-body {
  padding: var(--space-lg);
}

.avatar-upload-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-md);
  margin-bottom: var(--space-xl);
  padding: var(--space-xl);
  background: var(--color-surface);
  border-radius: var(--radius-lg);
}

.avatar-preview-wrap {
  position: relative;
  cursor: pointer;
}

.avatar-preview {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  object-fit: cover;
  border: 4px solid var(--color-primary);
  box-shadow: var(--shadow-md);
  display: block;
}

.avatar-overlay {
  position: absolute;
  inset: 0;
  border-radius: 50%;
  background: rgba(0, 0, 0, 0.6);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  opacity: 0;
  transition: opacity var(--transition);
}

.avatar-preview-wrap:hover .avatar-overlay {
  opacity: 1;
}

.upload-icon {
  font-size: 32px;
}

.upload-text {
  font-size: 12px;
  color: #fff;
  font-weight: 500;
}

.avatar-actions {
  display: flex;
  gap: var(--space-sm);
}

.btn-sm {
  padding: 6px 16px;
  font-size: 13px;
}

.avatar-hint {
  font-size: 12px;
  color: var(--color-text-muted);
  text-align: center;
}

.form-group {
  margin-bottom: var(--space-lg);
}

.form-group label {
  display: block;
  font-size: 14px;
  font-weight: 500;
  margin-bottom: 8px;
  color: var(--color-text);
}

.form-group input[type="text"],
.form-group input[type="email"],
.form-group input[type="url"],
.form-group textarea {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-surface);
  font-size: 14px;
  transition: all var(--transition);
}

.form-group input[type="text"]:focus,
.form-group input[type="email"]:focus,
.form-group input[type="url"]:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--color-primary);
  box-shadow: 0 0 0 3px rgba(236, 65, 65, 0.1);
}

.form-group textarea {
  resize: vertical;
  font-family: inherit;
}

.form-hint {
  font-size: 12px;
  color: var(--color-text-muted);
  margin-top: 4px;
}

.modal-footer {
  display: flex;
  gap: var(--space-md);
  justify-content: flex-end;
  margin-top: var(--space-xl);
  padding-top: var(--space-lg);
  border-top: 1px solid var(--color-border);
}

.modal-footer .btn {
  padding: 10px 24px;
  font-size: 14px;
}
</style>
