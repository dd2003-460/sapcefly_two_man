# core/input_manager.py
"""键盘鼠标输入管理"""
import pygame


class InputManager:
    def __init__(self):
        """
        初始化输入管理器
        """
        # 玩家1输入状态
        self.player1_thrust = False
        self.player1_rotate_left = False
        self.player1_rotate_right = False
        self.player1_boost = False
        
        # 玩家2输入状态
        self.player2_thrust = False
        self.player2_rotate_left = False
        self.player2_rotate_right = False
        self.player2_boost = False
        
        # 鼠标状态
        self.mouse_drag = False
        self.mouse_dx = 0
        self.mouse_dy = 0
        self.scroll_delta = 0
        
        # 其他控制
        self.toggle_starmap = False
        self.toggle_cheat_menu = False
        self.pause_menu = False
        
        # 时间流速控制
        self.time_scale_increase = False  # 加快时间（+ 键或 ]）
        self.time_scale_decrease = False  # 减慢时间（- 键或 [）
        self.time_scale_reset = False  # 重置为正常速度（= 键或 \）
    
    def update(self):
        """
        处理pygame事件
        
        重置鼠标delta和滚轮delta
        处理键盘和鼠标事件
        """
        # 重置鼠标delta
        self.mouse_dx = 0
        self.mouse_dy = 0
        self.scroll_delta = 0
        self.toggle_starmap = False
        self.toggle_cheat_menu = False
        self.pause_menu = False
        self.time_scale_increase = False
        self.time_scale_decrease = False
        self.time_scale_reset = False
        
        # 处理所有事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False  # 退出游戏
            
            # 键盘按下事件
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)
            
            # 键盘释放事件
            elif event.type == pygame.KEYUP:
                self._handle_keyup(event.key)
            
            # 鼠标按下事件
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键
                    self.mouse_drag = True
                elif event.button == 4:  # 滚轮上滚
                    self.scroll_delta = 1
                elif event.button == 5:  # 滚轮下滚
                    self.scroll_delta = -1
            
            # 鼠标释放事件
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:  # 左键
                    self.mouse_drag = False
            
            # 鼠标移动事件
            elif event.type == pygame.MOUSEMOTION:
                if self.mouse_drag:
                    self.mouse_dx, self.mouse_dy = event.rel
        
        return True
    
    def _handle_keydown(self, key):
        """
        处理键盘按下事件
        
        Args:
            key: 按下的键
        """
        # 玩家1控制 (WASD + Shift)
        if key == pygame.K_w:
            self.player1_thrust = True
        elif key == pygame.K_a:
            self.player1_rotate_left = True
        elif key == pygame.K_d:
            self.player1_rotate_right = True
        elif key == pygame.K_LSHIFT:
            self.player1_boost = True
        
        # 玩家2控制 (方向键 + Right Ctrl)
        elif key == pygame.K_UP:
            self.player2_thrust = True
        elif key == pygame.K_LEFT:
            self.player2_rotate_left = True
        elif key == pygame.K_RIGHT:
            self.player2_rotate_right = True
        elif key == pygame.K_RCTRL:
            self.player2_boost = True
        
        # 共享控制
        elif key == pygame.K_TAB:
            self.toggle_starmap = True
        elif key == pygame.K_F1:
            self.toggle_cheat_menu = True
        elif key == pygame.K_ESCAPE:
            self.pause_menu = True
        
        # 时间流速控制
        elif key == pygame.K_EQUALS or key == pygame.K_PLUS:  # + 键
            self.time_scale_increase = True
        elif key == pygame.K_MINUS:  # - 键
            self.time_scale_decrease = True
        elif key == pygame.K_BACKSLASH:  # \ 键，重置为正常速度
            self.time_scale_reset = True
    
    def _handle_keyup(self, key):
        """
        处理键盘释放事件
        
        Args:
            key: 释放的键
        """
        # 玩家1控制 (WASD + Shift)
        if key == pygame.K_w:
            self.player1_thrust = False
        elif key == pygame.K_a:
            self.player1_rotate_left = False
        elif key == pygame.K_d:
            self.player1_rotate_right = False
        elif key == pygame.K_LSHIFT:
            self.player1_boost = False
        
        # 玩家2控制 (方向键 + Right Ctrl)
        elif key == pygame.K_UP:
            self.player2_thrust = False
        elif key == pygame.K_LEFT:
            self.player2_rotate_left = False
        elif key == pygame.K_RIGHT:
            self.player2_rotate_right = False
        elif key == pygame.K_RCTRL:
            self.player2_boost = False
