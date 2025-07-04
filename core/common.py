import json
import traceback

import jsonpath
import time
import re
import importlib
import ast
import inspect
from functools import partial
from core.com.enum_obj import ParamsType, ParamsTypeMap
from apps.scripts.models import PythonScript
from apps.tests.models import CaseRunLog
from apps.envs.models import EnvGlobalParams
from core.step_model import CaseParams
from core.system_function.faker import faker_function_map



def get_module_functions(module_path):
    return dict(inspect.getmembers(importlib.import_module(module_path), inspect.isfunction))


def get_function_params(function_name):
    """
    获取函数名,函数参数类型,函数参数默认值
    """
    a = inspect.signature(function_name).parameters
    params_list = []
    for name, param in a.items():
        if name == 'self':
            continue
        params_info = dict()
        params_info['function_name'] = function_name.__name__
        params_info['params_name'] = name
        params_info['type'] = ParamsTypeMap[param.annotation]
        # 判断参数是否有默认值
        if param.default != param.empty:
            params_info['value'] = str(param.default)
        else:
            params_info['value'] = None
        params_list.append(params_info)
        # # 判断参数是否是可变位置参数
        # if param.kind == inspect.Parameter.VAR_POSITIONAL:
        #     print('可变位置参数')
        # # 判断参数是否是可变关键字参数
        # if param.kind == inspect.Parameter.VAR_KEYWORD:
        #     print('可变关键字参数')
    return params_list


def exec_and_return(python_obj, case, formatter_log, case_params):
    case_log = case.logs[-1]['logs']
    exec(python_obj.package)
    exec(python_obj.script, locals())
    return locals()


def get_env_params_by_env_id(env_id):
    """
    通过项目ID和环境ID获取环境下所有变量
    """
    return EnvGlobalParams.objects.all().filter(env=env_id, is_delete=False)


def loop_for_iterator(item):
    """
    循环执行迭代器中的内容
    """
    while True:
        try:
            next(item)
        except StopIteration:
            break


def extract_by_jsonpath(input_data, json_path, case_logs_obj, is_contains=False):
    extract_data = jsonpath.jsonpath(input_data, json_path)
    if extract_data:
        return True, extract_data[0]

    if is_contains:
        return False, None
    else:
        case_logs_obj.result = CaseRunLog.CaseResult.ERROR
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('ERROR', '变量引用失败'), 'value': f'请检查变量引用->{json_path}'})
        raise ValueError(f'请检查变量引用->{json_path}')


def formatter_log(log_type, log_title):
    local_time = time.strftime('%Y-%m-%d %H:%M:%S')
    return '【{}】【{}】【{}】'.format(local_time, log_type, log_title)


def list_to_dict(list_obj: list, json_data, case_params, case_logs_obj, step_id, data_type, root_data=None):
    """
    将列表嵌套字典转换成dict
    """
    if root_data is None:  # 第一次调用时初始化root_data
        root_data = json_data

    replace_request_data = partial(replace_params_class_data, case_params, case_logs_obj)
    for obj in list_obj:
        name, value, obj_type, children = obj['name'], str(obj['value']), obj['type'], obj.get('children', [])
        if obj_type == 'object':
            if isinstance(json_data, dict):
                json_data[name] = dict()
                list_to_dict(children, json_data[name], case_params, case_logs_obj, step_id, data_type, root_data)
                # 如果字典有对应的函数,进行函数运算
                if value:
                    request_body = json.dumps(json_data[name], indent=4, ensure_ascii=False)
                    case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Request Body'), 'value': request_body})
                    case_params.stepResponse[f'{step_id}'][data_type] = root_data
                    value = replace_request_data(value)
                    json_data[name] = replace_all_func_value(case_logs_obj, faker_function_map, value, case_params)
            else:
                json_data.append(dict())
                list_to_dict(children, json_data[-1], case_params, case_logs_obj, step_id, data_type, root_data)
            continue
        elif obj_type == 'array':
            if isinstance(json_data, dict):
                json_data[name] = list()
                list_to_dict(children, json_data[name], case_params, case_logs_obj, step_id, data_type, root_data)
            else:
                json_data.append(list())
                list_to_dict(children, json_data[-1], case_params, case_logs_obj, step_id, data_type, root_data)
            continue
        elif obj_type == 'string':
            value =  replace_all_func_value(case_logs_obj, faker_function_map, replace_request_data(value), case_params)
        elif obj_type == 'number':
            value = replace_all_func_value(case_logs_obj, faker_function_map, replace_request_data(value), case_params)
            try:
                value = int(value)
            except ValueError:
                try:
                    value = float(value)
                except ValueError:
                    value = value
        elif obj_type == 'boolean':
            value = value
        else:
            value = None
        if isinstance(json_data, dict):
            json_data[name] = value
        else:
            json_data.append(value)
        case_params.stepResponse[f'{step_id}'][data_type] = root_data
    return json_data

