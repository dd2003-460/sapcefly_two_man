# utils/i18n.py (国际化模块)
LANG = {
    'zh': {
        'fuel': '燃料',
        'speed': '速度',
        'time_dilation': '时间膨胀',
        # ...
    },
    'en': {
        'fuel': 'Fuel',
        'speed': 'Speed',
        'time_dilation': 'Time Dilation',
        # ...
    }
}

current_lang = 'zh'  # 从配置文件读取

def t(key):
    """翻译函数"""
    return LANG[current_lang].get(key, key)

# 使用
print(t('fuel'))  # 输出: 燃料 或 Fuel