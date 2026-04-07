# Claude Code API 错误修复指南

## ❌ 问题描述

**错误信息**:
```
API Error: 400 {"error":{"code":"invalid_parameter_error","message":"model `claude-sonnet-4-6` is not supported."}
```

## 🔍 问题根因

你配置的是**阿里云百炼 API**，但 Claude Code 默认使用的模型名称 `claude-sonnet-4-6` 是 Anthropic 官方的命名，阿里云百炼不支持这个模型名称。

## 📋 解决方案

### 方案一：确认代理 API 支持的模型名称（推荐）

你配置的 `https://coding.dashscope.aliyuncs.com/apps/anthropic` 是一个代理层，需要确认该代理支持哪些模型。

**步骤**:

1. **联系 API 提供方**（CC Switch 工作台管理员）询问支持的模型列表

2. **常见代理支持的模型名称**:
   - `claude-sonnet-4-5-20251001` (较新版本)
   - `claude-3-5-sonnet-20241022` (稳定版本)
   - `claude-3-opus-20240229`
   - `claude-3-sonnet-20240229`

3. **测试命令**:
   ```bash
   claude --model claude-3-5-sonnet-20241022 -p "你好，测试"
   ```

### 方案二：使用 Anthropic 官方 API

如果 CC Switch 工作台允许，可以切换到 Anthropic 官方 API：

1. 获取官方 API Key：https://console.anthropic.com/

2. 修改配置文件 `~/.claude/settings.json`:
   ```json
   {
     "env": {
       "ANTHROPIC_AUTH_TOKEN": "你的官方_API_KEY",
       "ANTHROPIC_BASE_URL": "https://api.anthropic.com"
     },
     "model": "claude-sonnet-4-6"
   }
   ```

### 方案三：使用阿里云通义千问模型

如果必须使用阿里云百炼，可以改用通义千问模型：

1. 修改配置文件 `~/.claude/settings.json`:
   ```json
   {
     "env": {
       "ANTHROPIC_AUTH_TOKEN": "你的阿里云_API_KEY",
       "ANTHROPIC_BASE_URL": "https://dashscope.aliyuncs.com/compatible-mode/v1"
     },
     "model": "qwen-plus"
   }
   ```

2. 注意：这需要 CC Switch 工作台支持 OpenAI 兼容模式

## 🔧 当前配置

**文件位置**: `~/.claude/settings.json`

**当前内容**:
```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "sk-sp-a32a80d47eac4539b2cf13fe4341b851",
    "ANTHROPIC_BASE_URL": "https://coding.dashscope.aliyuncs.com/apps/anthropic"
  },
  "model": "claude-sonnet-4-5-20251001",
  "includeCoAuthoredBy": false
}
```

## 📝 调试步骤

### 1. 检查当前配置
```bash
cat ~/.claude/settings.json
```

### 2. 测试 API 连接
```bash
claude --model <模型名称> -p "你好，测试连接"
```

### 3. 查看详细错误日志
```bash
claude --debug -p "测试"
```

### 4. 检查 CC Switch 工作台文档

查看 CC Switch 工作台的配置文档，确认：
- 支持的模型列表
- 正确的 API 端点
- 模型名称映射关系

## 💡 快速测试命令

尝试以下模型名称（按推荐顺序）:

```bash
# 测试 1: 较新的 Sonnet 版本
claude --model claude-3-5-sonnet-20241022 -p "测试"

# 测试 2: Opus 版本
claude --model claude-3-opus-20240229 -p "测试"

# 测试 3: 较旧的 Sonnet 版本
claude --model claude-3-sonnet-20240229 -p "测试"

# 测试 4: Haiku 版本
claude --model claude-3-haiku-20240307 -p "测试"
```

## ⚠️ 注意事项

1. **CC Switch 工作台限制**: 你使用的是企业/团队代理，模型支持取决于代理配置
2. **API Key 有效性**: 确认你的 API Key 有足够配额
3. **网络连通性**: 确保能访问代理服务器

## 📞 获取帮助

如果以上方案都无法解决，请：

1. 联系 CC Switch 工作台管理员
2. 提供完整错误信息
3. 询问支持的模型列表和正确配置方式

---

**最后更新**: 2026-04-07
**问题状态**: 待确认代理支持的模型名称
