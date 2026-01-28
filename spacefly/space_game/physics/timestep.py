"""
自适应时间步长计算器
根据距离强引力源的远近动态调整dt
"""
import numpy as np
from config import DT_MIN, DT_MAX, DT_FIXED, USE_ADAPTIVE_TIMESTEP

class AdaptiveTimestep:
    """自适应时间步长管理器"""
    
    def __init__(self):
        self.use_adaptive = USE_ADAPTIVE_TIMESTEP
        self.fixed_dt = DT_FIXED
    
    def calculate_dt(
        self,
        player_positions: list,  # [pos1, pos2]
        celestial_bodies: list   # [(pos, mass, type), ...]
    ) -> float:
        """
        计算当前帧的时间步长
        
        策略:
        - 距离黑洞/中子星 < 10*rs: dt_min
        - 距离 > 1000 单位: dt_max
        - 中间: 对数插值
        
        Args:
            player_positions: 玩家位置列表
            celestial_bodies: 天体列表
        Returns:
            dt: 时间步长
        """
        if not self.use_adaptive:
            return self.fixed_dt
        
        min_distance = float('inf')
        
        # 找到最近的强引力源
        for player_pos in player_positions:
            for body_pos, body_mass, body_type in celestial_bodies:
                if body_type not in ['black_hole', 'neutron_star']:
                    continue
                
                r = np.linalg.norm(player_pos - body_pos)
                
                # 计算史瓦西半径 (简化)
                rs = 2.0 * 6.674e-11 * body_mass / (100.0 * 100.0)
                
                # 归一化距离
                normalized_dist = r / (rs * 10.0)
                min_distance = min(min_distance, normalized_dist)
        
        # 如果没有强引力源
        if min_distance == float('inf'):
            return DT_MAX
        
        # 对数插值
        if min_distance < 1.0:
            return DT_MIN
        elif min_distance > 100.0:
            return DT_MAX
        else:
            # log插值: dt = dt_min + (dt_max - dt_min) * log(dist) / log(100)
            t = np.log(min_distance) / np.log(100.0)
            return DT_MIN + (DT_MAX - DT_MIN) * t
    
    def toggle_adaptive(self):
        """切换自适应/固定模式"""
        self.use_adaptive = not self.use_adaptive