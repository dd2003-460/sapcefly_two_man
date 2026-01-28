# render/shaders.py
"""着色器加载和管理"""


def load_shader(file_path):
    """
    加载着色器文件
    
    Args:
        file_path: 着色器文件路径
    
    Returns:
        着色器源代码字符串
    
    如果文件不存在或无法读取，返回空字符串
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error loading shader file {file_path}: {e}")
        return ""
