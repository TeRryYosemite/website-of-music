# 音纪音乐 - 在线音乐平台

基于 **Python Django + Vue.js** 构建的全栈在线音乐平台，数据来源于网易云音乐 API。

## 技术栈

| 层次 | 技术 |
|------|------|
| 前端 | Vue 3 + Vite + Pinia + Vue Router + Axios |
| 后端 | Python Django 4.2 + Django REST Framework + JWT |
| 数据库 | SQLite（开发）/ MySQL（生产） |
| 缓存 | 本地内存（开发）/ Redis（生产） |
| 音乐 API | NeteaseCloudMusicApi (NodeJS) |

## 快速启动

### 1. 启动网易云音乐 API 服务
```bash
# 在 netease-music-master 目录下，已在运行：
npx NeteaseCloudMusicApi@latest
# 服务地址：http://localhost:3000
```

### 2. 启动后端（Django）
```bash
cd music-platform/backend

# 首次安装依赖
pip install -r requirements.txt

# 执行数据库迁移（首次）
python manage.py makemigrations users
python manage.py migrate

# 启动开发服务器
python manage.py runserver 8000
# 服务地址：http://localhost:8000
```

### 3. 启动前端（Vue）
```bash
cd music-platform/frontend

# 首次安装依赖（已完成）
npm install

# 启动开发服务器
npm run dev
# 访问地址：http://localhost:5173
```

## 接口说明

### 音乐接口（代理网易云）
| 接口 | 说明 |
|------|------|
| `GET /api/music/banner/` | 首页 Banner |
| `GET /api/music/personalized/` | 推荐歌单 |
| `GET /api/music/search/?keywords=xxx` | 搜索 |
| `GET /api/music/song/detail/?ids=xxx` | 歌曲详情 |
| `GET /api/music/song/url/?id=xxx` | 播放 URL |
| `GET /api/music/song/lyric/?id=xxx` | 歌词 |
| `GET /api/music/toplist/` | 排行榜 |
| `GET /api/music/artist/?id=xxx` | 歌手详情 |

### 用户接口（自建）
| 接口 | 说明 |
|------|------|
| `POST /api/users/register/` | 注册 |
| `POST /api/users/login/` | 登录（返回 JWT）|
| `GET/PUT /api/users/profile/` | 个人信息 |
| `GET/POST /api/users/liked-songs/` | 收藏歌曲 |
| `GET/POST /api/users/playlists/` | 用户歌单 |
| `GET/POST /api/users/history/` | 播放历史 |

## 切换 MySQL / Redis（生产环境）

在 `backend/` 目录下复制 `.env.example` 为 `.env`，填写以下内容：

```env
DB_ENGINE=mysql
DB_NAME=music_platform
DB_USER=root
DB_PASSWORD=yourpassword
DB_HOST=127.0.0.1
DB_PORT=3306

REDIS_URL=redis://127.0.0.1:6379/0
```

## 项目结构

```
music-platform/
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── config/
│   │   ├── settings.py      # 全局配置
│   │   └── urls.py          # 根路由
│   └── apps/
│       ├── users/           # 用户模块
│       └── music/           # 音乐代理模块
└── frontend/
    └── src/
        ├── api/             # Axios 请求封装
        ├── store/           # Pinia 状态管理
        ├── router/          # Vue Router
        ├── components/      # 布局+音乐组件
        └── views/           # 页面视图
```
