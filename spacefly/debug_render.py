#!/usr/bin/env python3
"""
渲染调试脚本 - 检查摄像机和天体位置
检查OpenGL是否正确初始化和渲染
"""
import sys
import os

# 添加项目路径
spacefly_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, spacefly_dir)

import numpy as np
from core.camera import Camera
from world.generator import generate_random_system

print("=" * 60)
print("🔍 SPACE GAME - 渲染调试工具")
print("=" * 60)

# 1. 摄像机状态
print("\n📷 === 摄像机初始状态 ===")
camera = Camera()
print(f"位置: {camera.position}")
print(f"Yaw: {camera.yaw:.2f}° (偏航)")
print(f"Pitch: {camera.pitch:.2f}° (俯仰)")

view_dir = camera.get_forward_vector()
print(f"视线方向: {view_dir}")

# 2. 生成天体系统
print("\n🌌 === 天体系统生成 ===")
celestial_bodies = generate_random_system(seed=42)
print(f"天体数量: {len(celestial_bodies)}")

# 计算天体中心
if celestial_bodies:
    positions = np.array([body.position for body in celestial_bodies])
    center = np.mean(positions, axis=0)
    print(f"天体中心: {center}")
    print(f"天体包围盒:")
    print(f"  最小: {positions.min(axis=0)}")
    print(f"  最大: {positions.max(axis=0)}")
    
    # 3. 摄像机看向中心
    print("\n🎯 === 摄像机look_at测试 ===")
    camera.look_at(target=center)
    print(f"摄像机已看向中心: {center}")
    print(f"新的Yaw: {camera.yaw:.2f}°")
    print(f"新的Pitch: {camera.pitch:.2f}°")
    print(f"新的视线方向: {camera.get_forward_vector()}")
    
    # 4. 详细的天体信息
    print("\n✨ === 天体详细信息 ===")
    for i, body in enumerate(celestial_bodies):
        distance_to_center = np.linalg.norm(body.position - center)
        distance_to_camera = np.linalg.norm(body.position - camera.position)
        print(f"\n天体 {i}:")
        print(f"  类型: {body.type}")
        print(f"  位置: {body.position}")
        print(f"  质量: {body.mass:.2e}")
        print(f"  半径: {body.radius:.2f}")
        print(f"  到中心距离: {distance_to_center:.2f}")
        print(f"  到摄像机距离: {distance_to_camera:.2f}")
        
        # 检查是否在视锥内
        dir_to_body = body.position - camera.position
        dir_to_body = dir_to_body / np.linalg.norm(dir_to_body)
        cos_angle = np.dot(view_dir, dir_to_body)
        angle = np.degrees(np.arccos(np.clip(cos_angle, -1, 1)))
        fov_half = 30.0  # FOV 60度的一半
        
        if angle < fov_half:
            print(f"  ✅ 在视锥内 (夹角: {angle:.1f}°)")
        else:
            print(f"  ⚠️ 不在视锥内 (夹角: {angle:.1f}°, 需要 < {fov_half}°)")

print("\n" + "=" * 60)
print("✅ 调试信息生成完毕")
print("=" * 60)
print("\n🎮 现在启动游戏: python main.py")
print("📝 查看控制台输出进行诊断")
print("\n控制键:")
print("  W/↑: 向前推进")
print("  A/←, D/→: 旋转")
print("  鼠标拖拽: 旋转视角")
print("  ±: 调整时间流速")
print("  Esc: 暂停菜单")
