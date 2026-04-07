<template>
  <Teleport to="body">
    <div class="modal-overlay" v-if="modelValue" @click="handleClose">
      <div class="modal-content" @click.stop>
        <div class="modal-header">
          <h3>编辑歌单</h3>
          <button class="close-btn" @click="handleClose">✕</button>
        </div>
        <form @submit.prevent="handleSubmit" class="modal-body">
          <!-- 封面上传区域 -->
          <div class="cover-upload-section">
            <div class="cover-preview-wrap">
              <img 
                class="cover-preview" 
                :src="coverPreview || '/img/cd_tou.png'" 
                alt="歌单封面"
              />
              <div class="cover-overlay" @click="triggerFileInput">
                <span class="upload-icon">📷</span>
                <span class="upload-text">点击更换封面</span>
              </div>
            </div>
            <input 
              ref="fileInput"
              type="file" 
              accept="image/jpeg,image/png,image/jpg"
              @change="handleFileChange"
              style="display: none"
            />
            <div class="cover-actions">
              <button type="button" class="btn btn-sm btn-ghost" @click="triggerFileInput">
                选择封面
              </button>
              <button 
                type="button" 
                class="btn btn-sm btn-ghost" 
                @click="removeCover"
                v-if="coverFile || form.cover_url"
              >
                移除封面
              </button>
            </div>
            <p class="cover-hint">支持 JPG、PNG 格式，建议尺寸 300x300</p>
          </div>

          <div class="form-group">
            <label>歌单名称</label>
            <input 
              v-model="form.name" 
              type="text" 
              placeholder="请输入歌单名称" 
              required 
              maxlength="50"
            />
          </div>
          <div class="form-group">
            <label>歌单描述</label>
            <textarea 
              v-model="form.description" 
              placeholder="介绍一下这个歌单吧（可选）" 
              rows="3"
              maxlength="200"
            ></textarea>
          </div>
          <div class="form-group">
            <label class="checkbox-label">
              <input v-model="form.is_public" type="checkbox" />
              <span>公开歌单</span>
            </label>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-danger" @click="handleDelete">删除歌单</button>
            <div class="right-actions">
              <button type="button" class="btn btn-ghost" @click="handleClose">取消</button>
              <button type="submit" class="btn btn-primary" :disabled="loading">
                {{ loading ? '保存中...' : '保存' }}
              </button>
            </div>
          </div>
        </form>
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import { ref, watch, computed } from 'vue'
import { updatePlaylist, deletePlaylist } from '../../api/user'

const props = defineProps({
  modelValue: { type: Boolean, default: false },
  playlist: { type: Object, default: null },
})

const emit = defineEmits(['update:modelValue', 'updated', 'deleted'])

const form = ref({
  name: '',
  description: '',
  cover_url: '',
  is_public: true,
})

const fileInput = ref(null)
const coverFile = ref(null)
const loading = ref(false)

// 封面预览
const coverPreview = computed(() => {
  if (coverFile.value) {
    return URL.createObjectURL(coverFile.value)
  }
  return form.value.cover_url
})

watch(() => props.playlist, (val) => {
  if (val) {
    form.value = {
      name: val.name || '',
      description: val.description || '',
      cover_url: val.cover_url || '',
      is_public: val.is_public !== false,
    }
    coverFile.value = null
  }
})

function triggerFileInput() {
  fileInput.value?.click()
}

function handleFileChange(event) {
  const file = event.target.files[0]
  if (!file) return

  // 验证文件类型
  const validTypes = ['image/jpeg', 'image/png', 'image/jpg']
  if (!validTypes.includes(file.type)) {
    alert('请选择 JPG 或 PNG 格式的图片')
    return
  }

  // 验证文件大小（2MB）
  if (file.size > 2 * 1024 * 1024) {
    alert('图片大小不能超过 2MB')
    return
  }

  coverFile.value = file
}

function removeCover() {
  coverFile.value = null
  form.value.cover_url = ''
  if (fileInput.value) {
    fileInput.value.value = ''
  }
}

function handleClose() {
  emit('update:modelValue', false)
  coverFile.value = null
}

async function handleSubmit() {
  if (!form.value.name.trim() || !props.playlist?.id) return
  
  loading.value = true
  try {
    // 创建 FormData 对象
    const formData = new FormData()
    formData.append('name', form.value.name)
    formData.append('description', form.value.description)
    formData.append('is_public', form.value.is_public)
    
    // 如果有新上传的封面文件
    if (coverFile.value) {
      formData.append('cover', coverFile.value)
    }

    const { data } = await updatePlaylist(props.playlist.id, formData)
    emit('updated', data)
    handleClose()
  } catch (error) {
    console.error('更新失败:', error)
    alert('更新失败，请重试')
  } finally {
    loading.value = false
  }
}

async function handleDelete() {
  if (!confirm(`确定要删除歌单「${props.playlist?.name}」吗？此操作不可恢复。`)) {
    return
  }

  loading.value = true
  try {
    await deletePlaylist(props.playlist.id)
    emit('deleted', props.playlist.id)
    handleClose()
  } catch (error) {
    console.error('删除失败:', error)
    alert('删除失败，请重试')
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
  max-width: 480px;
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

.cover-upload-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-md);
  margin-bottom: var(--space-xl);
  padding: var(--space-lg);
  background: var(--color-surface);
  border-radius: var(--radius-lg);
}

.cover-preview-wrap {
  position: relative;
  cursor: pointer;
}

.cover-preview {
  width: 150px;
  height: 150px;
  border-radius: var(--radius-md);
  object-fit: cover;
  border: 2px solid var(--color-border);
  box-shadow: var(--shadow-md);
  display: block;
}

.cover-overlay {
  position: absolute;
  inset: 0;
  border-radius: var(--radius-md);
  background: rgba(0, 0, 0, 0.6);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  opacity: 0;
  transition: opacity var(--transition);
}

.cover-preview-wrap:hover .cover-overlay {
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

.cover-actions {
  display: flex;
  gap: var(--space-sm);
}

.btn-sm {
  padding: 6px 16px;
  font-size: 13px;
}

.cover-hint {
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

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  user-select: none;
}

.checkbox-label input[type="checkbox"] {
  width: 18px;
  height: 18px;
  cursor: pointer;
}

.checkbox-label span {
  font-size: 14px;
  font-weight: normal;
}

.modal-footer {
  display: flex;
  gap: var(--space-md);
  justify-content: space-between;
  margin-top: var(--space-xl);
}

.right-actions {
  display: flex;
  gap: var(--space-md);
}

.modal-footer .btn {
  padding: 10px 24px;
  font-size: 14px;
}

.btn-danger {
  background: #dc3545;
  color: #fff;
  border: none;
  padding: 10px 24px;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all var(--transition);
}

.btn-danger:hover {
  background: #c82333;
}
</style>
