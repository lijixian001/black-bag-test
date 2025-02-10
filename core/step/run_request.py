import json
from functools import partial

import requests.exceptions
from apps.interfaces.models import Api
from apps.envs.models import EnvService
from core.common import (
    formatter_log,
    extract_by_jsonpath,
    replace_params_class_data,
    json_to_dict,
    list_to_dict,
    replace_all_func_value,
)
from core.com.check import loop_assert_by_check_list
from apps.tests.models import CaseRunLog
from core.step_model import StepModel
from core.system_function.faker import faker_function_map


class ApiModel:

    def __init__(self, host, url, method, step, params_class, case_logs_obj):
        replace_request_data = partial(replace_params_class_data, params_class, case_logs_obj)

        self.host = host
        self.url = replace_request_data(url)
        self.method = method
        self.headers = replace_request_data(list_to_dict(step['api_headers'], json_data={}))
        self.headers = replace_all_func_value(case_logs_obj, faker_function_map, self.headers)
        self.params = replace_request_data(list_to_dict(step['api_params'], json_data={}))
        self.params = replace_all_func_value(case_logs_obj, faker_function_map, self.params)
        # self.extract = list_to_dict(step[]'.extract)
        self.check = step['check']
        self.json = replace_request_data(step['api_json'])
        self.json = replace_all_func_value(case_logs_obj, faker_function_map, self.json)
        self.json = list_to_dict(step['api_json_tree'], json_data={} if step['api_json_type'] == 'object' else [])
        import json
        json_file_path = 'data.json'

        # 使用json.dumps()将字典转换成JSON格式的字符串
        # 然后使用文件操作将其写入到指定的文件中
        with open(json_file_path, 'w', encoding='utf-8') as json_file:
            json.dump(self.json, json_file, ensure_ascii=False, indent=4)
        self.data = replace_request_data(step['api_data'])
        self.data = replace_all_func_value(case_logs_obj, faker_function_map, self.data)
        self.data = list_to_dict(step['api_data_tree'], json_data={} if step['api_data_type'] == 'object' else [])


def get_api_data(env_id, step, params_class, case_logs_obj):
    env_service = EnvService.objects.all().get(env=env_id, service=step['api_service'])

    return ApiModel(host=env_service.host, url=step['api_uri'], method=step['api_method'], step=step,
                    params_class=params_class, case_logs_obj=case_logs_obj)


def run_step_request(manager_obj, env_id, step, params_class, case_logs_obj):

    api_model: ApiModel = get_api_data(env_id, step, params_class, case_logs_obj)

    # 根据接口的域名判断需要几个Session
    manager_obj.add_session_manager(api_model.host)
    push_api_request_logs(case_logs_obj, api_model)
    api_response = manager_obj.session_manager[api_model.host].request(method=api_model.method,
                                                                       url=api_model.host + api_model.url,
                                                                       data=api_model.data,
                                                                       json=api_model.json,
                                                                       params=api_model.params,
                                                                       headers=api_model.headers,
                                                                       verify=False
                                                                       )
    # setattr(params_class, 'status_code_' + str(step_index + 1), api_response.status_code)
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口响应状态码'), 'value': f'{api_response.status_code}'})

    try:
        json_data = api_response.json()
        case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口响应体'), 'value': json.dumps(json_data, indent=4, ensure_ascii=False)})
    except requests.exceptions.JSONDecodeError:
        case_logs_obj.result = CaseRunLog.CaseResult.ERROR
        case_logs_obj.logs[-1].append(formatter_log('error', api_response.text))
        return None

    # 提取接口的响应参数
    extract_response_set_params(json_data, api_model.extract, params_class, case_logs_obj)

    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(api_model.check, params_class, case_logs_obj)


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


def push_api_request_logs(case_logs_obj, api_mode: ApiModel):
    headers = json.dumps(api_mode.headers, indent=4, ensure_ascii=False)
    params = json.dumps(api_mode.params, indent=4, ensure_ascii=False)
    body = json.dumps(api_mode.json if api_mode.json else api_mode.data, indent=4, ensure_ascii=False)
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口请求网址'), 'value': api_mode.host + api_mode.url})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口请求方法'), 'value': api_mode.method})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口请求头'), 'value': headers})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口请求参数'), 'value': params})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口请求体'), 'value': body})


def push_api_response_logs(case_logs_obj, status, response_body):
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '接口响应状态码'), 'value': status})




