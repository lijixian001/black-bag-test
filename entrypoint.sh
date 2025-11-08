#!/bin/sh

# 执行数据库迁移
# python manage.py makemigrations users
# python manage.py makemigrations projects
# python manage.py makemigrations elements
# python manage.py makemigrations envs
# python manage.py makemigrations interfaces
# python manage.py makemigrations reports
# python manage.py makemigrations scripts
# python manage.py makemigrations suites
# python manage.py makemigrations tests
# python manage.py migrate users
# python manage.py migrate projects
# python manage.py migrate elements
# python manage.py migrate envs
# python manage.py migrate interfaces
# python manage.py migrate reports
# python manage.py migrate scripts
# python manage.py migrate suites
# python manage.py migrate tests
# python manage.py makemigrations
# python manage.py migrate

#if [ $? -ne 0 ];then
#  echo '数据库连接失败重启'
#  exit 1
#fi

supervisorctl stop all > /dev/null 2>&1 || true
pkill -f "celery" > /dev/null 2>&1 || true
pkill -f "supervisord" > /dev/null 2>&1 || true

# 创建用户/角色/权限
echo "from create_super_user import permissions, create_permissions, create_role, create_super_user; create_super_user();" | python manage.py shell > /dev/null

supervisord -c supervisord.conf