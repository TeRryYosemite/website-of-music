<template>
  <div class="admin-manage-view">
    <div class="header">
      <h1 class="page-title">系统后台管理</h1>
      <p class="page-subtitle">管理所有注册用户及系统状态</p>
    </div>

    <div class="status-cards">
      <div class="stat-card">
        <div class="stat-icon user-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
        </div>
        <div class="stat-info">
          <span class="stat-value">{{ stats.total_users || users.length }}</span>
          <span class="stat-label">总用户数</span>
          <span class="stat-subtitle" v-if="stats.new_users_week !== undefined">本周新增: <strong style="color: #2b8a3e">+{{ stats.new_users_week }}</strong></span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon admin-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        </div>
        <div class="stat-info">
          <span class="stat-value">{{ adminCount }}</span>
          <span class="stat-label">管理员数</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon playlist-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18V5l12-2v13"></path><circle cx="6" cy="18" r="3"></circle><circle cx="18" cy="16" r="3"></circle></svg>
        </div>
        <div class="stat-info">
          <span class="stat-value">{{ stats.total_playlists }}</span>
          <span class="stat-label">系统歌单数</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon liked-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
        </div>
        <div class="stat-info">
          <span class="stat-value">{{ stats.total_liked_songs }}</span>
          <span class="stat-label">全站收藏数</span>
        </div>
      </div>
      <div class="stat-card">
        <div class="stat-icon play-icon">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg>
        </div>
        <div class="stat-info">
          <span class="stat-value">{{ stats.total_plays }}</span>
          <span class="stat-label">全站播放次数</span>
        </div>
      </div>
    </div>

    <div class="table-container">
      <div class="table-header">
        <h2>用户列表</h2>
        <div class="search-box">
          <input type="text" v-model="searchQuery" placeholder="搜索用户名或邮箱..." />
        </div>
      </div>
      
      <div v-if="loading" class="loading-state">
        <div class="spinner"></div>
        <p>正在加载数据...</p>
      </div>

      <div v-else-if="error" class="error-state">
        <p>{{ error }}</p>
        <button @click="fetchUsers" class="retry-btn">重试</button>
      </div>

      <table v-else class="admin-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>用户名</th>
            <th>邮箱</th>
            <th>注册时间</th>
            <th>角色</th>
            <th>状态</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in filteredUsers" :key="user.id">
            <td>#{{ user.id }}</td>
            <td class="user-cell">
              <span class="font-bold">{{ user.username }}</span>
            </td>
            <td>{{ user.email || '-' }}</td>
            <td>{{ formatDate(user.date_joined) }}</td>
            <td>
              <span class="role-badge" :class="user.is_superuser ? 'admin' : 'user'">
                {{ user.is_superuser ? '超级管理员' : (user.is_staff ? '工作人员' : '普通用户') }}
              </span>
            </td>
            <td>
              <span class="status-badge" :class="user.is_active ? 'active' : 'inactive'">
                {{ user.is_active ? '正常' : '封禁' }}
              </span>
            </td>
            <td class="action-cell">
              <!-- Edit Admin Status Button -->
              <button 
                class="action-btn edit-btn" 
                @click="toggleAdmin(user)" 
                :title="user.is_superuser ? '取消管理员' : '设为管理员'"
                :disabled="isProtected(user) && user.is_superuser"
                :class="{ 'disabled': isProtected(user) && user.is_superuser }"
              >
                {{ user.is_superuser ? '降级' : '提权' }}
              </button>
              <!-- Ban Button -->
              <button 
                class="action-btn" 
                @click="toggleActive(user)" 
                :title="user.is_active ? '封禁账号' : '解封账号'"
                :disabled="isProtected(user) && user.is_active"
                :class="[user.is_active ? 'ban-btn' : 'unban-btn', { 'disabled': isProtected(user) && user.is_active }]"
              >
                {{ user.is_active ? '封禁' : '解封' }}
              </button>
              <!-- Delete Button -->
              <button 
                class="action-btn delete-btn" 
                @click="confirmDelete(user)" 
                title="删除用户"
                :disabled="isProtected(user)"
                :class="{ 'disabled': isProtected(user) }"
              >
                删除
              </button>
            </td>
          </tr>
          <tr v-if="filteredUsers.length === 0">
            <td colspan="7" class="empty-state">没有找到匹配的用户</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { adminGetUsers, adminUpdateUser, adminDeleteUser, adminGetStats } from '../api/user'
import { useUserStore } from '../store/user'

const userStore = useUserStore()
const currentUserId = computed(() => userStore.user?.id)

