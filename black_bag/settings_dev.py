from .settings import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True


MEDIA_URL = '/upload_files/'  # 图片的访问 URL 前缀
MEDIA_ROOT = os.path.join(BASE_DIR, 'upload_files')  # 图片的存储路径
IMG_HOST = 'http://192.168.2.202:8000'

ALLOWED_HOSTS = ['*']

CORS_ALLOW_ALL_ORIGINS = True
# 允许cookies跨域
CORS_ALLOW_CREDENTIALS = True


CELERY_BROKER_URL = 'redis://192.168.2.204:6379/0'
CELERY_RESULT_BACKEND = 'redis://192.168.2.204:6379/1'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'black_bag_test.db'
    }
}