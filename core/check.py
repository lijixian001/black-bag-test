from apps.tests.models import CaseRunLog
from core.common import formatter_log, get_module_functions


def _check_text(check_type, exp, act):
    return '【{}】 【预期值：{}】 【预期值类型：{}】 【实际值：{}】 【实际值类型：{}】'.format(check_type, exp, type(exp),
                                                                 act, type(act))


def check_equal(exp, act, case_logs_obj, reverse=True):
    if exp == act:
        case_logs_obj.logs.append(formatter_log('success', _check_text('断言相等', exp, act)))
    else:
        case_logs_obj.logs.append(formatter_log('failed', _check_text('断言相等', exp, act)))
        case_logs_obj.result = CaseRunLog.CaseResult.FAIL


CHECK_FUNC_MAP = get_module_functions('core.check')


def loop_assert_by_check_list(check_list, case_logs_obj):
    for check_data in check_list:
        CHECK_FUNC_MAP[check_data['method']](check_data['exp'], check_data['act'], case_logs_obj,
                                             check_data['reverse'])
