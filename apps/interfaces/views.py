import uuid
import json
import jsonpath
import requests
import copy
import time
from datetime import datetime
from celery import shared_task
from urllib.parse import urlparse
from requests.sessions import Session
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request

from core.common import api_list_to_dict
from core.com.check import loop_assert_by_check_list, CHECK_FUNC_MAP
from utils.base_view import BaseModelViewSet
from utils.base import BasePageNumberPagination

from apps.interfaces.models import Api, ApiMock
from apps.envs.models import ServiceModule, Service, EnvService, Headers
from apps.users.models import User
from apps.interfaces.serializers import ApiSerializers, ApiMockSerializers
from rest_framework.permissions import IsAuthenticated
from apps.interfaces.filters import ApiFilter, ApiMockFilter


class UserRequest:

    def __init__(self, headers, query_params, body, params):
        self.headers = headers
        self.query_params = query_params
        self.body = body
        self.params = params


class ApiViewSet(BaseModelViewSet):
    serializer_class = ApiSerializers
    queryset = Api.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = ApiFilter


class ApiMockViewSet(BaseModelViewSet):
    serializer_class = ApiMockSerializers
    queryset = ApiMock.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = ApiMockFilter


@api_view(['POST'])
def json_obj_to_list(request: Request):
    """
    处置json导出过程中，json类型转化成数组
    """
    json_data = request.data.get('json_data')
    json_data = json.loads(json_data)
    base_json_params = request.data.get('json_params')
    table_data = []
    _json_to_dict(table_data, json_data, base_json_params, 0)
    return Response(data=table_data, status=200)


def _json_to_dict(table_data, json_data, base_json_params, level):
    if type(json_data) is dict:
        for key, value in json_data.items():
            base_json_params = copy.copy(base_json_params)
            base_json_params['id'] = uuid.uuid4()
            base_json_params['name'] = key
            base_json_params['level'] = level
            if type(value) is dict:
                base_json_params['children'] = []
                base_json_params['type'] = 'Dict'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is list:
                base_json_params['children'] = []
                base_json_params['type'] = 'List'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is str:
                base_json_params['type'] = 'Str'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is int:
                base_json_params['type'] = 'Int'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is float:
                base_json_params['type'] = 'Float'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is bool:
                base_json_params['type'] = 'Bool'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            else:
                base_json_params['type'] = 'type error'
                base_json_params['value'] = value
                table_data.append(base_json_params)
    else:
        for index, value in enumerate(json_data):
            base_json_params = copy.copy(base_json_params)
            base_json_params['id'] = uuid.uuid4()
            base_json_params['name'] = index
            base_json_params['level'] = level
            if type(value) is dict:
                base_json_params['children'] = []
                base_json_params['type'] = 'Dict'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is list:
                base_json_params['children'] = []
                base_json_params['type'] = 'List'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is str:
                base_json_params['type'] = 'Str'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is int:
                base_json_params['type'] = 'Int'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is float:
                base_json_params['type'] = 'Float'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is bool:
                base_json_params['type'] = 'Bool'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            else:
                base_json_params['type'] = 'type error'
                base_json_params['value'] = value
                table_data.append(base_json_params)


class ImportApiType:
    OpenApiJson = 'open-api-json'


def _deal_type(string_type: str):
    # ['string', 'boolean', 'array', 'object', 'number', 'null']
    if string_type is None:
        return 'object'
    if "INT" in string_type.upper():
        return 'number'
    else:
        return string_type


