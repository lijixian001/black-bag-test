from pydantic import TypeAdapter
from functools import partial
from typing import List
from core.step_model import SuiteCondition
from apps.suites.models import Suite
from apps.tests.models import Case, Tag
from core.run_one_case import run_one_case
from core.common import loop_for_iterator


class SuiteFilterMethod:
    ByCaseType = 1  # 按用例类型执行
    ByModule = 2  # 按用例所属模块执行
    ByTag = 3   # 按用例所属标签执行


def get_cases_by_type(project_id, value):
    """
    通过用例类型获取用例ID集合
    """
    return set(Case.objects.all().filter(project=project_id,
                                         type=value, is_delete=False).values_list('id', flat=True))


def get_cases_by_module(project_id, value):
    """
    通过用例所属模块获取用例ID集合
    """
    return set(Case.objects.all().filter(project=project_id,
                                         module__in=value, is_delete=False).values_list('id', flat=True))


def get_cases_by_tag(project_id, value):
    """
    通过用例标签获取用例ID集合
    """
    return set(Tag.objects.all().get(project=project_id,
                                     id=value).case_set.all().filter(is_delete=False).values_list('id', flat=True))


GetCasesFilterMap = {
    SuiteFilterMethod.ByCaseType: get_cases_by_type,
    SuiteFilterMethod.ByModule: get_cases_by_module,
    SuiteFilterMethod.ByTag: get_cases_by_tag
}


def get_suite_cases(suite_id):
    suite_obj = Suite.objects.all().get(id=suite_id)
    project_id = suite_obj.project
    if suite_obj.conditions:
        cases = set()
        suite_conditions_obj: List[SuiteCondition] = TypeAdapter(List[SuiteCondition]).validate_python(
            suite_obj.conditions)
        for index, suite_condition_obj in enumerate(suite_conditions_obj):
            method, value = suite_condition_obj.method, suite_condition_obj.value
            sub_cases = GetCasesFilterMap.get(method)(project_id, value)
            if index == 0:
                cases = cases.union(sub_cases)
            else:
                cases = cases.intersection(sub_cases) if suite_conditions_obj[index - 1].andOr == 'And' else cases.union(sub_cases)
        return list(cases)

    else:
        cases = Case.objects.all().filter(project=project_id, is_delete=False).values('id')
        return cases


def run_many_case(env_id, user_id, case_id):
    run_one_case(env_id=env_id, case_id=case_id, user_id=user_id)


def run_suite(data: dict, user_id):
    env_id = data.get('env_id')
    suite_id = data.get('suite_id')
    cases = get_suite_cases(suite_id)
    loop_for_iterator(map(partial(run_many_case, env_id, user_id), cases))

