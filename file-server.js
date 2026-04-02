const http = require('http');
const fs = require('fs');
const path = require('path');
const url = require('url');

const PORT = 8080;
const WORKSPACE_DIR = '/Users/liukun/.openclaw/workspace';

const server = http.createServer((req, res) => {
    const parsedUrl = url.parse(req.url, true);
    const pathname = parsedUrl.pathname;

    // CORS 头
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

    if (req.method === 'OPTIONS') {
        res.writeHead(200);
        res.end();
        return;
    }

    // API: 列出目录内容
    if (pathname === '/api/list') {
        const queryPath = parsedUrl.query.path || '/';
        const fullPath = path.join(WORKSPACE_DIR, queryPath);

        // 安全检查：确保路径在 workspace 内
        if (!fullPath.startsWith(WORKSPACE_DIR)) {
            res.writeHead(403);
            res.end(JSON.stringify({ error: 'Access denied' }));
            return;
        }

        fs.stat(fullPath, (err, stats) => {
            if (err) {
                res.writeHead(404);
                res.end(JSON.stringify({ error: 'Path not found' }));
                return;
            }

            if (!stats.isDirectory()) {
                res.writeHead(400);
                res.end(JSON.stringify({ error: 'Not a directory' }));
                return;
            }

            fs.readdir(fullPath, { withFileTypes: true }, (err, entries) => {
                if (err) {
                    res.writeHead(500);
                    res.end(JSON.stringify({ error: err.message }));
                    return;
                }

                const result = entries.map(entry => {
                    const itemPath = path.join(queryPath, entry.name);
                    return {
                        name: entry.name,
                        path: itemPath,
                        isDirectory: entry.isDirectory(),
                        size: entry.isDirectory() ? 0 : fs.statSync(path.join(fullPath, entry.name)).size,
                        modified: fs.statSync(path.join(fullPath, entry.name)).mtime
                    };
                });

                res.writeHead(200, { 'Content-Type': 'application/json' });
                res.end(JSON.stringify(result, null, 2));
            });
        });
        return;
    }

    // API: 读取文件内容
    if (pathname === '/api/read') {
        const queryPath = parsedUrl.query.path || '';
        const fullPath = path.join(WORKSPACE_DIR, queryPath);

        if (!fullPath.startsWith(WORKSPACE_DIR)) {
            res.writeHead(403);
            res.end(JSON.stringify({ error: 'Access denied' }));
            return;
        }

        fs.readFile(fullPath, 'utf-8', (err, data) => {
            if (err) {
                res.writeHead(500);
                res.end(JSON.stringify({ error: err.message }));
                return;
            }

            res.writeHead(200, { 'Content-Type': 'text/plain' });
            res.end(data);
        });
        return;
    }

    // 静态文件服务
    let filePath = pathname === '/' ? '/file-manager.html' : decodeURIComponent(pathname);
    filePath = path.join(WORKSPACE_DIR, filePath);

    // 安全检查
    if (!filePath.startsWith(WORKSPACE_DIR)) {
        res.writeHead(403);
        res.end('Access denied');
        return;
    }

    const ext = path.extname(filePath).toLowerCase();
    const contentTypes = {
        '.html': 'text/html; charset=utf-8',
        '.css': 'text/css; charset=utf-8',
        '.js': 'application/javascript; charset=utf-8',
        '.json': 'application/json; charset=utf-8',
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.gif': 'image/gif',
        '.md': 'text/markdown; charset=utf-8',
        '.txt': 'text/plain; charset=utf-8',
        '.pdf': 'application/pdf'
    };

    const contentType = contentTypes[ext] || 'application/octet-stream';

    fs.readFile(filePath, (err, content) => {
        if (err) {
            if (err.code === 'ENOENT') {
                res.writeHead(404);
                res.end('File not found: ' + pathname);
            } else {
                res.writeHead(500);
                res.end('Server error: ' + err.code);
            }
        } else {
            res.writeHead(200, { 
                'Content-Type': contentType,
                'Access-Control-Allow-Origin': '*'
            });
            res.end(content);
        }
    });
});

server.listen(PORT, () => {
    console.log(`
╔════════════════════════════════════════════════════════╗
║  📂 商服运营文件管理服务器已启动                        ║
║                                                        ║
║  访问地址：http://localhost:${PORT}                     ║
║  或：http://127.0.0.1:${PORT}                           ║
║                                                        ║
║  目录：${WORKSPACE_DIR}                        ║
║                                                        ║
║  按 Ctrl+C 停止服务器                                  ║
╚════════════════════════════════════════════════════════╝
    `);
});
