# render/renderer.py
"""OpenGL渲染器封装"""
import pygame
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader
import numpy as np
from .shaders import load_shader
from .models import Model
from .primitives import generate_sphere


class Renderer:
    def __init__(self):
        """
        初始化渲染器
        """
        self.shaders = {}
        self.models = {}
        self.init()
    
    def init(self):
        """
        初始化渲染器设置
        """
        # 启用深度测试
        glEnable(GL_DEPTH_TEST)
        glDepthFunc(GL_LEQUAL)
        
        # 启用背面剔除
        glEnable(GL_CULL_FACE)
        glCullFace(GL_BACK)
        
        # 加载着色器
        self._load_shaders()
        
        # 加载基础模型
        self._load_models()
    
    def _load_shaders(self):
        """
        加载着色器
        """
        try:
            # 加载基础着色器
            vertex_shader = load_shader('assets/shaders/basic.vert')
            fragment_shader = load_shader('assets/shaders/basic.frag')
            
            # 检查着色器代码是否为空
            if not vertex_shader or not fragment_shader:
                print("Shader code is empty, using default shaders")
                self._create_default_shaders()
                return
            
            self.shaders['basic'] = compileProgram(
                compileShader(vertex_shader, GL_VERTEX_SHADER),
                compileShader(fragment_shader, GL_FRAGMENT_SHADER)
            )
            print("Basic shader loaded successfully")
            
            # 加载红移着色器
            redshift_fragment = load_shader('assets/shaders/redshift.frag')
            if redshift_fragment:
                self.shaders['redshift'] = compileProgram(
                    compileShader(vertex_shader, GL_VERTEX_SHADER),
                    compileShader(redshift_fragment, GL_FRAGMENT_SHADER)
                )
                print("Redshift shader loaded successfully")
            else:
                self.shaders['redshift'] = self.shaders['basic']
                print("Redshift shader not found, using basic shader")
        except Exception as e:
            print(f"Error loading shaders: {e}")
            # 使用默认着色器作为备份
            self._create_default_shaders()
    
    def _create_default_shaders(self):
        """
        创建默认着色器（当加载失败时使用）
        """
        # 默认顶点着色器（支持光照）
        default_vertex = """
        #version 330 core
        layout (location = 0) in vec3 aPos;
        layout (location = 1) in vec3 aNormal;
        
        uniform mat4 model;
        uniform mat4 view;
        uniform mat4 projection;
        
        out vec3 FragPos;
        out vec3 Normal;
        
        void main()
        {
            FragPos = vec3(model * vec4(aPos, 1.0));
            Normal = mat3(transpose(inverse(model))) * aNormal;
            
            gl_Position = projection * view * vec4(FragPos, 1.0);
        }
        """
        
        # 默认片段着色器（支持光照）
        default_fragment = """
        #version 330 core
        out vec4 FragColor;
        
        in vec3 FragPos;
        in vec3 Normal;
        
        uniform vec3 objectColor;
        uniform vec3 lightPos;
        uniform vec3 viewPos;
        uniform vec3 lightColor;
        
        void main()
        {
            // 环境光
            float ambientStrength = 0.3;
            vec3 ambient = ambientStrength * lightColor;
            
            // 漫反射
            vec3 norm = normalize(Normal);
            vec3 lightDir = normalize(lightPos - FragPos);
            float diff = max(dot(norm, lightDir), 0.0);
            vec3 diffuse = diff * lightColor;
            
            // 镜面反射
            float specularStrength = 0.5;
            vec3 viewDir = normalize(viewPos - FragPos);
            vec3 reflectDir = reflect(-lightDir, norm);
            float spec = pow(max(dot(viewDir, reflectDir), 0.0), 32.0);
            vec3 specular = specularStrength * spec * lightColor;
            
            // 合并
            vec3 result = (ambient + diffuse + specular) * objectColor;
            FragColor = vec4(result, 1.0);
        }
        """
        
        try:
            self.shaders['basic'] = compileProgram(
                compileShader(default_vertex, GL_VERTEX_SHADER),
                compileShader(default_fragment, GL_FRAGMENT_SHADER)
            )
            self.shaders['redshift'] = self.shaders['basic']
        except Exception as e:
            print(f"Error creating default shaders: {e}")
    
    def _load_models(self):
        """
        加载基础模型
        """
        try:
            # 生成球体模型（带法线）
            vertices, normals, indices = generate_sphere(radius=1.0, segments=32)
            print(f"Generated sphere model with {len(vertices)} vertices and {len(indices)} indices")
            self.models['sphere'] = Model(vertices, indices, normals)
            print("Sphere model created successfully")
        except Exception as e:
            print(f"Error loading models: {e}")
    
    def render_scene(self, camera, entities):
        """
        渲染场景
        
        Args:
            camera: 摄像机对象
            entities: 要渲染的实体列表
        """
        # 清屏
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glClearColor(0.0, 0.0, 0.1, 1.0)  # 深蓝色背景
        
        print(f"Rendering scene with {len(entities)} entities")
        
        # 使用基础着色器
        shader = self.shaders.get('basic', None)
        if not shader:
            print("[ERROR] No shader available, skipping rendering")
            return
        
        print("[OK] Using basic shader")
        glUseProgram(shader)
        
        # 设置视图矩阵
        view_matrix = camera.get_view_matrix()
        print(f"[CAMERA] Position: {camera.position}")
        print(f"[CAMERA] Forward: {camera.get_forward_vector()}")
        glUniformMatrix4fv(
            glGetUniformLocation(shader, "view"),
            1,
            GL_FALSE,
            view_matrix
        )
        
        # 设置投影矩阵（透视投影）
        fov = 60.0  # 视野角度
        aspect_ratio = self.get_aspect_ratio()
        near = 0.1  # 近裁剪面
        far = 50000.0  # 远裁剪面（增大以容纳更远的对象）
        
        # 计算透视投影矩阵
        f = 1.0 / np.tan(np.radians(fov) / 2)
        projection_matrix = np.array([
            [f / aspect_ratio, 0, 0, 0],
            [0, f, 0, 0],
            [0, 0, (far + near) / (near - far), -1],
            [0, 0, (2 * far * near) / (near - far), 0]
        ], dtype=np.float32)
        glUniformMatrix4fv(
            glGetUniformLocation(shader, "projection"),
            1,
            GL_FALSE,
            projection_matrix
        )
        
        # 渲染每个实体
        for i, entity in enumerate(entities):
            # 调试信息
            if hasattr(entity, 'position'):
                print(f"  Entity {i}: pos={entity.position}, scale={getattr(entity, 'scale', 1.0)}")
            
            # 渲染黑洞吸积盘
            if hasattr(entity, 'type') and entity.type == 'black_hole':
                self.render_black_hole(entity, camera)
            
            # 设置模型矩阵
            model_matrix = np.eye(4, dtype=np.float32)
            if hasattr(entity, 'position'):
                # 确保position是float32
                pos = np.array(entity.position, dtype=np.float32)
                model_matrix[:3, 3] = pos
            if hasattr(entity, 'scale'):
                scale = float(entity.scale)
                model_matrix[0, 0] = scale
                model_matrix[1, 1] = scale
                model_matrix[2, 2] = scale
            
            glUniformMatrix4fv(
                glGetUniformLocation(shader, "model"),
                1,
                GL_FALSE,
                model_matrix
            )
            
            # 设置对象颜色
            if hasattr(entity, 'color'):
                color = np.array(entity.color, dtype=np.float32)
                glUniform3fv(
                    glGetUniformLocation(shader, "objectColor"),
                    1,
                    color
                )
            else:
                # 默认颜色
                glUniform3fv(
                    glGetUniformLocation(shader, "objectColor"),
                    1,
                    [0.8, 0.8, 0.8]
                )
            
            # 设置光源位置（在摄像机附近，向下照射）
            light_pos = camera.position + np.array([50, 100, 50], dtype=np.float32)
            glUniform3fv(
                glGetUniformLocation(shader, "lightPos"),
                1,
                light_pos
            )
            
            # 设置视角位置（摄像机位置）
            glUniform3fv(
                glGetUniformLocation(shader, "viewPos"),
                1,
                camera.position
            )
            
            # 设置光源颜色（白光）
            glUniform3fv(
                glGetUniformLocation(shader, "lightColor"),
                1,
                [1.0, 1.0, 1.0]
            )
            
            # 渲染模型
            sphere_model = self.models.get('sphere', None)
            if sphere_model:
                sphere_model.render()
            else:
                print(f"No sphere model available for entity {i}")
        
        # 检查OpenGL错误
        error = glGetError()
        if error != GL_NO_ERROR:
            print(f"❌ OpenGL error: {error}")
    
    def render_black_hole(self, black_hole, camera):
        """
        渲染黑洞及其吸积盘
        
        Args:
            black_hole: 黑洞对象
            camera: 摄像机对象
        """
        # 暂时禁用吸积盘渲染（避免OpenGL错误）
        # 直接重新启用着色器程序
        shader = self.shaders.get('basic', None)
        if shader:
            glUseProgram(shader)
    
    def _render_accretion_disk(self, black_hole):
        """
        渲染黑洞吸积盘
        
        Args:
            black_hole: 黑洞对象
        """
        try:
            # 确保所有VAO和VBO都已解绑
            glBindVertexArray(0)
            glBindBuffer(GL_ARRAY_BUFFER, 0)
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, 0)
            
            # 启用深度测试
            glEnable(GL_DEPTH_TEST)
            
            # 开始绘制四边形
            glBegin(GL_QUADS)
            
            # 吸积盘分段数
            segments = 32
            
            for i in range(segments):
                # 计算当前和下一个角度
                angle1 = (i / segments) * 2 * np.pi
                angle2 = ((i + 1) / segments) * 2 * np.pi
                
                # 计算内半径和外半径
                inner_radius = black_hole.radius
                outer_radius = black_hole.accretion_disk_radius
                
                # 计算四个点的位置
                x1_inner = np.cos(angle1) * inner_radius
                y1_inner = 0  # 吸积盘在y=0平面
                z1_inner = np.sin(angle1) * inner_radius
                
                x2_inner = np.cos(angle2) * inner_radius
                y2_inner = 0
                z2_inner = np.sin(angle2) * inner_radius
                
                x1_outer = np.cos(angle1) * outer_radius
                y1_outer = 0
                z1_outer = np.sin(angle1) * outer_radius
                
                x2_outer = np.cos(angle2) * outer_radius
                y2_outer = 0
                z2_outer = np.sin(angle2) * outer_radius
                
                # 计算角度对应的颜色（红移效果）
                red = 1.0
                green = 0.5 * (1 - i / segments)
                blue = 0.0
                
                # 应用黑洞位置
                pos = black_hole.position
                
                # 绘制四边形
                glColor3f(red, green, blue)
                glVertex3f(pos[0] + x1_inner, pos[1] + y1_inner, pos[2] + z1_inner)
                glVertex3f(pos[0] + x2_inner, pos[1] + y2_inner, pos[2] + z2_inner)
                glVertex3f(pos[0] + x2_outer, pos[1] + y2_outer, pos[2] + z2_outer)
                glVertex3f(pos[0] + x1_outer, pos[1] + y1_outer, pos[2] + z1_outer)
            
            glEnd()
        except Exception as e:
            print(f"Error rendering accretion disk: {e}")
    
    def render_chain(self, p1_position, p2_position):
        """
        渲染链条
        
        Args:
            p1_position: 第一个点的位置
            p2_position: 第二个点的位置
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
            
            # 创建线条
            glBegin(GL_LINES)
            glColor3f(1.0, 1.0, 0.0)  # 黄色
            # 确保位置数据是有效的
            if hasattr(p1_position, '__iter__') and hasattr(p2_position, '__iter__'):
                glVertex3fv(p1_position)
                glVertex3fv(p2_position)
            glEnd()
        except Exception as e:
            print(f"Error rendering chain: {e}")
    
    def render_text(self, text, position, size=36):
        """
        渲染文本
        
        Args:
            text: 要渲染的文本
            position: 文本位置 (x, y, z)
            size: 文本大小
        """
        # 这里简化处理，实际应该使用字体渲染库
        # 或者使用Pygame的文本渲染功能
        pass
    
    def get_aspect_ratio(self):
        """
        获取宽高比
        
        Returns:
            宽高比
        """
        # 尝试获取窗口大小
        try:
            import pygame
            width, height = pygame.display.get_surface().get_size()
            if height > 0:
                return width / height
        except:
            pass
        return 1.77777778  # 默认16:9

    def cleanup(self):
        """
        清理渲染器资源
        """
        # 清理着色器
        for shader in self.shaders.values():
            if shader:
                glDeleteProgram(shader)
        
        # 清理模型
        for model in self.models.values():
            if hasattr(model, 'cleanup'):
                model.cleanup()
