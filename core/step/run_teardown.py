from core.common import formatter_log
import core.system_function.faker as sys_function


def exec_and_return(script_code, case, formatter_log, case_params, sys_function):
    case_log = case.logs[-1]['logs']
    exec(script_code, locals())


def run_teardown_script(manager_obj, env_id, step, case_params, case_logs_obj):
    teardown_script = step['teardown']
    if teardown_script:
        exec_and_return(teardown_script, case_logs_obj, formatter_log, case_params, sys_function)