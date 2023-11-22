import time
from functools import partial

from apps.envs.models import Env, Headers, EnvService
from apps.interfaces.models import Api
from apps.tests.models import Case, Step, CaseRunLog
from core.common import formatter_log, loop_for_iterator
from core.run_step_api import ApiModel
from core.run_step_api import run_step_api


class StepType:
    API = 1
    FUNCTION = 2
    UI = 3
    STEP = 4


step_type_function = {
    StepType.API: run_step_api,
    StepType.FUNCTION: run_step_api,
    StepType.UI: run_step_api,
    StepType.STEP: run_step_api
}


def run_one_step(env_id, params_class, case_logs_obj, one_step_data):
    """
    执行一个测试步骤
    """
    # 获取步骤类型
    step_type = one_step_data.get('key')[0]
    step_key = one_step_data.get('key')[-1]
    try:
        step_type_function.get(step_type)(step_key, env_id, one_step_data, params_class, case_logs_obj)
    except AttributeError:
        pass
    return one_step_data


def run_one_case(data: dict, user_id):
    """
    执行一条测试用例
    """
    env_id = data.get('env_id')
    case_id = data.get('case_id')

    # 用例执行情况和日志记录
    result = CaseRunLog.CaseResult.SUCCESS
    run_case_logs = [formatter_log('success', '【用例执行环境：{}】'.format(Env.objects.all().get(id=env_id).name))]
    case_logs_obj = CaseRunLog(case_id=case_id, logs=run_case_logs, result=result, time=0,
                               create_by_id=user_id, update_by_id=user_id)

    # 根据用例ID+时间戳生成一个唯一的变量接受类
    params_class = type(str(case_id) + str(time.time()), (object, ), {})

    # 根据用例ID获取用例步骤
    case = Case.objects.all().get(id=case_id)
    run_start_time = time.time()

    loop_for_iterator(map(partial(run_one_step, env_id, params_class, case_logs_obj), case.steps))

    # 保存一条测试记录
    cost_time = time.time() - run_start_time
    case_logs_obj.logs.append(formatter_log('success', '【用例花费时间：{}】'.format(cost_time)))
    case_logs_obj.time = cost_time
    case_logs_obj.save()

    return case.name





