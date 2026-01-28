# render/primitives.py
"""基础几何体生成"""
import numpy as np
from math import cos, sin, pi


def generate_sphere(radius=1.0, segments=32):
    """
    生成球体几何体（带法线）
    
    Args:
        radius: 球体半径
        segments: 分段数
    
    Returns:
        (vertices, normals, indices) 元组
    """
    vertices = []
    normals = []
    indices = []
    
    # 生成顶点和法线
    for i in range(segments + 1):
        theta = i * pi / segments  # 极角
        sin_theta = sin(theta)
        cos_theta = cos(theta)
        
        for j in range(segments + 1):
            phi = j * 2 * pi / segments  # 方位角
            sin_phi = sin(phi)
            cos_phi = cos(phi)
            
            # 计算顶点位置
            x = radius * sin_theta * cos_phi
            y = radius * cos_theta
            z = radius * sin_theta * sin_phi
            
            vertices.append([x, y, z])
            
            # 对于球体，法线 = 标准化的顶点位置
            normals.append([sin_theta * cos_phi, cos_theta, sin_theta * sin_phi])
    
    # 生成索引
    for i in range(segments):
        for j in range(segments):
            # 计算当前四边形的四个顶点
            v0 = i * (segments + 1) + j
            v1 = i * (segments + 1) + (j + 1)
            v2 = (i + 1) * (segments + 1) + (j + 1)
            v3 = (i + 1) * (segments + 1) + j
            
            # 添加两个三角形
            indices.extend([v0, v1, v2])
            indices.extend([v0, v2, v3])
    
    # 转换为numpy数组
    vertices = np.array(vertices, dtype=np.float32)
    normals = np.array(normals, dtype=np.float32)
    indices = np.array(indices, dtype=np.uint32)
    
    return vertices, normals, indices


def generate_cylinder(radius=1.0, height=2.0, segments=32):
    """
    生成圆柱体几何体
    
    Args:
        radius: 圆柱体半径
        height: 圆柱体高度
        segments: 分段数
    
    Returns:
        (vertices, indices) 元组
    """
    vertices = []
    indices = []
    
    # 生成顶点
    half_height = height / 2
    
    # 顶部和底部中心
    vertices.append([0, half_height, 0])  # 顶部中心
    vertices.append([0, -half_height, 0])  # 底部中心
    
    # 生成侧面顶点
    for i in range(segments):
        theta = i * 2 * pi / segments
        x = radius * cos(theta)
        z = radius * sin(theta)
        
        # 顶部顶点
        vertices.append([x, half_height, z])
        # 底部顶点
        vertices.append([x, -half_height, z])
    
    # 生成索引
    # 顶部扇形
    for i in range(segments):
        v0 = 0  # 顶部中心
        v1 = 2 + i * 2
        v2 = 2 + ((i + 1) % segments) * 2
        indices.extend([v0, v1, v2])
    
    # 底部扇形
    for i in range(segments):
        v0 = 1  # 底部中心
        v1 = 3 + ((i + 1) % segments) * 2
        v2 = 3 + i * 2
        indices.extend([v0, v1, v2])
    
    # 侧面四边形
    for i in range(segments):
        v0 = 2 + i * 2
        v1 = 3 + i * 2
        v2 = 3 + ((i + 1) % segments) * 2
        v3 = 2 + ((i + 1) % segments) * 2
        indices.extend([v0, v1, v2])
        indices.extend([v0, v2, v3])
    
    # 转换为numpy数组
    vertices = np.array(vertices, dtype=np.float32)
    indices = np.array(indices, dtype=np.uint32)
    
    return vertices, indices
