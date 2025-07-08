import re
from core.common import formatter_log, exec_and_return as python_func_exec
from apps.scripts.models import PythonScript
import core.system_function.faker as sys_function


def exec_and_return(manager_obj, script_code, case, formatter_log, case_params, sys_function):
    if script_code:
        python_func_objs, script_code = parse_user_function(script_code)
        session = manager_obj.session_manager
        selenium = manager_obj.driver_manager
        if parse_user_function(script_code):
            for python_func_obj in python_func_objs:
                case_log = case.logs[-1]['logs']
                exec(python_func_obj.package)
                exec(python_func_obj.script, locals())
        case_log = case.logs[-1]['logs']
        exec(script_code, locals())


def run_python_script(manager_obj, env_id, step, case_params, case_logs_obj, run_times):
    step_id = step['id']
    case_params.stepResponse[f'{step_id}']['runTimes'] = run_times
    step_script = step['script']
    setup_script = step['setup']
    teardown_script = step['teardown']
    exec_and_return(manager_obj, setup_script, case_logs_obj, formatter_log, case_params, sys_function)
    exec_and_return(manager_obj, step_script, case_logs_obj, formatter_log, case_params, sys_function)
    exec_and_return(manager_obj, teardown_script, case_logs_obj, formatter_log, case_params, sys_function)


def parse_user_function(python_script, pattern = r"user_function\.(\w+)\("):
    """
    解析用户自定义函数
    """
    matches = re.findall(pattern, python_script)
    python_func_obj = []
    if matches:
        python_script = python_script.replace('user_function.', '')
        for func in matches:
            python_func_obj.append(PythonScript.objects.all().get(name=func, is_delete=False))
    return python_func_obj, python_script

