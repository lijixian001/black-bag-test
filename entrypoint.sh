#!/bin/sh

# 如果是执行从头到尾执行数据库迁移, 先删除所有迁移文件, 按下面顺序执行迁移
# 先注释reports.models下的LocustReport的case字段
# python manage.py makemigrations users
# python manage.py makemigrations projects
# python manage.py makemigrations elements
# python manage.py makemigrations envs
# python manage.py makemigrations interfaces
# python manage.py makemigrations reports
# python manage.py makemigrations scripts
# python manage.py makemigrations suites
# python manage.py makemigrations
# python manage.py migrate
# 取消reports.models下的LocustReport的case字段注释
# python manage.py makemigrations reports
# python manage.py migrate

# 执行数据库迁移
python manage.py migrate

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