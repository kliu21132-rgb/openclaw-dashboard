# web-dashboard

OpenClaw Web Dashboard 技能 - 管理和控制网站看板

## 功能

- 更新网站状态
- 添加/完成任务
- 发送消息
- 获取统计信息

## 使用方式

在 OpenClaw 中调用：

```
/技能 web-dashboard 更新状态为忙碌
/技能 web-dashboard 添加任务：完成项目部署
/技能 web-dashboard 发送消息：系统已更新
```

## API 端点

- POST /api/status - 更新状态
- POST /api/tasks - 添加任务
- PUT /api/tasks/:id/complete - 完成任务
- POST /api/messages - 发送消息
- GET /api/stats - 获取统计
