import jsonpath
from functools import partial
from requests.sessions import Session
from apps.interfaces.models import Api
from apps.envs.models import Env, Headers, EnvService
from core.common import (
    formatter_log,
    extract_by_jsonpath,
    replace_params_class_data,
    json_to_dict,
    list_to_dict,
)
from core.check import loop_assert_by_check_list


class ApiModel:

    def __init__(self, host, url, method, headers,
                 api_data: str, case_data: str,
                 api_json: str, case_json: str,
                 api_params, case_params,
                 extract, check,
                 params_class: object,
                 case_logs_obj):

        api_data = json_to_dict(api_data)
        case_data = json_to_dict(case_data)
        api_data.update(case_data)

        api_json = json_to_dict(api_json)
        case_json = json_to_dict(case_json)
        api_json.update(case_json)

        replace_request_data = partial(replace_params_class_data, params_class, case_logs_obj)

        self.host = host
        self.url = replace_request_data(url)
        self.method = method
        self.headers = replace_request_data(list_to_dict(headers))
        self.data = replace_request_data(api_data)
        self.json = replace_request_data(api_json)
        self.params = replace_request_data(list_to_dict(api_params).update(list_to_dict(case_params)))
        self.extract = list_to_dict(extract)
        self.check = check


def get_api_data(api_id, env_id, one_step_data, params_class, case_logs_obj):
    api = Api.objects.all().get(id=api_id)
    headers = Headers.objects.all().get(id=api.headers_id)
    env_service = EnvService.objects.all().get(env=env_id, service=api.service)

    return ApiModel(host=env_service.host, url=api.url, method=api.method,
                    api_json=api.json, case_json=one_step_data.get('body'),
                    api_data=api.data, case_data=one_step_data.get('body'),
                    api_params=api.params, case_params=one_step_data.get('params'),
                    headers=headers.value, extract=api.extract, check=api.check,
                    params_class=params_class, case_logs_obj=case_logs_obj)


def run_step_api(step_key, env_id, one_step_data, params_class, case_logs_obj):
    api_model: ApiModel = get_api_data(step_key, env_id, one_step_data, params_class, case_logs_obj)

    session_manager = dict()

    # 根据接口的域名判断需要几个Session
    if api_model.host not in session_manager:
        session_manager[api_model.host] = Session()

    api_response = session_manager[api_model.host].request(method=api_model.method,
                                                           url=api_model.host + api_model.url,
                                                           data=api_model.data,
                                                           json=api_model.json,
                                                           params=api_model.params,
                                                           headers=api_model.headers)
    # 推送接口的请求数据日志
    push_api_logs(case_logs_obj, api_model, api_response.status_code, api_response.json())

    # 提取接口的响应参数
    extract_response_set_params(api_response.json(), api_model.extract, params_class, case_logs_obj)

    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(replace_params_class_data(params_class, case_logs_obj, api_model.check), case_logs_obj)


def extract_response_set_params(json_data, extract_dict_data: dict, params_class, case_logs_obj):
    """
    根据json响应体提取值并设置变量
    """
    for var_name, json_path in extract_dict_data.items():
        result, extract_data = extract_by_jsonpath(json_data, json_path)
        if result:
            setattr(params_class, var_name, extract_data)
            case_logs_obj.logs.append(formatter_log('success', f'【表达式：{json_path} 提取的值为：{extract_data}】'))
        else:
            case_logs_obj.logs.append(formatter_log('warning', '【{}】'.format(extract_data)))


def push_api_logs(case_logs_obj, api_mode: ApiModel, status, response_body):
    case_logs_obj.logs.append(formatter_log('success', f'【接口请求网址: {api_mode.host + api_mode.url}】'))
    case_logs_obj.logs.append(formatter_log('success', f'【接口请求方法: {api_mode.method}】'))
    case_logs_obj.logs.append(formatter_log('success', f'【接口请求头: {api_mode.headers}】'))
    case_logs_obj.logs.append(formatter_log('success', f'【接口请求参数: {api_mode.params}】'))
    case_logs_obj.logs.append(formatter_log('success', f'【接口请求体: {api_mode.json if api_mode.json else api_mode.data}】'))
    case_logs_obj.logs.append(formatter_log('success', f'【接口响应状态码: {status}】'))
    case_logs_obj.logs.append(formatter_log('success', f'【接口响应体: {response_body}】'))




