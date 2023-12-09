import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.os_manager import ChromeType
from apps.elements.serializers import ElementSerializers
from apps.envs.models import EnvPlant
from apps.elements.models import Element
from core.common import formatter_log
from core.step_model import StepModel
from core.common import single_replace_data, set_func_extract
from core.check import loop_assert_by_check_list


class SeleniumBaseAction:

    def __init__(self, params_class: object, case_logs_obj: object, host):
        # windows系统
        if os.name == 'nt':
            service = ChromeService(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service)
        else:
            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--headless')
            self.driver = webdriver.Remote("http://zqc_chrome:4444/wd/hub", options=chrome_options,
                                           )
        self.driver.maximize_window()
        self.params_class = params_class
        self.case_logs_obj = case_logs_obj
        self.host = host

    @staticmethod
    def __text(obj):
        return '【{}_{}_{}_{}】'.format(obj['plant_name'], obj['module_name'], obj['page_name'], obj['name'])

    def wait_element_located(self, obj: ElementSerializers, timeout=5):
        """
        等待元素被加载到Dom树中，并且可见
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return None
        """
        loc_method = obj['by']
        loc_value = obj['value']
        WebDriverWait(self.driver, timeout, 0.5).until(
            expected_conditions.visibility_of_element_located((loc_method, loc_value)))

    def find_element(self, obj: ElementSerializers, timeout=5):
        """
        查找元素
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return None
        """
        loc_method = obj['by']
        loc_value = obj['value']
        self.wait_element_located(obj, timeout)
        return self.driver.find_element(loc_method, loc_value)

    def get(self, obj: ElementSerializers):
        """
        访问某个网址
        obj: 元素对象, 必填
        return: None
        """
        url = self.host + obj['page_url']
        self.case_logs_obj.logs.append(formatter_log('info', f'【访问网址：{url}】'))
        self.driver.get(url)

    def click(self, obj: ElementSerializers, timeout=5):
        """
        点击元素
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        self.case_logs_obj.logs.append(formatter_log('info', '【点击元素】' + self.__text(obj)))
        return self.find_element(obj, timeout).click()

    def send_keys(self, obj: ElementSerializers, value, timeout=5):
        """
        输入内容
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        self.case_logs_obj.logs.append(formatter_log('info', f'【输入：{value}】' + self.__text(obj)))
        return self.find_element(obj, timeout).send_keys(value)


selenium_actions = [{'id': key, 'name': key}
                    for key, value in SeleniumBaseAction.__dict__.items()
                    if not key.startswith('_')]

selenium_func_map = {key: value for key, value in SeleniumBaseAction.__dict__.items()
                     if not key.startswith('_')}

selenium_func_doc = {key: [new_str.strip() for new_str in value.__doc__.strip().split('\n')]
                     for key, value in SeleniumBaseAction.__dict__.items()
                     if not key.startswith('_')}


def _get_first_params_value(element_id, env_id):
    data = ElementSerializers(Element.objects.all().get(id=element_id)).data
    env_plant_obj = EnvPlant.objects.all().get(env=env_id, plant=data.get('plant_id'), is_delete=False)
    return env_plant_obj.host, data


def run_step_web_ui(manager_obj, steps: list, step_key, env_id, one_step_data: StepModel,
                    params_class, case_logs_obj):
    host, one_step_data.params[0].value = _get_first_params_value(one_step_data.params[0].value, env_id)
    if host not in manager_obj.driver_manager:
        manager_obj.driver_manager[host] = SeleniumBaseAction(params_class, case_logs_obj, host)
    params_list = [params_obj.value if params_obj.type != 'Dynamic' else
                   single_replace_data(params_class, case_logs_obj, params_obj.value)
                   for params_obj in one_step_data.params]

    return_value = selenium_func_map[step_key](manager_obj.driver_manager[host], *params_list)
    set_func_extract(return_value, one_step_data.extract, case_logs_obj, params_class)
    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(one_step_data.check, params_class, case_logs_obj)





