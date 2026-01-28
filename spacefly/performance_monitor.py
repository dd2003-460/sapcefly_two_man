#!/usr/bin/env python3
"""
太空游戏性能监控工具
用于分析游戏运行时的性能数据
"""

import sys
import os
import json
import time
from pathlib import Path

# 配置导入路径
spacefly_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, spacefly_dir)

import numpy as np
from space_game.core.engine import GameEngine
from space_game.core.input_manager import InputManager
from space_game.render.renderer import Renderer
import pygame


class PerformanceMonitor:
    """游戏性能监控类"""
    
    def __init__(self):
        self.frame_times = []
        self.physics_times = []
        self.render_times = []
        self.camera_times = []
        self.entity_count = 0
        self.start_time = time.time()
        
    def add_frame_time(self, frame_time):
        """记录帧时间"""
        self.frame_times.append(frame_time * 1000)  # 转换为毫秒
        
    def add_physics_time(self, phys_time):
        """记录物理计算时间"""
        self.physics_times.append(phys_time * 1000)
        
    def add_render_time(self, render_time):
        """记录渲染时间"""
        self.render_times.append(render_time * 1000)
        
    def add_camera_time(self, cam_time):
        """记录摄像机更新时间"""
        self.camera_times.append(cam_time * 1000)
        
    def get_stats(self):
        """获取统计数据"""
        if not self.frame_times:
            return {}
            
        return {
            "总运行时间(秒)": time.time() - self.start_time,
            "总帧数": len(self.frame_times),
            "帧时间(ms)": {
                "最小": min(self.frame_times),
                "最大": max(self.frame_times),
                "平均": np.mean(self.frame_times),
                "中位数": np.median(self.frame_times),
                "标准差": np.std(self.frame_times),
            },
            "物理时间(ms)": {
                "平均": np.mean(self.physics_times) if self.physics_times else 0,
                "最大": max(self.physics_times) if self.physics_times else 0,
            },
            "渲染时间(ms)": {
                "平均": np.mean(self.render_times) if self.render_times else 0,
                "最大": max(self.render_times) if self.render_times else 0,
            },
            "摄像机时间(ms)": {
                "平均": np.mean(self.camera_times) if self.camera_times else 0,
                "最大": max(self.camera_times) if self.camera_times else 0,
            },
            "平均FPS": 1000 / np.mean(self.frame_times) if self.frame_times else 0,
            "最低FPS": 1000 / max(self.frame_times) if self.frame_times else 0,
        }
    
    def print_stats(self):
        """打印统计数据"""
        stats = self.get_stats()
        
        print("\n" + "="*60)
        print("太空游戏 - 性能监控报告".center(60))
        print("="*60)
        
        for key, value in stats.items():
            if isinstance(value, dict):
                print(f"\n{key}:")
                for k, v in value.items():
                    print(f"  {k}: {v:.2f}")
            else:
                print(f"{key}: {value:.2f}")
        
        print("\n" + "="*60 + "\n")
    
    def save_json(self, filename="performance.json"):
        """保存性能数据为JSON"""
        stats = self.get_stats()
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=2, ensure_ascii=False)
        print(f"性能数据已保存至: {filename}")


def monitor_game(duration=60):
    """
    监控游戏性能
    
    Args:
        duration: 监控时长（秒）
    """
    print("初始化游戏...")
    engine = GameEngine()
    monitor = PerformanceMonitor()
    
    print(f"监控游戏 {duration} 秒...")
    print("按Ctrl+C可提前停止\n")
    
    frame_count = 0
    start_time = time.time()
    
    try:
        while time.time() - start_time < duration:
            frame_start = time.time()
            
            # 更新
            engine.update()
            
            # 渲染
            engine.render()
            
            frame_time = time.time() - frame_start
            monitor.add_frame_time(frame_time)
            frame_count += 1
            
            # 每10帧显示一次进度
            if frame_count % 10 == 0:
                current_fps = frame_count / (time.time() - start_time)
                print(f"帧数: {frame_count}, FPS: {current_fps:.1f}")
                
    except KeyboardInterrupt:
        print("\n监控已停止")
    except Exception as e:
        print(f"错误: {e}")
    finally:
        engine.cleanup()
        monitor.print_stats()
        monitor.save_json()


if __name__ == "__main__":
    duration = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    monitor_game(duration)
