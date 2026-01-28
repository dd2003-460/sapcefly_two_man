#!/usr/bin/env python3
"""
太空游戏系统诊断工具
检查系统是否满足游戏运行需求
"""

import sys
import os
import platform
import subprocess


class SystemDiagnostics:
    """系统诊断类"""
    
    def __init__(self):
        self.checks = []
        self.warnings = []
        self.errors = []
        
    def check_python_version(self):
        """检查Python版本"""
        version = sys.version_info
        min_version = (3, 10)
        
        if version >= min_version:
            self.checks.append(f"✅ Python {version.major}.{version.minor}.{version.micro}")
            return True
        else:
            self.errors.append(f"❌ Python版本过低: {version.major}.{version.minor} (需要3.10+)")
            return False
    
    def check_os(self):
        """检查操作系统"""
        os_name = platform.system()
        self.checks.append(f"✅ 操作系统: {os_name}")
        return True
    
    def check_package(self, package_name, import_name=None):
        """检查Python包"""
        import_name = import_name or package_name
        
        try:
            __import__(import_name)
            # 尝试获取版本
            try:
                module = sys.modules[import_name]
                version = getattr(module, '__version__', 'unknown')
                self.checks.append(f"✅ {package_name}: {version}")
            except:
                self.checks.append(f"✅ {package_name}: installed")
            return True
        except ImportError:
            self.errors.append(f"❌ 缺失依赖: {package_name}")
            return False
    
    def check_gpu_support(self):
        """检查GPU支持"""
        try:
            from OpenGL.GL import glGetString, GL_RENDERER, GL_VERSION
            import pygame
            pygame.init()
            pygame.display.set_mode((1, 1), pygame.OPENGL | pygame.DOUBLEBUF)
            
            try:
                renderer = glGetString(GL_RENDERER)
                version = glGetString(GL_VERSION)
                
                if renderer:
                    renderer = renderer.decode('utf-8') if isinstance(renderer, bytes) else str(renderer)
                    version = version.decode('utf-8') if isinstance(version, bytes) else str(version)
                    
                    self.checks.append(f"✅ GPU: {renderer}")
                    self.checks.append(f"✅ OpenGL: {version}")
                else:
                    self.warnings.append("⚠️ 无法检测GPU信息（可能在虚拟机中运行）")
            finally:
                pygame.quit()
            return True
        except Exception as e:
            self.warnings.append(f"⚠️ GPU检测失败: {str(e)[:50]}")
            return False
    
    def check_disk_space(self):
        """检查磁盘空间"""
        import shutil
        total, used, free = shutil.disk_usage("/")
        free_gb = free / (1024**3)
        
        if free_gb > 1:
            self.checks.append(f"✅ 磁盘空间: {free_gb:.1f} GB 可用")
            return True
        else:
            self.warnings.append(f"⚠️ 磁盘空间不足: {free_gb:.1f} GB")
            return False
    
    def check_memory(self):
        """检查内存"""
        try:
            import psutil
            memory = psutil.virtual_memory()
            available_gb = memory.available / (1024**3)
            total_gb = memory.total / (1024**3)
            
            if available_gb > 0.5:
                self.checks.append(f"✅ 内存: {total_gb:.1f} GB ({available_gb:.1f} GB 可用)")
                return True
            else:
                self.warnings.append(f"⚠️ 可用内存不足: {available_gb:.1f} GB")
                return False
        except ImportError:
            self.checks.append("ℹ️ 内存检测: psutil未安装（非必需）")
            return True
    
    def run_all_checks(self):
        """运行所有检查"""
        print("\n" + "="*60)
        print("太空游戏 - 系统诊断".center(60))
        print("="*60 + "\n")
        
        # 基础检查
        print("【系统信息】")
        self.check_python_version()
        self.check_os()
        print()
        
        # 依赖检查
        print("【Python依赖】")
        packages = [
            ("pygame", "pygame"),
            ("PyOpenGL", "OpenGL"),
            ("NumPy", "numpy"),
            ("Pillow", "PIL"),
        ]
        
        for package_name, import_name in packages:
            self.check_package(package_name, import_name)
        print()
        
        # 硬件检查
        print("【硬件配置】")
        self.check_gpu_support()
        self.check_memory()
        self.check_disk_space()
        print()
        
        # 显示检查结果
        print("【检查结果】")
        for check in self.checks:
            print(check)
        
        if self.warnings:
            print("\n【警告】")
            for warning in self.warnings:
                print(warning)
        
        if self.errors:
            print("\n【错误】")
            for error in self.errors:
                print(error)
        
        print("\n" + "="*60)
        
        # 诊断结果
        if self.errors:
            print("❌ 系统配置不满足要求，请安装缺失的依赖")
            print(f"\n修复建议:")
            print("  pip install pygame PyOpenGL numpy pillow")
            return False
        elif self.warnings:
            print("⚠️ 系统配置基本满足，但有一些警告")
            print("游戏可能运行，但性能可能不佳")
            return True
        else:
            print("✅ 系统配置完美，可以运行游戏！")
            return True


def main():
    """主函数"""
    diagnostics = SystemDiagnostics()
    success = diagnostics.run_all_checks()
    
    print("\n如需安装依赖，运行:")
    print("  pip install -r space_game/requirements.txt")
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