def api_list_to_dict(list_obj: list, json_data, case_params, case_logs_obj, step_id, data_type, root_data=None):
    """
    将列表嵌套字典转换成dict
    """
    if root_data is None:  # 第一次调用时初始化root_data
        root_data = json_data

    replace_request_data = partial(replace_params_class_data, case_params, case_logs_obj)
    for obj in list_obj:
        name, value, obj_type, children = obj['name'], str(obj['value']), obj['type'], obj.get('children', [])
        if obj_type == 'object':
            if isinstance(json_data, dict):
                json_data[name] = dict()
                list_to_dict(children, json_data[name], case_params, case_logs_obj, step_id, data_type, root_data)
                # 如果字典有对应的函数,进行函数运算
                if value:
                    request_body = json.dumps(json_data[name], indent=4, ensure_ascii=False)
                    case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Request Body'), 'value': request_body})
                    case_params.stepResponse[f'{step_id}'][data_type] = root_data
                    value = replace_request_data(value)
                    json_data[name] = replace_all_func_value(case_logs_obj, faker_function_map, value, case_params)
            else:
                json_data.append(dict())
                list_to_dict(children, json_data[-1], case_params, case_logs_obj, step_id, data_type, root_data)
            continue
        elif obj_type == 'array':
            if isinstance(json_data, dict):
                json_data[name] = list()
                list_to_dict(children, json_data[name], case_params, case_logs_obj, step_id, data_type, root_data)
            else:
                json_data.append(list())
                list_to_dict(children, json_data[-1], case_params, case_logs_obj, step_id, data_type, root_data)
            continue
        elif obj_type == 'string':
            value =  replace_all_func_value(case_logs_obj, faker_function_map, replace_request_data(value), case_params)
        elif obj_type == 'number':
            value = replace_all_func_value(case_logs_obj, faker_function_map, replace_request_data(value), case_params)
            try:
                value = int(value)
            except ValueError:
                try:
                    value = float(value)
                except ValueError:
                    value = value
        elif obj_type == 'boolean':
            value = value
        else:
            value = None
        if isinstance(json_data, dict):
            json_data[name] = value
        else:
            json_data.append(value)
        case_params.stepResponse[f'{step_id}'][data_type] = root_data
    return json_data

def json_to_dict(json_str):
    if json_str:
        return json.loads(json_str)
    return dict()


def str_to_number_and_bool(case_logs_obj, params_list, int_pattern='int[(].*?[)]', float_pattern='float[(].*?[)]',
                           bool_pattern='bool[(].*?[)]', list_pattern='list[(].*[)]', dict_pattern='dict[(].*[)]'):
    """
    解析函数中传入的参数并返回解析后参数的元组
    """
    for index, var in enumerate(params_list):
        bool_match = re.findall(bool_pattern, var)
        float_match = re.findall(float_pattern, var)
        int_match = re.findall(int_pattern, var)
        list_match = re.findall(list_pattern, var)
        dict_match = re.findall(dict_pattern, var)
        try:
            if int_match:
                params_list[index] = ast.literal_eval(int_match[0][4:-1])
            if float_match:
                params_list[index] = ast.literal_eval(float_match[0][6:-1])
            if bool_match:
                params_list[index] = ast.literal_eval(bool_match[0][5:-1])
            if list_match:
                params_list[index] = ast.literal_eval(list_match[0][5:-1])
            if dict_match:
                params_list[index] = ast.literal_eval(dict_match[0][5:-1])
        except Exception as e:
            _e = traceback.format_exc()
            case_logs_obj.result = CaseRunLog.CaseResult.ERROR
            case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('ERROR', e.__doc__), 'value': _e})
            raise e

    return params_list


