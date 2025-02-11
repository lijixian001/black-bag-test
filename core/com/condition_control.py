from functools import partial
from core.system_function.faker import faker_function_map
from core.common import formatter_log, single_replace_data, replace_params_class_data,\
    replace_all_func_value, list_to_dict
from core.com.check import loop_assert_by_check_list


def is_run_step(run_params, case_params, case_logs_obj, result=True) -> bool:
    """
    判断是否执行该测试步骤，True执行步骤，False不执行该步骤
    """
    if not run_params:
        return result

    replace_request_data = partial(replace_params_class_data, case_params, case_logs_obj)
    run_params = replace_request_data(run_params)
    run_params = replace_all_func_value(case_logs_obj, faker_function_map, run_params)
    result = loop_assert_by_check_list(run_params, case_params, case_logs_obj, is_check=False)
    value = '执行该步骤' if result else '跳过该步骤'
    case_logs_obj.logs[-1].append({'title': formatter_log('INFO', f'IF表达式的结果为： {result}'), 'value':  value})
    return result


def get_loop_number(step, case_params, case_logs_obj) -> int:
    """
    获取循环执行的次数，返回一个数字
    """
    if not step['loop']:
        return False

    exp = step.loop[0].exp
    _type = step.loop[0].type
    exp = exp if _type == 'Int' else single_replace_data(case_params, case_logs_obj, exp)
    case_logs_obj.logs[-1].append(formatter_log('info', "【循环执行次数为： {}】".format(exp)))
    return exp
