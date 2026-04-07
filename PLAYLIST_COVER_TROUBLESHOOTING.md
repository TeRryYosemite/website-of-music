# 歌单封面上传问题排查指南

## 已修复的问题

### 1. API 调用配置
- ✅ 修改了 `createPlaylist` 和 `updatePlaylist` API，添加了 `multipart/form-data` 头
- ✅ 确保 FormData 正确传递到后端

### 2. 后端序列化器
- ✅ 修改 `PlaylistSerializer.get_cover_url()` 返回完整的绝对URL
- ✅ 修改 `UserSerializer.get_avatar()` 返回完整的绝对URL
- ✅ 添加 `get_serializer_context()` 确保 request 传递到序列化器

### 3. 前端显示
- ✅ 添加图片加载错误处理（fallback 到默认图片）
- ✅ 在 SideBar 和 PlaylistCard 中添加 `@error` 处理

### 4. Vite 代理配置 ⭐ 关键修复
- ✅ 添加 `/media` 路径代理，确保前端可以访问上传的文件
- ✅ 这是封面无法显示的主要原因！

## 测试步骤

### 1. 重启后端服务器
```bash
cd music-platform/backend
python manage.py runserver
```

### 2. 重启前端开发服务器
```bash
cd music-platform/frontend
npm run dev
```

### 3. 测试创建歌单
1. 登录账号
2. 点击"新建歌单"
3. 点击"选择封面"按钮
4. 选择一张本地图片（JPG/PNG，小于2MB）
5. 查看预览是否正常显示
6. 填写歌单名称
7. 点击"创建"
8. 检查：
   - 歌单列表中是否显示封面
   - 侧边栏中是否显示封面
   - 刷新页面后封面是否仍然显示

### 4. 测试编辑歌单
1. 点击歌单卡片上的设置按钮
2. 点击"选择封面"更换封面
3. 点击"保存"
4. 检查封面是否实时更新（无需刷新页面）

### 5. 检查后端文件
```bash
cd music-platform/backend
ls -la media/playlist_covers/
```
应该能看到上传的封面文件

## 常见问题排查

### 问题1：封面上传后不显示
**可能原因：**
- 后端返回的是相对路径，前端无法访问
- CORS 配置问题

**解决方案：**
1. 检查浏览器控制台的网络请求
2. 查看返回的 `cover_url` 是否是完整URL（应该是 `http://127.0.0.1:8000/media/...`）
3. 如果是相对路径，检查序列化器是否正确获取 request 上下文

### 问题2：上传时报错
**可能原因：**
- 文件太大（超过2MB）
- 文件格式不支持
- Content-Type 未正确设置

**解决方案：**
1. 检查浏览器控制台的错误信息
2. 检查后端日志
3. 确认文件大小和格式符合要求

### 问题3：封面显示为默认图片
**可能原因：**
- 图片URL无法访问
- media 文件路径配置错误

**解决方案：**
1. 在浏览器中直接访问封面URL
2. 检查 Django settings.py 中的 MEDIA_URL 和 MEDIA_ROOT
3. 确认 urls.py 中添加了 static 文件服务

## 调试技巧

### 1. 查看网络请求
打开浏览器开发者工具 → Network 标签：
- 创建/编辑歌单时，查看请求的 Payload
- 确认 Content-Type 是 `multipart/form-data`
- 查看响应中的 `cover_url` 字段

### 2. 查看后端日志
```bash
# 在后端目录运行
python manage.py runserver
```
观察上传时的日志输出

### 3. 检查文件权限
```bash
cd music-platform/backend
chmod -R 755 media/
```

## 预期行为

### 创建歌单时
1. 选择封面 → 立即显示预览
2. 点击创建 → 上传文件到服务器
3. 返回歌单数据，包含完整的 `cover_url`
4. 前端显示封面（侧边栏 + 歌单列表）
5. 无需刷新页面

### 编辑歌单时
1. 打开编辑弹窗 → 显示当前封面
2. 选择新封面 → 立即显示预览
3. 点击保存 → 上传新文件
4. 所有显示封面的地方实时更新
5. 无需刷新页面

## 文件清单

### 前端修改
- `frontend/src/api/user.js` - 添加 FormData 支持
- `frontend/src/components/layout/SideBar.vue` - 添加图片错误处理
- `frontend/src/components/music/PlaylistCard.vue` - 添加图片错误处理
- `frontend/vite.config.js` - ⭐ 添加 /media 路径代理（关键修复）

### 后端修改
- `backend/apps/users/serializers.py` - 返回完整URL
- `backend/apps/users/views.py` - 传递 request 上下文

### 已有功能（无需修改）
- `frontend/src/components/modals/CreatePlaylistModal.vue` - 封面上传UI
- `frontend/src/components/modals/EditPlaylistModal.vue` - 封面编辑UI
- `frontend/src/composables/usePlaylistSync.js` - 热更新机制
- `backend/apps/users/models.py` - Playlist 模型
- `backend/config/urls.py` - media 文件服务
