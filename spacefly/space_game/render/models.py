# render/models.py
"""模型类"""
from OpenGL.GL import *
import numpy as np


class Model:
    def __init__(self, vertices, indices, normals=None):
        """
        初始化模型
        
        Args:
            vertices: 顶点数据
            indices: 索引数据
            normals: 法线数据（可选）
        """
        self.vertices = vertices
        self.indices = indices
        self.normals = normals
        self.vao = None
        self.vbo = None
        self.nbo = None  # 法线缓冲对象
        self.ebo = None
        self._setup_buffers()
    
    def _setup_buffers(self):
        """
        设置OpenGL缓冲区
        """
        try:
            # 创建VAO
            self.vao = glGenVertexArrays(1)
            glBindVertexArray(self.vao)
            
            # 创建VBO（顶点缓冲）
            self.vbo = glGenBuffers(1)
            glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
            glBufferData(
                GL_ARRAY_BUFFER,
                self.vertices.nbytes,
                self.vertices,
                GL_STATIC_DRAW
            )
            
            # 设置顶点属性
            glVertexAttribPointer(
                0,  # 位置属性
                3,  # 每个顶点有3个分量
                GL_FLOAT,
                GL_FALSE,
                3 * 4,  # 步长
                None
            )
            glEnableVertexAttribArray(0)
            
            # 如果有法线，设置法线缓冲
            if self.normals is not None:
                self.nbo = glGenBuffers(1)
                glBindBuffer(GL_ARRAY_BUFFER, self.nbo)
                glBufferData(
                    GL_ARRAY_BUFFER,
                    self.normals.nbytes,
                    self.normals,
                    GL_STATIC_DRAW
                )
                
                # 设置法线属性
                glVertexAttribPointer(
                    1,  # 法线属性
                    3,  # 每个法线有3个分量
                    GL_FLOAT,
                    GL_FALSE,
                    3 * 4,  # 步长
                    None
                )
                glEnableVertexAttribArray(1)
            
            # 创建EBO（索引缓冲）
            self.ebo = glGenBuffers(1)
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, self.ebo)
            glBufferData(
                GL_ELEMENT_ARRAY_BUFFER,
                self.indices.nbytes,
                self.indices,
                GL_STATIC_DRAW
            )
            
            # 解绑缓冲区
            glBindBuffer(GL_ARRAY_BUFFER, 0)
            glBindVertexArray(0)
        except Exception as e:
            print(f"Error setting up buffers: {e}")
    
    def render(self):
        """
        渲染模型
        """
        if self.vao is None:
            return
        
        try:
            glBindVertexArray(self.vao)
            glDrawElements(
                GL_TRIANGLES,
                len(self.indices),
                GL_UNSIGNED_INT,
                None
            )
            glBindVertexArray(0)
        except Exception as e:
            print(f"Error rendering model: {e}")
    
    def cleanup(self):
        """
        清理模型资源
        """
        try:
            if self.ebo:
                glDeleteBuffers(1, [self.ebo])
            if self.vbo:
                glDeleteBuffers(1, [self.vbo])
            if self.vao:
                glDeleteVertexArrays(1, [self.vao])
        except Exception as e:
            print(f"Error cleaning up model: {e}")
