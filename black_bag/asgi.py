"""
ASGI config for black_bag project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/3.2/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application
from env import env

os.environ.setdefault('DJANGO_SETTINGS_MODULE', env)

application = get_asgi_application()
