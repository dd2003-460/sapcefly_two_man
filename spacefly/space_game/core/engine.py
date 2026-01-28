# core/engine.py
"""游戏引擎核心逻辑"""
import pygame
import time
import numpy as np
from .window import Window
from .input_manager import InputManager
from .camera import Camera
from render.renderer import Renderer
from render.background_stars import SimpleStarfield
from physics.relativity import gamma_factor
from entities.player import Player
from entities.chain import Chain
from world.generator import generate_random_system
from ui.hud import HUD


class Engine:
    def __init__(self, width=1280, height=720):
        """
        初始化游戏引擎
        
        Args:
            width: 窗口宽度
            height: 窗口高度
        """
        # 初始化窗口
        self.window = Window(width, height)
        
        # 初始化输入管理器
        self.input_manager = InputManager()
        
        # 初始化摄像机 - 设置合理的起始位置（靠近玩家，靠近天体）
        self.camera = Camera()
        self.camera.position = np.array([20, 40, 80], dtype=np.float32)
        
        # 初始化渲染器
        self.renderer = Renderer()
        
        # 初始化游戏状态
        self.running = True
        self.game_mode = "survival"  # survival 或 god
        self.difficulty = "normal"  # easy, normal, hard
        
        # 初始化玩家（靠近天体！）
        self.player1 = Player(position=[-10, 20, 50])
        self.player2 = Player(position=[10, 20, 50])
        
        # 初始化链条约束
        self.chain = Chain()
        self.chain_length = 20.0
        
        # 初始化世界
        self.celestial_bodies = generate_random_system(seed=42)
        
        # 初始化HUD
        self.hud = HUD()
        
        # 初始化星空（简单版本）
        self.starfield = SimpleStarfield(num_stars=500)
        
        # 初始化时间
        self.last_time = time.time()
        self.delta_time = 0.0
        self.fps = 0
        self.frame_count = 0
        self.last_fps_update = time.time()
        
        # 时间流速控制（0.0~2.0，1.0为正常速度）
        self.time_scale = 1.0  # 正常速度
        self.time_scale_min = 0.1  # 最小速度（0.1倍）
        self.time_scale_max = 2.0  # 最大速度（2倍）
    
    def init(self):
        """
        初始化各个系统
        """
        print("Initializing game engine...")
        
        # 初始化渲染器
        self.renderer.init()
        
        # 初始化玩家
        self.player1.init()
        self.player2.init()
        
        # 初始化摄像机，让其看向世界中心
        if len(self.celestial_bodies) > 0:
            # 计算所有天体的中心
            center = np.mean([body.position for body in self.celestial_bodies], axis=0)
            self.camera.look_at(target=center)
            print(f"摄像机指向天体中心: {center}")
        else:
            # 如果没有天体，指向原点
            self.camera.look_at(target=np.array([0, 0, 0], dtype=np.float32))
            print("摄像机指向原点")
        
        print("Game engine initialized successfully!")
    
    def update(self):
        """
        更新游戏状态
        """
        # 计算 delta_time
        current_time = time.time()
        self.delta_time = min(current_time - self.last_time, 0.1)  # 限制最大时间步长
        self.last_time = current_time
        
        # 更新帧率
        self.frame_count += 1
        if current_time - self.last_fps_update > 1.0:
            self.fps = self.frame_count
            self.frame_count = 0
            self.last_fps_update = current_time
        
        # 处理输入
        if not self.input_manager.update():
            self.running = False
        
        # 处理时间流速控制
        if self.input_manager.time_scale_increase:
            self.time_scale = min(self.time_scale + 0.1, self.time_scale_max)
            print(f"时间流速: {self.time_scale:.1f}x")
        elif self.input_manager.time_scale_decrease:
            self.time_scale = max(self.time_scale - 0.1, self.time_scale_min)
            print(f"时间流速: {self.time_scale:.1f}x")
        elif self.input_manager.time_scale_reset:
            self.time_scale = 1.0
            print("时间流速: 1.0x（正常速度）")
        
        # 处理窗口事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            self.window.handle_event(event)
        
        # 更新摄像机
        self.update_camera()
        
        # 更新玩家
        self.update_players()
        
        # 临时禁用链条约束（防止额外加速度导致玩家飙升）
        # self.chain.apply_constraint(self.player1, self.player2, self.chain_length)
        
        # 更新物理
        self.update_physics()
        
        # 检查游戏状态
        self.check_game_state()
    
    def update_camera(self):
        """
        更新摄像机状态
        """
        # 鼠标旋转
        if self.input_manager.mouse_drag:
            self.camera.rotate(self.input_manager.mouse_dx, self.input_manager.mouse_dy)
        
        # 滚轮缩放
        if self.input_manager.scroll_delta != 0:
            self.camera.zoom(self.input_manager.scroll_delta)
        
        # 计算玩家中心点
        center_pos = (self.player1.position + self.player2.position) / 2
        
        # 检查玩家位置是否合理
        if np.any(np.abs(center_pos) > 1e6):
            # 如果玩家位置异常，重置到原点
            self.player1.position = np.array([-10, 0, 0], dtype=np.float32)
            self.player2.position = np.array([10, 0, 0], dtype=np.float32)
            center_pos = np.array([0, 0, 0], dtype=np.float32)
            print("⚠️ 玩家位置异常，已重置!")
            
            # 重置摄像机位置以匹配新的玩家位置（靠近一些！）
            self.camera.position = np.array([20, 40, 80], dtype=np.float32)
        
        # 摄像机跟随玩家中心，偏移量改为更近的距离（让玩家看到周围天体）
        # 现在使用更小的偏移 - 玩家已经靠近天体了
        camera_offset = np.array([20, 40, 80], dtype=np.float32)
        new_camera_pos = center_pos + camera_offset
        
        # 简单直接跟随（不要平滑缓动，否则玩家看不到）
        self.camera.position = new_camera_pos.astype(np.float32)
        
        # 让摄像机指向玩家前方（这样能看到更多天体）
        look_ahead = center_pos + np.array([0, 0, -30], dtype=np.float32)
        self.camera.look_at(target=look_ahead)
    
    def update_players(self):
        """
        更新玩家状态
        """
        # 玩家1控制
        if self.input_manager.player1_thrust:
            self.player1.apply_thrust(self.delta_time)
        if self.input_manager.player1_rotate_left:
            self.player1.rotate_left(self.delta_time)
        if self.input_manager.player1_rotate_right:
            self.player1.rotate_right(self.delta_time)
        if self.input_manager.player1_boost:
            self.player1.apply_boost(self.delta_time)
        
        # 玩家2控制
        if self.input_manager.player2_thrust:
            self.player2.apply_thrust(self.delta_time)
        if self.input_manager.player2_rotate_left:
            self.player2.rotate_left(self.delta_time)
        if self.input_manager.player2_rotate_right:
            self.player2.rotate_right(self.delta_time)
        if self.input_manager.player2_boost:
            self.player2.apply_boost(self.delta_time)
        
        # 更新玩家位置（应用时间流速控制）
        self.player1.update(self.delta_time, self.time_scale)
        self.player2.update(self.delta_time, self.time_scale)
    
    def update_physics(self):
        """
        更新物理状态（应用时间流速控制）
        """
        # 重置加速度
        self.player1.acceleration = np.array([0, 0, 0], dtype=np.float32)
        self.player2.acceleration = np.array([0, 0, 0], dtype=np.float32)
        
        # 应用引力（使用时间流速系数）
        for body in self.celestial_bodies:
            self.player1.apply_gravity(body, self.delta_time * self.time_scale)
            self.player2.apply_gravity(body, self.delta_time * self.time_scale)
        
        # 限制总加速度（防止多个天体导致爆炸）
        max_accel = 15.0  # 强制限制到15 m/s²
        accel_mag_1 = np.linalg.norm(self.player1.acceleration)
        if accel_mag_1 > max_accel:
            self.player1.acceleration = (self.player1.acceleration / accel_mag_1) * max_accel
        
        accel_mag_2 = np.linalg.norm(self.player2.acceleration)
        if accel_mag_2 > max_accel:
            self.player2.acceleration = (self.player2.acceleration / accel_mag_2) * max_accel
        
        # 应用相对论效应
        self.player1.apply_relativity()
        self.player2.apply_relativity()
        
        # 检查碰撞
        for body in self.celestial_bodies:
            if self.player1.check_collision(body):
                self.handle_collision(self.player1, body)
            if self.player2.check_collision(body):
                self.handle_collision(self.player2, body)
    
    def check_game_state(self):
        """
        检查游戏状态
        """
        # 检查速度阈值（根据难度）
        speed_thresholds = {
            "easy": 0.1,  # 0.1c
            "normal": 0.4,  # 0.4c
            "hard": 0.9  # 0.9c
        }
        
        threshold = speed_thresholds.get(self.difficulty, 0.4)
        
        # 检查玩家速度
        player1_speed = np.linalg.norm(self.player1.velocity) / 3e8  # 转换为光速比例
        player2_speed = np.linalg.norm(self.player2.velocity) / 3e8
        
        if player1_speed > threshold or player2_speed > threshold:
            # 高速警告
            pass
        
        # 检查暂停菜单
        if self.input_manager.pause_menu:
            self.show_pause_menu()
        
        # 检查星图
        if self.input_manager.toggle_starmap:
            self.toggle_starmap()
        
        # 检查作弊菜单
        if self.input_manager.toggle_cheat_menu:
            self.toggle_cheat_menu()
    
    def handle_collision(self, player, body):
        """
        处理碰撞
        
        Args:
            player: 玩家对象
            body: 天体对象
        """
        # 检查是否是黑洞
        if body.type == "black_hole":
            # 黑洞碰撞处理
            print(f"Player collided with black hole! Game over.")
            self.running = False
        else:
            # 普通天体碰撞处理
            player.velocity *= -0.5  # 反弹，损失一些能量
    
    def show_pause_menu(self):
        """
        显示暂停菜单
        """
        # 暂停游戏
        paused = True
        while paused:
            # 处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    paused = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        paused = False
            
            # 绘制暂停菜单
            # 这里简化处理，实际应该有更详细的菜单
            self.window.clear()
            self.renderer.render_text("PAUSE", [0, 0, 0], 50)
            self.window.swap_buffers()
            
            # 限制帧率
            pygame.time.wait(100)
    
    def toggle_starmap(self):
        """
        切换3D星图
        """
        # 这里简化处理，实际应该有更详细的星图实现
        print("Toggling starmap...")
    
    def toggle_cheat_menu(self):
        """
        切换作弊菜单
        """
        # 这里简化处理，实际应该有更详细的作弊菜单实现
        print("Toggling cheat menu...")
    
    def render(self):
        """
        渲染游戏
        """
        # 清除屏幕
        self.window.clear()
        
        # 渲染星空背景（远处的星星）
        self.starfield.render()
        
        # 渲染世界
        self.renderer.render_scene(
            self.camera,
            self.celestial_bodies + [self.player1, self.player2]
        )
        
        # 渲染HUD
        self.hud.draw_fuel_bar(self.window.screen, 10, 10, self.player1.fuel)
        self.hud.draw_fuel_bar(self.window.screen, 10, 40, self.player2.fuel)
        
        # 计算玩家速度和伽马因子
        player1_speed = np.linalg.norm(self.player1.velocity)
        player1_gamma = gamma_factor(self.player1.velocity)
        
        player2_speed = np.linalg.norm(self.player2.velocity)
        player2_gamma = gamma_factor(self.player2.velocity)
        
        # 渲染速度和时间 dilation
        self.hud.draw_speed(self.window.screen, player1_speed, player1_gamma)
        self.hud.draw_speed(self.window.screen, player2_speed, player2_gamma, x=400)
        
        # 渲染帧率
        self.hud.draw_fps(self.window.screen, self.fps)
        
        # 交换缓冲区
        self.window.swap_buffers()
    
    def run(self):
        """
        游戏主循环
        """
        # 初始化
        self.init()
        
        # 主循环
        while self.running:
            # 更新游戏状态
            self.update()
            
            # 渲染游戏
            self.render()
            
            # 限制帧率
            pygame.time.wait(16)  # 约60fps
        
        # 清理资源
        self.cleanup()
    
    def cleanup(self):
        """
        清理资源
        """
        print("Cleaning up game engine...")
        self.window.cleanup()
        print("Game engine cleaned up successfully!")
