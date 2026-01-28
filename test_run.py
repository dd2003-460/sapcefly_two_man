#!/usr/bin/env python3
"""
快速测试游戏运行（10秒后自动关闭）
"""
import subprocess
import time
import sys
import os

# 进入游戏目录
os.chdir(r'c:\Users\13054\Desktop\太空游戏工作区\spacefly')

print("[START] Launching game...")
print("Waiting 10 seconds, observing console output...")
print("-" * 60)

# 启动游戏进程
proc = subprocess.Popen(
    [sys.executable, 'space_game/main.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding='utf-8',
    errors='replace',
    bufsize=1
)

# 读取10秒的输出
start_time = time.time()
try:
    while time.time() - start_time < 10:
        line = proc.stdout.readline()
        if line:
            print(line.rstrip())
except KeyboardInterrupt:
    pass
finally:
    # 终止进程
    proc.terminate()
    try:
        proc.wait(timeout=2)
    except subprocess.TimeoutExpired:
        proc.kill()
    
    print("-" * 60)
    print("[END] Game closed")
