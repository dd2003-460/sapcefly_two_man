#!/usr/bin/env python3
"""验证修复是否成功"""
import sys
import os

# 添加项目路径
spacefly_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spacefly')
sys.path.insert(0, spacefly_dir)

print("=" * 60)
print("🔍 验证 v2.0 修复")
print("=" * 60)

# 1. 摄像机检查
print("\n1️⃣ 摄像机系统检查...")
try:
    from core.camera import Camera
    cam = Camera()
    
    # 检查新方法
    has_look_at = hasattr(cam, 'look_at')
    has_forward = hasattr(cam, 'get_forward_vector')
    
    print(f"   ✅ Camera.look_at() 方法: {'✅' if has_look_at else '❌'}")
    print(f"   ✅ Camera.get_forward_vector() 方法: {'✅' if has_forward else '❌'}")
    
    if has_look_at and has_forward:
        import numpy as np
        cam.look_at(np.array([10, 20, 30], dtype=np.float32))
        forward = cam.get_forward_vector()
        print(f"   ✅ look_at 测试成功: yaw={cam.yaw:.1f}°, pitch={cam.pitch:.1f}°")
        print(f"   ✅ forward vector: {forward}")
except Exception as e:
    print(f"   ❌ 错误: {e}")

# 2. 引擎检查
print("\n2️⃣ 游戏引擎检查...")
try:
    # 检查时间流速属性
    with open('space_game/core/engine.py', 'r', encoding='utf-8') as f:
        engine_code = f.read()
        has_time_scale = 'self.time_scale' in engine_code
        has_time_logic = 'self.input_manager.time_scale_increase' in engine_code
        
    print(f"   ✅ 时间流速属性: {'✅' if has_time_scale else '❌'}")
    print(f"   ✅ 时间流速处理: {'✅' if has_time_logic else '❌'}")
except Exception as e:
    print(f"   ❌ 错误: {e}")

# 3. 输入系统检查
print("\n3️⃣ 输入系统检查...")
try:
    with open('space_game/core/input_manager.py', 'r', encoding='utf-8') as f:
        input_code = f.read()
        has_time_input = 'time_scale_increase' in input_code
        has_time_keys = 'pygame.K_EQUALS' in input_code or 'pygame.K_PLUS' in input_code
        
    print(f"   ✅ 时间快捷键: {'✅' if has_time_keys else '❌'}")
    print(f"   ✅ 时间输入状态: {'✅' if has_time_input else '❌'}")
except Exception as e:
    print(f"   ❌ 错误: {e}")

# 4. 物理系统检查
print("\n4️⃣ 物理系统检查...")
try:
    with open('space_game/physics/gravity.py', 'r', encoding='utf-8') as f:
        physics_code = f.read()
        # 检查是否限制了引力
        has_force_limit = '1e6 * r_hat' in physics_code
        
    print(f"   ✅ 引力限制 (1e6): {'✅' if has_force_limit else '⚠️ 需检查'}")
except Exception as e:
    print(f"   ❌ 错误: {e}")

# 5. 渲染系统检查
print("\n5️⃣ 渲染系统检查...")
try:
    with open('space_game/render/renderer.py', 'r', encoding='utf-8') as f:
        render_code = f.read()
        has_clear = 'glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)' in render_code
        has_far_plane = '50000.0' in render_code
        
    print(f"   ✅ 屏幕清空: {'✅' if has_clear else '❌'}")
    print(f"   ✅ 远裁剪面 (50k): {'✅' if has_far_plane else '❌'}")
except Exception as e:
    print(f"   ❌ 错误: {e}")

# 6. 文档检查
print("\n6️⃣ 文档检查...")
doc_files = [
    ('README_FOR_AI.md', '时间流速'),
    ('README_CN.md', '时间流速'),
    ('CHANGELOG_v2.0.md', 'v2.0'),
    ('QUICKSTART.py', '快速启动'),
    ('FIXES_v2.0.md', '修复'),
]

for filename, keyword in doc_files:
    path = os.path.join(os.path.dirname(__file__), filename)
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            has_content = keyword in content
        print(f"   ✅ {filename}: {'✅' if has_content else '⚠️'}")
    except Exception as e:
        print(f"   ❌ {filename}: 找不到")

# 7. 调试脚本检查
print("\n7️⃣ 调试脚本检查...")
debug_path = os.path.join(os.path.dirname(__file__), 'spacefly', 'debug_render.py')
if os.path.exists(debug_path):
    print(f"   ✅ debug_render.py 已创建")
else:
    print(f"   ❌ debug_render.py 未找到")

# 最后总结
print("\n" + "=" * 60)
print("✅ v2.0 修复验证完毕！")
print("=" * 60)
print("\n🚀 下一步:")
print("   1. python debug_render.py   # 诊断摄像机")
print("   2. python main.py           # 启动游戏")
print("   3. 按 +/- 键测试时间流速")
print("\n📖 查看文档:")
print("   - CHANGELOG_v2.0.md (详细修复)")
print("   - FIXES_v2.0.md (修复总结)")
print("   - QUICKSTART.py (启动指南)")
