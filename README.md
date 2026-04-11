# 🎵 音纪 · 音乐平台

> 一款基于网易云音乐 API 的全栈音乐平台，支持歌曲搜索、歌单管理、最近播放、收藏、个人 FM 等功能。

---

## ✨ 项目预览

| 功能页面 | 说明 |
|---|---|
| 🏠 首页 | 推荐歌单、热歌榜、每日推荐 |
| 🔍 搜索 | 歌曲 / 歌手 / 专辑实时搜索 |
| 🕐 最近播放 | 记录并展示一周内的播放历史 |
| ❤️ 我喜欢 | 用户收藏的喜爱歌曲管理 |
| 📋 我的歌单 | 创建、编辑、删除个人歌单 |
| 📻 私人 FM | 随机推荐，沉浸式收听体验 |
| 🏆 排行榜 | 实时热歌 / 新歌榜单 |
| 👤 个人中心 | 头像上传、资料编辑、密码修改 |
| 🛡️ 管理后台 | 用户管理、数据大盘（管理员专用） |

---

## 🛠️ 技术栈

### 前端

| 技术 | 版本 | 用途 |
|---|---|---|
| Vue 3 | ^3.5.30 | 核心框架（Composition API） |
| Vite | ^5.4.21 | 构建工具 |
| Vue Router | ^4.6.4 | 前端路由 |
| Pinia | ^3.0.4 | 全局状态管理 |
| Axios | ^1.14.0 | HTTP 请求 |
| Vanilla CSS | — | 自定义样式（暗色主题 + 玻璃拟态） |

### 后端

| 技术 | 版本 | 用途 |
|---|---|---|
| Django | 4.2.16 | Web 后端框架 |
| Django REST Framework | 3.15.2 | RESTful API |
| SimpleJWT | 5.3.1 | JWT 身份认证 |
| MySQL | — | 主数据库 |
| Redis | — | 缓存（验证码 / 接口限流） |
| django-cors-headers | 4.4.0 | 跨域处理 |
| Pillow | 10.4.0 | 图片处理（头像上传） |
| NeteaseCloudMusicApi | latest | 第三方网易云 API 代理服务 |

---

## 📁 项目结构

```
music-platform/
├── backend/                  # Django 后端
│   ├── apps/
│   │   ├── music/            # 音乐相关接口（搜索、详情、歌词等）
│   │   └── users/            # 用户模块（认证、歌单、历史、收藏）
│   ├── config/               # Django 配置
│   ├── utils/                # 工具函数
│   ├── requirements.txt      # Python 依赖
│   └── manage.py
│
└── frontend/                 # Vue 3 前端
    ├── src/
    │   ├── views/            # 页面视图组件
    │   ├── components/       # 公共组件（播放器、侧边栏等）
    │   ├── store/            # Pinia 状态管理
    │   ├── api/              # 接口请求封装
    │   ├── router/           # 路由配置
    │   └── assets/           # 静态资源
    ├── package.json
    └── vite.config.js
```

---

## 🚀 快速启动

### 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 8.0+
- Redis 7.0+

### 1. 启动网易云 API 代理服务

```bash
npx NeteaseCloudMusicApi@latest
# 默认运行在 http://localhost:3000
```

### 2. 配置后端环境变量

在 `backend/` 目录下创建 `.env` 文件（参考 `.env.example`）：

```env
SECRET_KEY=your_django_secret_key
DEBUG=True

# 数据库
DB_NAME=music_platform
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=127.0.0.1
DB_PORT=3306

# Redis
REDIS_URL=redis://127.0.0.1:6379/1

# 邮箱（用于注册验证码 / 密码重置）
EMAIL_HOST=smtp.qq.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your_email@qq.com
EMAIL_HOST_PASSWORD=your_smtp_authorization_code

# 网易云 API 地址
NETEASE_API_BASE=http://127.0.0.1:3000
```

### 3. 启动 Django 后端

```bash
cd backend

# 安装依赖
pip install -r requirements.txt

# 迁移数据库
python manage.py migrate

# 创建超级管理员（可选）
python manage.py createsuperuser

# 启动开发服务器
python manage.py runserver 8000
```

### 4. 启动 Vue 前端

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
# 默认运行在 http://localhost:5173
```

---

## 🔑 主要功能说明

### 用户系统

- 邮箱注册（含验证码校验）
- JWT 登录 / Token 刷新
- 忘记密码（邮件重置）
- 头像上传（本地存储）
- 个人资料编辑（昵称 / 简介 / 性别 / 生日等）

### 音乐播放

- 实时流式播放网易云歌曲
- 进度条拖拽控制
- 播放模式切换（随机 / 单曲循环 / 顺序）
- 歌词滚动显示
- 播放历史自动记录（保留最近 7 天）

### 歌单 & 收藏

- 创建 / 编辑 / 删除个人歌单
- 歌单封面上传
- 喜欢 / 取消喜欢歌曲
- 歌曲添加至指定歌单

### 管理员后台

- 用户列表管理（封禁 / 解封 / 权限修改）
- 数据大盘（总用户数、新增用户、歌单数、收藏数、播放次数）
- 系统超管账号保护（不可被删除 / 封禁 / 降权）

---

## 📝 数据库说明

| 表名 | 说明 |
|---|---|
| `users` | 用户信息（继承 Django AbstractUser） |
| `user_liked_songs` | 用户收藏的歌曲 |
| `playlists` | 用户自建歌单 |
| `playlist_songs` | 歌单内的歌曲 |
| `play_history` | 播放历史（自动清理 7 天前记录） |

---

## 📮 接口概览

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/users/register/` | 用户注册 |
| POST | `/api/users/login/` | 用户登录 |
| POST | `/api/users/send-code/` | 发送注册验证码 |
| POST | `/api/users/forgot-password/` | 发送密码重置验证码 |
| POST | `/api/users/reset-password/` | 重置密码 |
| GET/PUT | `/api/users/profile/` | 获取 / 更新用户信息 |
| GET/POST | `/api/users/liked-songs/` | 收藏歌曲列表 / 添加收藏 |
| GET/POST | `/api/users/playlists/` | 歌单列表 / 创建歌单 |
| GET/POST | `/api/users/history/` | 播放历史（自动 7 天清理） |
| GET | `/api/music/search/` | 搜索歌曲 |
| GET | `/api/music/song/<id>/` | 歌曲详情 |

---

## 🧑‍💻 开发者

- 作者：Terry
- 仓库：[GitHub](https://github.com/TeRryNeo/AudioMemo)

---

## 📄 License

本项目仅供学习交流使用，网易云音乐相关数据版权归网易公司所有。
