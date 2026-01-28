#!/usr/bin/env python3
"""
快速启动脚本
"""
import subprocess
import sys
import os

# 切换到正确目录
os.chdir(r'c:\Users\13054\Desktop\太空游戏工作区\spacefly')

print("=" * 60)
print("🚀 太空游戏 - 相对论太空探索器")
print("=" * 60)
print("\n启动游戏...\n")

# 启动游戏
subprocess.call([sys.executable, 'space_game/main.py'])
