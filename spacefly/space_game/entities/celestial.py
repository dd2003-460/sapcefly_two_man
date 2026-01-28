# entities/celestial.py
"""天体类定义"""
import numpy as np


class CelestialBody:
    def __init__(self, pos, mass, radius, body_type):
        """
        初始化天体
        
        Args:
            pos: 位置坐标
            mass: 质量
            radius: 半径
            body_type: 天体类型，可选值: 'planet', 'black_hole', 'neutron_star'
        """
        self.position = np.array(pos, dtype=np.float32)
        self.mass = mass
        self.radius = radius
        self.type = body_type
        
        # 设置颜色
        if body_type == 'planet':
            self.color = np.array([0.2, 0.8, 0.2], dtype=np.float32)  # 绿色
        elif body_type == 'black_hole':
            self.color = np.array([0.0, 0.0, 0.0], dtype=np.float32)  # 黑色
        elif body_type == 'neutron_star':
            self.color = np.array([0.8, 0.8, 0.8], dtype=np.float32)  # 白色
        else:
            self.color = np.array([0.5, 0.5, 0.5], dtype=np.float32)  # 灰色
        
        # 其他属性
        self.scale = radius
        self.velocity = np.array([0, 0, 0], dtype=np.float32)
        
        # 黑洞特有属性
        if body_type == 'black_hole':
            self.event_horizon = 2 * 6.67430e-11 * mass / (3e8 ** 2)  # 史瓦西半径
            self.accretion_disk_radius = radius * 3  # 吸积盘半径
            self.accretion_disk_thickness = radius * 0.5  # 吸积盘厚度
    
    def get_state(self):
        """
        获取天体状态
        
        Returns:
            状态字典
        """
        return {
            'position': self.position.tolist(),
            'mass': self.mass,
            'radius': self.radius,
            'type': self.type,
            'color': self.color.tolist()
        }
