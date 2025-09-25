import ast
import re
import os
import inspect
import time
import json
import uuid
import core.system_function.faker as sys_function
from openai import OpenAI
from functools import partial
from core.common import (
    formatter_log,
    get_function_params,
    replace_params_class_data,
    list_to_dict,
    lis2dict,
    replace_all_func_value,
)
from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.support import expected_conditions
from webdriver_manager.chrome import ChromeDriverManager
from apps.elements.serializers import ElementSerializers
from apps.envs.models import EnvPlant, EnvWebExecutor, Cookies
from apps.elements.models import Element
from core.step_model import StepModel, StepResponse
from core.com.check import loop_assert_by_check_list
from black_bag import settings
from core.system_function.faker import faker_function_map
from core.step.run_python_script import exec_and_return



def generate_loc_path_by_ai(desc, code, case_logs_obj):
    system_role_msg = '你是一个资深的自动化测试工程师,擅长网页HTML元素定位分析,请帮我分析网页并提取元素定位表达式,并以json格式返回'
    content = '请帮我根据下面的代码, 自动生成{desc}元素定位表达式并以json格式返回,格式为"by": "xpath", "value": ""\n{code}'.format(desc=desc, code=code)
    client = OpenAI(api_key='',
                    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
                    )

    completion = client.chat.completions.create(model="qwen-plus",
                                                messages=[
                                                    {"role": "system", "content": system_role_msg},
                                                    {"role": "user", "content": content}],
                                                response_format={"type": "json_object"})
    case_logs_obj.logs[-1]['logs'].append(
        {'title': formatter_log('INFO', 'AI原始返回'), 'value': completion.model_dump_json()})
    ai_response = json.loads(completion.model_dump_json())
    ai_loc_obj = json.loads(ai_response['choices'][0]['message']['content'])
    case_logs_obj.logs[-1]['logs'].append(
        {'title': formatter_log('INFO', 'AI自动识别元素'), 'value': f'AI生成定位表达式为：{str(ai_loc_obj)}'})
    return ai_loc_obj

