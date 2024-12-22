import string
import random
import time
from core.common import get_module_functions
from faker import Faker


_faker = Faker('zh-CN')


def faker_name():
    """
    函数作用: 用来生成一个人名
    函数参数名: 无
    返回值类型: Str,返回值样式: 王阳
    """
    return _faker.name()


def faker_phone():
    """
    函数作用: 用来生成手机号码
    函数参数名: 无
    返回值类型: Str,返回值样式: 18921862119
    """
    return _faker.phone_number()


def faker_area_code():
    """
    模拟电话区号
    """
    return _faker.phonenumber_prefix()


def faker_company():
    """
    模拟公司名称数据
    """
    return _faker.company()


def faker_address():
    """
    函数作用: 用来生成一个地址数据
    函数参数名: 无
    返回值类型: Str,返回值样式: 重庆市芳县海港陈街B座 416844
    """
    return _faker.address()


def faker_street():
    """
    模拟街道数据
    """
    return _faker.street_address()


def faker_text(max_nb_chars: int = 200, test: str = '200'):
    """
    函数作用: 用来生成一段文本内容
    函数参数名: max_nb_chars, 默认值: 200, 入数类型: Int, 备注: 不能小于5
    返回值类型: Str, 返回值样式: 一直评论在线控制作品怎么功能完全大小
    """
    return _faker.text(max_nb_chars=max_nb_chars)


def faker_words():
    """
    模拟几个词数据
    :return: list
    """
    return _faker.words()


def faker_province():
    """
    模拟省数据
    :return:
    """
    return _faker.province()


def faker_city():
    """
    模拟生成市，县
    :return:
    """
    return _faker.city()


def faker_district():
    """
    模拟生成市，县
    :return:
    """
    return _faker.district()


def faker_post_code():
    """
    生成邮政编码
    """
    return _faker.postcode()


faker_function_map = get_module_functions('core.system_function.faker')
faker_function_map.pop('get_module_functions')


faker_function_doc = {key: [new_str for new_str in value.__doc__.strip().split('\n')]
                      for key, value in faker_function_map.items()}

faker_function_list = [{"id": func_name, "name": func_name}
                       for func_name in faker_function_map.keys()]




