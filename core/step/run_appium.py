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
from core.common import single_replace_data, set_func_extract, get_function_params
from core.com.check import loop_assert_by_check_list
from black_bag import settings
from core.step.run_setup import run_setup_script
from core.step.run_teardown import run_teardown_script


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
        self.case_logs_obj = case_logs_obj

    @staticmethod
    def __text(obj):
        return '【{}_{}_{}_{}】'.format(obj['plant_name'], obj['module_name'], obj['page_name'], obj['name'])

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

    def sleep(self, obj: ElementSerializers, sleep_time: int = 5):
        """
        休眠等待时间
        sleep_time: 休眠时间, int, 非必填，默认5s
        return None
        """
        self.__save_png()
        time.sleep(sleep_time)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【sleep】执行成功'),
                                                    'value': f'休眠：{sleep_time}秒'})

    def wait_element_located(self, obj: ElementSerializers, timeout: int = 5):
        """
        等待元素被加载到Dom树中，并且可见
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return None
        """

        loc_method, loc_value = self.__loc(obj)
        WebDriverWait(self.driver, timeout, 0.5).until(
            expected_conditions.visibility_of_element_located((loc_method, loc_value)))

    def find_element(self, obj: ElementSerializers, timeout: int = 5):
        """
        查找元素
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return None
        """
        loc_method, loc_value = self.__loc(obj)
        self.wait_element_located(obj, timeout)
        return self.driver.find_element(loc_method, loc_value)

    def click(self, obj: ElementSerializers, timeout: int = 5):
        """
        点击元素
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        element_obj = self.find_element(obj, timeout)
        uri = self.__save_png()
        element_obj.click()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【click】执行成功'),
                                                    'value': f'鼠标点击{self.__text(obj)}',
                                                    'uri': uri})

    def __terminate_app(self):
        """
        关闭app
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        self.driver.terminate_app(self.package_name)

    def __save_png(self):
        path_dir = os.path.join(settings.MEDIA_ROOT, f'{self.case_logs_obj.id}')
        file_name = uuid.uuid4()
        uri = settings.IMG_HOST + settings.MEDIA_URL + f'{self.case_logs_obj.id}' + f'/{file_name}.png'
        if not os.path.exists(path_dir):
            os.mkdir(path_dir)
        self.driver.save_screenshot(os.path.join(path_dir, f'{file_name}.png'))
        return uri

    def send_keys(self, obj: ElementSerializers, value: str, timeout: int = 5):
        """
        输入内容
        obj: 元素对象, 必填
        value: 输入得内容， 必填
        如果是键盘操作，value值参考下selenium官方文档
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        self.find_element(obj, timeout).send_keys(value)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【send_keys】执行成功'),
                                                    'value': f'在{self.__text(obj)}中输入{value}',
                                                    'uri': uri})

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

    def alert_accept(self, obj: ElementSerializers, timeout: int = 5):
        """
        点击Alert警告弹框的确认按钮
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        WebDriverWait(self.driver, timeout, 0.5).until(expected_conditions.alert_is_present())
        alter = self.driver.switch_to.alert
        alter.accept()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【alert_accept】执行成功'),
                                                    'value': '点击alert弹窗确认按钮', 'uri': uri})

    def alert_dismiss(self, obj: ElementSerializers, timeout: int = 5):
        """
        点击Alert警告弹框的取消按钮
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        WebDriverWait(self.driver, timeout, 0.5).until(expected_conditions.alert_is_present())
        alter = self.driver.switch_to.alert
        alter.dismiss()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【alert_dismiss】执行成功'),
                                                    'value': '点击alert弹窗取消按钮', 'uri': uri})

    def alert_send_keys(self, obj: ElementSerializers, value: str, timeout: int = 5):
        """
        在弹框中输入内容
        obj: 元素对象, 必填
        value: str, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        WebDriverWait(self.driver, timeout, 0.5).until(expected_conditions.alert_is_present())
        alter = self.driver.switch_to.alert
        alter.send_keys(value)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【alert_dismiss】执行成功'),
                                                    'value': f'在弹框中输入：{value}', 'uri': uri})

    def add_cookie(self, obj: ElementSerializers, cookie_value: dict):
        """
        添加cookie
        obj: 元素对象, 必填
        cookie_value: cookie值， dict类型， 必填
        return: None
        """
        self.driver.add_cookie()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【add_cookie】执行成功'),
                                                    'value': f'添加cookie -> {cookie_value}】'})

    def get_cookie(self, obj: ElementSerializers, cookie_name: str):
        """
        获取cookie
        obj: 元素对象, 必填
        cookie_name: cookie名， str类型， 必填
        return: cookie的值
        """
        cookie = self.driver.get_cookie(cookie_name)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_cookie】执行成功'),
                                                    'value': f'获取名为{cookie_name}的cookie值为 -> {cookie}'})
        return cookie

    def get_cookies(self, obj: ElementSerializers):
        """
        获取所有cookie
        obj: 元素对象, 必填
        return: list 所有cookie的值
        """
        cookies = self.driver.get_cookies()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_cookies】执行成功'),
                                                    'value': f'获取所有的cookie值为 -> {cookies}'})
        return cookies

    def delete_cookie(self, obj: ElementSerializers, cookie_name: str):
        """
        删除cookie
        obj: 元素对象, 必填
        cookie_name： str cookie名称
        return: None
        """
        self.driver.delete_cookie(cookie_name)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【delete_cookie】执行成功'),
                                                    'value': f'删除名称为{cookie_name}的cookie'})

    def delete_cookies(self, obj: ElementSerializers):
        """
        删除所有cookie
        obj: 元素对象, 必填
        return: None
        """
        self.driver.delete_all_cookies()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【delete_cookies】执行成功'),
                                                    'value': '删除所有cookies'})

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

    def get_current_url(self, obj: ElementSerializers):
        """
        获取当前页面的url
        obj: 元素对象, 必填
        return: str 当前页面的url
        """
        uri = self.__save_png()
        url = self.driver.current_url
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【get_current_url】执行成功'),
                                                    'value': f'获取到页面url为 -> {url}', 'uri': uri})
        return url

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

    def clear(self, obj: ElementSerializers, timeout: int = 5):
        """
        清楚元素的文本内容
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        self.find_element(obj, timeout).clear()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【clear】执行成功'),
                                                    'value': f'在{self.__text(obj)}中清空内容', 'uri': uri})

    def move_to_element(self, obj: ElementSerializers, timeout: int = 5):
        """
        鼠标悬停在某元素上
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        ActionChains(self.driver).move_to_element(self.find_element(obj, timeout)).perform()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【move_to_element】执行成功'),
                                                    'value': f'鼠标悬停在{self.__text(obj)}上', 'uri': uri})

    def double_click(self, obj: ElementSerializers, timeout: int = 5):
        """
        鼠标双击在某元素上
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        ActionChains(self.driver).double_click(self.find_element(obj, timeout)).perform()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【double_click】执行成功'),
                                                    'value': f'鼠标双击在{self.__text(obj)}上', 'uri': uri})

    def context_click(self, obj: ElementSerializers, timeout: int = 5):
        """
        在某元素上点击鼠标右键
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        ActionChains(self.driver).context_click(self.find_element(obj, timeout)).perform()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【context_click】执行成功'),
                                                    'value': f'鼠标右键在{self.__text(obj)}上', 'uri': uri})

    def drag_and_drop(self, obj1: ElementSerializers, obj2: ElementSerializers, timeout: int = 5):
        """
        拖到元素1到元素2
        obj1: 元素对象, 必填
        obj2: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        ele1, ele2 = self.find_element(obj1, timeout), self.find_element(obj2, timeout)
        ActionChains(self.driver).drag_and_drop(ele1, ele2).perform()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【drag_and_drop】执行成功'),
                                                    'value': f'拖拽元素{self.__text(obj1)}到{self.__text(obj2)}',
                                                    'uri': uri})

    def switch_frame(self, obj: ElementSerializers, timeout: int = 5):
        """
        进入frame
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        frame = self.find_element(obj, timeout)
        self.driver.switch_to.frame(frame)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【switch_frame】执行成功'),
                                                    'value': f'进入到{self.__text(obj)}的frame中', 'uri': uri})

    def exit_frame(self, obj: ElementSerializers, timeout: int = 5):
        """
        退出frame
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        frame = self.find_element(obj, timeout)
        self.driver.switch_to.default_content(frame)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【exit_frame】执行成功'),
                                                    'value': f'退出{self.__text(obj)}的frame', 'uri': uri})

    def scroll_into_view(self, obj: ElementSerializers, timeout: int = 5):
        """
        将元素移动到屏幕可见区域
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        self.driver.execute_script("arguments[0].scrollIntoView();", self.find_element(obj, timeout))
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Appium关键字【scroll_into_view】执行成功'),
                                                    'value': f'移动{self.__text(obj)}到可见区域', 'uri': uri})


