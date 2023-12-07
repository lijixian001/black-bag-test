import os


ENVIRONMENT = {
    'dev': 'black_bag.settings_dev',
    'pro': 'black_bag.settings_pro',
}

env = ENV = os.environ.get('RUN_ENV', 'pro')
