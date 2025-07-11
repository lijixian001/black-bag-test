import re
import ast
from functools import partial
from typing import List, Union
from apps.tests.models import CaseRunLog
from core.system_function.faker import faker_function_map
from core.common import formatter_log, get_module_functions, single_replace_data
from core.common import formatter_log, single_replace_data, replace_params_class_data, \
    replace_all_func_value, list_to_dict
from core.step_model import CheckModel, RunModel


def check_equal(index, check_params, check_exp_value, check_act_value, case_logs_obj, is_check=True):
    raw_exp_value = check_params[index]['exp_value']
    raw_act_value = check_params[index]['act_value']
    and_or = check_params[index].get('andOr')
    and_or_info = '' if and_or is None else f'\n与或非: {and_or}'
    check_info = f'预期结果: {raw_exp_value} -> {check_exp_value}\n实际结果: {raw_act_value} -> {check_act_value}\n断言结果: '
    if check_exp_value == check_act_value:
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', '断言相等'),
                                               'value': check_info + 'PASS' + and_or_info})
        return True
    else:
        log_level = 'INFO'
        if is_check:
            log_level = 'ERROR'
            case_logs_obj.result = CaseRunLog.CaseResult.FAIL
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log(log_level, '断言相等'),
                                               'value': check_info + 'FAILED' + and_or_info})

        return False

def check_number_equal(index, check_params, check_exp_value, check_act_value, case_logs_obj, is_check=True):
    raw_exp_value = check_params[index]['exp_value']
    raw_act_value = check_params[index]['act_value']
    try:
        check_exp_value = int(check_exp_value)
        check_act_value = int(check_act_value)
    except ValueError:
        try:
            check_exp_value = float(check_exp_value)
            check_act_value = float(check_act_value)
        except ValueError:
            check_exp_value = check_exp_value
            check_act_value = check_act_value
    and_or = check_params[index].get('andOr')
    and_or_info = '' if and_or is None else f'\n与或非: {and_or}'
    check_info = f'预期结果: {raw_exp_value} -> {check_exp_value}\n实际结果: {raw_act_value} -> {check_act_value}\n断言结果: '
    if check_exp_value == check_act_value:
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', '断言相等'),
                                               'value': check_info + 'PASS' + and_or_info})
        return True
    else:
        log_level = 'INFO'
        if is_check:
            log_level = 'ERROR'
            case_logs_obj.result = CaseRunLog.CaseResult.FAIL
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log(log_level, '断言相等'),
                                               'value': check_info + 'FAILED' + and_or_info})

        return False


def check_number_not_equal(index, check_params, check_exp_value, check_act_value, case_logs_obj, is_check=True):
    raw_exp_value = check_params[index]['exp_value']
    raw_act_value = check_params[index]['act_value']
    try:
        check_exp_value = int(check_exp_value)
        check_act_value = int(check_act_value)
    except ValueError:
        try:
            check_exp_value = float(check_exp_value)
            check_act_value = float(check_act_value)
        except ValueError:
            check_exp_value = check_exp_value
            check_act_value = check_act_value
    and_or = check_params[index].get('andOr')
    and_or_info = '' if and_or is None else f'\n与或非: {and_or}'
    check_info = f'预期结果: {raw_exp_value} -> {check_exp_value}\n实际结果: {raw_act_value} -> {check_act_value}\n断言结果: '
    if check_exp_value != check_act_value:
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', '断言相等'),
                                               'value': check_info + 'PASS' + and_or_info})
        return True
    else:
        log_level = 'INFO'
        if is_check:
            log_level = 'ERROR'
            case_logs_obj.result = CaseRunLog.CaseResult.FAIL
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log(log_level, '断言相等'),
                                               'value': check_info + 'FAILED' + and_or_info})

        return False


def check_not_equal(index, check_params, check_exp_value, check_act_value, case_logs_obj, is_check=True):
    raw_exp_value = check_params[index]['exp_value']
    raw_act_value = check_params[index]['act_value']
    and_or = check_params[index].get('andOr')
    and_or_info = '' if and_or is None else f'\n与或非: {and_or}'
    check_info = f'预期结果: {raw_exp_value} -> {check_exp_value}\n实际结果: {raw_act_value} -> {check_act_value}\n断言结果: '
    if check_exp_value != check_act_value:
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', '断言相等'),
                                               'value': check_info + 'PASS' + and_or_info})
        return True
    else:
        log_level = 'INFO'
        if is_check:
            log_level = 'ERROR'
            case_logs_obj.result = CaseRunLog.CaseResult.FAIL
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log(log_level, '断言相等'),
                                               'value': check_info + 'FAILED' + and_or_info})

        return False


def check_bool_equal(index, check_params, check_exp_value, check_act_value, case_logs_obj, is_check=True):
    raw_exp_value = check_params[index]['exp_value']
    raw_act_value = check_params[index]['act_value']
    and_or = check_params[index].get('andOr')
    and_or_info = '' if and_or is None else f'\n与或非: {and_or}'
    check_info = f'预期结果: {raw_exp_value} -> {check_exp_value}\n实际结果: {raw_act_value} -> {check_act_value}\n断言结果: '
    check_act_value =  'TRUE' if check_act_value else 'FALSE'
    if check_exp_value.upper() == check_act_value:
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', '断言相等'),
                                               'value': check_info + 'PASS' + and_or_info})
        return True
    else:
        log_level = 'INFO'
        if is_check:
            log_level = 'ERROR'
            case_logs_obj.result = CaseRunLog.CaseResult.FAIL
        case_logs_obj.logs[-1]['logs'].append({'title': formatter_log(log_level, '断言相等'),
                                               'value': check_info + 'FAILED' + and_or_info})

        return False



CHECK_FUNC_MAP = get_module_functions('core.com.check')


def loop_assert_by_check_list(run_params, case_params, case_logs_obj, is_check=True, result=True):
    replace_request_data = partial(replace_params_class_data, case_params, case_logs_obj)
    # check_list = replace_request_data(run_params)
    # check_list = replace_all_func_value(case_logs_obj, faker_function_map, check_list, case_params)

    for index, check_obj in enumerate(run_params):
        check_act_value = replace_all_func_value(case_logs_obj, faker_function_map,
                                                 replace_request_data(check_obj['act_value']), case_params)
        try:
            check_act_value = ast.literal_eval(check_act_value)
            if isinstance(check_act_value, int) or isinstance(check_act_value, float):
                check_act_value = str(check_act_value)
        except SyntaxError:
            check_act_value = check_act_value
        check_exp_value = replace_all_func_value(case_logs_obj, faker_function_map, replace_request_data(check_obj['exp_value']), case_params)
        check_result = CHECK_FUNC_MAP[check_obj['method']](index, run_params, check_exp_value, check_act_value,
                                                           case_logs_obj, is_check=is_check)

        if not is_check:
            if index == 0:
                result = check_result
            else:
                result = result and check_result if run_params[index - 1]['andOr'] == 'And' else result or check_result
    return result
