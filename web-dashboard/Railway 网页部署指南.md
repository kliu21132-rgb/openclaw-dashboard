# 🌐 Railway 网页界面部署指南（推荐）

**更新时间**: 2026-04-07 17:55

---

## ✅ 为什么使用网页界面？

- ✅ 无需 CLI 认证（避免超时问题）
- ✅ 可视化操作，更简单
- ✅ 自动检测项目类型
- ✅ 实时查看部署日志

---

## 📝 部署步骤

### 步骤 1: 将代码推送到 GitHub

```bash
cd /Users/liukun/.openclaw/workspace/web-dashboard

# 添加新文件
git add -A

# 提交
git commit -m "Ready for Railway deployment"

# 推送到 GitHub
git push origin main
```

**没有 GitHub 仓库？**

1. 访问 https://github.com/new
2. 创建新仓库，名称如：`openclaw-dashboard`
3. 复制仓库 URL
4. 执行：
   ```bash
   git remote add origin https://github.com/你的用户名/openclaw-dashboard.git
   git push -u origin main
   ```

---

### 步骤 2: 在 Railway 网页界面部署

#### 2.1 登录 Railway

1. 访问 https://railway.app
2. 点击 **"Login"**
3. 选择 **"Login with GitHub"**（推荐）或邮箱登录

#### 2.2 创建新项目

1. 点击 **"New Project"**
2. 选择 **"Deploy from GitHub repo"**
3. 选择你的仓库 `openclaw-dashboard`

#### 2.3 配置部署

Railway 会自动检测 Node.js 项目，确认以下设置：

| 设置 | 值 |
|------|-----|
| **Build Command** | `npm install` |
| **Start Command** | `node api/server.js` |
| **Root Directory** | `web-dashboard` (如果需要) |

#### 2.4 开始部署

点击 **"Deploy"**，等待 1-2 分钟。

---

### 步骤 3: 获取外网 URL

部署成功后：

1. 点击项目卡片
2. 进入 **"Settings"** 标签
3. 滚动到 **"Domains"** 部分
4. 点击 **"Generate Domain"**
5. 你会看到外网 URL：
   ```
   https://openclaw-dashboard-production.up.railway.app
   ```

---

### 步骤 4: 配置环境变量

在 Railway 项目页面：

1. 点击 **"Variables"** 标签
2. 添加以下变量：

| 变量名 | 值 |
|--------|-----|
| `PORT` | `3000` |
| `NODE_ENV` | `production` |

3. 点击 **"Save"**

---

### 步骤 5: 测试访问

在浏览器访问你的外网 URL：
```
https://你的应用.up.railway.app
```

或测试 API：
```bash
curl https://你的应用.up.railway.app/api/status
```

---

## 🎯 快速命令汇总

```bash
# 推送代码到 GitHub
cd /Users/liukun/.openclaw/workspace/web-dashboard
git add -A
git commit -m "Update for deployment"
git push origin main
```

---

## 🔍 部署后检查

### 检查部署状态

在 Railway 项目页面查看：
- ✅ 部署状态（绿色表示成功）
- ✅ 构建日志
- ✅ 运行日志

### 检查外网访问

```bash
# 测试 API
curl https://你的应用.up.railway.app/api/status

# 应该返回：
# {"status":"running","visitors":0,...}
```

---

## 💰 免费额度

Railway 免费计划：
- ✅ $5/月 额度
- ✅ 按使用量计费
- ✅ 无需信用卡
- ✅ 足够个人项目使用

---

## 📊 部署架构

```
GitHub 仓库
    ↓ (自动触发)
Railway 部署
    ↓
外网 URL
    ↓
用户访问
```

---

## 🎨 项目文件结构

确保以下文件存在：

```
web-dashboard/
├── api/
│   └── server.js      # 主服务器文件
├── public/
│   └── index.html     # 前端页面
├── package.json       # 依赖配置
├── railway.json       # Railway 配置
└── .gitignore         # Git 忽略文件
```

---

## 📞 遇到问题？

### 问题 1: 部署失败
**解决**: 查看构建日志，检查错误信息

### 问题 2: 无法访问
**解决**: 检查 PORT 环境变量是否设置为 3000

### 问题 3: WebSocket 不工作
**解决**: Railway 支持 WebSocket，无需额外配置

---

## 🌟 部署成功标志

- ✅ 绿色对勾表示部署成功
- ✅ 可以访问外网 URL
- ✅ API 返回正常响应
- ✅ 网页正常加载

---

**下一步**: 将代码推送到 GitHub，然后在 Railway 网页界面部署
