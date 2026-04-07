# "我喜欢的音乐" 动态封面功能

## 功能说明

"我喜欢的音乐"歌单的封面会自动显示最新添加的歌曲封面，实现动态更新。

## 实现细节

### 1. 后端修改

**文件：** `backend/apps/users/views.py`

- 修改 `LikedSongListView` 的 `get_queryset()` 方法
- 按创建时间倒序排列（`order_by('-created_at')`）
- 确保最新添加的歌曲排在第一位

### 2. 前端核心逻辑

**文件：** `frontend/src/composables/useLike.js`

新增功能：
- `latestLikedCover` - 存储最新喜欢歌曲的封面URL
- `onCoverChange()` - 注册封面更新监听器
- `refreshLatestCover()` - 刷新最新封面
- 发布-订阅模式实现实时更新

### 3. 显示位置

#### 侧边栏（SideBar.vue）
- "创建的歌单"部分的"我喜欢的音乐"项
- 显示最新添加歌曲的封面
- 实时更新，无需刷新页面

#### 我喜欢的音乐页面（MyLikedSongsView.vue）
- 页面头部的大封面
- 如果有歌曲，显示最新歌曲封面
- 如果没有歌曲，显示红色渐变背景 + 爱心图标

## 更新机制

### 添加歌曲时
1. 用户点击歌曲的爱心按钮
2. 调用 `toggleLike()` 添加歌曲
3. 立即更新 `latestLikedCover` 为新歌曲的封面
4. 通知所有监听器（侧边栏、详情页）
5. 所有显示位置实时更新

### 删除歌曲时
1. 用户取消喜欢某首歌
2. 调用 `toggleLike()` 删除歌曲
3. 调用 `refreshLatestCover()` 重新获取最新封面
4. 通知所有监听器
5. 所有显示位置实时更新

### 登录时
1. 用户登录后调用 `initLikedSongs()`
2. 加载喜欢列表，获取最新歌曲封面
3. 更新所有显示位置

### 登出时
1. 调用 `resetLikedSongs()`
2. 清空封面缓存
3. 通知所有监听器

## 视觉效果

### 有歌曲时
```
┌─────────────────┐
│                 │
│   [歌曲封面]    │  ← 最新添加歌曲的封面
│                 │
└─────────────────┘
```

### 无歌曲时
```
┌─────────────────┐
│                 │
│      ❤️         │  ← 红色渐变背景 + 爱心图标
│                 │
└─────────────────┘
```

## 技术特点

1. **实时更新**：使用发布-订阅模式，无需刷新页面
2. **全局同步**：所有显示位置自动同步更新
3. **性能优化**：封面URL缓存在内存中，减少API调用
4. **错误处理**：图片加载失败时显示默认图片
5. **用户体验**：添加/删除歌曲后立即看到封面变化

## 使用示例

### 在组件中监听封面变化

```javascript
import { useLike } from '@/composables/useLike'

const { latestLikedCover, onCoverChange } = useLike()

// 初始值
const cover = ref(latestLikedCover.value)

// 监听更新
onMounted(() => {
  const unsubscribe = onCoverChange((newCover) => {
    cover.value = newCover
  })
  
  // 组件卸载时取消监听
  onUnmounted(() => {
    unsubscribe()
  })
})
```

## 测试步骤

1. 登录账号
2. 点击任意歌曲的爱心按钮，添加到"我喜欢的音乐"
3. 观察：
   - ✅ 侧边栏"我喜欢的音乐"封面立即更新
   - ✅ 进入"我喜欢的音乐"页面，头部封面显示该歌曲封面
4. 再添加另一首歌
5. 观察：
   - ✅ 封面更新为新添加的歌曲封面
6. 取消喜欢最新的歌曲
7. 观察：
   - ✅ 封面回退到上一首歌的封面
8. 取消所有喜欢的歌曲
9. 观察：
   - ✅ 封面变为红色渐变背景 + 爱心图标

## 相关文件

### 前端
- `frontend/src/composables/useLike.js` - 核心逻辑
- `frontend/src/components/layout/SideBar.vue` - 侧边栏显示
- `frontend/src/views/MyLikedSongsView.vue` - 详情页显示

### 后端
- `backend/apps/users/views.py` - API排序逻辑
- `backend/apps/users/models.py` - UserLikedSong模型

## 注意事项

1. 封面URL来自网易云音乐API，可能存在跨域或失效问题
2. 如果封面加载失败，会自动显示默认图片
3. 封面更新是异步的，但通常非常快（<100ms）
4. 登出后封面会被清空，重新登录后会重新加载
