import json
from functools import partial
import requests.exceptions
from requests import Response, PreparedRequest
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
from core.step_model import StepModel, CaseParams, StepResponse
from core.system_function.faker import faker_function_map


class ApiModel:

    def __init__(self, host, url, method, step, case_params, case_logs_obj):
        replace_request_data = partial(replace_params_class_data, case_params, case_logs_obj)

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


def get_api_data(env_id, step, case_params, case_logs_obj):
    env_service = EnvService.objects.all().get(env=env_id, service=step['api_service'])

    return ApiModel(host=env_service.host, url=step['api_uri'], method=step['api_method'], step=step,
                    case_params=case_params, case_logs_obj=case_logs_obj)


def run_step_request(manager_obj, env_id, step, case_params, case_logs_obj):

    api_request: ApiModel = get_api_data(env_id, step, case_params, case_logs_obj)

    # 根据接口的域名判断需要几个Session
    manager_obj.add_session_manager(api_request.host)
    api_response = manager_obj.session_manager[api_request.host].request(method=api_request.method,
                                                                         url=api_request.host + api_request.url,
                                                                         data=api_request.data,
                                                                         json=api_request.json,
                                                                         params=api_request.params,
                                                                         headers=api_request.headers,
                                                                         verify=False)
    push_api_request_logs(case_logs_obj, api_response, api_request)

    # 提取接口的响应参数
    extract_response_set_params(api_request, api_response, case_params, case_logs_obj)

    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(api_request.check, case_params, case_logs_obj)


def extract_response_set_params(api_request: ApiModel, api_response: Response, case_params: CaseParams, case_logs_obj):
    """
    根据json响应体提取值并设置变量
    """
    try:
        response_body = api_response.json()
    except requests.exceptions.JSONDecodeError:
        response_body = api_response.text
    step_response = StepResponse(apiUrl=api_response.url, apiMethod=api_request.method,
                                 apiRequestHeaders=dict(api_response.request.headers),
                                 apiRequestParams=api_request.params,
                                 apiRequestBody=api_request.json if api_request.json else api_request.data,
                                 apiStatusCode=api_response.status_code,
                                 apiResponseHeaders=dict(api_response.headers),
                                 apiResponseCookies=dict(api_response.cookies),
                                 apiResponseBody=response_body)

    case_params.stepResponse.append(step_response)


def push_api_request_logs(case_logs_obj, api_response: Response, api_request: ApiModel):
    request_headers = json.dumps(dict(api_response.request.headers), indent=4, ensure_ascii=False)
    response_headers = json.dumps(dict(api_response.headers), indent=4, ensure_ascii=False)
    response_cookies = json.dumps(dict(api_response.cookies), indent=4, ensure_ascii=False)
    request_params = json.dumps(api_request.params, indent=4, ensure_ascii=False)
    status_code = f'{api_response.status_code}'
    request_body = json.dumps(api_request.json if api_request.json else api_request.data, indent=4, ensure_ascii=False)
    try:
        response_body = api_response.json()
        response_body = json.dumps(response_body, indent=4, ensure_ascii=False)
    except requests.exceptions.JSONDecodeError:
        response_body = api_response.text

    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Request Url'), 'value': api_response.url})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Request Method'), 'value': api_request.method})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Request Headers'), 'value': request_headers})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Request Params'), 'value': request_params})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Request Body'), 'value': request_body})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Response Status Code'), 'value': status_code})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Response Headers'), 'value': response_headers})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Response Cookies'), 'value': response_cookies})
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', 'Response Body'), 'value': response_body})







