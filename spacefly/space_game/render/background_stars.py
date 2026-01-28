# render/background_stars.py
"""简单的后台星空渲染"""
import numpy as np
import ctypes
from OpenGL.GL import *

class SimpleStarfield:
    """简单星空 - 固定的点渲染"""
    
    def __init__(self, num_stars=500):
        self.num_stars = num_stars
        self.vao = None
        self.vbo = None
        self.vertex_count = 0
        self._setup_stars()
    
    def _setup_stars(self):
        """设置星星数据"""
        try:
            # 生成随机星星位置（在远处的球面上）
            stars = []
            for _ in range(self.num_stars):
                # 随机方向
                theta = np.random.uniform(0, 2 * np.pi)
                phi = np.random.uniform(0, np.pi)
                
                # 固定距离（远处）
                distance = 5000
                
                x = distance * np.sin(phi) * np.cos(theta)
                y = distance * np.sin(phi) * np.sin(theta)
                z = distance * np.cos(phi)
                
                stars.append([x, y, z])
            
            stars = np.array(stars, dtype=np.float32)
            self.vertex_count = len(stars)
            
            # 创建VAO和VBO
            self.vao = glGenVertexArrays(1)
            self.vbo = glGenBuffers(1)
            
            glBindVertexArray(self.vao)
            glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
            glBufferData(GL_ARRAY_BUFFER, stars.nbytes, stars, GL_STATIC_DRAW)
            
            # 设置顶点属性
            glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 12, ctypes.c_void_p(0))
            glEnableVertexAttribArray(0)
            
            glBindBuffer(GL_ARRAY_BUFFER, 0)
            glBindVertexArray(0)
            
            print(f"SimpleStarfield initialized with {self.vertex_count} stars")
        except Exception as e:
            print(f"Error setting up starfield: {e}")
    
    def render(self):
        """渲染星空"""
        try:
            if self.vao is None:
                return
            
            # 设置点大小
            glPointSize(2.0)
            
            # 渲染星星
            glBindVertexArray(self.vao)
            glDrawArrays(GL_POINTS, 0, self.vertex_count)
            glBindVertexArray(0)
            
            # 恢复点大小
            glPointSize(1.0)
        except Exception as e:
            print(f"Error rendering starfield: {e}")