@shared_task
def create_api_by_open_api_json(export_obj: dict, uri: str, service: int, user_id: int, paths='paths',
                                components='components', properties='properties'):
    export_obj = json.loads(export_obj)
    paths_map: dict = export_obj[paths]
    many = True if len(paths_map.keys()) > 1 else False
    service_obj = Service.objects.get(id=service, is_delete=False)
    user_obj = User.objects.get(id=user_id, is_delete=False)

    # 处理接口基础参数
    for path_key, path_value in paths_map.items():
        for method_key, method_value in path_value.items():
            module_name = method_value.get('tags')[0]
            module_obj = ServiceModule.objects.filter(name=module_name, is_delete=False, service=service_obj)
            if module_obj.exists():
                module_obj = module_obj[0]
            else:
                module_obj = ServiceModule.objects.create(name=module_name, project=service_obj.project,
                                                          service=service_obj, parent=None, create_by=user_obj,
                                                          update_by=user_obj)
            api_model_map: dict = dict(module=module_obj, service=service_obj, headers=[], params=[], json=[],
                                       response=[], data=[], create_by=user_obj, update_by=user_obj)
            api_model_map['url'] = uri + path_key
            api_model_map['method'] = method_key.upper()
            api_model_map['name'] = method_value.get('summary', '')
            responses = method_value.get('responses', {})
            request_body = method_value.get('requestBody', {})
            parameters = method_value.get('parameters', [])

            # 处理接口查询参数
            for params_obj in parameters:

                params_map = dict(id=str(uuid.uuid4()), is_required=params_obj.get('required', ''),
                                  name=params_obj.get('name', ''), explain='',
                                  type='string', value='', parentId='')
                api_model_map['params'].append(params_map)

            # 处理接口请求体参数
            if request_body:
                content = request_body.get('content')
                if content.get('application/json'):
                    body_params = content.get('application/json').get('schema').get('$ref')
                    request_body_type = 'json'
                elif content.get('multipart/form-data'):
                    body_params = content.get('multipart/form-data').get('schema').get('$ref')
                    request_body_type = 'data'
                    api_model_map['body_type'] = Api.BodyType.Data
                else:
                    raise ValueError('需要更新代码')
                try:
                    deal_body_data(export_obj, api_model_map, body_params, many=many, body_type=request_body_type)
                except RecursionError:
                    pass

            # 处理响应体参数
            if responses:
                for response_status_code, response_value in responses.items():
                    responses_params = jsonpath.jsonpath(response_value, "$..$ref")
                    body_type = 'response'
                    api_model_map[body_type].append({'response_data': [], 'response_status': response_status_code})
                    if responses_params:
                        responses_params = responses_params[0]
                    else:
                        continue
                    try:
                        deal_body_data(export_obj, api_model_map, responses_params, body_type=body_type, many=many)
                    except RecursionError:
                        pass

            api_query = Api.objects.filter(service=service_obj, method=api_model_map['method'],
                                           url=api_model_map['url'], is_delete=False)
            if api_query:
                api_query.update(**api_model_map, update_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f"))
            else:
                Api.objects.create(**api_model_map)


def deal_body_data(export_obj, api_model_map, body_params, parent_id=None, components='components',
                   properties='properties', body_type='json', many=False, schemas='schemas'):
    if body_params:
        body_param_name = body_params.split('/')[-1]
        body_obj = export_obj[components][schemas][body_param_name] if many else export_obj[components][body_param_name]
        parent_type = body_obj.get('type')
        if body_obj.get('properties'):
            for body_name, body_map in body_obj[properties].items():
                unique_id = str(uuid.uuid4())
                params_type = 'string' if body_type == 'data' else _deal_type(body_map.get('type'))
                if body_type == 'json' or body_type == 'data':
                    value = body_map.get('example', '')
                    is_required = True if body_name in body_obj.get('required', '') else False
                    explain = body_map.get('description', '')
                    request_body_map = dict(id=unique_id, is_required=is_required, name=body_name, value=value,
                                            parentId=parent_id, explain=explain, type=params_type)
                    api_model_map[body_type].append(request_body_map)
                    body = api_model_map[body_type]
                elif body_type == 'response':
                    request_body_map = dict(id=unique_id, is_required=True, check_type=False, check_method='no_check',
                                            name=body_name, value='', parentId=parent_id,
                                            explain=body_map.get('description'),
                                            type=params_type)
                    api_model_map[body_type][-1]['response_data'].append(request_body_map)
                    body = api_model_map[body_type][-1]['response_data']

                if body_map.get('items'):
                    body_params = body_map.get('items').get('$ref')
                    children_body_param_name = body_params.split('/')[-1] if body_params else None
                    child_type = body_map.get('items').get('type', 'object')
                    if parent_type == 'array' or params_type == 'array':
                        uuid_str = str(uuid.uuid4())
                        body.append(dict(id=uuid_str, is_required=True, name='0', value='', parentId=unique_id, explain='',
                                         type=_deal_type(child_type), check_method='no_check', check_type=False))
                        if children_body_param_name != body_param_name:
                            deal_body_data(export_obj, api_model_map, body_params, parent_id=uuid_str, many=many,
                                           body_type=body_type)
                    else:
                        if children_body_param_name != body_param_name:
                            deal_body_data(export_obj, api_model_map, body_params, parent_id=unique_id, many=many,
                                           body_type=body_type)

                if body_map.get('$ref'):
                    body_params = body_map.get('$ref')
                    children_body_param_name = body_params.split('/')[-1] if body_params else None
                    if parent_type == 'array' or params_type == 'array':
                        uuid_str = str(uuid.uuid4())
                        request_body_map = dict(id=uuid_str, is_required=True, check_type=False, check_method='no_check',
                                                name='0', value='', parentId=unique_id, explain='', type='object')
                        body.append(request_body_map)
                        if children_body_param_name != body_param_name:
                            deal_body_data(export_obj, api_model_map, body_params, parent_id=uuid_str, many=many,
                                           body_type=body_type)
                    else:
                        if children_body_param_name != body_param_name:
                            deal_body_data(export_obj, api_model_map, body_params, parent_id=unique_id, many=many,
                                           body_type=body_type)


@api_view(['POST'])
def import_api(request: Request):
    """
    处置json导出过程中，json类型转化成数组
    """
    export_obj = request.data.get('value')
    export_type = request.data.get('exportType')
    uri = request.data.get('uri')
    service = request.data.get('service')
    # module = request.data.get('module')
    user_id = request.user.id
    if export_type == ImportApiType.OpenApiJson:
        create_api_by_open_api_json(export_obj, uri, service, user_id, 'paths')
    return Response(data='成功', status=200)


@api_view(['POST'])
def api_run(request: Request):
    # 对应接口文档中的接口调试
    if request.data.get('host'):
        host = request.data.get('host')
        headers = request.data.get('headers')
        body_type = request.data.get('body_type')
        params = request.data.get('params')
        json_body = request.data.get('json_tree')
        data_body = request.data.get('data')
        api_json_type = request.data.get('api_json_type')
        uri = request.data.get('url')
        method = request.data.get('method')
        response = run_api_request(host, headers, params, json_body, data_body, uri, method, api_json_type,
                                   body_type, False)
    # 对应单个步骤中的接口调试
    else:
        host = request.data.get('api_host')
        headers = request.data.get('api_headers')
        body_type = request.data.get('body_type')
        params = request.data.get('api_params')
        json_body = request.data.get('api_json_tree')
        data_body = request.data.get('api_data')
        api_json_type = request.data.get('api_json_type')
        uri = request.data.get('api_uri')
        plant_id = request.data.get('plant')
        env_id = request.data.get('env_id')
        method = request.data.get('api_method')
        env_headers_query = Headers.objects.filter(plant=plant_id, is_delete=False, is_all_run=False, env=env_id,
                                                   create_by=request.user.id)
        env_header  = env_headers_query[0].value if env_headers_query else False
        response = run_api_request(host, headers, params, json_body, data_body, uri, method, api_json_type,
                                   body_type, env_header)
    # if isinstance(response, dict):
    #     response = json.dumps(response, indent=4, ensure_ascii=False)
    return Response(data=response, status=200)


@api_view(['POST'])
def mock_api_run(request: Request):
    user_request = UserRequest(headers={}, query_params={}, body={}, params={})
    user_request.headers = api_list_to_dict(request.data.get('headers'), {})
    user_request.params = api_list_to_dict(request.data.get('params'), {})
    if request.data.get('body_type') == ApiMock.BodyType.Json:
        json_body = api_list_to_dict(request.data.get('json_tree'), {} if request.data.get('api_json_type') == 'object' else [])
        user_request.body = json_body
    else:
        data_body = api_list_to_dict(request.data.get('data'), {})
        user_request.body = data_body

    data, status_code = _api_mock_view(user_request, '/'.join(urlparse(request.data.get('url')).path.split('/')[2:]))
    # if isinstance(data, dict):
    #     data = json.dumps(data, indent=4, ensure_ascii=False)
    return Response(data=data, status=status_code)


def run_api_request(host, headers, params, json_body, data_body, uri, method, api_json_type, body_type, env_header):

    _api_response = {'request_body': None, 'request_header': None, 'response_body': None, 'response_header': None,
                    'response_status': None, 'request_url': None}
    # 处理请求头和查询参数
    headers = api_list_to_dict(headers, {})
    params = api_list_to_dict(params, {})

    if env_header:
        env_header = api_list_to_dict(env_header, {})
        env_header.update(headers)
    else:
        env_header = headers

    if body_type == ApiMock.BodyType.Json:
        # 处理请求体
        json_body = api_list_to_dict(json_body, {} if api_json_type == 'object' else [])
        body = json_body
        api_response = Session().request(method=method, url=host + uri, json=json_body, headers=env_header,
                                         params=params, verify=False)
    else:
        data_body = api_list_to_dict(data_body, {})
        body = data_body
        api_response = Session().request(method=method, url=host + uri, data=data_body, headers=env_header,
                                         params=params, verify=False)

    _api_response['response_status'] = str(api_response.status_code)
    _api_response['request_body'] = body
    _api_response['request_header'] = api_response.request.headers
    _api_response['request_url'] = api_response.request.url
    _api_response['response_header'] = api_response.headers
    try:
        _api_response['response_body'] = api_response.json()
    except requests.exceptions.JSONDecodeError:
        _api_response['response_body'] = api_response.text

    return _api_response


def _api_mock_view(request, sub_path):
    # 获取mock请求的api的接口ID
    api_id = sub_path.strip('/').split('/')[0]
    api_mock_queryset = ApiMock.objects.filter(is_delete=False, api=api_id, is_enable=True)
    if not api_mock_queryset.exists():
        return '该接口没有创建Mock规则或者没有启用', 200

    match_mock_obj = None
    for api_mock_obj in api_mock_queryset:
        if not check_headers_condition(request.headers, api_mock_obj.headers):
            continue
        if not check_body_condition(request, api_mock_obj):
            continue
        if not check_params_condition(request.query_params, api_mock_obj.params):
            continue
        match_mock_obj = api_mock_obj
        break

    if match_mock_obj is None:
        return '该接口请求没有满足Mock触发条件', 200
    # 设置响应延长时间
    time.sleep(match_mock_obj.timeout / 1000)
    data_type = {} if match_mock_obj.api_response_type == 'object' else []
    response_header =  api_list_to_dict(match_mock_obj.response_headers, {})
    mock_response = {'request_body': request.body, 'request_header': request.headers, 'response_body': {},
                     'response_header': response_header,
                     'response_status': str(match_mock_obj.status_code),
                     'request_params': request.params}
    if match_mock_obj.response_type == ApiMock.ResBodyType.Json:
        mock_response['response_body'] = api_list_to_dict(match_mock_obj.response_tree, data_type)
        return mock_response, match_mock_obj.status_code
    else:
        api_obj = Api.objects.get(is_delete=False, id=api_id)
        for obj in api_obj.response_tree:
            if int(obj['response_status']) == match_mock_obj.status_code:
                mock_response['response_body'] = api_list_to_dict(obj['response_data'], data_type)
                return mock_response, match_mock_obj.status_code

        return '该接口文档响应体没有对应的响应状态码', match_mock_obj.status_code


@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'HEAD', 'OPTIONS'])
def api_mock_view(request: Request, sub_path=None):
    # 获取mock请求的api的接口ID
    api_id = sub_path.strip('/').split('/')[0]
    api_mock_queryset = ApiMock.objects.filter(is_delete=False, api=api_id, is_enable=True)
    if not api_mock_queryset.exists():
        return Response(data='该接口没有创建Mock规则或者没有启用', status=200)

    match_mock_obj = None
    for api_mock_obj in api_mock_queryset:
        if not check_headers_condition(request.headers, api_mock_obj.headers):
            continue
        if not check_body_condition(request, api_mock_obj):
            continue
        if not check_params_condition(request.query_params, api_mock_obj.params):
            continue
        match_mock_obj = api_mock_obj
        break

    if match_mock_obj is None:
        return Response(data='该接口请求没有满足Mock触发条件', status=200)
    # 设置响应延长时间
    time.sleep(match_mock_obj.timeout / 1000)
    data_type = {} if match_mock_obj.api_response_type == 'object' else []
    if match_mock_obj.response_type == ApiMock.ResBodyType.Json:
        data = api_list_to_dict(match_mock_obj.response_tree, data_type)
        headers = api_list_to_dict(match_mock_obj.response_headers, {})
        return Response(data=data, status=match_mock_obj.status_code, headers=headers)
    else:
        api_obj = Api.objects.get(is_delete=False, id=api_id)
        for obj in api_obj.response_tree:
            if int(obj['response_status']) == match_mock_obj.status_code:
                data = api_list_to_dict(obj['response_data'], data_type)
                return Response(data=data, status=match_mock_obj.status_code)
        return Response(data='该接口文档响应体没有对应的响应状态码', status=200)


