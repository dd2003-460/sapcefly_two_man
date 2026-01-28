#!/bin/bash
# 太空游戏快速启动脚本 - macOS/Linux

echo ""
echo "========================================"
echo "       太空游戏 - 快速启动"
echo "========================================"
echo ""

# 检查Python是否已安装
if ! command -v python3 &> /dev/null; then
    echo "错误：未检测到Python！"
    echo "请先安装Python 3.10+"
    exit 1
fi

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# 检查依赖
echo "检查依赖..."
python3 -c "import pygame; import OpenGL; import numpy" 2>/dev/null
if [ $? -ne 0 ]; then
    echo ""
    echo "警告：缺少必要的Python包"
    echo "正在安装依赖..."
    pip3 install pygame PyOpenGL numpy -q
fi

# 运行游戏
echo ""
echo "启动游戏中..."
echo ""
python3 space_game/main.py

# 处理游戏异常退出
if [ $? -ne 0 ]; then
    echo ""
    echo "游戏异常退出！"
fi

exit 0
