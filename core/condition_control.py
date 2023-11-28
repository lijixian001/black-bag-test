from core.step_model import StepModel, RunModel
from core.common import formatter_log
from core.check import loop_assert_by_check_list


def is_run_step(one_step_data: StepModel, params_class, case_logs_obj, result=True):
    if not one_step_data.run:
        return result

    result = loop_assert_by_check_list(one_step_data.run, params_class, case_logs_obj, is_check=False)
    case_logs_obj.logs.append(formatter_log('info', "【IF 表达式的结果为： {}】".format(result)))
    return result
