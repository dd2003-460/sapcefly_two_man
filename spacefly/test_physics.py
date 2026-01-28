#!/usr/bin/env python3
"""快速测试物理修复"""
import sys
import os

# 添加路径
spacefly_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, spacefly_dir)
os.chdir(os.path.join(spacefly_dir, 'space_game'))

import numpy as np
from entities.player import Player
from world.generator import generate_random_system

print("=" * 60)
print("🧪 物理系统快速测试")
print("=" * 60)

# 生成天体系统
print("\n1️⃣ 生成天体系统...")
bodies = generate_random_system(seed=42)
print(f"✅ 生成 {len(bodies)} 个天体")

for i, body in enumerate(bodies):
    print(f"   天体 {i}: 质量={body.mass:.2e}, 半径={body.radius:.1f}, 类型={body.type}")

# 创建玩家
print("\n2️⃣ 创建玩家...")
player = Player(position=[0, 0, 0])
print(f"✅ 玩家初始位置: {player.position}")
print(f"   玩家质量: {player.mass}")
print(f"   最大加速度限制: 100.0 m/s²")

# 测试物理
print("\n3️⃣ 测试引力计算...")
test_time = 0.016  # 16ms (60fps)

for step in range(5):
    player.acceleration = np.array([0, 0, 0], dtype=np.float32)
    
    # 计算所有天体的引力
    for body in bodies:
        player.apply_gravity(body, test_time)
    
    print(f"\n   步骤 {step+1}:")
    print(f"   加速度: {player.acceleration} (m/s²)")
    acc_mag = np.linalg.norm(player.acceleration)
    print(f"   加速度大小: {acc_mag:.2f} m/s²")
    
    if acc_mag > 100.0:
        print(f"   ❌ 超过限制! (应该 <= 100)")
    else:
        print(f"   ✅ 在安全范围内")
    
    # 更新速度和位置
    player.velocity += player.acceleration * test_time
    player.position += player.velocity * test_time
    
    print(f"   位置: {player.position}")
    print(f"   速度大小: {np.linalg.norm(player.velocity):.2f} m/s")

print("\n" + "=" * 60)
print("✅ 物理测试完毕")
print("=" * 60)
print("\n预期结果:")
print("- 加速度应该被限制在 100 m/s² 以内")
print("- 玩家位置应该缓慢移动，不会飙升")
print("- 速度应该逐步增加，不会瞬间巨大")
