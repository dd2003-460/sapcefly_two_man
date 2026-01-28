# main.py
"""游戏入口点"""
import sys
import argparse
import pygame
from core.engine import Engine
from ui.login import MainMenu


def parse_args():
    """
    解析命令行参数
    
    Returns:
        解析后的参数
    """
    parser = argparse.ArgumentParser(description="Space Game - Relativistic Space Explorer")
    
    # 窗口设置
    parser.add_argument(
        "--width",
        type=int,
        default=1280,
        help="Window width (default: 1280)"
    )
    parser.add_argument(
        "--height",
        type=int,
        default=720,
        help="Window height (default: 720)"
    )
    
    # 游戏模式
    parser.add_argument(
        "--mode",
        type=str,
        default="survival",
        choices=["survival", "god"],
        help="Game mode (default: survival)"
    )
    
    # 难度设置
    parser.add_argument(
        "--difficulty",
        type=str,
        default="normal",
        choices=["easy", "normal", "hard"],
        help="Difficulty level (default: normal)"
    )
    
    # 调试选项
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug mode"
    )
    
    return parser.parse_args()


def main():
    """
    游戏主函数
    """
    try:
        # 确保工作目录正确
        import os
        script_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(script_dir)
        
        # 解析命令行参数
        args = parse_args()
        
        # 打印游戏信息
        print("Space Game - Relativistic Space Explorer")
        print(f"Window size: {args.width}x{args.height}")
        print(f"Game mode: {args.mode}")
        print(f"Difficulty: {args.difficulty}")
        if args.debug:
            print("Debug mode: enabled")
        print("\nControls:")
        print("Player 1: W (thrust), A/D (rotate), Shift (boost)")
        print("Player 2: ↑ (thrust), ←/→ (rotate), Right Ctrl (boost)")
        print("Mouse: Drag to rotate camera, Scroll to zoom")
        print("Tab: Toggle 3D starmap")
        print("F1: Toggle cheat menu")
        print("Esc: Pause menu")
        print("\nStarting game...")
        
        # 初始化Pygame
        pygame.init()
        
        # 创建窗口
        screen = pygame.display.set_mode((args.width, args.height))
        pygame.display.set_caption("Space Game - Main Menu")
        
        # 创建主菜单
        main_menu = MainMenu(screen)
        
        # 主菜单循环
        menu_running = True
        while menu_running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    menu_running = False
                    sys.exit(0)
                
                # 处理菜单事件
                result = main_menu.handle_event(event)
                if result == 'start_game':
                    print("Starting new game...")
                    menu_running = False
                elif result == 'quit':
                    print("Quit button clicked")
                    menu_running = False
                    sys.exit(0)
                elif result and result.startswith('load_save:'):
                    # 加载存档
                    save_slot = int(result.split(':')[1])
                    print(f"Loading save from slot {save_slot}...")
                    menu_running = False
                elif result and result.startswith('save_game:'):
                    # 保存存档
                    save_slot = int(result.split(':')[1])
                    print(f"Saving game to slot {save_slot}...")
                    # 这里可以添加保存游戏的逻辑
            
            # 绘制主菜单
            main_menu.draw()
        
        # 登录成功后，进入游戏
        print("\nStarting game...")
        
        # 初始化游戏引擎
        engine = Engine(width=args.width, height=args.height)
        
        # 设置游戏模式和难度
        engine.game_mode = args.mode
        engine.difficulty = args.difficulty
        
        # 启动游戏主循环
        engine.run()
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nGame interrupted by user")
        sys.exit(0)
    finally:
        print("\nGame exited")


if __name__ == "__main__":
    main()