def check_headers_condition(act_headers, exp_headers, result=True):
    """
    检查请求头的参数是否满足Mock条件
    """
    for check_obj in exp_headers:
        check_str = check_obj['check_method']
        check_func = CHECK_FUNC_MAP[check_str]
        check_exp_value = check_obj['value']
        check_act_value = act_headers.get(check_obj['name'])
        check_result = check_func(check_exp_value, check_act_value, raise_assert_error=False)
        result = result and check_result
        if not result:
            break
    return result


def check_body_condition(request, api_mock_obj, content_type='application/json'):
    """
    检查请求体的参数是否满足Mock条件
    """
    if api_mock_obj.body_type == ApiMock.BodyType.Json:
        if isinstance(request, UserRequest):
            data = request.body
        else:
            data = request.data if content_type in request.content_type else {}
        json_data = {} if api_mock_obj.api_json_type == 'object' else []
        _, check_list = get_json_check_condition(api_mock_obj.json_tree, json_data, [])
        return check_json_condition(check_list, data)
    else:
        if isinstance(request, UserRequest):
            data = request.body
        else:
            data = {} if content_type in request.content_type else request.data
        return check_data_condition(data, api_mock_obj.data)


def check_data_condition(act_data, exp_data, result=True):
    """
    检查Form-data参数是否满足Mock条件
    """

    for check_obj in exp_data:
        check_str = check_obj['check_method']
        check_func = CHECK_FUNC_MAP[check_str]
        check_exp_value = check_obj['value']
        check_act_value = act_data.get(check_obj['name'])
        check_result = check_func(check_exp_value, check_act_value, raise_assert_error=False)
        result = result and check_result
        if not result:
            break
    return result


