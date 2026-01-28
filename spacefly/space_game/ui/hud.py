# ui/hud.py
"""HUD渲染 (用pygame绘制2D文字)"""
import pygame


class HUD:
    def __init__(self):
        """
        初始化HUD
        """
        # 初始化pygame字体
        pygame.font.init()
        
        # 加载字体
        try:
            self.font = pygame.font.SysFont('Arial', 24)
            self.small_font = pygame.font.SysFont('Arial', 18)
        except:
            self.font = pygame.font.Font(None, 24)
            self.small_font = pygame.font.Font(None, 18)
        
        # 颜色
        self.text_color = (255, 255, 255)  # 白色
        self.fuel_bar_color = (0, 255, 0)  # 绿色
        self.fuel_bar_background = (50, 50, 50)  # 灰色
        self.speed_color = (255, 255, 0)  # 黄色
        self.fps_color = (0, 255, 255)  # 青色
    
    def draw_fuel_bar(self, screen, x, y, fuel_percent):
        """
        绘制燃料条
        
        Args:
            screen: pygame屏幕
            x: x坐标
            y: y坐标
            fuel_percent: 燃料百分比 (0-100)
        """
        # 确保燃料百分比在0-100之间
        fuel_percent = max(0, min(100, fuel_percent))
        
        # 燃料条尺寸
        width = 200
        height = 20
        
        # 绘制背景
        pygame.draw.rect(screen, self.fuel_bar_background, (x, y, width, height))
        
        # 绘制燃料条
        fill_width = width * fuel_percent / 100
        pygame.draw.rect(screen, self.fuel_bar_color, (x, y, fill_width, height))
        
        # 绘制边框
        pygame.draw.rect(screen, self.text_color, (x, y, width, height), 2)
        
        # 绘制文字
        text = self.small_font.render(f"Fuel: {fuel_percent:.1f}%", True, self.text_color)
        screen.blit(text, (x + 5, y + 2))
    
    def draw_speed(self, screen, speed, gamma_factor, x=10, y=70):
        """
        绘制速度和时间 dilation
        
        Args:
            screen: pygame屏幕
            speed: 速度 (m/s)
            gamma_factor: 伽马因子
            x: x坐标
            y: y坐标
        """
        # 转换速度单位
        speed_km_s = speed / 1000
        speed_c = speed / 3e8
        
        # 计算时间 dilation
        time_dilation = 1.0 / gamma_factor
        
        # 绘制速度
        speed_text = self.font.render(f"Speed: {speed_km_s:.2f} km/s ({speed_c:.4f}c)", True, self.speed_color)
        screen.blit(speed_text, (x, y))
        
        # 绘制时间 dilation
        dilation_text = self.font.render(f"Time Dilation: {time_dilation:.4f}x", True, self.speed_color)
        screen.blit(dilation_text, (x, y + 30))
    
    def draw_fps(self, screen, fps):
        """
        绘制帧率
        
        Args:
            screen: pygame屏幕
            fps: 帧率
        """
        fps_text = self.small_font.render(f"FPS: {fps}", True, self.fps_color)
        screen.blit(fps_text, (10, 130))
    
    def draw_menu(self, screen, options, selected_index):
        """
        绘制菜单
        
        Args:
            screen: pygame屏幕
            options: 菜单选项列表
            selected_index: 当前选中的选项索引
        """
        screen_width, screen_height = screen.get_size()
        menu_width = 300
        menu_height = len(options) * 40 + 20
        x = (screen_width - menu_width) // 2
        y = (screen_height - menu_height) // 2
        
        # 绘制菜单背景
        pygame.draw.rect(screen, (0, 0, 0, 200), (x, y, menu_width, menu_height))
        pygame.draw.rect(screen, self.text_color, (x, y, menu_width, menu_height), 2)
        
        # 绘制菜单选项
        for i, option in enumerate(options):
            option_y = y + 10 + i * 40
            
            # 绘制选中项
            if i == selected_index:
                pygame.draw.rect(screen, (50, 100, 200), (x + 5, option_y, menu_width - 10, 30))
            
            # 绘制文字
            text = self.font.render(option, True, self.text_color)
            text_x = x + 15
            text_y = option_y + 5
            screen.blit(text, (text_x, text_y))
    
    def draw_game_over(self, screen):
        """
        绘制游戏结束画面
        
        Args:
            screen: pygame屏幕
        """
        screen_width, screen_height = screen.get_size()
        
        # 绘制背景
        pygame.draw.rect(screen, (0, 0, 0, 150), (0, 0, screen_width, screen_height))
        
        # 绘制文字
        game_over_text = self.font.render("GAME OVER", True, (255, 0, 0))
        restart_text = self.font.render("Press R to restart", True, self.text_color)
        quit_text = self.font.render("Press Q to quit", True, self.text_color)
        
        text_x = (screen_width - game_over_text.get_width()) // 2
        text_y = (screen_height - game_over_text.get_height()) // 2
        screen.blit(game_over_text, (text_x, text_y))
        
        text_x = (screen_width - restart_text.get_width()) // 2
        text_y = text_y + 50
        screen.blit(restart_text, (text_x, text_y))
        
        text_x = (screen_width - quit_text.get_width()) // 2
        text_y = text_y + 30
        screen.blit(quit_text, (text_x, text_y))
