# core/camera.py
"""FPS风格摄像机"""
import numpy as np
from math import cos, sin, radians


class Camera:
    def __init__(self):
        """
        初始化摄像机
        
        坐标系: +X右 +Y上 -Z前 (OpenGL标准)
        """
        self.position = np.array([0, 0, 100], dtype=np.float32)
        self.yaw = 180.0  # 偏航角 (绕Y轴)，初始朝向-Z方向
        self.pitch = -20.0  # 俯仰角 (绕X轴)，稍微向下看
        self.speed = 5.0  # 移动速度
        self.sensitivity = 0.1  # 鼠标灵敏度
    
    def get_view_matrix(self) -> np.ndarray:
        """
        返回OpenGL格式4x4视图矩阵
        
        Returns:
            4x4视图矩阵，OpenGL格式
        """
        # 将角度转换为弧度
        pitch_rad = radians(self.pitch)
        yaw_rad = radians(self.yaw)
        
        # 计算方向向量
        front_x = cos(pitch_rad) * cos(yaw_rad)
        front_y = sin(pitch_rad)
        front_z = cos(pitch_rad) * sin(yaw_rad)
        
        # 归一化方向向量
        front = np.array([front_x, front_y, front_z], dtype=np.float32)
        front = front / np.linalg.norm(front)
        
        # 计算右向量
        up = np.array([0.0, 1.0, 0.0], dtype=np.float32)
        right = np.cross(front, up)
        right = right / np.linalg.norm(right)
        
        # 重新计算上向量，确保正交
        up = np.cross(right, front)
        up = up / np.linalg.norm(up)
        
        # 构造视图矩阵
        # 视图矩阵 = 平移矩阵 * 旋转矩阵
        # 旋转部分: [right, up, -front]
        # 平移部分: -position 投影到各个轴
        view_matrix = np.array([
            [right[0], up[0], -front[0], 0.0],
            [right[1], up[1], -front[1], 0.0],
            [right[2], up[2], -front[2], 0.0],
            [-np.dot(right, self.position), -np.dot(up, self.position), np.dot(front, self.position), 1.0]
        ], dtype=np.float32)
        
        return view_matrix
    
    def rotate(self, mouse_dx, mouse_dy):
        """
        鼠标旋转摄像机
        
        Args:
            mouse_dx: 鼠标水平移动量
            mouse_dy: 鼠标垂直移动量
        
        限制pitch在[-89°, 89°]防止万向锁
        """
        # 应用鼠标灵敏度
        self.yaw += mouse_dx * self.sensitivity
        self.pitch -= mouse_dy * self.sensitivity  # 负号因为鼠标上移应该向下看
        
        # 限制pitch在[-89°, 89°]防止万向锁
        self.pitch = max(-89.0, min(89.0, self.pitch))
    
    def zoom(self, scroll_delta):
        """
        滚轮缩放（前后移动）
        
        Args:
            scroll_delta: 滚轮移动量，正值为放大（向前），负值为缩小（向后）
        """
        # 计算方向向量
        pitch_rad = radians(self.pitch)
        yaw_rad = radians(self.yaw)
        
        front_x = cos(pitch_rad) * cos(yaw_rad)
        front_y = sin(pitch_rad)
        front_z = cos(pitch_rad) * sin(yaw_rad)
        front = np.array([front_x, front_y, front_z], dtype=np.float32)
        front = front / np.linalg.norm(front)
        
        # 沿方向向量移动
        zoom_speed = 10.0
        # 确保所有计算都使用float32类型
        movement = front * float(scroll_delta) * float(zoom_speed)
        self.position = self.position.astype(np.float32)
        self.position += movement.astype(np.float32)
    
    def move(self, forward, right, up):
        """
        移动摄像机
        
        Args:
            forward: 前后移动量，正值向前
            right: 左右移动量，正值向右
            up: 上下移动量，正值向上
        """
        # 计算方向向量
        pitch_rad = radians(self.pitch)
        yaw_rad = radians(self.yaw)
        
        # 前向向量
        front_x = cos(pitch_rad) * cos(yaw_rad)
        front_y = sin(pitch_rad)
        front_z = cos(pitch_rad) * sin(yaw_rad)
        front = np.array([front_x, front_y, front_z], dtype=np.float32)
        front = front / np.linalg.norm(front)
        
        # 右向向量
        up_vec = np.array([0.0, 1.0, 0.0], dtype=np.float32)
        right_vec = np.cross(front, up_vec)
        right_vec = right_vec / np.linalg.norm(right_vec)
        
        # 上向向量
        up_vec = np.cross(right_vec, front)
        up_vec = up_vec / np.linalg.norm(up_vec)
        
        # 计算移动向量
        move_vector = (
            front * forward +
            right_vec * right +
            up_vec * up
        ) * self.speed
        
        # 更新位置
        self.position += move_vector
    
    def look_at(self, target: np.ndarray):
        """
        让摄像机看向目标点
        
        Args:
            target: 目标点坐标 (np.ndarray)
        """
        # 计算从摄像机指向目标的方向
        direction = target - self.position
        distance = np.linalg.norm(direction)
        
        if distance < 1e-6:
            return  # 目标太近，不处理
        
        direction = direction / distance  # 归一化
        
        # 计算偏航角（yaw）和俯仰角（pitch）
        # yaw: 绕Y轴的角度
        # pitch: 绕X轴的角度
        
        self.pitch = np.degrees(np.arcsin(direction[1]))  # Y分量决定俯仰
        self.yaw = np.degrees(np.arctan2(direction[2], direction[0]))  # X和Z决定偏航
    
    def get_forward_vector(self) -> np.ndarray:
        """
        获取摄像机的前向向量
        
        Returns:
            前向单位向量
        """
        pitch_rad = radians(self.pitch)
        yaw_rad = radians(self.yaw)
        
        front_x = cos(pitch_rad) * cos(yaw_rad)
        front_y = sin(pitch_rad)
        front_z = cos(pitch_rad) * sin(yaw_rad)
        
        front = np.array([front_x, front_y, front_z], dtype=np.float32)
        return front / np.linalg.norm(front)
