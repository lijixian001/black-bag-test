"""
ASGI config - 详细诊断
"""

import os
import sys

print("=" * 60)
print("开始详细诊断...")
print("=" * 60)

os.environ.setdefault("RUN_ENV", "dev")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "black_bag.settings_dev")

print("[1] 设置环境变量完成")
sys.stdout.flush()

print("[2] 导入 get_asgi_application...")
from django.core.asgi import get_asgi_application
print("[2] 导入成功")
sys.stdout.flush()

print("[3] 调用 get_asgi_application()...")
sys.stdout.flush()
application = get_asgi_application()
print("[3] get_asgi_application() 完成")
sys.stdout.flush()

print("=" * 60)
print("所有步骤完成！应该能启动了")
print("=" * 60)
