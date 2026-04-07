# 头像上传功能设置指南

## 数据库迁移

由于修改了 User 模型的 avatar 字段（从 URLField 改为 ImageField），需要创建并应用数据库迁移。

### 步骤

1. 创建迁移文件：
```bash
cd backend
python manage.py makemigrations users
```

2. 应用迁移：
```bash
python manage.py migrate
```

### 迁移说明

这次迁移会将 `avatar` 字段从 `URLField` 改为 `ImageField`，支持：
- 上传本地图片文件
- 文件存储在 `media/avatars/` 目录
- 自动验证文件类型和大小
- 生成可访问的 URL

## 依赖安装

确保安装了 Pillow 库（用于图片处理）：

```bash
pip install Pillow
```

如果已经安装，可以跳过此步骤。

## 媒体文件配置

配置已在 `config/settings.py` 中完成：

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

开发环境下，Django 会自动提供媒体文件访问服务。

## 文件上传限制

### 前端验证
- 文件类型：JPG、PNG、GIF
- 文件大小：最大 2MB

### 后端验证
- 在 `UserSerializer` 中实现
- 自动拒绝不符合要求的文件

## 目录结构

上传的头像文件会保存在：
```
backend/
  media/
    avatars/
      user_avatar_xxx.jpg
      user_avatar_yyy.png
      ...
```

## API 使用

### 更新用户资料（包含头像）

**请求方式：** PUT/PATCH  
**URL：** `/api/users/profile/`  
**Content-Type：** `multipart/form-data`

**请求参数：**
```
username: string (必填)
email: string (必填)
bio: string (可选)
avatar: file (可选，图片文件)
```

**响应示例：**
```json
{
  "id": 1,
  "username": "用户名",
  "email": "user@example.com",
  "avatar": "/media/avatars/user_avatar_xxx.jpg",
  "bio": "个人简介",
  "date_joined": "2024-01-01T00:00:00Z"
}
```

## 注意事项

### 生产环境

在生产环境中，建议：

1. **使用云存储服务**（如 AWS S3、阿里云 OSS）
   - 安装 `django-storages`
   - 配置云存储后端

2. **使用 CDN 加速**
   - 提高图片加载速度
   - 减轻服务器压力

3. **定期清理**
   - 删除用户更换后的旧头像
   - 避免占用过多存储空间

### 安全性

- 文件类型验证（防止上传恶意文件）
- 文件大小限制（防止占用过多空间）
- 文件名随机化（防止文件名冲突）
- 权限控制（只能修改自己的头像）

## 测试

### 使用 Postman 测试

1. 选择 PUT 方法
2. URL: `http://localhost:8000/api/users/profile/`
3. Headers: `Authorization: Bearer <your_token>`
4. Body: 选择 `form-data`
5. 添加字段：
   - username: 文本
   - email: 文本
   - bio: 文本
   - avatar: 文件（选择图片）

### 使用 curl 测试

```bash
curl -X PUT http://localhost:8000/api/users/profile/ \
  -H "Authorization: Bearer <your_token>" \
  -F "username=testuser" \
  -F "email=test@example.com" \
  -F "bio=Hello World" \
  -F "avatar=@/path/to/image.jpg"
```

## 故障排除

### 问题：上传后图片无法访问

**解决方案：**
1. 检查 `MEDIA_ROOT` 目录是否存在
2. 检查目录权限
3. 确认 `DEBUG=True`（开发环境）
4. 检查 URL 配置是否包含 media 路由

### 问题：文件上传失败

**解决方案：**
1. 检查文件大小是否超过限制
2. 检查文件类型是否支持
3. 检查 Pillow 是否已安装
4. 查看服务器日志获取详细错误信息

### 问题：迁移失败

**解决方案：**
1. 备份数据库
2. 删除旧的迁移文件
3. 重新创建迁移
4. 如果是 SQLite，可以删除 db.sqlite3 重新创建

## 更新日志

### v1.0.0
- ✅ 支持本地文件上传
- ✅ 文件类型验证
- ✅ 文件大小限制
- ✅ 自动生成访问 URL
- ✅ 前端实时预览