def run_func_return_value(match_value, case_logs_obj, inner_funcs, case_params):
    match_split = match_value[2:-1].split('|&|')
    match_func_name = match_split[0]
    match_func_params = str_to_number_and_bool(case_logs_obj, match_split[1:])
    # 函数执行匹配到内部函数
    if inner_funcs.get(match_func_name):
        params_value = inner_funcs[match_func_name](*match_func_params)
    # 函数执行匹配到用户自定义函数
    elif PythonScript.objects.all().filter(name=match_func_name, is_delete=False):
        python_obj = PythonScript.objects.all().get(name=match_func_name)
        params_value = exec_and_return(python_obj, case_logs_obj, formatter_log, case_params)[match_func_name](*match_func_params)
    # 没有配置到函数,用户脚本错误
    else:
        case_logs_obj.result = CaseRunLog.CaseResult.ERROR
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('ERROR', '函数不存在'), 'value': f'请检查函数名称->{match_func_name}'})
        raise KeyError
    return params_value


def replace_all_func_value(case_logs_obj, inner_funcs, params_value, case_params, f_pattern=r'f{.*}'):

    def inner_replace(match):
        return str(run_func_return_value(match.group(0), case_logs_obj, inner_funcs, case_params))

    # if isinstance(params_value, str):
    return re.sub(f_pattern, inner_replace, params_value)
    # else:
    #     return ast.literal_eval(re.sub(f_pattern, inner_replace, str(params_value)))


def set_user_params(case_params: CaseParams, case_logs_obj, params: list, inner_funcs, f_pattern=r'f{.*}'):
    """
    设置用户全局变量
    """
    if params:
        for params_obj in params:
            params_key = params_obj['name']
            params_value = params_obj['value']
            params_value = single_replace_data(case_params, case_logs_obj, params_value)
            # 返回的非字符串类型,不用在进行函数执行匹配
            if not isinstance(params_value, str):
                case_params.caseParams[params_key] = params_value
                continue

            match_all = re.findall(f_pattern, params_value)
            # 只匹配到了一个执行函数并且匹配函数的字符串长度和原字符串长度相等
            if match_all and len(match_all) == 1 and len(params_value) == len(match_all[0]):
                params_value = run_func_return_value(match_all[0], case_logs_obj, inner_funcs, case_params)
            # 匹配到执行函数
            elif match_all:
                params_value = replace_all_func_value(case_logs_obj, inner_funcs, params_value)
            # 用户参数为固定值
            else:
                params_value = params_value
            case_params.caseParams[params_key] = params_value
        case_params = json.dumps(case_params.caseParams, indent=4, ensure_ascii=False)
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', '设置全局用例变量'), 'value': case_params})
    else:
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', '设置全局用例变量'), 'value': None})


def single_replace_data(case_params: CaseParams, case_logs_obj, original_data, pattern=r'\${.*?}'):
    match_all = re.findall(pattern, original_data)
    if match_all and len(match_all) == 1 and len(original_data) == len(match_all[0]):
        return get_attr(case_params, case_logs_obj, match_all[0][2: -1])
    else:
        return replace_params_class_data(case_params, case_logs_obj, original_data)


def get_attr(case_params: CaseParams, case_logs_obj, attr_name):
    try:
        extra_json_path = '$.' + attr_name
        extra_result, extra_data = extract_by_jsonpath(case_params.__dict__, extra_json_path, case_logs_obj)
        return extra_data
    except AttributeError as e:
        case_logs_obj.result = CaseRunLog.CaseResult.ERROR
        raise e


def replace_params_class_data(case_params: CaseParams, case_logs_obj, original_data, pattern=r'\${.*?}'):
    """
    替换用例中URL， Method， Headers， Data， Params，Json， 断言中的数据，通过正则， 默认的替换规规是${}
    """
    def inner_replace(match):
        end_position = -1
        match_group = match.group(0)
        start_position = 3 if '$1' in match_group else 2
        match_value = match_group[start_position: end_position]
        extra_json_path = '$.' + match_value
        extra_result, extra_data = extract_by_jsonpath(case_params.__dict__, extra_json_path, case_logs_obj)
        return str(extra_data)
    # if isinstance(original_data, str):
    return re.sub(r'\S1{.*?}', inner_replace, re.sub(pattern, inner_replace, original_data))
    # else:
    #     data = re.sub(pattern, inner_replace, str(original_data))
    #     return ast.literal_eval(data)


def set_func_extract(return_value, extract, case_logs_obj, params_class):
    if isinstance(return_value, tuple):
        {setattr(params_class, extract_obj.key, return_value[index]):
         case_logs_obj.logs.append(formatter_log('success', '【{} 被设置为: {}】'.format(extract_obj.key,
                                                                                   return_value[index])))
         for index, extract_obj in enumerate(extract)}
    elif extract:
        setattr(params_class, extract[0].key, return_value)
        case_logs_obj.logs.append(formatter_log('success', '【{} 被设置为: {}】'.format(extract[0].key, return_value)))