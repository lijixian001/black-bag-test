from core.common import formatter_log


def exec_and_return(script_code, case, formatter_log, case_params):
    case_log = case.logs[-1]['logs']
    exec(script_code, locals())


def run_python_script(manager_obj, env_id, step, case_params, case_logs_obj, run_times):
    step_id = step['id']
    case_params.stepResponse[f'{step_id}']['runTimes'] = run_times
    script = step['script']
    exec_and_return(script, case_logs_obj, formatter_log, case_params)