# 🚀 一键部署到 Railway

**创建时间**: 2026-04-07 17:50

---

## ✅ 准备工作已完成

| 项目 | 状态 |
|------|------|
| Railway CLI | ✅ 已安装 (v4.36.1) |
| railway.json | ✅ 已创建 |
| 项目结构 | ✅ 已优化 |
| 部署指南 | ✅ 已生成 |

---

## 📝 部署步骤

### 步骤 1: 登录 Railway

在**终端.app**中执行：

```bash
cd /Users/liukun/.openclaw/workspace/web-dashboard
./node_modules/.bin/railway login
```

这会打开浏览器，登录 Railway 账号。

**没有 Railway 账号？**
- 访问 https://railway.app
- 用 GitHub 账号登录（最简单）
- 或邮箱注册

---

### 步骤 2: 初始化项目

```bash
./node_modules/.bin/railway init
```

选择：
1. **"Create new project"** (创建新项目)
2. 输入项目名称：`openclaw-dashboard`
3. 选择区域：选择离你最近的（推荐 `asia-northeast1` 东京）

---

### 步骤 3: 部署

```bash
./node_modules/.bin/railway up
```

等待部署完成（约 1-2 分钟）。

---

### 步骤 4: 获取外网 URL

```bash
./node_modules/.bin/railway domain
```

你会得到一个外网 URL：
```
https://openclaw-dashboard-production.up.railway.app
```

---

### 步骤 5: 测试访问

```bash
curl https://你的应用.up.railway.app/api/status
```

或在浏览器访问：
```
https://你的应用.up.railway.app
```

---

## 🌐 使用网页界面部署（更简单）

如果 CLI 部署遇到问题，可以用网页界面：

### 步骤 1: 将代码推送到 GitHub

```bash
cd /Users/liukun/.openclaw/workspace/web-dashboard

# 初始化 Git（如果还没有）
git init
git add -A
git commit -m "Web Dashboard ready for deployment"

# 创建 GitHub 仓库并推送
# 访问 https://github.com/new 创建新仓库
# 然后执行：
git remote add origin https://github.com/你的用户名/你的仓库.git
git push -u origin main
```

### 步骤 2: 在 Railway 部署

1. 访问 https://railway.app
2. 点击 **"New Project"**
3. 选择 **"Deploy from GitHub repo"**
4. 选择你的仓库
5. Railway 会自动部署！

### 步骤 3: 获取 URL

部署成功后，点击项目 → **Settings** → **Domains**，你会看到外网 URL。

---

## 📊 部署后配置

### 环境变量

在 Railway 项目设置中添加：

| 变量 | 值 |
|------|-----|
| `PORT` | `3000` |
| `NODE_ENV` | `production` |

### 域名配置

Railway 提供：
- ✅ 免费子域名：`xxx.up.railway.app`
- ✅ HTTPS 自动配置
- ✅ 可绑定自定义域名

---

## 💰 免费额度

Railway 免费计划：
- ✅ $5/月 额度
- ✅ 足够个人项目使用
- ✅ 按使用量计费
- ✅ 无需信用卡

---

## 🔍 部署状态检查

```bash
# 查看部署状态
./node_modules/.bin/railway status

# 查看日志
./node_modules/.bin/railway logs

# 查看环境变量
./node_modules/.bin/railway variables
```

---

## 🎯 快速命令汇总

```bash
# 登录
./node_modules/.bin/railway login

# 初始化
./node_modules/.bin/railway init

# 部署
./node_modules/.bin/railway up

# 获取域名
./node_modules/.bin/railway domain

# 查看状态
./node_modules/.bin/railway status

# 查看日志
./node_modules/.bin/railway logs
```

---

## 📞 遇到问题？

### 问题 1: 登录失败
**解决**: 在浏览器访问 https://railway.app 手动登录

### 问题 2: 部署失败
**解决**: 查看日志 `railway logs`，检查错误信息

### 问题 3: 无法访问
**解决**: 检查域名配置 `railway domain`

---

## 🌐 部署成功后

你的网站将可以通过外网访问：
```
https://xxx-production.up.railway.app
```

所有人都可以通过这个 URL 访问你的 OpenClaw Web Dashboard！

---

**下一步**: 在终端.app 中执行部署命令
