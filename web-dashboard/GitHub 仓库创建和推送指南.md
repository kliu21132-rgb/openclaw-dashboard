# 🚀 创建 GitHub 仓库并部署 - 完整指南

**更新时间**: 2026-04-07 18:05

---

## ✅ 代码已准备好

你的项目已经准备好推送：
- ✅ 代码已提交
- ✅ railway.json 已配置
- ✅ .gitignore 已创建

---

## 📝 请在终端.app 中执行以下步骤

### 步骤 1: 创建 GitHub 仓库（网页界面）

1. **访问**: https://github.com/new
2. **填写**:
   - **Repository name**: `openclaw-dashboard`
   - **Description**: `OpenClaw Web Dashboard`
   - **Public/Private**: 选择 Public（免费）
3. **点击**: **"Create repository"**
4. **复制** 显示的仓库 URL，格式如：
   ```
   https://github.com/你的用户名/openclaw-dashboard.git
   ```

---

### 步骤 2: 推送代码到 GitHub（终端）

```bash
# 进入项目目录
cd /Users/liukun/.openclaw/workspace/web-dashboard

# 添加远程仓库（替换为你的仓库 URL）
git remote add origin https://github.com/你的用户名/openclaw-dashboard.git

# 推送代码
git branch -M main
git push -u origin main
```

**如果提示需要认证**:
- 使用你的 GitHub 账号密码
- 或使用 Personal Access Token（推荐）

---

### 步骤 3: 在 Railway 部署（网页界面）

1. **访问**: https://railway.app
2. **登录**: 用 GitHub 账号登录
3. **点击**: "New Project"
4. **选择**: "Deploy from GitHub repo"
5. **选择**: `openclaw-dashboard` 仓库
6. **等待**: 自动部署（1-2 分钟）

---

### 步骤 4: 获取外网 URL

部署成功后：
1. 点击项目
2. 进入 **"Settings"**
3. 点击 **"Generate Domain"**
4. 获得外网 URL

---

## 🔑 GitHub 认证方法

### 方法 1: 使用 Personal Access Token（推荐）

1. 访问 https://github.com/settings/tokens
2. 点击 **"Generate new token"** → **"Classic"**
3. 勾选权限：`repo`, `workflow`
4. 点击 **"Generate token"**
5. **复制 Token**（只显示一次！）
6. 推送时使用 Token 作为密码

### 方法 2: 使用 GitHub CLI

```bash
# 安装 gh CLI
brew install gh

# 认证
gh auth login

# 创建仓库
gh repo create openclaw-dashboard --public --source=. --push
```

---

## 🎯 快速命令汇总

```bash
# 推送代码（替换 URL 为你的）
cd /Users/liukun/.openclaw/workspace/web-dashboard
git remote add origin https://github.com/你的用户名/openclaw-dashboard.git
git push -u origin main
```

---

## 📊 部署检查清单

- [ ] GitHub 账号已注册
- [ ] 仓库已创建
- [ ] 代码已推送
- [ ] Railway 已登录
- [ ] 项目已部署
- [ ] 外网 URL 已获取

---

## 💡 提示

- GitHub 仓库名称必须唯一
- Railway 免费额度：$5/月
- 部署时间：1-2 分钟
- 外网 URL 格式：`https://xxx-production.up.railway.app`

---

**下一步**: 访问 https://github.com/new 创建仓库！
