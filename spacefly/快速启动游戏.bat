@echo off
REM 太空游戏快速启动脚本 - Windows批处理文件

REM 检查Python是否已安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未检测到Python！
    echo 请先安装Python 3.10+
    pause
    exit /b 1
)

echo.
echo ========================================
echo       太空游戏 - 快速启动
echo ========================================
echo.

REM 获取脚本所在目录
set SCRIPT_DIR=%~dp0
cd /d "%SCRIPT_DIR%"

REM 检查依赖
echo 检查依赖...
python -c "import pygame; import OpenGL; import numpy" >nul 2>&1
if errorlevel 1 (
    echo.
    echo 警告：缺少必要的Python包
    echo 正在安装依赖...
    pip install pygame PyOpenGL numpy -q
)

REM 运行游戏
echo.
echo 启动游戏中...
echo.
python space_game/main.py

REM 等待用户按键（如果游戏异常退出）
if errorlevel 1 (
    echo.
    echo 游戏异常退出！按任意键继续...
    pause
)

exit /b 0
