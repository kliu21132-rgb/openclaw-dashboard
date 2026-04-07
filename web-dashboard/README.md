# OpenClaw Web Dashboard

一个可被外部访问的 OpenClaw 状态看板网站。

## 🚀 快速开始

### 1. 安装依赖
```bash
cd /Users/liukun/.openclaw/workspace/web-dashboard
npm install
```

### 2. 启动服务
```bash
# 方式 1: 使用启动脚本
./start.sh

# 方式 2: 直接运行
npm start

# 方式 3: 开发模式（自动重载）
npm run dev
```

### 3. 访问网站
- **本地访问**: http://localhost:3000
- **局域网访问**: http://<你的 IP>:3000

## 🌐 让外网访问

### 方式 1: 使用 ngrok（推荐，最简单）
```bash
# 安装 ngrok
brew install ngrok

# 启动 ngrok
ngrok http 3000
```
ngrok 会给你一个外网可访问的 URL，如：https://xxx.ngrok.io

### 方式 2: 使用 Cloudflare Tunnel
```bash
# 安装 cloudflared
brew install cloudflared

# 启动隧道
cloudflared tunnel --url http://localhost:3000
```

### 方式 3: 部署到服务器
如果有公网服务器，可以：
```bash
# 使用 pm2 管理进程
npm install -g pm2
pm2 start api/server.js --name openclaw-dashboard

# 使用 nginx 反向代理
# 配置 nginx 将域名请求转发到 localhost:3000
```

## 📡 API 文档

### 获取状态
```bash
GET /api/status
```

### 更新状态
```bash
POST /api/status
Body: { "status": "running|stopped|busy" }
```

### 获取任务列表
```bash
GET /api/tasks
```

### 添加任务
```bash
POST /api/tasks
Body: { "name": "任务名称" }
```

### 完成任务
```bash
PUT /api/tasks/:id/complete
```

### 获取消息
```bash
GET /api/messages
```

### 发送消息
```bash
POST /api/messages
Body: { "content": "消息内容", "from": "发送者" }
```

### 获取统计
```bash
GET /api/stats
```

## 🔌 WebSocket 实时通信

网站使用 WebSocket 实现实时更新，无需刷新即可看到：
- 状态变化
- 新任务添加
- 新消息到达

## 🛠️ 与 OpenClaw 集成

### 在 OpenClaw 中调用网站 API

```javascript
// 更新网站状态
fetch('http://localhost:3000/api/status', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ status: 'busy' })
});

// 添加任务
fetch('http://localhost:3000/api/tasks', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name: '新任务' })
});
```

### 创建 OpenClaw Skill

可以参考 `skills/` 目录下的其他 skill，创建一个 `web-dashboard` skill 来方便调用。

## 📊 功能特性

- ✅ **实时状态显示** - WebSocket 实时更新
- ✅ **任务管理** - 添加、完成、查看任务
- ✅ **消息互动** - 访客可以留言
- ✅ **统计面板** - 访客数、任务数、消息数
- ✅ **响应式设计** - 支持手机和电脑
- ✅ **美观界面** - 渐变色、卡片式设计

## 🔒 安全提示

当前版本为演示版本，生产环境建议：
1. 添加用户认证
2. 启用 HTTPS
3. 配置防火墙
4. 限制 API 访问频率
5. 数据持久化到数据库

## 📝 状态文件

网站状态保存在 `api/state.json`，重启后会保留。

## 🎨 自定义

- 修改 `public/index.html` 自定义界面
- 修改 `api/server.js` 自定义 API 逻辑
- 修改 CSS 变量自定义颜色主题

## 📞 问题反馈

如有问题，请查看日志或联系管理员。
