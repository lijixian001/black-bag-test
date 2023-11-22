import json
import jsonpath
import time
import re
import importlib
import inspect

from apps.tests.models import CaseRunLog


def get_module_functions(module_path):
    return dict(inspect.getmembers(importlib.import_module(module_path), inspect.isfunction))


def loop_for_iterator(item):
    """
    循环执行迭代器中的内容
    """
    while True:
        try:
            next(item)
        except StopIteration:
            break


def extract_by_jsonpath(input_data, json_path):
    extract_data = jsonpath.jsonpath(input_data, json_path)
    if extract_data:
        return True, extract_data[0]
    return False, f'表达式：{json_path} 未匹配到结果'


def formatter_log(log_type, log_content):
    local_time = time.strftime('%Y-%m-%d %H:%M:%S')
    return '【{}】【{}】{}'.format(local_time, log_type, log_content)


def list_to_dict(list_obj: list):
    """
    将列表嵌套字典转换成dict
    """
    if list_obj:
        return {list_dict_obj['key']: list_dict_obj['value'] for list_dict_obj in list_obj}
    else:
        return dict()


def json_to_dict(json_str):
    if json_str:
        return json.loads(json_str)
    return dict()


def replace_params_class_data(params_class: object, case_logs_obj, original_data, pattern=r'\${.*?}'):
    """
    替换用例中URL， Method， Headers， Data， Params，Json， 断言中的数据，通过正则， 默认的替换规规是${}
    """

    def inner_replace(match):
        match_group = match.group(0)
        params_class_attr = match_group[2: -1]
        try:
            attr_value = getattr(params_class, params_class_attr)
            case_logs_obj.logs.append(formatter_log('success', '【{} 替换值为：{}】'.format(match_group, attr_value)))
        except AttributeError as e:
            case_logs_obj.result = CaseRunLog.CaseResult.ERROR
            params_attr = {key: value for key, value in params_class.__dict__.items() if not key.startswith('__')
                           and not key.endswith('__')}
            case_logs_obj.logs.append(formatter_log('error', '【{} 替换失败, 请参考已存在变量{}】'.format(match_group, params_attr)))
            # attr_value = '未匹配到该属性'
            raise e

        return attr_value

    if isinstance(original_data, str):
        return re.sub(pattern, inner_replace, original_data)
    else:
        return eval(re.sub(pattern, inner_replace, str(original_data)))

