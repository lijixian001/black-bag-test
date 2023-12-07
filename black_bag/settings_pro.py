from .settings import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False

ALLOWED_HOSTS = ['*']

CORS_ALLOW_ALL_ORIGINS = True
# 允许cookies跨域
CORS_ALLOW_CREDENTIALS = True


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'HOST': 'zqc_db',
        'PORT': 3306,
        'USER': 'root',
        'PASSWORD': 'zqc_db',
        'NAME': 'blackbag',
        'OPTIONS': {"init_command": "SET storage_engine=INNODB", }
    }
}

# CELERY_TIMEZONE = TIME_ZONE
# CELERY_BROKER_URL = ''