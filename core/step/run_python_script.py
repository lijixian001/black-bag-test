from core.common import formatter_log


def exec_and_return(script_code, case, formatter_log, case_params):
    case_log = case.logs[-1]
    exec(script_code, locals())


def run_python_script(manager_obj, env_id, step, case_params, case_logs_obj, executor_id):
    script = step['script']
    exec_and_return(script, case_logs_obj, formatter_log, case_params)