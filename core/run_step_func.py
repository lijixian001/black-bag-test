from core.faker import FAKER_FUNC_MAP
from core.common import single_replace_data, formatter_log
from apps.tests.models import CaseRunLog
from apps.scripts.models import PythonScript
from core.step_model import StepModel
from core.check import loop_assert_by_check_list


def run_step_inner_func(session_manager, steps, step_key, env_id, one_step_data: StepModel, params_class, case_logs_obj):
    params_list = [params_obj['value'] if params_obj['type'] != 'Dynamic' else
                   single_replace_data(params_class, case_logs_obj, params_obj['value'])
                   for params_obj in one_step_data.params]

    return_value = FAKER_FUNC_MAP[step_key](*tuple(params_list))
    case_logs_obj.logs.append(formatter_log('success', '【{} 函数返回值为: {}】'.format(step_key, return_value)))
    set_func_extract(return_value, one_step_data.extract, case_logs_obj, params_class)
    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(one_step_data.check, params_class, case_logs_obj)


def run_step_script(session_manager, steps, step_key, env_id, one_step_data: StepModel, params_class, case_logs_obj):
    params_list = [params_obj['value'] if params_obj['type'] != 'Dynamic' else
                   single_replace_data(params_class, case_logs_obj, params_obj['value'])
                   for params_obj in one_step_data.params]
    script_obj = PythonScript.objects.all().get(id=step_key)
    exec(script_obj.script)
    return_value = locals()[script_obj.name](*params_list)
    case_logs_obj.logs.append(formatter_log('success', '【{} 函数返回值为: {}】'.format(script_obj.name, return_value)))
    set_func_extract(return_value, one_step_data.extract, case_logs_obj, params_class)
    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(one_step_data.check, params_class, case_logs_obj)


def set_func_extract(return_value, extract, case_logs_obj, params_class):
    if isinstance(return_value, tuple):
        {setattr(params_class, extract_obj['key'], return_value[index]):
         case_logs_obj.logs.append(formatter_log('success', '【{} 被设置为: {}】'.format(extract_obj['key'],
                                                                                   return_value[index])))
         for index, extract_obj in enumerate(extract)}
    elif extract:
        setattr(params_class, extract[0]['key'], return_value)
        case_logs_obj.logs.append(formatter_log('success', '【{} 被设置为: {}】'.format(extract[0]['key'], return_value)))