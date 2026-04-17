from apps.users.models import User, Permission, RolePermission, Role


permissions = [
    {
        'name': '用户管理',
        'level': 1,
        'path': 'user',
        'icon': 'Avatar',
        'parent': 0,
        'children': [
            {
                'name': '用户列表',
                'level': 2,
                'path': '/user/list',
                'icon': 'User',
                'parent': 1,
            },
            {
                'name': '角色列表',
                'level': 2,
                'path': '/user/role',
                'icon': 'SwitchFilled',
                'parent': 1,
            },
            {
                'name': '权限列表',
                'level': 2,
                'path': '/user/permission',
                'icon': 'Burger',
                'parent': 1,
            }
        ]
    },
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
            # {
            #     'name': '模块列表',
            #     'level': 2,
            #     'path': '/env/module',
            #     'icon': 'Memo',
            #     'parent': 1,
            # },
            # {
            #     'name': '页面列表',
            #     'level': 2,
            #     'path': '/env/page',
            #     'icon': 'Document',
            #     'parent': 1,
            # },
            # {
            #     'name': '请求头列表',
            #     'level': 2,
            #     'path': '/env/header',
            #     'icon': 'Coordinate',
            #     'parent': 1,
            # },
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
                'path': '/test/step',
                'icon': 'Connection',
                'parent': 1,
            },
            # {
            #     'name': 'Selenium',
            #     'level': 2,
            #     'path': '/common/selenium',
            #     'icon': 'Key',
            #     'parent': 1,
            # },
            # {
            #     'name': 'Appium',
            #     'level': 2,
            #     'path': '/common/appium',
            #     'icon': 'Cellphone',
            #     'parent': 1,
            # },
        ]
    },
    {
        'name': '接口管理',
        'level': 1,
        'path': 'interface',
        'icon': 'Operation',
        'parent': 0,
        'children': [
            {
                'name': '接口列表',
                'level': 2,
                'path': '/interface/api',
                'icon': 'Link',
                'parent': 1,
            },
        ]
    },
    {
        'name': '用例管理',
        'level': 1,
        'path': 'case',
        'icon': 'SetUp',
        'parent': 0,
        'children': [
            {
                'name': '用例标签',
                'level': 2,
                'path': '/test/tag',
                'icon': 'CollectionTag',
                'parent': 1,
            },
            {
                'name': '功能用例',
                'level': 2,
                'path': '/test/func_case',
                'icon': 'Briefcase',
                'parent': 1,
            },
            {
                'name': '脚本用例',
                'level': 2,
                'path': '/test/case',
                'icon': 'Coin',
                'parent': 1,
            },
            # {
            #     'name': '造数平台',
            #     'level': 2,
            #     'path': '/test/factory',
            #     'icon': 'Printer',
            #     'parent': 1
            # },
            # {
            #     'name': '性能用例',
            #     'level': 2,
            #     'path': '/test/performance',
            #     'icon': 'MostlyCloudy',
            #     'parent': 1
            # },
        ]
    },
    {
        'name': '测试计划',
        'level': 1,
        'path': 'suite',
        'icon': 'Film',
        'parent': 0,
        'children': [
            {
                'name': '计划列表',
                'level': 2,
                'path': '/suite/list',
                'icon': 'Orange',
                'parent': 1,
            },
            {
                'name': '定时任务',
                'level': 2,
                'path': '/suite/task',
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


def create_role(permissions_ids):
    if not Role.objects.exists():
        role_obj = Role.objects.create(name='超级管理员')
        for permission_id in permissions_ids:
            RolePermission.objects.create(role_id=role_obj.id, permission_id=permission_id, has_permission=True,
                                          has_read_permission=True, has_delete_permission=True, has_add_permission=True,
                                          has_edit_permission=True)
        return role_obj


def create_super_user():
    if not User.objects.exists():
        permissions_ids = create_permissions()
        role_obj = create_role(permissions_ids)
        user_obj = User.objects.create_superuser(role_id=role_obj.id, username='admin', password='admin',
                                                 email='admin@qq.com')
        Permission.objects.update(create_by=user_obj.id, update_by=user_obj.id)
        Role.objects.update(create_by=user_obj.id, update_by=user_obj.id)
        User.objects.update(create_by=user_obj.id, update_by=user_obj.id)
