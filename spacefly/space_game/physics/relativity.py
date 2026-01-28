"""
狭义相对论动力学计算
实现洛伦兹变换、时间膨胀、相对论动量
"""
import numpy as np
from config import C

def gamma_factor(velocity: np.ndarray) -> float:
    """
    计算洛伦兹因子 γ = 1/sqrt(1 - v²/c²)
    Args:
        velocity: 3D速度向量 (m/s)
    Returns:
        gamma: 洛伦兹因子 (>=1.0)
    """
    v_squared = np.dot(velocity, velocity)
    beta_squared = v_squared / (C * C)
    
    # 防止超光速 (数值误差保护)
    if beta_squared >= 1.0:
        beta_squared = 0.9999
    
    return 1.0 / np.sqrt(1.0 - beta_squared)

def relativistic_momentum(mass: float, velocity: np.ndarray) -> np.ndarray:
    """
    相对论动量 p = γmv
    Args:
        mass: 静止质量 (kg)
        velocity: 3D速度向量
    Returns:
        momentum: 3D动量向量
    """
    gamma = gamma_factor(velocity)
    return gamma * mass * velocity

def relativistic_energy(mass: float, velocity: np.ndarray) -> float:
    """
    总能量 E = γmc²
    Args:
        mass: 静止质量
        velocity: 速度向量
    Returns:
        energy: 总能量
    """
    gamma = gamma_factor(velocity)
    return gamma * mass * C * C

def update_velocity_relativistic(
    velocity: np.ndarray,
    force: np.ndarray,
    mass: float,
    dt: float
) -> np.ndarray:
    """
    相对论动力学速度更新
    使用 dp/dt = F 其中 p = γmv
    
    简化方法: 
    1. 计算加速度 a = F/m (牛顿近似)
    2. 更新速度 v' = v + a*dt
    3. 限制 |v'| < c
    
    Args:
        velocity: 当前速度
        force: 合外力
        mass: 静止质量
        dt: 时间步长
    Returns:
        new_velocity: 更新后速度
    """
    # 牛顿加速度
    acceleration = force / mass
    
    # 更新速度
    new_velocity = velocity + acceleration * dt
    
    # 限制光速
    speed = np.linalg.norm(new_velocity)
    if speed >= C:
        new_velocity = new_velocity * (0.9999 * C / speed)
    
    return new_velocity

def doppler_shift(velocity: np.ndarray, observer_dir: np.ndarray) -> float:
    """
    多普勒频移因子 (用于红移效果)
    factor = sqrt((1-β)/(1+β)) 其中 β = v·dir/c
    
    Args:
        velocity: 物体速度
        observer_dir: 观察方向单位向量 (指向物体)
    Returns:
        shift_factor: <1为红移, >1为蓝移
    """
    v_radial = np.dot(velocity, observer_dir)
    beta = v_radial / C
    
    # 防止除零
    if abs(1.0 + beta) < 1e-6:
        return 0.01  # 极端红移
    
    return np.sqrt((1.0 - beta) / (1.0 + beta))