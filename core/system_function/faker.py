import inspect
import base64

from faker import Faker
from Crypto.Cipher import PKCS1_v1_5
from core.common import get_module_functions
from Crypto.PublicKey import RSA


_faker = Faker('zh-CN')


def faker_encrypt_pwd(password: str ='pwd', base64_key: str ='key'):
    """
    函数作用: aes加密算法
    函数参数名: password, 默认值: pwd, 入数类型: str
    函数参数名: base64_key, 默认值: key, 入数类型: str
    返回值类型: Str, 返回值样式: 1
    """
    base64_key = base64_key.strip()
    print(base64_key, 'tests')
    key_der = base64.b64decode(base64_key)
    pem_key = (
            "-----BEGIN PUBLIC KEY-----\n" +
            base64.b64encode(key_der).decode('utf-8') + "\n" +
            "-----END PUBLIC KEY-----"
    )
    key = RSA.import_key(pem_key)
    cipher = PKCS1_v1_5.new(key)
    encrypted = cipher.encrypt(password.encode('utf-8'))

    return base64.b64encode(encrypted).decode('utf-8')


def faker_random_digit():
    """
    函数作用: 随机生成0-9的整数
    函数参数名: 无
    返回值类型: Int,返回值样式: 1
    """
    return _faker.random_digit()


def faker_random_digit_not_null():
    """
    函数作用: 随机生成1-9的整数
    函数参数名: 无
    返回值类型: Int,返回值样式: 9
    """
    return _faker.random_digit_not_null()


def faker_random_digit_or_empty():
    """
    函数作用: 随机生成0-9的整数或空值
    函数参数名: 无
    返回值类型: Int或Str,返回值样式: 9或‘’
    """
    return _faker.random_digit_or_empty()


def faker_random_int(min_value: int = 0, max_value: int = 100, step: int = 1):
    """
    函数作用: 在最小值和最大值之间生成随机整数
    函数参数名: min_value, 默认值: 0, 入数类型: Int
    函数参数名: max_value, 默认值: 100, 入数类型: Int
    函数参数名: step, 默认值: 1, 入数类型: Int
    返回值类型: Int,返回值样式: 100
    """
    return _faker.random_int(min=min_value, max=max_value, step=step)


def faker_random_letter():
    """
    函数作用: 在[a-zA-Z]中随机生成一个字符串
    函数参数名: 无
    返回值类型: Str,返回值样式: H
    """
    return _faker.random_letter()


def faker_random_letters(length: int = 10):
    """
    函数作用: 在[a-zA-Z]中随机生成一个字符串列表
    函数参数名: 无
    返回值类型: List,返回值样式: [a,b,c]
    """
    return _faker.random_letters(length=length)


def faker_name():
    """
    函数作用: 用来生成一个人名
    函数参数名: 无
    返回值类型: Str,返回值样式: 王阳
    """
    return _faker.name()


def faker_country():
    """
    函数作用: 生成一个国家名
    函数参数名: 无
    返回值类型: Str,返回值样式: 中国
    """
    return _faker.country()


def faker_phone():
    """
    函数作用: 用来生成手机号码
    函数参数名: 无
    返回值类型: Str,返回值样式: 18921862119
    """
    return _faker.phone_number()


def faker_phonenumber_prefix():
    """
    函数作用: 用来生成区号
    函数参数名: 无
    返回值类型: Str,返回值样式: 186
    """
    return _faker.phonenumber_prefix()


def faker_company():
    """
    函数作用: 返回一个公司名称
    函数参数名: 无
    返回值类型: Str,返回值样式: 艾提科信信息有限公司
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
    函数作用: 返回一个街道地址
    函数参数名: 无
    返回值类型: Str,返回值样式: 林街K座
    """
    return _faker.street_address()


def faker_text(max_nb_chars: int = 200):
    """
    函数作用: 用来生成一段文本内容
    函数参数名: max_nb_chars, 默认值: 200, 入数类型: Int, 备注: 不能小于5
    返回值类型: Str, 返回值样式: 一直评论在线控制作品怎么功能完全大小
    """
    return _faker.text(max_nb_chars=max_nb_chars)


def faker_words():
    """
    函数作用: 返回一个街道地址
    函数参数名: 无
    返回值类型: List,返回值样式: ['如何', '女人', '虽然']
    """
    return _faker.words()


def faker_province():
    """
    函数作用: 返回一个省名称
    函数参数名: 无
    返回值类型: Str,返回值样式: 山西省
    """
    return _faker.province()


def faker_city():
    """
    函数作用: 返回一个城市名称
    函数参数名: 无
    返回值类型: Str,返回值样式: 哈尔滨县
    """
    return _faker.city()


def faker_district():
    """
    函数作用: 返回一个地区名称
    函数参数名: 无
    返回值类型: Str,返回值样式: 大兴
    """
    return _faker.district()


def faker_post_code():
    """
    函数作用: 返回一个邮政编码
    函数参数名: 无
    返回值类型: Str,返回值样式: 171037
    """
    return _faker.postcode()


def faker_domain_name():
    """
    函数作用: 返回一个域名
    函数参数名: 无
    返回值类型: Str,返回值样式: qiao.cn
    """
    return _faker.domain_name()


def faker_email():
    """
    函数作用: 返回一个邮箱地址
    函数参数名: 无
    返回值类型: Str,返回值样式: longping@example.com
    """
    return _faker.email()


def faker_ipv4():
    """
    函数作用: 返回一个ipv4地址
    函数参数名: 无
    返回值类型: Str,返回值样式: 210.30.213.96
    """
    return _faker.ipv4()


def faker_job():
    """
    函数作用: 返回一个工作职称
    函数参数名: 无
    返回值类型: Str,返回值样式: 贸易/外贸专员/助理
    """
    return _faker.job()


def faker_user_name():
    """
    函数作用: 返回一个用户名
    函数参数名: 无
    返回值类型: Str,返回值样式: gang84
    """
    return _faker.user_name()


def faker_password(length: int = 10):
    """
    函数作用: 返回一个用户名
    函数参数名: length, 默认值: 10, 入数类型: Int, 密码长度
    返回值类型: Str,返回值样式: T^2R5Q9nQ^
    """
    return _faker.password(length=10)


faker_function_map = get_module_functions('core.system_function.faker')
faker_function_map.pop('get_module_functions')


faker_function_doc = {key: [new_str for new_str in value.__doc__.strip().split('\n')]
                      for key, value in faker_function_map.items()}

faker_function_doc_two = {key: inspect.getsource(value) for key, value in faker_function_map.items()}

faker_function_list = [{"id": func_name, "name": func_name}
                       for func_name in faker_function_map.keys()]




