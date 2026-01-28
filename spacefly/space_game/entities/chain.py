# entities/chain.py
"""链条约束"""
import numpy as np


class Chain:
    def apply_constraint(self, player1, player2, chain_length):
        """
        刚体约束: |p1 - p2| = chain_length
        
        Args:
            player1: 第一个玩家
            player2: 第二个玩家
            chain_length: 链条长度
        """
        # 计算两个玩家之间的向量
        delta = player1.position - player2.position
        distance = np.linalg.norm(delta)
        
        # 如果距离为零，避免除以零
        if distance < 1e-10:
            return
        
        # 计算当前距离与目标距离的差值
        difference = distance - chain_length
        
        # 计算修正方向
        direction = delta / distance
        
        # 计算修正量，两个玩家各移动一半
        correction = direction * difference * 0.5
        
        # 修正位置
        player1.position -= correction
        player2.position += correction
        
        # 计算张力
        tension = difference * 1000.0  # 简单的弹簧力模型
        
        # 应用张力到速度（可选，用于更平滑的物理效果）
        if distance > chain_length:
            # 张力方向与delta相反
            tension_direction = -direction
            player1.velocity += tension_direction * tension / player1.mass * 0.01
            player2.velocity -= tension_direction * tension / player2.mass * 0.01
