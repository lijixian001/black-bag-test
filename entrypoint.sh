#!/bin/sh

# 执行数据库迁移 先注释LocustReport下的Case字段， Suite 中的auto_cases，func_cases, TestPlan中的func_cases, TestPlanFuncCase的func_case
# python manage.py makemigrations users
# python manage.py makemigrations projects
# python manage.py makemigrations elements
# python manage.py makemigrations envs
# python manage.py makemigrations interfaces
# python manage.py makemigrations tests
# python manage.py makemigrations scripts
# python manage.py makemigrations suites
# python manage.py makemigrations reports
# python manage.py migrate

# 在次执行数据库迁移 取消注释LocustReport下的Case字段，Suite 中的auto_cases，func_cases
#python manage.py makemigrations suites
#python manage.py makemigrations reports
#python manage.py migrate

# python manage.py migrate

# if [ $? -ne 0 ];then
#  echo '数据库连接失败重启'
#  exit 1
# fi

# supervisorctl stop all > /dev/null 2>&1 || true
# pkill -f "celery" > /dev/null 2>&1 || true
# pkill -f "supervisord" > /dev/null 2>&1 || true

# 创建管理员账号,角色
#echo "from create_super_user import permissions, create_permissions, create_role, create_super_user; create_super_user();" | python manage.py shell > /dev/null

supervisord -c supervisord.conf