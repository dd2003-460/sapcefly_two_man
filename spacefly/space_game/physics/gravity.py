"""
引力计算: 牛顿引力 + 施瓦西度规修正
"""
import numpy as np
from config import G, C

class GravityCalculator:
    """引力计算器 - 支持牛顿和广义相对论"""
    
    @staticmethod
    def schwarzschild_radius(mass: float) -> float:
        """
        史瓦西半径 rs = 2GM/c²
        Args:
            mass: 天体质量
        Returns:
            rs: 史瓦西半径
        """
        return 2.0 * G * mass / (C * C)
    
    @staticmethod
    def newtonian_force(
        pos1: np.ndarray,
        pos2: np.ndarray,
        mass1: float,
        mass2: float
    ) -> np.ndarray:
        """
        牛顿万有引力 F = GMm/r² (向量形式)
        Args:
            pos1, pos2: 两物体位置
            mass1, mass2: 质量
        Returns:
            force_on_1: 作用在物体1上的力
        """
        r_vec = pos2 - pos1
        r = np.linalg.norm(r_vec)
        
        # 防止碰撞除零
        if r < 1e-3:
            return np.zeros(3)
        
        r_hat = r_vec / r
        force_magnitude = G * mass1 * mass2 / (r * r)
        
        return force_magnitude * r_hat
    
    @staticmethod
    def schwarzschild_force(
        pos1: np.ndarray,
        pos2: np.ndarray,
        mass1: float,
        mass2: float
    ) -> np.ndarray:
        """
        施瓦西度规下的引力 (简化为径向修正)
        F = F_newton * (1 + 3rs/(2r))
        
        Args:
            pos1: 测试粒子位置
            pos2: 黑洞/中子星位置
            mass1: 测试粒子质量
            mass2: 黑洞质量
        Returns:
            force: 修正后引力
        """
        r_vec = pos2 - pos1
        r = np.linalg.norm(r_vec)
        
        rs = GravityCalculator.schwarzschild_radius(mass2)
        
        # 事件视界内限制力的大小（防止爆炸）
        if r <= rs:
            r_hat = r_vec / (r + 1e-10)
            return 1e6 * r_hat  # 降低极大值，防止物理爆炸
        
        # 牛顿项
        f_newton = GravityCalculator.newtonian_force(pos1, pos2, mass1, mass2)
        
        # GR修正项
        correction = 1.0 + 3.0 * rs / (2.0 * r)
        
        return f_newton * correction
    
    @staticmethod
    def time_dilation_factor(pos: np.ndarray, black_hole_pos: np.ndarray, black_hole_mass: float) -> float:
        """
        施瓦西时间膨胀因子 τ = sqrt(1 - rs/r)
        τ < 1 表示时间变慢
        
        Args:
            pos: 观测者位置
            black_hole_pos: 黑洞位置
            black_hole_mass: 黑洞质量
        Returns:
            tau: 时间流逝比例 (0~1)
        """
        r_vec = black_hole_pos - pos
        r = np.linalg.norm(r_vec)
        
        rs = GravityCalculator.schwarzschild_radius(black_hole_mass)
        
        if r <= rs:
            return 0.0  # 视界上时间停止
        
        ratio = rs / r
        if ratio >= 1.0:
            return 1e-6
        
        return np.sqrt(1.0 - ratio)
    
    @staticmethod
    def calculate_total_force(
        test_pos: np.ndarray,
        test_mass: float,
        celestial_bodies: list  # [(pos, mass, type), ...]
    ) -> np.ndarray:
        """
        计算所有天体对测试粒子的总引力
        Args:
            test_pos: 测试粒子位置
            test_mass: 测试粒子质量
            celestial_bodies: 天体列表 [(位置, 质量, 类型), ...]
                             类型: 'normal' | 'black_hole' | 'neutron_star'
        Returns:
            total_force: 总引力向量
        """
        total_force = np.zeros(3)
        
        for body_pos, body_mass, body_type in celestial_bodies:
            if body_type in ['black_hole', 'neutron_star']:
                force = GravityCalculator.schwarzschild_force(
                    test_pos, body_pos, test_mass, body_mass
                )
            else:
                force = GravityCalculator.newtonian_force(
                    test_pos, body_pos, test_mass, body_mass
                )
            
            total_force += force
        
        return total_force