class SeleniumBaseAction:

    def __init__(self, case_params: object, case_logs_obj: object, host, executor_id, plant_id, manager_obj, step_id):

        executor_obj = EnvWebExecutor.objects.get(id=executor_id)
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-software-rasterizer")
        chrome_options.add_argument("--disable-features=VizDisplayCompositor")
        chrome_options.add_argument('--ignore-certificate-errors')
        # chrome_options.add_argument('--no-sandbox')
        # if executor_obj.type != EnvWebExecutor.ExecutorType.StandAlone:

        self.plant_id = plant_id
        self.step_id = step_id
        self.manager_obj = manager_obj
        self.driver = webdriver.Remote(command_executor=executor_obj.url, options=chrome_options)
        self.driver.maximize_window()
        self.case_params = case_params
        self.case_logs_obj = case_logs_obj
        self.host = host
        self.code = None

    def __deal_cookies(self):
        if self.manager_obj.report_id:
            env_cookie_query = Cookies.objects.filter(plant=self.plant_id, is_delete=False, is_all_run=True)
        else:
            env_cookie_query = Cookies.objects.filter(plant=self.plant_id, is_delete=False, is_all_run=False,
                                                      create_by=self.manager_obj.user_id)
        env_cookie_obj = env_cookie_query[0] if env_cookie_query else None
        if env_cookie_obj:
            cookie_values, _ = lis2dict(env_cookie_obj.value, self.case_params, self.case_logs_obj, self.step_id, 'tmp')
            if env_cookie_obj.type == Cookies.CookieType.Cookie:
                self.driver.add_cookie(cookie_values)
            elif env_cookie_obj.type == Cookies.CookieType.Session:
                for session_key, session_value in cookie_values.items():
                    if isinstance(session_value, dict) or isinstance(session_value, list):
                        session_value = json.dumps(session_value)
                    self.driver.execute_script("sessionStorage.setItem(arguments[0], arguments[1]);",
                                               session_key, session_value)
            else:
                for local_key, local_value in cookie_values.items():
                    if isinstance(local_value, dict) or isinstance(local_value, list):
                        local_value = json.dumps(local_value)
                    self.driver.execute_script("localStorage.setItem(arguments[0], arguments[1]);",
                                               local_key, local_value)

    @staticmethod
    def __text(obj):
        return '【{}_{}_{}_{}】'.format(obj['plant_name'], obj['module_name'], obj['page_name'], obj['name'])

    def _quit(self):
        self.driver.quit()

    def sleep(self, obj: ElementSerializers, sleep_time: int = 5):
        """
        休眠等待时间
        sleep_time: 休眠时间, int, 非必填，默认5s
        return None
        """
        self.__save_png()
        time.sleep(sleep_time)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【sleep】执行成功'),
                                                    'value': f'休眠：{sleep_time}秒'})

    def execute_script(self, obj: ElementSerializers, script: str):
        """
        执行js脚本
        script: 执行的脚本, str, 必填
        return None
        """
        self.__save_png()
        self.driver.execute_script(script)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【execute_script】执行成功'),
                                                    'value': f'执行脚本：{script}'})

    def wait_element_located(self, obj: ElementSerializers, timeout: int = 5):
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


    def _update_loc(self, obj, web_loc_list, ai_loc_by, ai_loc_value):
        web_loc_list.append({'by': ai_loc_by, 'value': ai_loc_value})
        element_obj = Element.objects.get(id=obj['id'])
        element_obj.web = web_loc_list
        element_obj.save()

    def _get_driver_by_ai(self, obj, web_loc_list):
        try:
            ai_loc_obj = generate_loc_path_by_ai(obj['name'], self.code, self.case_logs_obj)
            ai_loc_by, ai_loc_value = ai_loc_obj['by'],  ai_loc_obj['value']
            driver_obj = self.driver.find_element(ai_loc_by, ai_loc_value)
            self._update_loc(obj, web_loc_list, ai_loc_by, ai_loc_value)
            return driver_obj
        except Exception:
            raise NoSuchElementException

    def find_element(self, obj: ElementSerializers, timeout: int = 5):
        """
        查找元素
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return None
        """
        web_loc_list = obj['web']
        self._update_page_content()
        for web_obj in web_loc_list:
            try:
                self.wait_element_located(web_obj, timeout)
                return self.driver.find_element(web_obj['by'], web_obj['value'])
            except TimeoutException:
                self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', f'等待{obj["name"]}元素出现失败'), 'value': f'定位方式：{web_obj["by"]}, 定位值：{web_obj["value"]}'})
                continue

        return self._get_driver_by_ai(obj, web_loc_list)

    def _update_page_content(self):
        self.code = self.driver.page_source
        self.code = re.search(r'<body.*?>.*?</body>', self.code, re.DOTALL).group()

    def get(self, obj: ElementSerializers, need_add_cookie: bool = False):
        """
        访问某个网址
        obj: 元素对象, 必填
        need_add_cookie: 是否需要添加Cookie，
        return: None
        """
        uri = self.__save_png()
        url = self.host + obj['page_url']
        if need_add_cookie:
            self.driver.get(url)
            self.__deal_cookies()
        self.driver.get(url)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get】执行成功'),
                                                    'value': f'访问网址：{url}', 'uri': uri})

    def click(self, obj: ElementSerializers, timeout: int = 5):
        """
        点击元素
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        self.find_element(obj, timeout).click()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【click】执行成功'),
                                                    'value': f'鼠标点击{self.__text(obj)}',
                                                    'uri': uri})

    def submit(self, obj: ElementSerializers, timeout: int = 5):
        """
        提交表单
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        self.find_element(obj, timeout).submit()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【submit】执行成功'),
                                                    'value': f'鼠标点击{self.__text(obj)}',
                                                    'uri': uri})

    def is_selected(self, obj: ElementSerializers, timeout: int = 5):
        """
        判断元素是否被选中
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: True 被选中 False 没有被选中
        """
        uri = self.__save_png()
        result = self.find_element(obj, timeout).is_selected()
        if result:
            self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【is_selected】执行成功'),
                                                        'value': '元素属于选中状态', 'uri': uri})
        else:
            self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【is_selected】执行成功'),
                                                        'value': '元素属于非选中状态', 'uri': uri})
        return result

    def __save_png(self):
        path_dir = os.path.join(settings.MEDIA_ROOT, f'{self.case_logs_obj.id}')
        file_name = uuid.uuid4()
        uri = settings.IMG_HOST + settings.MEDIA_URL + f'{self.case_logs_obj.id}' + f'/{file_name}.png'
        if not os.path.exists(path_dir):
            os.makedirs(path_dir, exist_ok=True)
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【send_keys】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_text】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_tag_name】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_attribute】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_alert_text】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【alert_accept】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【alert_dismiss】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【alert_dismiss】执行成功'),
                                                    'value': f'在弹框中输入：{value}', 'uri': uri})

    def add_cookie(self, obj: ElementSerializers, cookie_value: dict):
        """
        添加cookie
        obj: 元素对象, 必填
        cookie_value: cookie值， dict类型， 必填
        return: None
        """
        self.driver.add_cookie()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【add_cookie】执行成功'),
                                                    'value': f'添加cookie -> {cookie_value}】'})

    def get_cookie(self, obj: ElementSerializers, cookie_name: str):
        """
        获取cookie
        obj: 元素对象, 必填
        cookie_name: cookie名， str类型， 必填
        return: cookie的值
        """
        cookie = self.driver.get_cookie(cookie_name)
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_cookie】执行成功'),
                                                    'value': f'获取名为{cookie_name}的cookie值为 -> {cookie}'})
        return cookie

    def get_cookies(self, obj: ElementSerializers):
        """
        获取所有cookie
        obj: 元素对象, 必填
        return: list 所有cookie的值
        """
        cookies = self.driver.get_cookies()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_cookies】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【delete_cookie】执行成功'),
                                                    'value': f'删除名称为{cookie_name}的cookie'})

    def delete_cookies(self, obj: ElementSerializers):
        """
        删除所有cookie
        obj: 元素对象, 必填
        return: None
        """
        self.driver.delete_all_cookies()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【delete_cookies】执行成功'),
                                                    'value': '删除所有cookies'})

    def get_title(self, obj: ElementSerializers):
        """
        获取当前页面的标题
        obj: 元素对象, 必填
        return: str 当前页面的标题
        """
        uri = self.__save_png()
        title = self.driver.title
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_title】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【get_current_url】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【back】执行成功'),
                                                    'value': '返回浏览器上一页', 'uri': uri})

    def forward(self, obj: ElementSerializers):
        """
        前进
        obj: 元素对象, 必填
        return: None
        """
        uri = self.__save_png()
        self.driver.forward()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【forward】执行成功'),
                                                    'value': '返回浏览器下一页', 'uri': uri})

    def refresh(self, obj: ElementSerializers):
        """
        刷新
        obj: 元素对象, 必填
        return: None
        """
        uri = self.__save_png()
        self.driver.refresh()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【refresh】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【clear】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【move_to_element】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【double_click】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【context_click】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【drag_and_drop】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【switch_frame】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【exit_frame】执行成功'),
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
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【scroll_into_view】执行成功'),
                                                    'value': f'移动{self.__text(obj)}到可见区域', 'uri': uri})

    def select_by_label(self, obj: ElementSerializers, label_text: str, select: bool = True, timeout: int = 5):
        """
        通过下拉列表的文本选中某选项
        obj: 元素对象, 必填
        label_text: str, 下拉列表的文本值
        select: bool 默认是Ture，选中， False： 取消选中
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        if select:
            Select(self.find_element(obj, timeout)).select_by_visible_text(label_text)
            self.case_logs_obj.logs[-1]['logs'].append(
                {'title': formatter_log('INFO', 'Selenium关键字【select_by_label】执行成功'),
                 'value': f'在{self.__text(obj)}中选中下拉列表的文本值为{label_text}的选项',
                 'uri': uri})
        else:
            Select(self.find_element(obj, timeout)).deselect_by_visible_text(label_text)
            self.case_logs_obj.logs[-1]['logs'].append(
                {'title': formatter_log('INFO', 'Selenium关键字【select_by_label】执行成功'),
                 'value': f'在{self.__text(obj)}中取消选中下拉列表的文本值为{label_text}的选项',
                 'uri': uri})

    def select_by_value(self, obj: ElementSerializers, value: str, select: bool = True, timeout: int = 5):
        """
        通过下拉列表的值选中某选项
        obj: 元素对象, 必填
        value: str, 下拉列表的值
        select: bool 默认是Ture，选中， False： 取消选中
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        if select:
            Select(self.find_element(obj, timeout)).select_by_value(value)
            self.case_logs_obj.logs[-1]['logs'].append(
                {'title': formatter_log('INFO', 'Selenium关键字【select_by_value】执行成功'),
                 'value': f'在{self.__text(obj)}中选中下拉列表的值为{value}的选项',
                 'uri': uri})
        else:
            Select(self.find_element(obj, timeout)).deselect_by_value(value)
            self.case_logs_obj.logs[-1]['logs'].append(
                {'title': formatter_log('INFO', 'Selenium关键字【select_by_value】执行成功'),
                 'value': f'在{self.__text(obj)}中取消选中下拉列表的值为{value}的选项',
                 'uri': uri})

    def select_by_index(self, obj: ElementSerializers, index: int, select: bool = True, timeout: int = 5):
        """
        通过下拉列表的索引选中某选项
        obj: 元素对象, 必填
        index: int, 索引值
        select: bool 默认是Ture，选中， False： 取消选中
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        if select:
            Select(self.find_element(obj, timeout)).select_by_index(index)
            self.case_logs_obj.logs[-1]['logs'].append(
                {'title': formatter_log('INFO', 'Selenium关键字【select_by_index】执行成功'),
                 'value': f'在{self.__text(obj)}中选中下拉列表索引值为{index}的选项',
                 'uri': uri})
        else:
            Select(self.find_element(obj, timeout)).deselect_by_index(index)
            self.case_logs_obj.logs[-1]['logs'].append(
                {'title': formatter_log('INFO', 'Selenium关键字【select_by_index】执行成功'),
                 'value': f'在{self.__text(obj)}中取消选中下拉列表索引值为{index}的选项',
                 'uri': uri})

    def deselect_all(self, obj: ElementSerializers, timeout: int = 5):
        """
        取消所有选中项
        obj: 元素对象, 必填
        timeout: 超时时间, int, 非必填，默认5s
        return: None
        """
        uri = self.__save_png()
        Select(self.find_element(obj, timeout)).deselect_all()
        self.case_logs_obj.logs[-1]['logs'].append({'title': formatter_log('INFO', 'Selenium关键字【deselect_all】执行成功'),
                                                    'value': f'在{self.__text(obj)}中取消选中所有的选项',
                                                    'uri': uri})


selenium_actions = [{'id': key, 'name': key, 'script': inspect.getsource(value), 'params': get_function_params(value),
                     'desc': [new_str.strip() for new_str in value.__doc__.strip().split('\n')]}
                    for key, value in SeleniumBaseAction.__dict__.items()
                    if not key.startswith('_')]

selenium_func_map = {key: value for key, value in SeleniumBaseAction.__dict__.items()
                     if not key.startswith('_')}

selenium_func_doc = {key: [new_str.strip() for new_str in value.__doc__.strip().split('\n')]
                     for key, value in SeleniumBaseAction.__dict__.items()
                     if not key.startswith('_')}


def get_obj_params_value(element_id, env_id):
    data = ElementSerializers(Element.objects.all().get(id=element_id, is_delete=False)).data
    plant_id = data.get('plant_id')
    env_plant_obj = EnvPlant.objects.all().get(env=env_id, plant=plant_id, is_delete=False)
    return env_plant_obj.host, data, plant_id


def run_step_selenium(manager_obj, env_id, step, case_params, case_logs_obj, run_times):
    step_id = step['id']
    case_params.stepResponse[f'{step_id}']['runTimes'] = run_times
    replace_request_data = partial(replace_params_class_data, case_params, case_logs_obj)
    keyword = step['keyword']
    params_list, host = list(), None
    for params_obj in step['func_params']:
        if params_obj['type'] == 'EleObject':
            host, obj, plant_id = get_obj_params_value(params_obj['value'], env_id)
            params_list.append(obj)
        else:
            value = replace_request_data(str(params_obj['value']))
            value = replace_all_func_value(faker_function_map, value)
            if params_obj['type'] == 'Str':
                value = value
            elif params_obj['type'] == 'Int':
                value = int(value)
            elif params_obj['type'] == 'Float':
                value = float(value)
            elif params_obj['type'] == 'Bool':
                if value.upper() == "TRUE":
                    value = True
                else:
                    value = False
            else:
                value = ast.literal_eval(value)
            params_list.append(value)

    if host not in manager_obj.driver_manager and host is not None:
        manager_obj.driver_manager[host] = SeleniumBaseAction(case_params, case_logs_obj, host,
                                                              manager_obj.web_executor_id, plant_id, manager_obj, step_id)
    exec_and_return(manager_obj, step['setup'], case_logs_obj, formatter_log, case_params, sys_function)
    return_value = selenium_func_map[keyword](manager_obj.driver_manager[host], *params_list)
    case_params.stepResponse[f'{step_id}']['funcReturn'] = return_value
    exec_and_return(manager_obj, step['teardown'], case_logs_obj, formatter_log, case_params, sys_function)

    # 执行步骤的断言参数,如果步骤中有断言数据则忽略接口的断言数据
    loop_assert_by_check_list(step['check'], case_params, case_logs_obj)
