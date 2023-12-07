import os
from celery import Celery
from env import env

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env)

app = Celery('black_bag')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()