const users = ref([])
const loading = ref(true)
const error = ref('')
const searchQuery = ref('')
const stats = ref({
  total_users: 0,
  new_users_week: 0,
  total_playlists: 0,
  total_liked_songs: 0,
  total_plays: 0
})

const adminCount = computed(() => users.value.filter(u => u.is_superuser).length)

function isProtected(user) {
  return user.username === '读书成诗' || user.id === currentUserId.value
}

const filteredUsers = computed(() => {
  const query = searchQuery.value.toLowerCase()
  return users.value.filter(u => 
    u.username.toLowerCase().includes(query) || 
    (u.email && u.email.toLowerCase().includes(query))
  )
})

async function fetchUsers() {
  loading.value = true
  error.value = ''
  try {
    const { data } = await adminGetUsers()
    // Django REST Framework pagination usually returns data.results if paginated
    users.value = data.results || data || []
  } catch (err) {
    console.error('Failed to fetch users:', err)
    error.value = '无法加载用户列表，请确保您有管理员权限。'
  } finally {
    loading.value = false
  }
}

async function fetchStats() {
  try {
    const { data } = await adminGetStats()
    stats.value = data
  } catch (err) {
    console.error('Failed to fetch stats:', err)
  }
}

function formatDate(isoString) {
  if (!isoString) return '-'
  const date = new Date(isoString)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

async function toggleAdmin(user) {
  const promptText = user.is_superuser 
    ? `确定要将 ${user.username} 降级为普通用户吗？`
    : `确定要将 ${user.username} 提升为管理员吗？`
    
  if (!confirm(promptText)) return

  try {
    await adminUpdateUser(user.id, {
      is_superuser: !user.is_superuser,
      is_staff: !user.is_superuser // Usually staff goes along with superuser in simple setups
    })
    // Update local state
    user.is_superuser = !user.is_superuser
    user.is_staff = user.is_superuser
  } catch (err) {
    alert('操作失败: ' + (err.response?.data?.detail || err.message))
  }
}

async function toggleActive(user) {
  const actionName = user.is_active ? '封禁' : '解封'
  if (!confirm(`确定要${actionName}用户 ${user.username} 吗？`)) return

  try {
    await adminUpdateUser(user.id, {
      is_active: !user.is_active
    })
    user.is_active = !user.is_active
  } catch (err) {
    alert('操作失败: ' + (err.response?.data?.detail || err.message))
  }
}

async function confirmDelete(user) {
  if (!confirm(`警告：确定要永久删除用户 ${user.username} 吗？此操作不可恢复！`)) return

  try {
    await adminDeleteUser(user.id)
    // Remove from local list
    users.value = users.value.filter(u => u.id !== user.id)
  } catch (err) {
    alert('删除失败: ' + (err.response?.data?.detail || err.message))
  }
}

onMounted(() => {
  fetchUsers()
  fetchStats()
})
</script>

<style scoped>
.admin-manage-view {
  padding: var(--space-xl);
  max-width: 1200px;
  margin: 0 auto;
}

.header {
  margin-bottom: var(--space-xl);
}

.page-title {
  font-size: 32px;
  font-weight: 800;
  color: var(--color-text-primary);
  margin-bottom: var(--space-xs);
  background: linear-gradient(135deg, var(--color-primary), #6b8cff);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.page-subtitle {
  color: var(--color-text-muted);
  font-size: 16px;
}

/* Stat Cards */
.status-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: var(--space-lg);
  margin-bottom: var(--space-xl);
}

.stat-card {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  padding: 24px var(--space-lg);
  display: flex;
  align-items: center;
  gap: var(--space-lg);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05); /* 更富质感的阴影 */
  transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.3s ease;
  border: 1px solid var(--color-border);
  position: relative;
  overflow: hidden;
}

.stat-card::before {
  content: '';
  position: absolute;
  top: 0;
  right: 0;
  width: 120px;
  height: 120px;
  background: radial-gradient(circle, rgba(255,255,255,0.4) 0%, transparent 70%);
  border-radius: 50%;
  transform: translate(30%, -30%);
  pointer-events: none;
  opacity: 0.5;
}

@media (prefers-color-scheme: dark) {
  .stat-card::before {
    background: radial-gradient(circle, rgba(255,255,255,0.05) 0%, transparent 70%);
  }
  .stat-card {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  }
}

.stat-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.1);
}

.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: rgba(43, 107, 255, 0.1);
  color: var(--color-primary);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-icon svg {
  width: 28px;
  height: 28px;
}

