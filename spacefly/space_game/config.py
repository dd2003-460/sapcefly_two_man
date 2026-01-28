"""
全局配置文件 - 所有常量定义
[CRITICAL] 所有模块必须从这里导入常量，禁止硬编码
"""
import numpy as np

# ==== 物理常量 ====
C = 100.0  # 光速 (游戏单位/秒)
G = 6.674e-11  # 引力常数 (缩放后)
SOLAR_MASS = 1.989e30  # 太阳质量

# ==== 游戏设置 ====
TARGET_FPS = 30
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080

# ==== 时间步长 ====
DT_MIN = 1.0 / 120.0  # 强引力区最小步长
DT_MAX = 1.0 / 12.0   # 远距离最大步长
DT_FIXED = 1.0 / 60.0 # 固定步长模式
USE_ADAPTIVE_TIMESTEP = True  # 自适应开关

# ==== 死亡判定 ====
DEATH_SPEED_RATIO = 0.9  # 相对光速比例
DEATH_SPEED = DEATH_SPEED_RATIO * C
BLACK_HOLE_HORIZON_THRESHOLD = 0.01  # 事件视界判定系数

# ==== 天体生成 ====
STRONG_GRAVITY_MIN = 2
STRONG_GRAVITY_MAX = 3
PLANET_MIN = 0
PLANET_MAX = 8

# ==== 链条 ====
CHAIN_LENGTH_DEFAULT = 20.0
CHAIN_STIFFNESS = 1000.0  # 弹簧系数

# ==== 燃料 ====
FUEL_MAX = 100.0
FUEL_CONSUME_NORMAL = 1.0  # 每秒消耗
FUEL_CONSUME_BOOST = 5.0
FUEL_REGEN_RATE = 0.5  # 靠近行星恢复速率

# ==== 推进力 ====
THRUST_NORMAL = 10.0  # 正常推力 (N)
THRUST_BOOST = 50.0   # 加力推力
ROTATION_SPEED = 2.0  # 旋转速度 (rad/s)

# ==== 渲染 ====
LOD_DISTANCE_HIGH = 100.0
LOD_DISTANCE_MED = 500.0
CAMERA_FOV = 60.0
CAMERA_NEAR = 0.1
CAMERA_FAR = 10000.0

# ==== 语言 ====
LANGUAGE = 'zh'  # 'zh' | 'en's