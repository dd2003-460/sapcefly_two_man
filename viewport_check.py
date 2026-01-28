#!/usr/bin/env python3
"""
快速视口对比：显示前几帧的摄像机和天体位置
"""
import subprocess
import time
import sys
import os

os.chdir(r'c:\Users\13054\Desktop\太空游戏工作区\spacefly')

print("[VIEWPORT CHECK] Launching game for 8 seconds...")
print("=" * 70)

proc = subprocess.Popen(
    [sys.executable, 'space_game/main.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding='utf-8',
    errors='replace',
    bufsize=1
)

start_time = time.time()
frame_count = 0
camera_positions = []
entity_positions = []

try:
    while time.time() - start_time < 8:
        line = proc.stdout.readline()
        if line:
            # 只显示关键信息
            if '[CAMERA] Position:' in line:
                print(line.rstrip())
                frame_count += 1
            elif 'Entity 0:' in line:
                print(line.rstrip())
except KeyboardInterrupt:
    pass
finally:
    proc.terminate()
    try:
        proc.wait(timeout=2)
    except subprocess.TimeoutExpired:
        proc.kill()
    
    print("=" * 70)
    print(f"[RESULT] Captured {frame_count} frames")
    print("\n分析:")
    print("- 摄像机应该在靠近玩家的位置（后上方，约[0, 30, 120]偏移）")
    print("- 应该能看到Entity 0-7（天体）的细节，不只是远处的轮廓")
    print("- 如果看不到天体，需要进一步调整摄像机距离或FOV")