appium_actions = [{'id': key, 'name': key, 'script': inspect.getsource(value), 'params': get_function_params(value),
                   'desc': [new_str.strip() for new_str in value.__doc__.strip().split('\n')]}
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
    return env_plant_obj.host, env_plant_obj.activity, data


def run_step_appium(manager_obj, env_id, step, case_params, case_logs_obj, run_times):
    keyword = step['keyword']
    step_id = step['id']
    # 设备步骤的执行次数
    case_params.stepResponse[f'{step_id}']['runTimes'] = run_times
    params_list, package_name, activity_name = list(), None, None
    for params_obj in step['func_params']:
        if params_obj['type'] == 'EleObject':
            package_name, activity_name, obj = get_obj_params_value(params_obj['value'], env_id)
            params_list.append(obj)
        else:
            params_list.append(params_obj['value'])

    if package_name not in manager_obj.driver_manager and package_name is not None:
        manager_obj.driver_manager[package_name] = AppiumBaseAction(case_params, case_logs_obj, package_name,
                                                                    activity_name, manager_obj.app_executor_id)
    run_setup_script(manager_obj, env_id, step, case_params, case_logs_obj)
    return_value = appium_func_map[keyword](manager_obj.driver_manager[package_name], *params_list)
    case_params.stepResponse[f'{step_id}']['funcReturn'] = return_value
    run_teardown_script(manager_obj, env_id, step, case_params, case_logs_obj)

    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(step['check'], case_params, case_logs_obj)
