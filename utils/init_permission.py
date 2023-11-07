from requests import Session
import json
url = 'http://127.0.0.1:9999/user/permission/'
menu_data = [
    {
        'name': '用户管理',
        'level': 1,
        'path': 'user',
        'icon': 'Avatar',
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
        'children': [
            {
                'name': '环境列表',
                'level': 2,
                'path': '/env/env',
                'icon': 'Share',
                'parent': 1,
            },
            {
                'name': '服务列表',
                'level': 2,
                'path': '/env/service',
                'icon': 'Promotion',
                'parent': 1,
            },
            {
                'name': '平台列表',
                'level': 2,
                'path': '/env/plant',
                'icon': 'CollectionTag',
                'parent': 1,
            },
            {
                'name': '模块列表',
                'level': 2,
                'path': '/env/module',
                'icon': 'Coin',
                'parent': 1,
            },
            {
                'name': '页面列表',
                'level': 2,
                'path': '/env/page',
                'icon': 'Money',
                'parent': 1,
            },
            {
                'name': '请求头列表',
                'level': 2,
                'path': '/env/header',
                'icon': 'Place',
                'parent': 1,
            },
            {
                'name': '数据库列表',
                'level': 2,
                'path': '/env/db',
                'icon': 'Loading',
                'parent': 1,
            },
        ]

    },
    {
        'name': '接口管理',
        'level': 1,
        'path': 'interface',
        'icon': 'Operation',
        'children': [
            {
                'name': '接口列表',
                'level': 2,
                'path': '/interface/api',
                'icon': 'SetUp',
                'parent': 1,
            },
        ]
    },
    {
        'name': '元素管理',
        'level': 1,
        'path': 'loc',
        'icon': 'Reading',
        'children': []
    },
    {
        'name': '用例管理',
        'level': 1,
        'path': 'case',
        'icon': 'SetUp',
        'children': []
    },
    {
        'name': '套件管理',
        'level': 1,
        'path': 'suite',
        'icon': 'Film',
        'children': []
    },
    {
        'name': 'Bug管理',
        'level': 1,
        'path': 'bug',
        'icon': 'TrendCharts',
        'children': []
    },
    {
        'name': '报告管理',
        'level': 1,
        'path': 'report',
        'icon': 'Histogram',
        'children': []
    },

]


http_request = Session()
for data in menu_data:
    response = http_request.post(url=url, json=data)
    permission_obj = response.json()
    parent_id = permission_obj['result']['id']
    for child_data in data['children']:
        child_data['parent'] = parent_id
        response = http_request.post(url=url, json=child_data)