def check_params_condition(act_params, exp_params, result=True):
    """
    检查查询参数是否满足Mock条件
    """

    for check_obj in exp_params:
        check_str = check_obj['check_method']
        check_func = CHECK_FUNC_MAP[check_str]
        check_exp_value = check_obj['value']
        check_act_value = act_params.get(check_obj['name'])
        check_result = check_func(check_exp_value, check_act_value, raise_assert_error=False)
        result = result and check_result
        if not result:
            break
    return result


def get_json_check_condition(list_obj: list, json_data, check_list, json_path='$'):
    """
    检查json参数是否满足Mock条件
    """
    for obj in list_obj:
        name, value, obj_type, children = obj['name'], str(obj['value']), obj['type'], obj.get('children', [])
        is_required, check_method = obj['is_required'], obj['check_method']
        check_list.append({'json_path': json_path + f'.{name}', 'check_method': check_method,
                           'is_required': is_required, 'exp_value': value})
        if obj_type == 'object':
            if isinstance(json_data, dict):
                json_data[name] = dict()
                get_json_check_condition(children, json_data[name],  check_list, json_path + f'.{name}')
            else:
                json_data.append(dict())
                get_json_check_condition(children, json_data[-1],  check_list, json_path + f'.{name}')
            continue
        elif obj_type == 'array':
            if isinstance(json_data, dict):
                json_data[name] = list()
                get_json_check_condition(children, json_data[name], check_list,  json_path + f'.{name}')
            else:
                json_data.append(list())
                get_json_check_condition(children, json_data[-1],  check_list, json_path + f'.{name}')
            continue
        elif obj_type == 'string':
            value = value
        elif obj_type == 'number':
            try:
                value = int(value)
            except ValueError:
                try:
                    value = float(value)
                except ValueError:
                    value = value
        elif obj_type == 'boolean':
            if value.upper() == "TRUE":
                value = True
            else:
                value = False
        else:
            value = None
        if isinstance(json_data, dict):
            json_data[name] = value
        else:
            json_data.append(value)

    return json_data, check_list


def check_json_condition(check_list, act_body):
    """
    检查json请求参数
    """
    for check_obj in check_list:
        check_method = check_obj['check_method']
        path = check_obj['json_path']
        is_required = check_obj['is_required']
        exp_value = check_obj['exp_value']

        get_data = jsonpath.jsonpath(act_body, path)
        if not get_data:
            if check_method != 'no_check' or is_required:
                return False
        if get_data and check_method != 'no_check':
            result = CHECK_FUNC_MAP[check_method](exp_value, get_data[0], raise_assert_error=False)
            if not result:
                return False
    else:
        return True