.stat-icon.user-icon { background: rgba(43, 107, 255, 0.1); color: var(--color-primary); }
.stat-icon.admin-icon { background: rgba(255, 107, 107, 0.1); color: #ff6b6b; }
.stat-icon.playlist-icon { background: rgba(132, 94, 247, 0.1); color: #845ef7; }
.stat-icon.liked-icon { background: rgba(250, 82, 82, 0.1); color: #fa5252; }
.stat-icon.play-icon { background: rgba(55, 178, 77, 0.1); color: #37b24d; }

.stat-info {
  display: flex;
  flex-direction: column;
  z-index: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: 800;
  color: var(--color-text-primary);
  line-height: 1.2;
}

.stat-label {
  font-size: 14px;
  color: var(--color-text-secondary);
  font-weight: 500;
}

.stat-subtitle {
  font-size: 12px;
  margin-top: 4px;
  color: var(--color-text-muted);
}

/* Table Container */
.table-container {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--color-border);
  overflow-x: auto;
  overflow-y: hidden;
}

.table-header {
  padding: var(--space-lg);
  border-bottom: 1px solid var(--color-border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: var(--space-md);
}

.table-header h2 {
  font-size: 20px;
  font-weight: 700;
  margin: 0;
}

.search-box input {
  padding: 10px 16px;
  border-radius: var(--radius-full);
  border: 1px solid var(--color-border);
  background: var(--color-background);
  color: var(--color-text-primary);
  width: 260px;
  font-size: 14px;
  transition: all 0.3s;
}

.search-box input:focus {
  outline: none;
  border-color: var(--color-primary);
  box-shadow: 0 0 0 3px rgba(43, 107, 255, 0.1);
}

/* Table Content */
.admin-table {
  width: 100%;
  min-width: 800px;
  border-collapse: collapse;
  text-align: left;
}

.admin-table th, .admin-table td {
  padding: 16px var(--space-lg);
  border-bottom: 1px solid var(--color-border);
}

.admin-table th {
  font-size: 13px;
  text-transform: uppercase;
  color: var(--color-text-muted);
  font-weight: 600;
  letter-spacing: 0.05em;
  background: rgba(0,0,0,0.02);
  white-space: nowrap;
}

.admin-table tr {
  transition: background 0.2s;
}

.admin-table tbody tr:hover {
  background: rgba(43, 107, 255, 0.02);
}

.font-bold {
  font-weight: 600;
  color: var(--color-text-primary);
}

/* Badges */
.role-badge, .status-badge {
  display: inline-block;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
}

.role-badge.admin {
  background: rgba(255, 107, 107, 0.1);
  color: #e03131;
}

.role-badge.user {
  background: rgba(43, 107, 255, 0.1);
  color: var(--color-primary);
}

.status-badge.active {
  background: rgba(55, 178, 77, 0.1);
  color: #2b8a3e;
}

.status-badge.inactive {
  background: rgba(240, 62, 62, 0.1);
  color: #c92a2a;
}

/* Action Buttons */
.action-cell {
  white-space: nowrap;
}

.action-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  border: none;
  transition: all 0.2s;
  white-space: nowrap;
}

.action-btn + .action-btn {
  margin-left: 8px;
}

.edit-btn {
  background: rgba(245, 159, 0, 0.1);
  color: #e67700;
}

.edit-btn:hover:not(.disabled) {
  background: rgba(245, 159, 0, 0.2);
}

.ban-btn {
  background: rgba(73, 80, 87, 0.1);
  color: #495057;
}

.ban-btn:hover:not(.disabled) {
  background: rgba(73, 80, 87, 0.2);
}

.unban-btn {
  background: rgba(55, 178, 77, 0.1);
  color: #2b8a3e;
}

.unban-btn:hover:not(.disabled) {
  background: rgba(55, 178, 77, 0.2);
}

.delete-btn {
  background: rgba(240, 62, 62, 0.1);
  color: #c92a2a;
}

.delete-btn:hover:not(.disabled) {
  background: rgba(240, 62, 62, 0.2);
}

.action-btn.disabled {
  opacity: 0.5;
  cursor: not-allowed;
  pointer-events: none;
}

/* States */
.loading-state, .error-state, .empty-state {
  padding: var(--space-2xl);
  text-align: center;
  color: var(--color-text-secondary);
}

.spinner {
  width: 40px;
  height: 40px;
  border: 3px solid rgba(0,0,0,0.1);
  border-top-color: var(--color-primary);
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto var(--space-md);
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.retry-btn {
  margin-top: var(--space-md);
  padding: 8px 24px;
  background: var(--color-primary);
  color: white;
  border: none;
  border-radius: var(--radius-full);
  cursor: pointer;
}

@media (prefers-color-scheme: dark) {
  .admin-table th {
    background: rgba(255,255,255,0.02);
  }
}
</style>
