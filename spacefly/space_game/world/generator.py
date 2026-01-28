# world/generator.py
"""随机天体生成"""
import numpy as np
from entities.celestial import CelestialBody


def generate_random_system(seed):
    """
    生成随机太阳系
    
    Args:
        seed: 随机种子
    
    Returns:
        天体列表，包含2-3个强引力源 + 0-8行星
    """
    # 设置随机种子
    np.random.seed(seed)
    
    celestial_bodies = []
    
    # 生成强引力源（黑洞或中子星）
    num_gravity_sources = np.random.randint(2, 4)  # 2-3个
    
    for i in range(num_gravity_sources):
        # 随机位置（更接近原点）
        position = np.random.uniform(-50, 50, 3)
        
        # 随机类型
        body_type = np.random.choice(['black_hole', 'neutron_star'])
        
        # 随机质量和半径（大幅降低质量，防止引力爆炸）
        if body_type == 'black_hole':
            mass = np.random.uniform(1e16, 5e16)  # 大幅降低：1e20 → 1e16
            radius = np.random.uniform(10, 30)  # 黑洞视觉半径
        else:  # neutron_star
            mass = np.random.uniform(1e16, 3e16)  # 大幅降低
            radius = np.random.uniform(10, 20)  # 中子星半径
        
        # 创建天体
        body = CelestialBody(position, mass, radius, body_type)
        celestial_bodies.append(body)
    
    # 生成行星
    num_planets = np.random.randint(0, 9)  # 0-8个
    
    for i in range(num_planets):
        # 随机位置（更接近原点）
        position = np.random.uniform(-100, 100, 3)
        
        # 确保不与强引力源重叠
        overlap = False
        for body in celestial_bodies:
            distance = np.linalg.norm(position - body.position)
            if distance < (body.radius + 30):  # 至少距离30单位
                overlap = True
                break
        
        if overlap:
            continue
        
        # 随机质量和半径（也大幅降低）
        mass = np.random.uniform(1e10, 1e13)  # 大幅降低：1e14 → 1e10
        radius = np.random.uniform(10, 50)  # 行星半径
        
        # 创建天体
        body = CelestialBody(position, mass, radius, 'planet')
        celestial_bodies.append(body)
    
    # 确保至少有一个强引力源
    if len(celestial_bodies) == 0:
        # 创建一个默认的黑洞（质量大幅降低）
        position = np.array([0, 0, 0])
        mass = 2e16  # 大幅降低：2e20 → 2e16
        radius = 20
        body = CelestialBody(position, mass, radius, 'black_hole')
        celestial_bodies.append(body)
    
    print(f"Generated random system with {len(celestial_bodies)} celestial bodies")
    return celestial_bodies
