#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
# import gevent.monkey
# gevent.monkey.patch_all()
import os
import sys

ENV = os.environ.get('RUN_ENV', 'dev')

ENVIRONMENT = {
    'dev': 'black_bag.settings_dev',
    'pro': 'black_bag.settings_pro',
}


def main():
    """Run administrative tasks."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", ENVIRONMENT.get(ENV))
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
