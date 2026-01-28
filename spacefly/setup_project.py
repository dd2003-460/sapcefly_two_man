#!/usr/bin/env python3
"""
自动创建项目结构脚本
运行: python setup_project.py
"""

import os
from pathlib import Path

PROJECT_NAME = "space_game"

STRUCTURE = {
    "": [  # 根目录文件
        "main.py",
        "config.py",
        "requirements.txt",
        "README.md",
        "README_FOR_AI.md",
        ".gitignore"
    ],
    "core": [
        "__init__.py",
        "engine.py",
        "camera.py",
        "window.py",
        "input_manager.py"
    ],
    "physics": [
        "__init__.py",
        "relativity.py",
        "gravity.py",
        "collision.py",
        "timestep.py"
    ],
    "entities": [
        "__init__.py",
        "player.py",
        "chain.py",
        "celestial.py"
    ],
    "world": [
        "__init__.py",
        "generator.py",
        "sandbox.py",
        "starmap.py"
    ],
    "render": [
        "__init__.py",
        "renderer.py",
        "shaders.py",
        "models.py",
        "primitives.py"
    ],
    "ui": [
        "__init__.py",
        "hud.py",
        "menu.py",
        "starmap_ui.py",
        "god_mode_ui.py"
    ],
    "utils": [
        "__init__.py",
        "math_helper.py",
        "constants.py",
        "logger.py"
    ],
    "assets/shaders": [
        "basic.vert",
        "basic.frag",
        "redshift.frag"
    ],
    "saves": [
        ".gitkeep"
    ]
}

INIT_CONTENT = {
    "__init__.py": '"""Module initialization"""',
    ".gitignore": """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
*.egg-info/
dist/
build/

# IDE
.vscode/
.idea/
*.swp

# Game data
saves/*.json
!saves/.gitkeep
""",
    ".gitkeep": ""
}


def create_structure():
    """创建完整项目结构"""
    base_path = Path(PROJECT_NAME)
    
    if base_path.exists():
        print(f"⚠️  目录 {PROJECT_NAME} 已存在!")
        response = input("是否清空并重新创建? (yes/no): ")
        if response.lower() != 'yes':
            print("取消操作")
            return
        import shutil
        shutil.rmtree(base_path)
    
    print(f"📁 创建项目: {PROJECT_NAME}")
    base_path.mkdir()
    
    for folder, files in STRUCTURE.items():
        if folder:
            folder_path = base_path / folder
            folder_path.mkdir(parents=True, exist_ok=True)
            print(f"  📂 {folder}/")
        else:
            folder_path = base_path
        
        for file in files:
            file_path = folder_path / file
            
            # 使用预定义内容或创建空文件
            content = INIT_CONTENT.get(file, "")
            file_path.write_text(content, encoding='utf-8')
            
            icon = "📄" if file.endswith(('.py', '.txt', '.md')) else "📜"
            print(f"    {icon} {file}")
    
    print(f"\n✅ 项目结构创建完成!")
    print(f"\n下一步:")
    print(f"  1. cd {PROJECT_NAME}")
    print(f"  2. pip install -r requirements.txt")
    print(f"  3. python main.py")


if __name__ == "__main__":
    create_structure()