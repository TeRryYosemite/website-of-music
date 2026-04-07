# 快速测试指南 - 歌单封面上传

## 🚀 重要提示

**必须重启前端开发服务器！** Vite配置已更新，需要重启才能生效。

## 测试步骤

### 1. 重启服务器

#### 后端（如果已在运行，可以不重启）
```bash
cd music-platform/backend
python manage.py runserver
```

#### 前端（必须重启！）
```bash
cd music-platform/frontend
# 按 Ctrl+C 停止当前服务器
npm run dev
```

### 2. 测试创建歌单

1. 打开浏览器访问 `http://localhost:5173`
2. 登录账号
3. 点击左侧边栏的 **"+"** 按钮（创建歌单旁边）
4. 在弹窗中：
   - 点击封面区域或"选择封面"按钮
   - 选择一张本地图片（JPG/PNG，小于2MB）
   - 应该立即看到预览
   - 输入歌单名称（必填）
   - 输入描述（可选）
   - 点击"创建"
5. 检查结果：
   - ✅ 歌单列表中显示封面
   - ✅ 左侧边栏"创建的歌单"中显示封面
   - ✅ 刷新页面后封面仍然显示

### 3. 测试编辑歌单

1. 在个人中心页面，找到刚创建的歌单
2. 点击歌单卡片上的 **⚙️** 按钮
3. 在编辑弹窗中：
   - 点击封面区域或"选择封面"按钮
   - 选择另一张图片
   - 应该立即看到新的预览
   - 点击"保存"
4. 检查结果：
   - ✅ 所有显示该歌单的地方都更新了封面
   - ✅ 无需刷新页面

### 4. 验证文件上传

打开终端，检查文件是否真的上传了：

```bash
cd music-platform/backend
ls -la media/playlist_covers/
```

应该能看到上传的图片文件。

## 🔍 如果还是不行

### 检查1：浏览器控制台
1. 按 F12 打开开发者工具
2. 切换到 **Network** 标签
3. 创建歌单时观察：
   - 找到 `/api/users/playlists/` 请求
   - 查看 **Request Headers**，应该有 `Content-Type: multipart/form-data`
   - 查看 **Response**，`cover_url` 应该是完整URL（如 `http://127.0.0.1:8000/media/playlist_covers/xxx.jpg`）

### 检查2：图片URL
1. 创建歌单后，右键点击封面图片
2. 选择"在新标签页中打开图片"
3. 如果能正常显示，说明上传成功
4. 如果显示404，说明代理配置有问题

### 检查3：Vite配置
确认 `frontend/vite.config.js` 包含：
```javascript
proxy: {
  '/api': {
    target: 'http://127.0.0.1:8000',
    changeOrigin: true,
  },
  '/media': {  // 这一行很重要！
    target: 'http://127.0.0.1:8000',
    changeOrigin: true,
  },
}
```

## 📝 已修复的问题

1. ✅ API调用添加了 `multipart/form-data` 支持
2. ✅ 后端返回完整的绝对URL
3. ✅ Vite添加了 `/media` 路径代理（关键！）
4. ✅ 前端添加了图片加载错误处理
5. ✅ 热更新机制确保实时同步

## 💡 预期效果

- 上传封面后立即显示
- 所有地方同步更新（侧边栏、歌单列表、详情页）
- 刷新页面后封面仍然存在
- 无需任何手动操作
