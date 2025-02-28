from functools import partial
from core.system_function.faker import faker_function_map
from core.common import formatter_log, single_replace_data, replace_params_class_data,\
    replace_all_func_value, list_to_dict
from core.com.check import loop_assert_by_check_list


def is_run_step(run_params, case_params, case_logs_obj, result=True, is_if=True) -> bool:
    """
    判断是否执行该测试步骤，True执行步骤，False不执行该步骤
    """
    if not run_params:
        return result

    result = loop_assert_by_check_list(run_params, case_params, case_logs_obj, is_check=False)
    if is_if:
        value = '执行该步骤' if result else '跳过该步骤'
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', f'条件表达式的结果为： {result}'), 'value':  value})
    else:
        value = '退出一直循环' if result else '条件不满足继续循环执行'
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', f'条件表达式的结果为： {result}'), 'value': value})
    return result


def get_loop_number(step, case_params, case_logs_obj) -> int:
    """
    获取循环执行的次数，返回一个数字
    """
    if not step['loop']:
        return False

    row_loop_times = step['loop'][0]['loop_times']
    replace_request_data = partial(replace_params_class_data, case_params, case_logs_obj)
    loop_times = replace_request_data(row_loop_times)
    loop_times = replace_all_func_value(case_logs_obj, faker_function_map, loop_times)
    try:
        loop_times = int(loop_times)
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', f"循环执行次数为： {loop_times}"),
                                       'value': f'{row_loop_times} -> {loop_times}'})
    except ValueError as e:
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('ERROR', f"循环执行次数非正整数"),
                                       'value': f'{row_loop_times} -> {loop_times}'})
        raise e

    return loop_times
