from core.common import formatter_log
import core.system_function.faker as sys_function


def exec_and_return(script_code, case, formatter_log, case_params, sys_function):
    case_log = case.logs[-1]['logs']
    exec(script_code, locals())


def run_setup_script(manager_obj, env_id, step, case_params, case_logs_obj):
    setup_script = step['setup']
    if setup_script:
        exec_and_return(setup_script, case_logs_obj, formatter_log, case_params, sys_function)
