# core/window.py
"""Pygame窗口管理和OpenGL上下文初始化"""
import pygame
from pygame.locals import *
from OpenGL.GL import *


class Window:
    def __init__(self, width=1280, height=720, title="Space Game - Relativistic Space Explorer"):
        """
        初始化窗口
        
        Args:
            width: 窗口宽度
            height: 窗口高度
            title: 窗口标题
        """
        # 初始化Pygame
        pygame.init()
        
        # 设置窗口属性
        self.width = width
        self.height = height
        self.title = title
        
        # 设置OpenGL属性
        try:
            pygame.display.gl_set_attribute(GL_CONTEXT_MAJOR_VERSION, 3)
            pygame.display.gl_set_attribute(GL_CONTEXT_MINOR_VERSION, 3)
            # 尝试设置核心配置文件，但如果不支持则忽略
            try:
                from OpenGL.GL import GL_CONTEXT_PROFILE_MASK, GL_CONTEXT_PROFILE_CORE
                pygame.display.gl_set_attribute(GL_CONTEXT_PROFILE_MASK, GL_CONTEXT_PROFILE_CORE)
            except:
                pass
        except:
            # 如果不支持OpenGL 3.3，使用默认设置
            pass
        
        # 创建窗口
        self.screen = pygame.display.set_mode(
            (self.width, self.height),
            DOUBLEBUF | OPENGL | RESIZABLE
        )
        
        # 设置窗口标题
        pygame.display.set_caption(self.title)
        
        # 初始化OpenGL
        self._init_opengl()
    
    def _init_opengl(self):
        """
        初始化OpenGL设置
        """
        # 设置背景颜色
        glClearColor(0.0, 0.0, 0.05, 1.0)
        
        # 启用深度测试
        glEnable(GL_DEPTH_TEST)
        
        # 设置深度测试函数
        glDepthFunc(GL_LEQUAL)
        
        # 启用背面剔除
        glEnable(GL_CULL_FACE)
        glCullFace(GL_BACK)
        
        # 设置视口
        glViewport(0, 0, self.width, self.height)
    
    def handle_event(self, event):
        """
        处理窗口事件
        
        Args:
            event: Pygame事件
        """
        if event.type == VIDEORESIZE:
            # 处理窗口大小调整
            self.width, self.height = event.size
            glViewport(0, 0, self.width, self.height)
            return True
        return False
    
    def clear(self):
        """
        清除屏幕
        """
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    
    def swap_buffers(self):
        """
        交换缓冲区
        """
        pygame.display.flip()
    
    def get_size(self):
        """
        获取窗口大小
        
        Returns:
            (width, height) 元组
        """
        return (self.width, self.height)
    
    def get_aspect_ratio(self):
        """
        获取窗口宽高比
        
        Returns:
            宽高比
        """
        if self.height == 0:
            return 1.0
        return self.width / self.height
    
    def is_closed(self):
        """
        检查窗口是否关闭
        
        Returns:
            True 如果窗口被关闭，False 否则
        """
        for event in pygame.event.get(QUIT):
            return True
        return False
    
    def cleanup(self):
        """
        清理窗口资源
        """
        pygame.quit()
