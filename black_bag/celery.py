import os
from celery import Celery

ENV = os.environ.get('RUN_ENV', 'pro')


ENVIRONMENT = {
    'dev': 'black_bag.settings_dev',
    'pro': 'black_bag.settings_pro',
}

os.environ.setdefault("DJANGO_SETTINGS_MODULE", ENVIRONMENT.get(ENV))
app = Celery('black_bag')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()
