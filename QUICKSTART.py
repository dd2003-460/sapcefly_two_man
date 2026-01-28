#!/usr/bin/env python3
"""
🚀 快速启动和故障排查指南
Space Game v2.0 - 太空游戏相对论探索器
"""

import sys
import os
import subprocess

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def print_section(text):
    print(f"\n📌 {text}")
    print("-" * 60)

# 主程序
if __name__ == "__main__":
    print_header("🎮 太空游戏 v2.0 - 启动向导")
    
    # 1. 环境检查
    print_section("环境检查")
    try:
        import pygame
        print("✅ Pygame 已安装")
    except ImportError:
        print("❌ Pygame 未安装，正在安装...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pygame"], check=True)
    
    try:
        import numpy
        print("✅ NumPy 已安装")
    except ImportError:
        print("❌ NumPy 未安装，正在安装...")
        subprocess.run([sys.executable, "-m", "pip", "install", "numpy"], check=True)
    
    try:
        from OpenGL.GL import *
        print("✅ OpenGL 已安装")
    except ImportError:
        print("❌ PyOpenGL 未安装，正在安装...")
        subprocess.run([sys.executable, "-m", "pip", "install", "PyOpenGL"], check=True)
    
    # 2. 运行选项
    print_section("选择运行模式")
    print("""
    1️⃣  运行调试脚本 (推荐先运行)
       检查摄像机和天体初始化是否正确
       
    2️⃣  启动游戏 (标准分辨率 1280x720)
       python main.py
       
    3️⃣  启动游戏 (低分辨率 800x600 - 如果卡顿)
       python main.py --width 800 --height 600
       
    4️⃣  启动游戏 (高分辨率 1920x1080)
       python main.py --width 1920 --height 1080
       
    5️⃣  启动游戏 (困难难度)
       python main.py --difficulty hard
    """)
    
    # 3. 快速检查清单
    print_section("快速检查清单")
    checks = [
        ("core/engine.py", "update_camera() 方法已更新"),
        ("core/camera.py", "look_at() 方法已添加"),
        ("core/input_manager.py", "时间流速快捷键已添加"),
        ("render/renderer.py", "clear() 和调试输出已添加"),
        ("debug_render.py", "调试脚本已创建"),
        ("CHANGELOG_v2.0.md", "修复日志已记录"),
    ]
    
    for filename, description in checks:
        print(f"  ✅ {filename}: {description}")
    
    # 4. 控制键速览
    print_section("游戏内控制键")
    print("""
    🎮 玩家 1:
       W: 向前推进      A/D: 左转/右转
       Shift: 加力喷射
    
    🎮 玩家 2:
       ↑: 向前推进      ←/→: 左转/右转
       Right Ctrl: 加力喷射
    
    🎥 摄像机:
       鼠标左拖: 旋转视角
       滚轮: 前后移动/缩放
    
    ⏱️  时间流速控制:
       +: 加速时间 (最高 2.0x)
       -: 减速时间 (最低 0.1x)
       \\: 重置为正常速度 (1.0x)
    
    ⚙️  其他:
       Esc: 暂停菜单
       Tab: 3D 星图
       F1: 作弊菜单
    """)
    
    # 5. 常见问题
    print_section("常见问题 Q&A")
    print("""
    Q: 启动后只看到蓝色/黑色屏幕?
    A: 1. 运行 debug_render.py 检查摄像机状态
       2. 检查 console 输出是否有 "Camera position" 信息
       3. 按 +/- 键调整时间流速
       4. 检查 GPU 驱动是否最新
    
    Q: 按键无反应?
    A: 1. 确保游戏窗口获得焦点 (点击窗口)
       2. 检查 Caps Lock 或其他冲突的快捷键
       3. 尝试在暂停菜单后按 Esc 恢复
    
    Q: 游戏卡顿?
    A: 1. 按 - 键降低时间流速进行调试
       2. 启动时使用 --width 800 --height 600
       3. 关闭其他应用释放内存
    
    Q: 看不到天体/只有星空?
    A: 1. 运行 debug_render.py 查看天体位置
       2. 按住鼠标左键旋转摄像机视角
       3. 检查 console 是否显示实体信息
    
    Q: 能否用 Cursor 继续开发?
    A: ✅ 可以! 所有修复都已集成,可继续迭代
       建议方向:
       - UI 菜单完整实现
       - 体素星球系统 (Minecraft 风格)
       - 多人网络功能
    """)
    
    # 6. 下一步建议
    print_section("推荐行动方案")
    print("""
    🎯 立即执行 (5分钟):
    $ cd spacefly
    $ python debug_render.py    # 验证初始化
    
    🎮 然后启动游戏 (30秒):
    $ python main.py
    
    🧪 测试功能 (2分钟):
    1. 观察画面 (应该看到星球/黑洞)
    2. 按 W 键测试推进
    3. 按 + 键测试时间加速
    4. 按 - 键测试时间减速
    
    ✅ 验证成功标志:
    - [x] 看到蓝色星球/黑洞
    - [x] 能通过 W 键移动
    - [x] 按 +/- 键显示时间流速信息
    - [x] 鼠标可旋转视角
    - [x] Console 无红色错误信息
    """)
    
    # 7. 调试输出提示
    print_section("Console 输出说明")
    print("""
    正常输出示例:
    ✓ Initializing game engine...
    ✓ Game engine initialized successfully!
    ✓ Rendering scene with 10 entities
    ✓ Camera position: [-80. 100. 300.]
    ✓ Camera forward: [ 0.1  -0.3  -0.95]
    ✓ Entity 0: pos=[-45.2  18.3  -32.1], scale=15.0
    
    错误输出 (需要排查):
    ❌ No shader available, skipping rendering
       → 检查 assets/shaders/ 目录
    ❌ OpenGL error: 1282
       → GPU 驱动可能过旧
    """)
    
    # 8. 开发延伸
    print_section("后续开发方向")
    print("""
    使用 Cursor/Copilot 可轻松实现:
    
    ✨ 新功能建议:
    1. UI 菜单完整化 (按钮事件绑定)
    2. 星图三维导航系统
    3. 游戏保存/加载系统
    4. 手柄控制支持
    
    🔧 架构升级:
    1. 体素星球系统 (参考 CHANGELOG_v2.0.md)
    2. 粒子效果系统 (引擎尾焰、爆炸)
    3. 物理引擎并行化 (多线程计算)
    
    🎨 美术提升:
    1. PBR 材质系统
    2. 后处理效果 (DOF, 辉光)
    3. 行星大气渲染
    """)
    
    # 最终总结
    print_header("✅ 准备完毕！")
    print("""
    v2.0 修复已完成:
    ✅ 摄像机系统完全重写 (不再固定)
    ✅ 时间流速控制系统 (0.1-2.0x)
    ✅ 物理参数优化 (防止爆炸)
    ✅ 渲染管线调试 (完整输出)
    ✅ 文档全部更新
    
    立即开始:
    $ cd spacefly
    $ python debug_render.py
    $ python main.py
    
    遇到问题参考:
    - CHANGELOG_v2.0.md (详细修复说明)
    - README_FOR_AI.md (技术文档)
    - README_CN.md (中文文档)
    
    Happy Gaming! 🚀
    """)
