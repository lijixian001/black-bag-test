from apps.users.models import User, Permission, RolePermission, Role


permissions = [
    {
        'name': '环境管理',
        'level': 1,
        'path': 'env',
        'icon': 'HelpFilled',
        'parent': 0,
        'children': [
            {
                'name': '环境配置',
                'level': 2,
                'path': '/env/env',
                'icon': 'Share',
                'parent': 1,
            },
            {
                'name': '服务配置',
                'level': 2,
                'path': '/env/service',
                'icon': 'SwitchFilled',
                'parent': 1,
            },
            {
                'name': '产品配置',
                'level': 2,
                'path': '/env/plant',
                'icon': 'Box',
                'parent': 1,
            },
            {
                'name': '数据库配置',
                'level': 2,
                'path': '/env/db',
                'icon': 'Setting',
                'parent': 1,
            },
        ]

    },
    {
        'name': '公共资源',
        'level': 1,
        'path': 'common',
        'icon': 'Reading',
        'parent': 0,
        'children': [
            {
                'name': '文件管理',
                'level': 2,
                'path': '/common/file',
                'icon': 'Files',
                'parent': 1,
            },
            {
                'name': '元素配置',
                'level': 2,
                'path': '/common/element',
                'icon': 'Grape',
                'parent': 1,
            },
            {
                'name': '常量配置',
                'level': 2,
                'path': '/common/enum',
                'icon': 'TakeawayBox',
                'parent': 1,
            },
            {
                'name': '用户函数',
                'level': 2,
                'path': '/common/python',
                'icon': 'EditPen',
                'parent': 1,
            },
            {
                'name': '步骤管理',
                'level': 2,
                'path': '/common/step',
                'icon': 'Connection',
                'parent': 1,
            },
        ]
    },
    {
        'name': '测试资产',
        'level': 1,
        'path': 'case',
        'icon': 'SetUp',
        'parent': 0,
        'children': [
            {
                'name': '标签管理',
                'level': 2,
                'path': '/resource/tag',
                'icon': 'CollectionTag',
                'parent': 1,
            },
            {
                'name': '接口管理',
                'level': 2,
                'path': '/resource/api',
                'icon': 'Link',
                'parent': 1,
            },
            {
                'name': '功能用例',
                'level': 2,
                'path': '/resource/funcCase',
                'icon': 'Briefcase',
                'parent': 1,
            },
            {
                'name': '脚本用例',
                'level': 2,
                'path': '/resource/scriptCase',
                'icon': 'Coin',
                'parent': 1,
            },
        ]
    },
    {
        'name': '执行中心',
        'level': 1,
        'path': 'suite',
        'icon': 'Film',
        'parent': 0,
        'children': [
             {
                'name': '测试计划',
                'level': 2,
                'path': '/exec/plan',
                'icon': 'Orange',
                'parent': 1,
            },
            {
                'name': '套件管理',
                'level': 2,
                'path': '/exec/suite',
                'icon': 'Orange',
                'parent': 1,
            },
            {
                'name': '定时任务',
                'level': 2,
                'path': '/exec/task',
                'icon': 'AlarmClock',
                'parent': 1,
            },
        ]
    },
    {
        'name': '报告管理',
        'level': 1,
        'path': 'report',
        'icon': 'Histogram',
        'parent': 0,
        'children': [
            {
                'name': '日志列表',
                'level': 2,
                'path': '/report/log',
                'icon': 'VideoCameraFilled',
                'parent': 1
            },
            {
                'name': '功能报告',
                'level': 2,
                'path': '/report/list',
                'icon': 'PieChart',
                'parent': 1
             },
            {
                'name': '性能报告',
                'level': 2,
                'path': '/report/locust',
                'icon': 'TrendCharts',
                'parent': 1
             },
        ]
    },
]


def create_permissions():
    if not Permission.objects.exists():
        permission_ids = []
        for permission_data in permissions:
            children = permission_data.pop('children')
            permission_obj = Permission.objects.create(**permission_data)
            permission_ids.append(permission_obj.id)
            for children_permission_data in children:
                children_permission_data['parent'] = permission_obj.id
                permission_children_obj = Permission.objects.create(**children_permission_data)
                permission_ids.append(permission_children_obj.id)
        return permission_ids


def update_permissions():
    Permission.objects.all().delete()
    permission_ids = []
    for permission_data in permissions:
        children = permission_data.pop('children')
        permission_obj = Permission.objects.create(**permission_data)
        permission_ids.append(permission_obj.id)
        for children_permission_data in children:
            children_permission_data['parent'] = permission_obj.id
            permission_children_obj = Permission.objects.create(**children_permission_data)
            permission_ids.append(permission_children_obj.id)
    return permission_ids


if __name__ == '__main__':
    import django
    import os
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'black_bag.settings_dev')
    django.setup()
    
    print('正在更新权限菜单...')
    update_permissions()
    print('权限菜单更新完成！')
    
    if not User.objects.filter(username='admin').exists():
        user = User.objects.create_superuser('admin', 'admin@example.com', '123456')
        role = Role.objects.create(name='admin', desc='管理员')
        permission_ids = Permission.objects.values_list('id', flat=True)
        role_permission_list = []
        for permission_id in permission_ids:
            role_permission_list.append(RolePermission(role_id=role.id, permission_id=permission_id))
        RolePermission.objects.bulk_create(role_permission_list)
        user.roles.add(role)
        print('超级用户创建成功！用户名: admin, 密码: 123456')
