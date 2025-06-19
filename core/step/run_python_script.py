from core.common import formatter_log
from core.step.run_teardown import run_teardown_script
from core.step.run_setup import run_setup_script
import core.system_function.faker as sys_function


def exec_and_return(script_code, case, formatter_log, case_params, sys_function):
    case_log = case.logs[-1]['logs']
    exec(script_code, locals())


def run_python_script(manager_obj, env_id, step, case_params, case_logs_obj, run_times):
    step_id = step['id']
    case_params.stepResponse[f'{step_id}']['runTimes'] = run_times
    script = step['script']
    run_setup_script(manager_obj, env_id, step, case_params, case_logs_obj)
    exec_and_return(script, case_logs_obj, formatter_log, case_params, sys_function)
    run_teardown_script(manager_obj, env_id, step, case_params, case_logs_obj)