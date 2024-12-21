import string
import random
import time
from core.common import get_module_functions
from faker import Faker


_faker = Faker('zh-CN')


def faker_name():
    """
    模拟人姓名数据
    """
    return _faker.name()


def faker_phone():
    """
    模拟收集号码数据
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
    函数参数：无
    返回值类型: Str
    比如: 重庆市芳县海港陈街B座 416844
    """
    return _faker.address()


def faker_street():
    """
    模拟街道数据
    """
    return _faker.street_address()


def faker_text(max_nb_chars=200):
    """
    模拟文本数据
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


def faker_code(length=18):
    """
    返回字母数字18位字符串
    """
    return ''.join(random.choices(string.digits + string.ascii_letters, k=length))


def faker_post_code():
    """
    生成邮政编码
    """
    return _faker.postcode()


faker_function_map = get_module_functions('core.system_function.faker')
faker_function_map.pop('get_module_functions')


faker_function_doc = {key: [new_str.strip() for new_str in value.__doc__.strip().split('\n')]
                      for key, value in faker_function_map.items()}

faker_function_list = [{"id": func_name, "name": func_name}
                       for func_name in faker_function_map.keys()]


if __name__ == '__main__':
    faker_address()


