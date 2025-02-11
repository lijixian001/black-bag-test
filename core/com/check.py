import re
from typing import List, Union
from apps.tests.models import CaseRunLog
from core.common import formatter_log, get_module_functions, single_replace_data
from core.step_model import CheckModel, RunModel


def check_equal(check_type, check_exp_value, check_act_value, case_params, case_logs_obj, is_check=True):
    check_info = f'预期结果->\n{check_exp_value}\n实际结果->\n{check_act_value}\n断言结果->'
    if check_exp_value == check_act_value:
        case_logs_obj.logs[-1].append({'title': formatter_log('INFO', '断言相等'), 'value':  check_info + 'PASS'})
        return True
    else:
        case_logs_obj.logs[-1].append({'title': formatter_log('ERROR', '断言相等'), 'value': check_info + 'FAILED'})
        if is_check:
            case_logs_obj.result = CaseRunLog.CaseResult.FAIL
        return False


CHECK_FUNC_MAP = get_module_functions('core.com.check')


def loop_assert_by_check_list(check_list, case_params, case_logs_obj, is_check=True, result=True):

    for index, check_obj in enumerate(check_list):
        check_type = check_obj['type']
        check_act_value = check_obj['act_value']
        check_exp_value = check_obj['exp_value']
        check_result = CHECK_FUNC_MAP[check_obj['method']](check_type, check_exp_value, check_act_value, case_params,
                                                           case_logs_obj, is_check=is_check)

        if not is_check:
            if index == 0:
                result = check_result
            else:
                result = result and check_result if check_list[index - 1].andOr == 'And'\
                    else result or check_result
    return result
