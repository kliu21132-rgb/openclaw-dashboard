# 🌐 ngrok 外网访问配置指南

## ✅ ngrok 已安装

ngrok 已成功安装到你的系统：
- **路径**: `/opt/homebrew/bin/ngrok`
- **版本**: 3.37.3

---

## 🔑 第一步：注册 ngrok 账号（免费）

1. 访问 https://ngrok.com/signup
2. 注册免费账号
3. 获取你的 Authtoken

---

## ⚙️ 第二步：配置 Authtoken

注册后，在终端执行：

```bash
ngrok config add-authtoken 你的_Authtoken
```

示例：
```bash
ngrok config add-authtoken 2aBcDeFgHiJkLmNoPqRsTuVwXyZ123456789
```

---

## 🚀 第三步：启动 ngrok

### 方式 1: 简单启动（推荐）
```bash
ngrok http 3000
```

### 方式 2: 使用固定域名（需要付费）
```bash
ngrok http 3000 --url=your-name.ngrok.io
```

### 方式 3: 后台运行
```bash
ngrok http 3000 &
```

---

## 📊 第四步：获取外网 URL

启动后，ngrok 会显示类似信息：

```
Forwarding    https://abc123.ngrok-free.app -> http://localhost:3000
```

这个 `https://abc123.ngrok-free.app` 就是你的外网访问 URL！

任何人都可以通过这个 URL 访问你的网站。

---

## 🔍 第五步：查看 ngrok 状态

### 查看隧道列表
```bash
ngrok tunnel list
```

### 查看隧道详情
```bash
ngrok tunnel inspect
```

### 查看请求日志
```bash
ngrok tunnel logs
```

---

## 🛑 停止 ngrok

按 `Ctrl+C` 停止当前运行的 ngrok。

---

## 📱 使用示例

### 启动网站 + ngrok

```bash
# 终端 1: 启动网站
cd /Users/liukun/.openclaw/workspace/web-dashboard
npm start

# 终端 2: 启动 ngrok
ngrok http 3000
```

### 使用启动脚本

```bash
# 终端 1: 启动网站
./web-dashboard/start.sh

# 终端 2: 启动 ngrok
ngrok http 3000
```

---

## 🎯 免费计划限制

| 项目 | 限制 |
|------|------|
| 隧道数量 | 1 个 |
| 流量 | 每月 40GB |
| 域名 | 随机分配（每次重启会变） |
| 并发连接 | 最多 40 个 |

---

## 💡 替代方案

如果不想使用 ngrok，还有其他选择：

### 1. Cloudflare Tunnel（免费，更稳定）
```bash
brew install cloudflared
cloudflared tunnel --url http://localhost:3000
```

### 2. LocalXpose（免费）
```bash
brew install localxpose
loclx tunnel http --to localhost:3000
```

### 3. 部署到公网服务器
- Vercel
- Netlify
- Railway
- Render

---

## 📞 当前网站状态

- **本地访问**: http://localhost:3000
- **局域网访问**: http://30.165.9.80:3000
- **外网访问**: 启动 ngrok 后获取

---

## 🤖 使用 OpenClaw 控制网站

```bash
# 更新状态
curl -X POST http://localhost:3000/api/status \
  -H "Content-Type: application/json" \
  -d '{"status": "running"}'

# 添加任务
curl -X POST http://localhost:3000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"name": "新任务"}'

# 发送消息
curl -X POST http://localhost:3000/api/messages \
  -H "Content-Type: application/json" \
  -d '{"content": "你好", "from": "OpenClaw"}'
```

---

**创建时间**: 2026-04-07  
**状态**: 等待 ngrok 认证配置
