# Claude Code 安装与配置指南

## ✅ 安装状态

- **安装时间**: 2026-04-07
- **版本**: 2.1.85
- **安装方式**: Homebrew Cask
- **安装位置**: `/opt/homebrew/bin/claude`
- **状态**: ✅ 已安装，待登录
- **健康检查**: ✅ 通过
- **最新版本**: 2.1.92 (可选升级)

---

## 📋 安装步骤回顾

### 1. 系统要求检查
- ✅ macOS (ARM64)
- ✅ Homebrew 5.1.1
- ✅ Node.js v24.14.0

### 2. 安装命令（已完成）
```bash
brew install --cask claude-code
```

### 3. 验证安装
```bash
claude --version
# 输出：2.1.85 (Claude Code)
```

### 4. 健康检查（已完成）
```bash
claude doctor
# 结果：✅ 通过
```

### 5. 可选：升级到最新版本
```bash
brew upgrade --cask claude-code
# 最新版本：2.1.92
```

---

## 🔐 登录认证（需要完成）

### 方式一：扫码登录（推荐）

1. 运行登录命令：
```bash
claude auth login
```

2. 终端会显示二维码

3. 打开手机上的 Claude App

4. 扫描屏幕上的二维码

5. 确认登录

### 方式二：API Key 登录

1. 获取 API Key：
   - 访问 https://console.anthropic.com/
   - 登录你的 Anthropic 账户
   - 创建 API Key

2. 创建配置文件：
```bash
mkdir -p ~/.claude
cat > ~/.claude/settings.json << 'EOF'
{
  "apiKey": "sk-ant-api03-你的_API_KEY"
}
EOF
```

3. 验证登录状态：
```bash
claude auth status
```

---

## 🚀 快速开始

### 交互式会话
```bash
cd /Users/liukun/.openclaw/workspace
claude
```

### 单次命令执行
```bash
claude -p "帮我解释一下这个项目的结构"
```

### 指定模型
```bash
claude --model opus -p "分析这段代码"
```

### 添加工作目录
```bash
claude --add-dir /Users/liukun/.openclaw/workspace
```

---

## 📚 常用命令

| 命令 | 说明 |
|------|------|
| `claude` | 启动交互式会话 |
| `claude -p "提示词"` | 执行单次任务后退出 |
| `claude --resume` | 恢复之前的会话 |
| `claude --continue` | 继续当前目录的会话 |
| `claude auth login` | 登录 |
| `claude auth logout` | 登出 |
| `claude auth status` | 查看登录状态 |
| `claude --help` | 查看帮助 |
| `claude doctor` | 检查健康状态 |

---

## ⚙️ 配置选项

### 全局配置文件位置
`~/.claude/settings.json`

### 常用配置项
```json
{
  "model": "claude-sonnet-4",
  "effort": "medium",
  "theme": "dark",
  "showTokenUsage": true
}
```

### 项目级配置
在项目根目录创建 `.claude/settings.json`

---

## 🔧 调试模式

### 启用调试
```bash
claude --debug
```

### 查看特定类别的调试信息
```bash
claude --debug "api,hooks"
```

### 禁用调试
```bash
claude
```

---

## ⚠️ 注意事项

1. **权限管理**: Claude Code 会请求文件读写、命令执行等权限，首次使用时需要授权
2. **API 费用**: 使用 API Key 方式会产生 API 调用费用
3. **网络要求**: 需要能访问 Anthropic API 服务器
4. **macOS 版本**: 当前使用 macOS 13，Homebrew 提示这是 Tier 3 支持级别

---

## 🆘 故障排除

### 问题：无法登录
- 检查网络连接
- 确认 Anthropic 账户状态正常
- 尝试重新生成 API Key

### 问题：命令执行失败
- 检查权限设置
- 查看调试日志：`claude --debug`
- 运行健康检查：`claude doctor`

### 问题：模型响应慢
- 尝试指定其他模型：`claude --model sonnet`
- 检查 API 配额
- 使用 `--fallback-model` 选项

---

## 📖 官方文档

- 安装指南：https://code.claude.com/docs/en/setup
- 使用文档：https://code.claude.com/docs/en/overview
- Discord 社区：https://anthropic.com/discord

---

## 下一步

1. 完成登录认证
2. 运行 `claude doctor` 检查健康状态
3. 尝试第一个命令：`claude -p "你好，请介绍一下你自己"`
