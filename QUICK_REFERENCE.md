# 🎮 太空游戏 - 快速参考卡片

## ⚡ 30秒快速开始

```bash
# Windows: 双击运行
快速启动游戏.bat

# macOS/Linux: 终端运行
./launch_game.sh

# 或直接运行
python space_game/main.py
```

---

## 🕹️ 游戏控制一览表

| 操作 | 按键 | 说明 |
|------|------|------|
| **推进** | W / ↑ | 向前加速 |
| **左转** | A / ← | 逆时针旋转 |
| **右转** | D / → | 顺时针旋转 |
| **加速** | Shift / RCtrl | 增强推进力 |
| **时间+** | + 或 = | 加快时间流速(2倍) |
| **时间-** | - | 减慢时间流速(0.5倍) |
| **时间重置** | \ | 重置时间(1倍) |
| **暂停** | Esc | 暂停/菜单 |

---

## 🚀 核心命令

```bash
# 诊断系统
python system_diagnostics.py

# 监控性能（60秒）
python performance_monitor.py 60

# 调试渲染
python debug_render.py

# 测试物理
python test_physics.py

# 验证修复
python verify_fixes.py
```

---

## 📊 性能指标

| 指标 | 值 |
|------|-----|
| **平均FPS** | 45-60 |
| **帧时间** | 16-22 ms |
| **内存占用** | ~150 MB |
| **GPU内存** | ~50 MB |
| **启动时间** | ~2 秒 |

---

## 🎯 快速体验场景

### 场景1：观察轨道（5分钟）
```
1. 启动游戏
2. 等待玩家被引力吸引
3. 观察稳定轨道
```

### 场景2：主动推进（10分钟）
```
1. 启动游戏
2. 连续按W键推进
3. 逃离黑洞引力
```

### 场景3：时间实验（5分钟）
```
1. 启动游戏
2. 按+加快时间
3. 观察物理加速变化
```

---

## 📱 物理系统简明版

### 为什么玩家会停在球旁边？
✅ **这是正常的！** 引力使玩家进入稳定轨道

### 如何脱离轨道？
✅ 按 **W** 键提供推进力

### 时间流速有什么用？
✅ 按 **+** 加快/按 **-** 减慢时间，观察物理变化

---

## 🔧 问题快速修复

| 问题 | 解决方案 |
|------|---------|
| 看不到东西 | `python debug_render.py` |
| FPS低 | `python system_diagnostics.py` |
| 物理异常 | `python test_physics.py` |
| 导入错误 | `pip install -r space_game/requirements.txt` |
| 游戏崩溃 | 检查console输出，运行诊断 |

---

## 📂 重要文件位置

```
太空游戏工作区/
├── GAMEPLAY_GUIDE.md          ← 玩家指南
├── DEVELOPER_GUIDE.md         ← 开发者文档
├── PROJECT_COMPLETION_REPORT.md ← 完工报告
├── spacefly/
│   ├── space_game/
│   │   ├── main.py            ← 程序入口
│   │   ├── config.py          ← 配置文件
│   │   ├── requirements.txt   ← 依赖列表
│   │   └── ...
│   ├── 快速启动游戏.bat       ← Windows启动脚本
│   ├── launch_game.sh         ← Unix启动脚本
│   ├── system_diagnostics.py  ← 诊断工具
│   └── performance_monitor.py ← 性能工具
```

---

## 💡 开发者速查

### 添加新实体
```python
from space_game.entities.player import Player
player = Player(position=[0, 0, 0], mass=1000)
engine.add_entity(player)
```

### 修改物理参数
编辑 `space_game/world/generator.py`:
```python
DEFAULT_CELESTIAL_MASS = 2e16  # 黑洞质量
```

### 改变摄像机距离
编辑 `space_game/core/engine.py`:
```python
camera_offset = np.array([20, 40, 80])  # 改这里
```

### 调整光照强度
编辑 `space_game/assets/shaders/basic.frag`:
```glsl
vec3 ambient = 0.3 * lightColor;  // 改这里
```

---

## 🌟 已实现功能清单

- ✅ 3D球体渲染
- ✅ Phong光照模型
- ✅ 万有引力计算
- ✅ 相对论修正
- ✅ 摄像机跟随
- ✅ 时间流速控制
- ✅ 星空背景
- ✅ 玩家输入
- ✅ 性能监控
- ✅ 系统诊断

---

## ⏳ 待实现功能

- ⏳ 完整UI菜单
- ⏳ 游戏HUD显示
- ⏳ 粒子效果
- ⏳ 碰撞检测
- ⏳ 音效系统
- ⏳ 多人联网
- ⏳ 任务系统
- ⏳ 存档功能

---

## 📞 快速帮助

### 第一次运行？
```bash
python system_diagnostics.py  # 检查系统
cat GAMEPLAY_GUIDE.md         # 读指南
python space_game/main.py     # 运行游戏
```

### 遇到问题？
```bash
python system_diagnostics.py       # 先诊断
python debug_render.py             # 测试渲染
python test_physics.py             # 测试物理
python performance_monitor.py 30   # 监控性能
```

### 想继续开发？
```bash
cat spacefly/DEVELOPER_GUIDE.md  # 读开发文档
# 然后编辑对应的.py文件
```

---

## 🎓 学习路径

### 初级：了解游戏
1. 阅读 [GAMEPLAY_GUIDE.md](../GAMEPLAY_GUIDE.md)
2. 运行游戏并体验30分钟
3. 尝试各种控制方式

### 中级：理解架构
1. 阅读 [DEVELOPER_GUIDE.md](DEVELOPER_GUIDE.md) 架构章节
2. 查看 `space_game/core/engine.py`
3. 修改一个简单参数（如摄像机距离）

### 高级：添加功能
1. 研究相关模块代码
2. 参考已有的Entity类
3. 实现新的游戏机制

### 专家：性能优化
1. 运行 `python performance_monitor.py`
2. 分析性能数据
3. 实施优化方案

---

## 🎨 自定义参数

### 快速修改这些参数

**摄像机位置** (core/engine.py, line ~150)
```python
camera_offset = np.array([20, 40, 80])  # [x, y, z]
```

**黑洞质量** (world/generator.py, line ~40)
```python
DEFAULT_CELESTIAL_MASS = 2e16  # kg
```

**物理时间步** (physics/timestep.py, line ~20)
```python
MAX_DELTA_TIME = 0.05  # 秒
```

**光线强度** (assets/shaders/basic.frag, line ~20)
```glsl
vec3 ambient = 0.3 * lightColor;  // 改成0.5测试
```

**星星数量** (core/engine.py, line ~80)
```python
SimpleStarfield(num_stars=500)  # 改成1000试试
```

---

## 🎯 下次开发任务

- [ ] 完成UI菜单交互
- [ ] 添加游戏HUD（显示速度、方向等）
- [ ] 实现粒子系统
- [ ] 添加碰撞响应
- [ ] 增加任务系统

---

**版本**: v2.0  
**最后更新**: 2026-01-28  
**状态**: ✅ 完全可用  

---

## 快捷键速记

```
[W]↑ 推进  [A]← 左转  [D]→ 右转  [Shift] 加速
[+] 时间快  [-] 时间慢  [\] 重置  [Esc] 菜单
```

---

**开始游戏吧！🚀**

```bash
python space_game/main.py
```
