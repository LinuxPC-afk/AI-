import sys
import os
from PyInstaller.__main__ import run

# 设置项目路径
project_path = os.path.dirname(os.path.abspath(__file__))

# 添加项目路径到sys.path
sys.path.insert(0, project_path)

# PyInstaller打包参数
opts = [
    '--name=AI深度研究工具',
    '--onefile',
    '--windowed',
    '--add-data=templates;templates',
    '--add-data=research_records.json;.',
    '--hidden-import=flask',
    '--hidden-import=openai',
    '--hidden-import=werkzeug',
    'app.py'
]

# 执行打包
run(opts)