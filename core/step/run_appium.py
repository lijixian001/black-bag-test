import os
import inspect
import time
import uuid

from appium import webdriver
from appium.webdriver.common import appiumby
from selenium.webdriver.support.select import Select
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from webdriver_manager.chrome import ChromeDriverManager
from apps.elements.serializers import ElementSerializers
from apps.envs.models import EnvPlant, EnvWebExecutor, EnvAppExecutor
from apps.elements.models import Element
from core.common import formatter_log, get_function_params
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from core.common import single_replace_data, set_func_extract, get_function_params, func_list_to_dict
from core.com.check import loop_assert_by_check_list
from black_bag import settings
from core.step.run_python_script import exec_and_return
from core.step_model import StepModel, StepResponse, action_group, AppiumStepType


class AppiumBaseAction:

    def __init__(self, case_params: object, case_logs_obj: object, package_name, activity_name, executor_id):

        self.package_name = package_name
        self.activity_name = activity_name

        app_obj = EnvAppExecutor.objects.get(id=executor_id)
        if app_obj.platform_name == 1:
            self.platform_name = 'Android'
            self.isAndroid = True
            self.device_driver = 'UiAutomator2'
        else:
            self.isAndroid = False
            self.platform_name = 'iOS'
            self.device_driver = 'xcuitest'
        desired_caps = {
            "platformName": self.platform_name,
            "appium:automationName": self.device_driver,
            "appium:appPackage": self.package_name,
            "appium:appActivity": self.activity_name,
            "appium:noReset": "true",
            # "chromedriverExecutable": 'D:\PythonProject\AutoTest\chromedriver.exe'
        }
        if case_logs_obj.report is None:
            desired_caps['appium:udid'] = app_obj.device_name
        self.device_options = UiAutomator2Options().load_capabilities(desired_caps) if app_obj.platform_name == 1 \
            else XCUITestOptions().load_capabilities(desired_caps)
        self.driver = webdriver.Remote(command_executor=app_obj.hub_url, options=self.device_options)
        self.case_params = case_params

    @property
    def _log(self):
        return self.case_logs_obj.logs[-1]['logs']

    def _quit(self):
        self.__terminate_app()
        self.driver.quit()

    def __loc(self, obj):
        if self.isAndroid:
            loc_method = obj['by']
            loc_value = obj['value']
        else:
            loc_method = obj['ios_by']
            loc_value = obj['ios_value']
        return loc_method, loc_value

    def wait_element_located(self, obj: ElementSerializers, timeout: int = 5):
        """
        等待元素被加载到Dom树中，并且可见
        obj: 元素对象, 必填
        timeout: 等待元素出现超时时间, int, 必填，默认5s
        return None
        """

        loc_method, loc_value = self.__loc(obj)
        WebDriverWait(self.driver, timeout, 0.5).until(
            expected_conditions.visibility_of_element_located((loc_method, loc_value)))

    @action_group(AppiumStepType.ElementAction)
    def find_element(self, obj: ElementSerializers, timeout: int = 5):
        """
        查找元素
        obj: 元素对象, 必填
        timeout: 查找元素超时时间, int, 必填，默认5s
        return obj 元素对象
        """
        app_loc_list = obj['web']
        for app_obj in app_loc_list:
            try:
                loc_method, loc_value = self.__loc(app_obj)
                self.wait_element_located(app_obj, timeout)
                return self.driver.find_element(loc_method, loc_value)
            except TimeoutException:
                base64_str = 'data:image/png;base64,' + self.driver.get_screenshot_as_base64()
                self._log.append({'title': formatter_log('ERROR', f'查找元素失败'), 'value': f'', 'uri': base64_str})
                continue

    @action_group(AppiumStepType.ElementAction)
    def click(self, obj: ElementSerializers, timeout: int = 5):
        """
        点击元素
        obj: 元素对象, 必填
        timeout: 查找元素超时时间, int, 必填，默认5s
        return: None
        """
        self.find_element(obj, timeout).click()
        self._log.append({'title': formatter_log('INFO', '点击元素'), 'value': f'鼠标点击成功'})

    @action_group(AppiumStepType.ElementAction)
    def send_keys(self, obj: ElementSerializers, value: str, timeout: int = 5):
        """
        输入内容
        obj: 元素对象, 必填
        value: 输入得内容， 必填
        timeout: 查找元素超时时间, int, 必填，默认5s
        return: None
        """
        self.find_element(obj, timeout).send_keys(value)
        self._log.append({'title': formatter_log('INFO', '输入内容'), 'value': f'{value}'})

    @action_group(AppiumStepType.ElementAction)
    def clear(self, obj: ElementSerializers, timeout: int = 5):
        """
        清空元素的文本内容
        obj: 元素对象, 必填
        timeout: 查找元素超时时间, int, 非必填，默认5s
        return: None
        """
        self.find_element(obj, timeout).clear()
        self._log.append({'title': formatter_log('INFO', '清空内容'), 'value': f'清空内容成功'})

    @action_group(AppiumStepType.Screenshots)
    def screenshot(self):
        """
        屏幕截图
        return str
        """
        base64_str = 'data:image/png;base64,' + self.driver.get_screenshot_as_base64()
        self._log.append({'title': formatter_log('INFO', '屏幕截图'), 'value': '', 'uri': base64_str})

    def get_text(self, obj: ElementSerializers, timeout: int = 5):
        """
        获取元素文本得值
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: str 元素文本值
        """
        uri = self.__save_png()
        text = self.find_element(obj, timeout).text
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_text】执行成功'),
                                                    'value': f'{self.__text(obj)}中获取到元素文本值为 -> {text}', 'uri': uri})
        return text

    def get_tag_name(self, obj: ElementSerializers, timeout: int = 5):
        """
        获取元素标签名
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: str 元素标签名
        """
        uri = self.__save_png()
        tag_name = self.find_element(obj, timeout).tag_name
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_tag_name】执行成功'),
                                                    'value': f'{self.__text(obj)}中获取到元素标签名为 -> {tag_name}', 'uri': uri})
        return tag_name

    def get_attribute(self, obj: ElementSerializers, name: str, timeout: int = 5):
        """
        获取元素的属性
        obj: 元素对象, 必填
        name: 元素属性名称, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: str 元素属性值
        """
        uri = self.__save_png()
        attr_value = self.find_element(obj, timeout).get_attribute(name)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_attribute】执行成功'),
                                                    'value': f'{self.__text(obj)}获取到元素属性名为{name}的属性值为 -> {attr_value}',
                                                    'uri': uri})
        return attr_value

    def get_alert_text(self, obj: ElementSerializers, timeout: int = 5):
        """
        获取Alert警告弹框的文本内容
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: str 弹框的文本内容
        """
        uri = self.__save_png()
        WebDriverWait(self.driver, timeout, 0.5).until(expected_conditions.alert_is_present())
        alter = self.driver.switch_to.alert
        text = alter.text
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_alert_text】执行成功'),
                                                    'value': f'{self.__text(obj)}获取到alert文本值为：{text}',
                                                    'uri': uri})
        return text

    def get_title(self, obj: ElementSerializers):
        """
        获取当前页面的标题
        obj: 元素对象, 必填
        return: str 当前页面的标题
        """
        uri = self.__save_png()
        title = self.driver.title
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_title】执行成功'),
                                                    'value': f'获取到页面标题为 -> {title}', 'uri': uri})
        return title

    def back(self, obj: ElementSerializers):
        """
        后退
        obj: 元素对象, 必填
        return: None
        """
        uri = self.__save_png()
        self.driver.back()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【back】执行成功'),
                                                    'value': '返回浏览器上一页', 'uri': uri})

    def forward(self, obj: ElementSerializers):
        """
        前进
        obj: 元素对象, 必填
        return: None
        """
        uri = self.__save_png()
        self.driver.forward()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【forward】执行成功'),
                                                    'value': '返回浏览器下一页', 'uri': uri})

    def refresh(self, obj: ElementSerializers):
        """
        刷新
        obj: 元素对象, 必填
        return: None
        """
        uri = self.__save_png()
        self.driver.refresh()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【refresh】执行成功'),
                                                    'value': '刷新浏览器', 'uri': uri})

    def __terminate_app(self):
        """
        关闭app
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        self.driver.terminate_app(self.package_name)


appium_actions = [{
    'id': key,
    'name': key,
    'script': inspect.getsource(value),
    'params': get_function_params(value),
    'desc': [new_str.strip() for new_str in value.__doc__.strip().split('\n')],
    'group': value.__dict__.get('group')}
    for key, value in AppiumBaseAction.__dict__.items()
    if not key.startswith('_')]

appium_func_map = {key: value for key, value in AppiumBaseAction.__dict__.items()
                   if not key.startswith('_')}

appium_func_doc = {key: [new_str.strip() for new_str in value.__doc__.strip().split('\n')]
                   for key, value in AppiumBaseAction.__dict__.items()
                   if not key.startswith('_')}


def get_obj_params_value(element_id, env_id):
    data = ElementSerializers(Element.objects.all().get(id=element_id, is_delete=False)).data
    env_plant_obj = EnvPlant.objects.all().get(env=env_id, plant=data.get('plant_id'), is_delete=False)
    return env_plant_obj.package, env_plant_obj.activity, data


def run_step_appium(manager_obj, env_id, step, case_params, case_logs_obj, run_times):
    step_id = step['id']
    plant_id = step['plant']
    env_plant_obj = EnvPlant.objects.all().get(env=env_id, plant=plant_id, is_delete=False)
    package_name = env_plant_obj.package_name
    activity_name = env_plant_obj.activity

    case_params.stepResponse[f'{step_id}']['runTimes'] = run_times
    keyword = step['keyword']
    func_params = func_list_to_dict(step['func_params'], {}, case_params, case_logs_obj)
    case_params.stepResponse[f'{step_id}']['funcParams'] = func_params

    if package_name not in manager_obj.driver_manager and package_name is not None:
        manager_obj.driver_manager[package_name] = AppiumBaseAction(case_params, case_logs_obj, package_name,
                                                                    activity_name, manager_obj.app_executor_id)
    exec_and_return(manager_obj, env_id, step['setup'], case_params, case_logs_obj)
    return_value = appium_func_map[keyword](manager_obj.driver_manager[package_name], **func_params)
    case_params.stepResponse[f'{step_id}']['funcReturn'] = return_value
    exec_and_return(manager_obj, env_id, step['teardown'], case_params, case_logs_obj)

    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(step['check'], case_params, case_logs_obj)