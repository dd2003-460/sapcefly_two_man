# entities/player.py
"""玩家类"""
import numpy as np
from physics.relativity import gamma_factor


class Player:
    def __init__(self, position=[0, 0, 0]):
        """
        初始化玩家
        
        Args:
            position: 初始位置
        """
        # 确保所有属性都是 float32 类型
        self.position = np.array(position, dtype=np.float32)
        self.velocity = np.array([0, 0, 0], dtype=np.float32)
        self.acceleration = np.array([0, 0, 0], dtype=np.float32)
        self.rotation = np.array([0, 0, 0], dtype=np.float32)  # 欧拉角
        self.scale = 1.0
        self.color = np.array([0.0, 0.7, 1.0], dtype=np.float32)  # 蓝色
        
        # 物理属性
        self.mass = 1000.0  # 质量
        self.thrust_force = 500.0  # 推力
        self.boost_force = 2000.0  # boost推力
        self.rotation_speed = 180.0  # 旋转速度（度/秒）
        
        # 资源
        self.fuel = 100.0  # 燃料
        self.fuel_consumption = 1.0  # 普通推力燃料消耗
        self.boost_fuel_consumption = 5.0  # boost燃料消耗
        
        # 状态
        self.alive = True
    
    def init(self):
        """
        初始化玩家
        """
        print("Initializing player...")
    
    def apply_thrust(self, delta_time):
        """
        应用推力
        
        Args:
            delta_time: 时间步长
        """
        if self.fuel <= 0:
            return
        
        # 计算推力方向
        thrust_direction = self._get_forward_direction()
        
        # 应用推力
        force = thrust_direction * self.thrust_force
        self.acceleration += force / self.mass
        
        # 消耗燃料
        self.fuel -= self.fuel_consumption * delta_time
        self.fuel = max(0.0, self.fuel)
    
    def apply_boost(self, delta_time):
        """
        应用boost
        
        Args:
            delta_time: 时间步长
        """
        if self.fuel <= 0:
            return
        
        # 计算推力方向
        thrust_direction = self._get_forward_direction()
        
        # 应用boost推力
        force = thrust_direction * self.boost_force
        self.acceleration += force / self.mass
        
        # 消耗燃料
        self.fuel -= self.boost_fuel_consumption * delta_time
        self.fuel = max(0.0, self.fuel)
    
    def rotate_left(self, delta_time):
        """
        向左旋转
        
        Args:
            delta_time: 时间步长
        """
        self.rotation[1] -= self.rotation_speed * delta_time
    
    def rotate_right(self, delta_time):
        """
        向右旋转
        
        Args:
            delta_time: 时间步长
        """
        self.rotation[1] += self.rotation_speed * delta_time
    
    def apply_gravity(self, celestial_body, delta_time):
        """
        应用引力
        
        Args:
            celestial_body: 天体对象
            delta_time: 时间步长
        """
        # 计算距离
        distance_vector = celestial_body.position - self.position
        distance = np.linalg.norm(distance_vector)
        
        # 避免除以零
        if distance < 1e-10:
            return
        
        # 计算引力大小 (F = G * m1 * m2 / r^2)
        G = 6.67430e-11  # 万有引力常数
        force_magnitude = G * self.mass * celestial_body.mass / (distance ** 2)
        
        # 计算加速度大小
        acceleration_magnitude = force_magnitude / self.mass
        
        # 计算引力方向
        force_direction = distance_vector / distance
        
        # 应用引力（总体限制在 update_physics 中处理）
        self.acceleration += force_direction * acceleration_magnitude
    
    def apply_relativity(self):
        """
        应用相对论效应
        """
        # 计算伽马因子
        gamma = gamma_factor(self.velocity)
        
        # 相对论质量增加
        relativistic_mass = self.mass * gamma
        
        # 这里可以添加更多相对论效应，如时间膨胀、长度收缩等
    
    def update(self, delta_time, time_scale=1.0):
        """
        更新玩家状态
        
        Args:
            delta_time: 时间步长
            time_scale: 时间流速系数（默认1.0为正常速度）
        """
        # 应用时间流速系数
        delta_time = float(delta_time) * float(time_scale)
        
        # 计算速度变化
        velocity_change = self.acceleration * delta_time
        
        # 更新速度
        self.velocity = self.velocity.astype(np.float32)
        self.velocity += velocity_change.astype(np.float32)
        
        # 计算位置变化
        position_change = self.velocity * delta_time
        
        # 更新位置
        self.position = self.position.astype(np.float32)
        self.position += position_change.astype(np.float32)
        
        # 重置加速度
        self.acceleration = np.array([0, 0, 0], dtype=np.float32)
        
        # 检查速度限制（接近光速）
        max_speed = 0.9 * 3e8  # 最大速度为光速的90%
        speed = np.linalg.norm(self.velocity)
        if speed > max_speed:
            self.velocity = (self.velocity / speed) * max_speed
    
    def check_collision(self, celestial_body):
        """
        检查碰撞
        
        Args:
            celestial_body: 天体对象
        
        Returns:
            True 如果碰撞，False 否则
        """
        distance = np.linalg.norm(self.position - celestial_body.position)
        return distance < (self.scale + celestial_body.radius)
    
    def _get_forward_direction(self):
        """
        获取前向方向
        
        Returns:
            前向方向向量
        """
        # 从欧拉角计算方向向量
        yaw = np.radians(self.rotation[1])
        pitch = np.radians(self.rotation[0])
        
        forward_x = np.cos(pitch) * np.cos(yaw)
        forward_y = np.sin(pitch)
        forward_z = np.cos(pitch) * np.sin(yaw)
        
        forward = np.array([forward_x, forward_y, forward_z], dtype=np.float32)
        return forward / np.linalg.norm(forward)
    
    def get_state(self):
        """
        获取玩家状态
        
        Returns:
            状态字典
        """
        return {
            'position': self.position.tolist(),
            'velocity': self.velocity.tolist(),
            'rotation': self.rotation.tolist(),
            'fuel': self.fuel,
            'alive': self.alive
        }
    
    def set_state(self, state):
        """
        设置玩家状态
        
        Args:
            state: 状态字典
        """
        if 'position' in state:
            self.position = np.array(state['position'], dtype=np.float32)
        if 'velocity' in state:
            self.velocity = np.array(state['velocity'], dtype=np.float32)
        if 'rotation' in state:
            self.rotation = np.array(state['rotation'], dtype=np.float32)
        if 'fuel' in state:
            self.fuel = state['fuel']
        if 'alive' in state:
            self.alive = state['alive']
