const express = require('express');
const cors = require('cors');
const http = require('http');
const WebSocket = require('ws');
const fs = require('fs');
const path = require('path');
const { v4: uuidv4 } = require('uuid');

const app = express();
const PORT = process.env.PORT || 3000;
const WORKSPACE_DIR = '/Users/liukun/.openclaw/workspace';
const STATE_FILE = path.join(__dirname, 'state.json');

// 中间件
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, '../public')));

// 初始化状态
let serverState = {
    status: 'running',
    visitors: 0,
    tasks: [],
    lastUpdate: new Date().toISOString(),
    messages: []
};

// 加载保存的状态
if (fs.existsSync(STATE_FILE)) {
    try {
        serverState = JSON.parse(fs.readFileSync(STATE_FILE, 'utf8'));
    } catch (e) {
        console.log('No saved state found, using default');
    }
}

// 保存状态
function saveState() {
    serverState.lastUpdate = new Date().toISOString();
    fs.writeFileSync(STATE_FILE, JSON.stringify(serverState, null, 2));
}

// WebSocket 服务器（用于实时更新）
const server = http.createServer(app);
const wss = new WebSocket.Server({ server });

wss.on('connection', (ws) => {
    console.log('New WebSocket connection');
    
    // 发送当前状态
    ws.send(JSON.stringify({ type: 'init', state: serverState }));
    
    ws.on('message', (message) => {
        try {
            const data = JSON.parse(message);
            handleMessage(ws, data);
        } catch (e) {
            ws.send(JSON.stringify({ type: 'error', message: 'Invalid message format' }));
        }
    });
    
    ws.on('close', () => {
        console.log('WebSocket connection closed');
    });
});

// 处理 WebSocket 消息
function handleMessage(ws, data) {
    switch (data.type) {
        case 'update_status':
            serverState.status = data.status;
            broadcast({ type: 'status_update', status: serverState.status });
            saveState();
            ws.send(JSON.stringify({ type: 'ack', message: 'Status updated' }));
            break;
            
        case 'add_task':
            const task = {
                id: uuidv4(),
                name: data.name,
                status: 'pending',
                createdAt: new Date().toISOString(),
                completedAt: null
            };
            serverState.tasks.push(task);
            broadcast({ type: 'task_added', task });
            saveState();
            ws.send(JSON.stringify({ type: 'ack', message: 'Task added', task }));
            break;
            
        case 'complete_task':
            const taskIndex = serverState.tasks.findIndex(t => t.id === data.taskId);
            if (taskIndex !== -1) {
                serverState.tasks[taskIndex].status = 'completed';
                serverState.tasks[taskIndex].completedAt = new Date().toISOString();
                broadcast({ type: 'task_updated', task: serverState.tasks[taskIndex] });
                saveState();
            }
            ws.send(JSON.stringify({ type: 'ack', message: 'Task completed' }));
            break;
            
        case 'add_message':
            const message = {
                id: uuidv4(),
                content: data.content,
                from: data.from || 'anonymous',
                timestamp: new Date().toISOString()
            };
            serverState.messages.push(message);
            // 只保留最近 50 条消息
            if (serverState.messages.length > 50) {
                serverState.messages = serverState.messages.slice(-50);
            }
            broadcast({ type: 'new_message', message });
            saveState();
            ws.send(JSON.stringify({ type: 'ack', message: 'Message added' }));
            break;
            
        default:
            ws.send(JSON.stringify({ type: 'error', message: 'Unknown message type' }));
    }
}

// 广播消息给所有连接
function broadcast(data) {
    wss.clients.forEach(client => {
        if (client.readyState === WebSocket.OPEN) {
            client.send(JSON.stringify(data));
        }
    });
}

// REST API

// 获取当前状态
app.get('/api/status', (req, res) => {
    serverState.visitors++;
    res.json(serverState);
});

// 更新状态
app.post('/api/status', (req, res) => {
    const { status } = req.body;
    if (status) {
        serverState.status = status;
        saveState();
        broadcast({ type: 'status_update', status: serverState.status });
        res.json({ success: true, status: serverState.status });
    } else {
        res.status(400).json({ error: 'Status required' });
    }
});

// 获取任务列表
app.get('/api/tasks', (req, res) => {
    res.json(serverState.tasks);
});

// 添加任务
app.post('/api/tasks', (req, res) => {
    const { name } = req.body;
    if (name) {
        const task = {
            id: uuidv4(),
            name,
            status: 'pending',
            createdAt: new Date().toISOString(),
            completedAt: null
        };
        serverState.tasks.push(task);
        saveState();
        broadcast({ type: 'task_added', task });
        res.json({ success: true, task });
    } else {
        res.status(400).json({ error: 'Task name required' });
    }
});

// 完成任务
app.put('/api/tasks/:id/complete', (req, res) => {
    const { id } = req.params;
    const taskIndex = serverState.tasks.findIndex(t => t.id === id);
    if (taskIndex !== -1) {
        serverState.tasks[taskIndex].status = 'completed';
        serverState.tasks[taskIndex].completedAt = new Date().toISOString();
        saveState();
        broadcast({ type: 'task_updated', task: serverState.tasks[taskIndex] });
        res.json({ success: true, task: serverState.tasks[taskIndex] });
    } else {
        res.status(404).json({ error: 'Task not found' });
    }
});

// 获取消息
app.get('/api/messages', (req, res) => {
    res.json(serverState.messages);
});

// 发送消息
app.post('/api/messages', (req, res) => {
    const { content, from } = req.body;
    if (content) {
        const message = {
            id: uuidv4(),
            content,
            from: from || 'anonymous',
            timestamp: new Date().toISOString()
        };
        serverState.messages.push(message);
        if (serverState.messages.length > 50) {
            serverState.messages = serverState.messages.slice(-50);
        }
        saveState();
        broadcast({ type: 'new_message', message });
        res.json({ success: true, message });
    } else {
        res.status(400).json({ error: 'Content required' });
    }
});

// 获取访客统计
app.get('/api/stats', (req, res) => {
    res.json({
        visitors: serverState.visitors,
        activeConnections: wss.clients.size,
        tasks: serverState.tasks.length,
        messages: serverState.messages.length
    });
});

// 启动服务器
server.listen(PORT, '0.0.0.0', () => {
    console.log(`
╔════════════════════════════════════════════════════════╗
║   OpenClaw Web Dashboard 已启动！                        ║
╠════════════════════════════════════════════════════════╣
║   本地访问：http://localhost:${PORT}                      ║
║   局域网访问：http://<你的 IP>:${PORT}                    ║
║   WebSocket: ws://<你的 IP>:${PORT}                       ║
╠════════════════════════════════════════════════════════╣
║   API 端点：                                            ║
║   GET  /api/status    - 获取状态                        ║
║   POST /api/status    - 更新状态                        ║
║   GET  /api/tasks     - 获取任务                        ║
║   POST /api/tasks     - 添加任务                        ║
║   GET  /api/messages  - 获取消息                        ║
║   POST /api/messages  - 发送消息                        ║
║   GET  /api/stats     - 获取统计                        ║
╚════════════════════════════════════════════════════════╝
    `);
    saveState();
});

// 优雅关闭
process.on('SIGINT', () => {
    console.log('\nSaving state and shutting down...');
    saveState();
    server.close(() => {
        console.log('Server closed');
        process.exit(0);
    });
});
