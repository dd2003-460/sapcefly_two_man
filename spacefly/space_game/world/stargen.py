# world/stargen.py
"""星空生成器"""
import numpy as np
from OpenGL.GL import *


class Starfield:
    def __init__(self, num_stars=1000):
        """
        初始化星空
        
        Args:
            num_stars: 星星数量
        """
        self.num_stars = num_stars
        self.stars = self._generate_stars()
    
    def _generate_stars(self):
        """
        生成星星
        
        Returns:
            星星列表，每个星星包含位置和亮度
        """
        stars = []
        for _ in range(self.num_stars):
            # 随机位置（球坐标系）
            theta = np.random.uniform(0, 2 * np.pi)
            phi = np.random.uniform(0, np.pi)
            distance = np.random.uniform(1000, 10000)  # 星星距离
            
            # 转换为笛卡尔坐标
            x = distance * np.sin(phi) * np.cos(theta)
            y = distance * np.sin(phi) * np.sin(theta)
            z = distance * np.cos(phi)
            
            # 随机亮度
            brightness = np.random.uniform(0.5, 1.0)
            
            stars.append({
                'position': np.array([x, y, z], dtype=np.float32),
                'brightness': brightness
            })
        return stars
    
    def render(self, camera, renderer):
        """
        渲染星空
        
        Args:
            camera: 摄像机对象
            renderer: 渲染器对象
        """
        try:
            # 确保所有VAO和VBO都已解绑
            glBindVertexArray(0)
            glBindBuffer(GL_ARRAY_BUFFER, 0)
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0)
            
            # 禁用着色器程序
            glUseProgram(0)
            
            # 启用深度测试
            glEnable(GL_DEPTH_TEST)
            
            # 启用点大小变化
            glEnable(GL_PROGRAM_POINT_SIZE)
            
            # 开始绘制点
            glBegin(GL_POINTS)
            
            for star in self.stars:
                # 计算星星到摄像机的距离
                star_to_camera = star['position'] - camera.position
                distance = np.linalg.norm(star_to_camera)
                
                # 根据距离调整大小和亮度
                if distance < 1000:
                    # 近处的星星
                    size = 5.0
                    brightness = star['brightness']
                else:
                    # 远处的星星
                    size = max(1.0, 10000 / distance)
                    brightness = star['brightness'] * (10000 / distance)
                
                # 设置点大小
                glPointSize(size)
                
                # 设置星星颜色（白色）
                glColor3f(brightness, brightness, brightness)
                
                # 绘制星星
                glVertex3fv(star['position'])
            
            glEnd()
            
            # 禁用点大小变化
            glDisable(GL_PROGRAM_POINT_SIZE)
        except Exception as e:
            print(f"Error rendering starfield: {e}")