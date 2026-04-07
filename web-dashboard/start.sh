#!/bin/bash

# OpenClaw Web Dashboard 启动脚本

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "╔════════════════════════════════════════════════════════╗"
echo "║   OpenClaw Web Dashboard                               ║"
echo "╠════════════════════════════════════════════════════════╣"

# 检查 Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js 未安装，请先安装 Node.js"
    exit 1
fi

echo "✅ Node.js: $(node --version)"
echo "✅ npm: $(npm --version)"

# 检查依赖
if [ ! -d "node_modules" ]; then
    echo "📦 首次运行，安装依赖..."
    npm install
fi

# 获取本机 IP
LOCAL_IP=$(ipconfig getifaddr en0 2>/dev/null || hostname -I | awk '{print $1}')

echo "╠════════════════════════════════════════════════════════╣"
echo "║   访问地址：                                            ║"
echo "║   本地：http://localhost:3000                          ║"
echo "║   局域网：http://${LOCAL_IP}:3000                    ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""
echo "🚀 启动服务器..."
echo ""

# 启动服务器
node api/server.js
