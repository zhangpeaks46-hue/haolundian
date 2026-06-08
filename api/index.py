import os
import sys

# 将 backend 目录添加到 Python 路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.main import app

# Vercel Serverless Function 入口
# FastAPI app 会被 ASGI 服务器调用
