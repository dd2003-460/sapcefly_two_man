# utils/math_helper.py
"""向量/四元数工具函数"""
import numpy as np
from typing import Tuple, Union


def normalize(vec: np.ndarray) -> np.ndarray:
    """
    归一化向量
    
    Args:
        vec: 输入向量
    
    Returns:
        归一化后的向量
    
    处理零向量情况，返回原向量
    """
    norm = np.linalg.norm(vec)
    if norm < 1e-10:  # 处理零向量情况
        return vec
    return vec / norm


def distance(p1: np.ndarray, p2: np.ndarray) -> float:
    """
    计算两点之间的距离
    
    Args:
        p1: 第一个点的坐标向量
        p2: 第二个点的坐标向量
    
    Returns:
        两点之间的欧几里得距离
    """
    return np.linalg.norm(p1 - p2)


def angle_between(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    计算两个向量之间的角度（弧度）
    
    Args:
        v1: 第一个向量
        v2: 第二个向量
    
    Returns:
        两个向量之间的角度（弧度）
    
    处理零向量情况，返回0
    """
    norm_v1 = np.linalg.norm(v1)
    norm_v2 = np.linalg.norm(v2)
    
    if norm_v1 < 1e-10 or norm_v2 < 1e-10:  # 处理零向量情况
        return 0.0
    
    # 计算点积并限制在 [-1, 1] 范围内，避免浮点误差导致的问题
    dot_product = np.clip(np.dot(v1, v2) / (norm_v1 * norm_v2), -1.0, 1.0)
    return np.arccos(dot_product)


def rotate_vector(v: np.ndarray, axis: np.ndarray, angle: float) -> np.ndarray:
    """
    绕指定轴旋转向量
    
    Args:
        v: 要旋转的向量
        axis: 旋转轴向量
        angle: 旋转角度（弧度）
    
    Returns:
        旋转后的向量
    
    使用罗德里格斯旋转公式
    """
    # 确保轴向量是归一化的
    axis = normalize(axis)
    
    # 罗德里格斯旋转公式
    cos_theta = np.cos(angle)
    sin_theta = np.sin(angle)
    
    # 计算旋转后的向量
    rotated = (
        v * cos_theta +
        np.cross(axis, v) * sin_theta +
        axis * np.dot(axis, v) * (1 - cos_theta)
    )
    
    return rotated
