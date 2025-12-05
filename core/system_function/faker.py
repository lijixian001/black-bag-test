import inspect
import json
import importlib
from hashlib import md5, sha1, sha256
from base64 import b64decode, b64encode
from urllib.parse import quote, unquote, quote_plus, unquote_plus
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256, MD5, SHA1
from faker import Faker
from Crypto.Cipher import PKCS1_v1_5
from Crypto.PublicKey import RSA
from core.step_model import action_group
from core.com.enum_obj import ParamsTypeMap

_faker = Faker('zh-CN')

MAX_ENCRYPT_BLOCK = 117  # RSA with PKCS1_v1_5 can encrypt 117 bytes at a time for 1024-bit key

MAX_DECRYPT_BLOCK = 128  # RSA 1024-bit密钥解密块大小


def _get_function_params(function_name):
    """
    获取函数名,函数参数类型,函数参数默认值
    """
    a = inspect.signature(function_name).parameters
    print(function_name, 'hah')
    func_desc = [new_str for new_str in function_name.__doc__.strip().split('\n')]

    params_list = []
    index = 0
    for name, param in a.items():
        if name == 'self':
            continue
        params_info = dict()
        params_info['function_name'] = function_name.__name__
        params_info['explain'] = func_desc[index + 1][len(name) + 1:]
        params_info['name'] = name
        print(param.annotation, name,  'hahh')
        params_info['type'] = ParamsTypeMap[param.annotation]
        # 判断参数是否有默认值
        if param.default != param.empty:
            params_info['value'] = str(param.default)
        else:
            params_info['value'] = None
        index = index + 1
        params_list.append(params_info)
    return params_list


def _get_module_functions(module_path):
    return dict(inspect.getmembers(importlib.import_module(module_path), inspect.isfunction))


def rsa_public_encrypt_pem(data: str = 'pwd', base64_key: str = 'key'):
    """
    函数作用: aes加密算法
    函数参数名: data, 默认值: pwd, 入数类型: str
    函数参数名: base64_key, 默认值: key, 入数类型: str
    返回值类型: Str, 返回值样式: 1
    """
    base64_key = base64_key.strip()
    key_der = b64decode(base64_key)
    pem_key = (
            "-----BEGIN PUBLIC KEY-----\n" +
            b64encode(key_der).decode('utf-8') + "\n" +
            "-----END PUBLIC KEY-----"
    )
    key = RSA.import_key(pem_key)
    cipher = PKCS1_v1_5.new(key)
    encrypted = cipher.encrypt(data.encode('utf-8'))

    return b64encode(encrypted).decode('utf-8')


def rsa_private_decrypt(private_key: str, data: str):
    """
    rsa使用私钥解密数据
    :param data: Base64编码的加密数据
    :param private_key: Base64编码的私钥
    :return: 解密后的字符串
    :raises: RuntimeError 如果解密失败
    """
    try:
        encrypted_data = b64decode(data)
        private_key_obj = RSA.import_key(b64decode(private_key))

        # 创建解密器
        cipher = PKCS1_v1_5.new(private_key_obj)

        # 分段解密
        input_len = len(encrypted_data)
        offset = 0
        decrypted_parts = []

        while input_len - offset > 0:
            if input_len - offset > MAX_DECRYPT_BLOCK:
                chunk = encrypted_data[offset:offset + MAX_DECRYPT_BLOCK]
            else:
                chunk = encrypted_data[offset:input_len]
            decrypted_part = cipher.decrypt(chunk, None)
            if decrypted_part is None:
                raise ValueError("解密失败")

            decrypted_parts.append(decrypted_part)
            offset += MAX_DECRYPT_BLOCK
        return b''.join(decrypted_parts).decode()
    except Exception as e:
        raise RuntimeError("解密失败")


def rsa_public_encrypt(public_key: str = '', data: str = ''):
    """
    使用rsa公钥加密字符串数据
    :param data: 要加密的字符串
    :param public_key: Base64编码的公钥
    :return: Base64编码的加密结果
    """
    # 解码Base64公钥并重建公钥对象
    pub_key = RSA.import_key(b64decode(public_key))

    # 创建加密器
    cipher = PKCS1_v1_5.new(pub_key)

    # 分段加密
    input_len = len(data.encode())
    offset = 0
    encrypted_parts = []

    while input_len - offset > 0:
        if input_len - offset > MAX_ENCRYPT_BLOCK:
            chunk = data[offset:offset + MAX_ENCRYPT_BLOCK]
        else:
            chunk = data[offset:input_len]

        encrypted_part = cipher.encrypt(chunk)
        encrypted_parts.append(encrypted_part)
        offset += MAX_ENCRYPT_BLOCK

    return b64encode(b''.join(encrypted_parts)).decode('utf-8')


def _get_sign_content(sorted_param):
    """
    将字典按键排序后生成字符串（类似Java的LinkedHashMap.toString()格式）

    :param sorted_param: 输入的字典
    :return: 排序后的字符串表示，格式如 "{key1=value1, key2=value2}"
    """
    # 过滤None值并转换为字符串
    filtered_params = {k: str(v) for k, v in sorted_param.items() if v is not None}

    # 按键排序
    sorted_items = sorted(filtered_params.items(), key=lambda x: x[0])

    # 生成Java风格的字符串
    content = ", ".join(f"{k}={v}" for k, v in sorted_items)
    return f"{{{content}}}"


def rsa_private_sign(private_key: str = '', data: dict = {}, algorithm: str = 'md5'):
    """
    使用私钥对数据进行签名
    :param data: 要签名的字符串数据
    :param private_key: Base64编码的私钥
    :param algorithm 签名算法 默认md5/sha1/sha256
    :return: Base64编码的签名结果
    :raises: RuntimeError 如果签名失败
    """
    try:
        data = _get_sign_content(data)
        # 解码Base64私钥并重建私钥对象
        private_key = b64decode(private_key)
        private_key_obj = RSA.import_key(private_key)

        # 创建哈希对象
        if algorithm == 'md5':
            hash_obj = MD5.new(data.encode())
        elif algorithm == 'sha2':
            hash_obj = SHA1.new(data.encode())
        else:
            hash_obj = SHA256.new(data.encode())

        # 使用PKCS#1 v1.5方案进行签名
        signer = pkcs1_15.new(private_key_obj)
        signature = signer.sign(hash_obj)
        return b64encode(signature).decode()
    except Exception as e:
        raise RuntimeError("签名失败")


"""
faker_base
"""


def faker_bothify(text: str = '## ??', letters: str = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    """
    功能：生成一个字符串，其中 text 参数中的每个占位符将根据以下规则被替换：
    井号 (#): 将被替换为一个随机数字 (0 到 9)。
    百分号 (%): 将被替换为一个随机非零数字 (1 到 9)。
    美元符号 ($): 将被替换为一个随机的大于二的数字 (2 到 9)。
    感叹号 (!): 将被替换为一个随机数字或空字符串 (即可能被移除)。
    At 符号 (@): 将被替换为一个随机非零数字或空字符串 (即可能被移除)。
    问号 (?): 将被替换为 letters 参数中的一个随机字符。
    参数说明：
        text: str = '## ??': 包含占位符的输入字符串。默认值为 '## ??' (两个数字后跟一个空格和两个字母)。
        letters: str = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ': 指定当替换问号 (?) 时，从中随机选取字符的字符集。默认包含所有大小写 ASCII 字母
    """
    return _faker.bothify()


def faker_hexify(text: str = '^^^^', upper: bool = False):
    """
    功能：生成一个字符串，将 text 参数中的每个脱字符 (^) 替换为一个随机的十六进制字符。
    参数说明：
        text: str = '^^^^': 包含脱字符 (^) 占位符的输入字符串。默认值为 '^^^^' (四个十六进制字符占位符)。
        upper: bool = False: 控制输出十六进制字符的大小写。
        False (默认): 输出使用小写十六进制字符 (a-f)。
        True: 输出使用大写十六进制字符 (A-F)。
    返回值： str - 替换后的字符串。
    """
    return _faker.hexify(text=text, upper=upper)


def faker_language_code():
    """
    功能：生成一个随机的 i18n（国际化）语言代码（例如：en）
    language_code() → str
    """
    return _faker.language_code()


def faker_lexify(text: str = '????', letters: str = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    """
    功能：生成一个字符串，将 text 参数中的每个问号 (?) 替换为 letters 参数中的一个随机字符。
    参数说明：
        text: str = '????': 包含问号 (?) 占位符的输入字符串。默认值为 '????' (四个字母占位符)。
        letters: str = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ': 指定当替换问号 (?) 时，从中随机选取字符的字符集。默认包含所有大小写 ASCII 字母 (a-z, A-Z)。
    返回值： str - 替换后的字符串。
    """
    return _faker.lexify(text=text, letters=letters)


def faker_locale():
    """
    功能：生成一个随机的、以下划线连接的 i18n（国际化）区域代码（例如：en_US）。
    """
    return _faker.locale()


def faker_numerify(text: str = '###'):
    """
    功能： 生成一个字符串，将 text 参数中的每个占位符根据以下规则替换为随机数字或空字符串：
    井号 (#): 替换为一个随机数字 (0 到 9)。
    百分号 (%): 替换为一个随机非零数字 (1 到 9)。
    美元符号 ($): 替换为一个随机的大于二的数字 (2 到 9)。
    感叹号 (!): 替换为一个随机数字或空字符串 (即可能被移除)。
    At 符号 (@): 替换为一个随机非零数字或空字符串 (即可能被移除)。
    参数说明：
        text: str = '###': 包含数字占位符的输入字符串。默认值为 '###' (三个随机数字占位符)。
    返回值： str - 替换后的字符串。
    """
    return _faker.numerify(text=text)


def faker_random_choices(elements: str = 'abc', length: int = 3):
    """
    功能： 生成一个列表，其中的对象是从 elements 参数中有放回地随机抽取的。
    参数说明：
        elements: 提供抽样来源的集合或加权字典。可以是：默认值为 ('a', 'b', 'c')。
        length: int  指定要生成的随机序列的长度。
        如果提供整数 n，则返回包含 n 个元素的列表。
    返回值： Sequence[T] - 包含随机抽取元素的序列（列表）。
    """
    return _faker.random_choices(elements=elements, length=length)


def faker_random_digit():
    """
    功能：生成一个随机数字（范围从 0 到 9）。
    返回值：int - 一个介于 0（包含）和 9（包含）之间的随机整数
    """
    return _faker.random_digit()


def faker_random_digit_above_two():
    """
    功能：生成一个大于二的随机数字（范围从 2 到 9）。
    返回值：int - 一个介于 2（包含） 和 9（包含） 之间的随机整数。
    """
    return _faker.random_digit_above_two()


def faker_random_digit_not_null():
    """
    功能： 生成一个非零的随机数字（范围从 1 到 9）。
    返回值： int - 一个介于 1（包含） 和 9（包含） 之间的随机整数。
    """
    return _faker.random_digit_not_null()


def faker_random_digit_not_null_or_empty():
    """
    功能： 生成一个随机的非零数字 (1 到 9) 或一个空字符串。
    返回值： int | str - 返回值有两种可能：
        一个介于 1（包含） 和 9（包含） 之间的随机整数 (int)，或者
        一个空字符串 (str，即 '')。
    """
    return _faker.random_digit_not_null_or_empty()


def faker_random_digit_or_empty():
    """
    功能： 生成一个随机的数字 (0 到 9) 或一个空字符串。
    返回值： int | str - 返回值有两种可能：
        一个介于 0（包含） 和 9（包含） 之间的随机整数 (int)，或者
        一个空字符串 (str，即 '')。
    """
    return _faker.random_digit_or_empty()


def faker_random_element(elements: str = 'abc'):
    """
    功能： 从 elements 参数中随机抽取一个对象。
    参数说明：
        elements: 提供抽样来源的字符串。可以是：默认值为 abc。
    返回值： T - 从 elements 中随机抽取的单个元素。返回值的类型 (T) 与输入集合中元素的类型一致
    """
    return _faker.random_element(elements=elements)


def faker_random_elements(elements: str = 'abc', length: int = 3, unique: bool = False):
    """
    功能： 从 elements 参数中生成一个随机抽样对象列表。
    参数说明：
        elements (抽样来源):str 默认值为 abc。
        length: int (列表长度):指定要生成的随机序列的长度 (n)。
        unique: bool = False (唯一性/抽样方式):
        unique=False (默认): 进行有放回随机抽样 (random sampling with replacement)。同一个元素可以被多次抽中（即在结果列表中出现多次）。
        unique=True: 进行无放回随机抽样 (random sampling without replacement)。同一个元素最多只能在结果列表中出现一次（元素在结果中是唯一的）。
    重要限制: 如果 unique=True，则 length 的值不能大于 elements 中的元素数量（因为不可能无重复地抽取比总元素数还多的元素）。
    """
    return _faker.random_elements(elements=elements, length=length, unique=unique, use_weighting=None)


def faker_random_int(min_value: int = 0, max_value: int = 9999, step: int = 1):
    """
    功能： 在指定的最小值 (min) 和最大值 (max) 之间（包含两端），按照给定的步长 (step) 生成一个随机整数。
    参数说明：
        min: int = 0: 随机整数范围的下限（包含）。默认值为 0。
        max: int = 9999: 随机整数范围的上限（包含）。默认值为 9999。
        step: int = 1: 生成随机数的步长（增量）。默认值为 1。
        该值必须是一个正整数。
        它定义了从 min 到 max 范围内有效候选数的间隔（例如，step=2 时只生成偶数或奇数，取决于 min）。
    返回值： int - 满足 min <= random_number <= max 且 (random_number - min) % step == 0 的随
    """
    return _faker.random_int(min=min_value, max=max_value, step=step)


def faker_random_letter():
    """
    功能：生成一个随机的 ASCII 字母（a-z 或 A-Z）。
    返回值： str - 一个随机的大写或小写英文字母组成的单字符字符串。
    """
    return _faker.random_letter()


def faker_random_letters(length: int = 16):
    """
    功能： 生成一个包含指定数量 (length) 的随机 ASCII 字母（a-z 和 A-Z）的列表。
    参数说明：
        length: int = 16: 指定要生成的字母数量（即列表长度）。默认值为 16。
    返回值： Sequence[str] - 一个包含 length 个随机字母字符串的序列（通常为列表）。每个元素是单
    """
    return _faker.random_letters(length=length)


def faker_random_lowercase_letter():
    """
    功能：生成一个随机的小写 ASCII 字母（a 到 z）。
    返回值：str - 一个随机的小写英文字母组成的单字符字符串。
    """
    return _faker.random_lowercase_letter()


def faker_random_number(digits: int = 1, fix_len: bool = False):
    """
    功能： 根据以下规则生成一个随机整数：
    digits 参数处理：
        如果 digits 为 None (默认)，则其值会被设置为 1 到 9 之间的随机整数。
        如果显式指定 digits (正整数)，则使用该值作为数字位数基准。
    fix_len 参数行为：
        fix_len=False (默认)： 生成不超过 digits 位数的随机整数。
        范围从 1 到 10^digits - 1 (即最小为 1 位，最大为 digits 位的最大数)。
        例如：digits=3 可能生成 5 (1位)、42 (2位) 或 789 (3位)。
        fix_len=True： 生成严格等于 digits 位数的随机整数。
        范围从 10^(digits-1) 到 10^digits - 1。
        例如：digits=3 只会生成 100 到 999 之间的数 (始终是3位数)。
    """
    return _faker.random_number(digits=digits, fix_len=fix_len)


def faker_random_uppercase_letter():
    """
    功能：生成一个随机的大写 ASCII 字母（A 到 Z）。
    返回值：str - 一个随机的大写英文字母组成的单字符字符串。
    """
    return _faker.random_uppercase_letter()


def faker_random_sample(elements: str = 'abc', length: int = 3):
    """
    功能： 从 elements 参数中生成一个无放回随机抽样的对象列表（即每个元素在结果中最多出现一次）。
    参数说明：
        elements: 提供抽样来源的字符串。默认值为 abc。
        length: int 指定要生成的随机序列的长度。
        如果提供整数 n，则返回包含 n 个元素的列表。
    重要限制： length 的值不能大于 elements 中的元素数量（因为不可能无重复地抽取比总元素数还多的元素）。
    返回值： Sequence[T] - 包含随机抽取元素的序列（列表），其中每个元素都是唯一的
    """
    return _faker.random_sample(elements=elements, length=length)


def faker_randomize_nb_elements(number: int = 10, le: bool = False, ge: bool = False, min: int = 1, max: int = 10):
    """
    功能： 生成一个接近给定数字 number 的随机整数，遵循以下规则：
    基本范围规则：
        le=False (默认)： 允许生成最高达 number 的 140% 的值（即上限为 1.4 * number）。
        le=True： 生成上限被限制在 100% 的 number（即不超过 number）。
        ge=False (默认)： 允许生成最低至 number 的 60% 的值（即下限为 0.6 * number）。
        ge=True： 生成下限被限制在 100% 的 number（即不低于 number）。
        最小值/最大值钳制规则：
        如果提供了数值型 min 参数，则任何小于 min 的生成值将被钳制（clamp） 到 min。
        如果提供了数值型 max 参数，则任何大于 max 的生成值将被钳制（clamp） 到 max。
    特殊情况规则：
        如果 le=True 且 ge=True，则无论 min 和 max 的值如何，函数将直接返回 number。
    参数说明：
        number: int = 10: 基准数字，用于计算随机范围的中心点。默认值为 10。
        le: bool = False: 控制是否限制上限不超过 number。
        ge: bool = False: 控制是否限制下限不低于 number。
        min: int | None = None: 生成值的绝对最小值（钳制下限）。如果为 None，则不应用此钳制。
        max: int | None = None: 生成值的绝对最大值（钳制上限）。如果为 None，则不应用此钳制。
    返回值： int - 根据上述规则生成的随机整数。
    """
    return _faker.randomize_nb_elements(number=number, le=le, ge=ge, min=min, max=max)


"""
faker_address
"""


def faker_address():
    """
    功能: 用来生成一个地址数据
    返回值类型: Str,返回值样式: 重庆市芳县海港陈街B座 416844
    """
    return _faker.address()


def faker_building_number():
    """
    功能: 返回一个表示建筑物门牌号的字符串
    返回值类型: Str,返回值样式: 791
    """
    return _faker.building_number()


def faker_city():
    """
    功能: 返回一个表示城市名称的字符串。
    返回值类型: Str,返回值样式: 哈尔滨县
    """
    return _faker.city()


def faker_city_suffix():
    """
    功能: 一个表示城市名称常见后缀的字符串
    返回值类型: Str,返回值样式: 市/县
    """
    return _faker.city_suffix()


def faker_country():
    """
    功能: 一个表示国家名称的字符串。
    返回值类型: Str,返回值样式: 中国
    """
    return _faker.country()


def faker_country_code(representation: str = 'alpha-2'):
    """
    功能： 根据指定的表示格式 (representation) 生成 ISO 3166-1 标准的国家代码。
    输出特点：
        默认情况下（不传参数或 representation='alpha-2'）返回两位字母代码 (如 CN, US, GB)。
        指定 representation='alpha-3' 时返回三位字母代码 (如 CHN, USA, GBR)。
    """
    return _faker.country_code(representation=representation)


def faker_current_country():
    """
    功能：返回一个表示当前所在国家名称的字符串。eg：People's Republic of China
    """
    return _faker.current_country()


def faker_current_country_code():
    """
    功能：一个表示当前所在国家代码的字符串（通常为 ISO 3166-1 alpha-2 标准的两位字母代码）eg:CN
    """
    return _faker.current_country_code()


def faker_postcode():
    """
    功能: 生成一个随机的、符合特定国家或地区格式的邮政编码。eg:171037
    返回值类型: Str, eg:171037
    """
    return _faker.postcode()


def faker_street_address():
    """
    功能: 一个表示街道级别地址的字符串（通常包含门牌号和街道名称）
    返回值类型: Str, eg: 林街K座
    """
    return _faker.street_address()


def faker_street_name():
    """
    功能: 一个表示街道名称的字符串（不包含门牌号）
    返回值类型: Str, eg: 林街
    """
    return _faker.street_name()


def faker_street_suffix():
    """
    功能: 一个表示街道名称常见类型后缀的字符串
    返回值类型: Str, eg: 街
    """
    return _faker.street_suffix()


"""
faker_automotive
"""


def faker_license_plate():
    """
    功能: 生成符合特定国家或地区格式的随机车辆牌照（车牌号）
    返回值类型: Str, eg: 陕X-94236
    """
    return _faker.license_plate()


def faker_vin():
    """
    功能: 一个表示车辆识别码 (VIN) 的字符串。
    返回值类型: Str, eg: JEX6RM4S11G9L2N4R
    """
    return _faker.vin()


"""
faker_bank
"""


def faker_aba():
    """
    功能: 一个符合美国银行家协会 (ABA) 标准的 9 位路由号码字符串。
    返回值类型: Str, eg: 096155192
    """
    return _faker.aba()


def faker_bank_country():
    """
    功能: 生成代表银行机构注册地或主要运营国家的标准国家代码
    返回值类型: Str, eg: GB
    """
    return _faker.bank_country()


def faker_bban():
    """
    功能: 生成符合各国银行标准的随机基本银行账号（Basic Bank Account Number）
    返回值类型: Str, eg: OSPU3903149782402
    """
    return _faker.bban()


def faker_iban():
    """
    功能: 生成符合 ISO 13616 标准的随机国际银行账号（International Bank Account Number）
    返回值类型: Str, eg: GB84MYNB48764759382421
    """
    return _faker.iban()


"""
faker_phone_number
"""


def faker_country_calling_code():
    """
    功能: 生成一个随机的 国际电话区号（国家呼叫代码）
    返回值类型: Str, eg: +86
    """
    return _faker.country_calling_code()


def faker_msisdn():
    """
    功能: 表示国际格式手机号码的字符串（纯数字，无分隔符）
    返回值类型: Str, eg: 5314630552163
    """
    return _faker.msisdn()


def faker_phone_number():
    """
    功能: 生成一个电话号码字符串
    返回值类型: Str, eg: 18888888888
    """
    return _faker.phone_number()


"""
faker_person
"""


def faker_ssn():
    """
    功能: 生成身份证号码
    返回值类型: Str, eg: 411103196304014858
    """
    return _faker.ssn()


def faker_first_name():
    """
    功能: 生成 通用的中文名字（不区分性别）
    返回值类型: Str, eg: 淑英
    """
    return _faker.first_name()


def faker_first_name_female():
    """
    功能: 生成 通用的中文女性名字
    返回值类型: Str, eg: 淑英
    """
    return _faker.first_name_female()


def faker_first_name_male():
    """
    功能: 生成 通用的中文男性名字
    返回值类型: Str, eg: 志强
    """
    return _faker.first_name_male()


def faker_language_name():
    """
    功能: 生成一个随机的 国际化语言名称（符合 i18n 标准的语言名称）。
    返回值类型: Str, eg: Herero
    """
    return _faker.language_name()


def faker_last_name():
    """
    功能: 生成常见中文姓氏
    返回值类型: Str, eg: 黄
    """
    return _faker.last_name()


def faker_last_name_female():
    """
    功能: 生成常见女性中文姓氏
    返回值类型: Str, eg: 黄
    """
    return _faker.last_name_female()


def faker_last_name_male():
    """
    功能: 生成常见男性中文姓氏
    返回值类型: Str, eg: 黄
    """
    return _faker.last_name_male()


def faker_name():
    """
    功能: 生成常见中文姓名
    返回值类型: Str, eg: 黄
    """
    return _faker.name()


def faker_name_female():
    """
    功能: 生成常见女性中文姓名
    返回值类型: Str, eg: 黄
    """
    return _faker.name_female()


def faker_name_male():
    """
    功能: 生成常见男性中文姓名
    返回值类型: Str, eg: 黄
    """
    return _faker.name_male()


"""
faker_company
"""


def faker_bs():
    """
    功能: 生成随机的 商业术语短语（Business Speak），模仿企业场景中的专业术语表达
    返回值类型: Str, eg: brand web-enabled platforms
    """
    return _faker.bs()


def faker_catch_phrase():
    """
    功能: 生成随机的 产品宣传口号（Catch Phrase），即简短有力的广告语或产品标语
    返回值类型: Str, eg: Robust 6thgeneration function
    """
    return _faker.catch_phrase()


def faker_company():
    """
    功能: 生成公司名称
    返回值类型: Str, eg: 同兴万点信息有限公司
    """
    return _faker.company()


def faker_company_suffix():
    """
    功能: 生成公司名称后缀
    返回值类型: Str, eg: 信息有限公司
    """
    return _faker.company_suffix()


"""
faker_job
"""


def faker_job():
    """
    功能: 随机生成工作名称
    返回值类型: Str, eg: 叉车司机
    """
    return _faker.job()


"""
faker_date_time
"""


def faker_date(pattern: str = '%Y-%m-%d', end_datetime: str = 'None'):
    """
    功能: 生成一个 1970年1月1日至指定结束日期 之间的随机日期字符串。
    pattern: str 默认值 '%Y-%m-%d'
    end_datetime:
        +1d = 加1天
        +2m = 加2个月
        +3y = 加3年
        -1w = 减1周（过去1周）
    返回值类型: Str, eg: 1978-06-30
    """
    end_datetime = None if end_datetime == 'None' else end_datetime
    return _faker.date(pattern=pattern, end_datetime=end_datetime)


def faker_date_between(start_date: str = 'today', end_date: str = 'today', pattern: str = '%Y-%m-%d'):
    """
    功能: 在开始时间和结束时间随机返回一个日期数据
    start_date: str 默认值 'today'
        +1d = 加1天
        +2m = 加2个月
        +3y = 加3年
        -1w = 减1周（过去1周）
    end_datetime:  str 默认值 'today'
        +1d = 加1天
        +2m = 加2个月
        +3y = 加3年
        -1w = 减1周（过去1周）
    pattern: str 默认值 '%Y-%m-%d'
    返回值类型: Str, eg: 1978-06-30
    """
    return _faker.date_between(start_date=start_date, end_date=end_date).strftime(pattern)


def faker_date_this_month(before_today: bool = True, after_today: bool = False, pattern: str = '%Y-%m-%d'):
    """
    功能: 获取 当前月份内 的随机日期对象。
    before_today: bool 默认值 True 是否包含今天之前的日期
    after_today:  bool 默认值 False 是否包含今天之后的日期
    pattern: str 默认值 '%Y-%m-%d'
    返回值类型: Str, eg: 2025-06-30
    """
    return _faker.date_this_month(before_today=before_today, after_today=after_today).strftime(pattern)


def faker_date_this_year(before_today: bool = True, after_today: bool = False, pattern: str = '%Y-%m-%d'):
    """
    功能: 获取 当前年份内 的随机日期对象。
    before_today: bool 默认值 True 是否包含今天之前的日期
    after_today:  bool 默认值 False 是否包含今天之后的日期
    pattern: str 默认值 '%Y-%m-%d'
    返回值类型: Str, eg: 2025-06-30
    """
    return _faker.date_this_year(before_today=before_today, after_today=after_today).strftime(pattern)


def faker_date_time(end_datetime: str = 'None', pattern: str = '%Y-%m-%d %H-%M-%S'):
    """
    功能: 获取 1970年1月1日至指定结束时间 之间的随机 日期时间字符串（包含时间部分）
    pattern: str 默认值 '%Y-%m-%d %H-%M-%S'
    end_datetime:
        +1d = 加1天
        +2m = 加2个月
        +3y = 加3年
        -1w = 减1周（过去1周）
    返回值类型: Str, eg: 1978-06-30
    """
    end_datetime = None if end_datetime == 'None' else end_datetime
    return _faker.date_time(end_datetime=end_datetime).strftime(pattern)


def faker_date_time_between(start_date: str = 'now', end_date: str = 'now',
                            pattern: str = '%Y-%m-%d %H-%M-%S', return_type: str = 'str'):
    """
    功能: 获取 开始时间和结束时间之间随机时间，默认获取当前时间
    start_date: str 默认值 now
        +3y = 加3年
        +3M = 加3个月
        -1d = 减1天
        +2h = 加2小时
        +2m = 加2分钟
        +1s = 加1s
        -1w = 减1周（过去1周）
    end_date: str 默认值 now
        +3y = 加3年
        +3M = 加3个月
        -1d = 减1天
        +2h = 加2小时
        +2m = 加2分钟
        +1s = 加1s
        -1w = 减1周（过去1周）
    return_type : str = 'str' 'ints‘ 返回秒的整数时间戳， ’intms' 返回微妙的整数时间戳
    返回值类型: Str, eg: 2025-08-18 07-54-21
    """
    if return_type == 'str':
        return _faker.date_time_between(start_date=start_date, end_date=end_date).strftime(pattern)
    elif return_type == 'ints':
        return int(_faker.date_time_between(start_date=start_date, end_date=end_date).timestamp())
    else:
        return int(_faker.date_time_between(start_date=start_date, end_date=end_date).timestamp() * 1000)


def faker_date_time_this_month(before_now: bool = True, after_now: bool = False, pattern: str = '%Y-%m-%d %H-%M-%S'):
    """
    功能: 获取 当前月份内 的随机时间
    before_now: bool 默认值 True 是否包含当前时间之前的时间
    after_now:  bool 默认值 False 是否包含当前时间之后的时间
    pattern: str 默认值 %Y-%m-%d %H-%M-%S
    返回值类型: Str, eg: 2025-08-18 07-54-21
    """
    return _faker.date_time_this_month(before_now=before_now, after_now=after_now).strftime(pattern)


def faker_date_time_this_year(before_now: bool = True, after_now: bool = False, pattern: str = '%Y-%m-%d %H-%M-%S'):
    """
    功能: 获取 当前年份内 的随机时间
    before_now: bool 默认值 True 是否包含当前时间之前的时间
    after_now:  bool 默认值 False 是否包含当前时间之后的时间
    pattern: str 默认值 %Y-%m-%d %H-%M-%S
    返回值类型: Str, eg: 2025-08-18 07-54-21
    """
    return _faker.date_time_this_year(before_now=before_now, after_now=after_now).strftime(pattern)


def faker_day_of_month():
    """
    功能: 获取当前月份的第几天
    返回值类型: Str, eg: 04
    """
    return _faker.day_of_month()


def faker_month():
    """
    功能: 随机获取月份
    返回值类型: Str, eg: 04
    """
    return _faker.month()


def faker_year():
    """
    功能: 随机获取年份
    返回值类型: Str, eg: 04
    """
    return _faker.year()


"""
faker_internet
"""


def faker_company_email():
    """
    功能: 随机生成一个公司邮箱
    返回值类型: Str, eg: 'achang@green.info'
    """
    return _faker.company_email()


def faker_email():
    """
    功能: 随机生成一个邮箱
    返回值类型: Str, eg: 'tammy76@example.com'
    """
    return _faker.email()


def faker_domain_name():
    """
    功能: 随机生成一个域名
    返回值类型: Str, eg: williamson-hopkins.jackson.com
    """
    return _faker.domain_name()


def faker_http_method():
    """
    功能: 随机http请求方法
    返回值类型: Str, eg: get
    """
    return _faker.http_method()


def faker_image_url():
    """
    功能: 随机返回一个图片访问url地址
    返回值类型: STR, eg: https://picsum.photos/788/861
    """
    return _faker.image_url()


def faker_ipv4():
    """
    功能: 随机返回一个IPV4地址
    返回值类型: STR, eg: 171.174.170.81
    """
    return _faker.ipv4()


def faker_ipv4_private():
    """
    功能: 随机返回一个私有IPV4地址
    返回值类型: STR, eg: 171.174.170.81
    """
    return _faker.ipv4_private()


def faker_ipv4_public():
    """
    功能: 随机返回一个公有IPV4地址
    返回值类型: STR, eg: 171.174.170.81
    """
    return _faker.ipv4_public()


def faker_ipv6():
    """
    功能: 随机返回一个IPV6地址
    返回值类型: STR, eg: e3e7:682:c209:4cac:629f:6fbf:d82c:7cd
    """
    return _faker.ipv6()


def faker_mac_address():
    """
    功能: 随机返回一个mac地址
    返回值类型: STR, eg: 66:c5:d7:14:84:f8
    """
    return _faker.mac_address()


def faker_port_number():
    """
    功能: 随机返回一个端口号
    返回值类型: INT, eg: 3306
    """
    return _faker.port_number()


def faker_uri():
    """
    功能: 随机返回一个uri地址
    返回值类型: STR, eg: https://hull-gallegos.info/categorylogin.jsp
    """
    return _faker.uri()


def faker_uri_path():
    """
    功能: 随机返回一个uri_path地址
    返回值类型: STR, eg: posts/tag
    """
    return _faker.uri_path()


def faker_url():
    """
    功能: 随机返回一个url地址
    返回值类型: STR, eg: posts/tag
    """
    return _faker.url()


def faker_user_name():
    """
    功能: 随机返回一个用户名
    返回值类型: STR, eg: achang
    """
    return _faker.user_name()


"""
faker_color
"""


def faker_color_name():
    """
    功能: 随机返回颜色名称
    返回值类型: STR, eg: OliveDrab
    """
    return _faker.color_name()


def faker_rgb_css_color():
    """
    功能: 随机返回GRB颜色名称
    返回值类型: STR, eg: OliveDrab
    """
    return _faker.rgb_css_color()


def faker_hex_color():
    """
    功能: 随机返回16进制颜色
    返回值类型: STR, eg: OliveDrab
    """
    return _faker.hex_color()


"""
faker_python
"""


def faker_pyint(min_value: int = 0, max_value: int = 9999, step: int = 1):
    """
    功能: 在最大值和最小值之间返回一个正数
    返回值类型: INT, eg: 1
    """
    return _faker.pyint(min_value=min_value, max_value=max_value, step=step)


def faker_pystr(min_chars: int = 8, max_chars: int = 12, prefix: str = '', suffix: str = '') -> str:
    """
    功能: 随机返回GRB颜色名称
    返回值类型: STR, eg: OliveDrab
    """
    return _faker.pystr(min_chars=min_chars, max_chars=max_chars, prefix=prefix, suffix=suffix)


def faker_pybool(truth_probability: int = 50) -> bool:
    """
    功能: 随机返回True或False
    truth_probability = 100 返回 True， 0 返回False
    返回值类型: bool, eg: OliveDrab
    """
    return _faker.pybool(truth_probability=truth_probability)


"""
faker_misc
"""


def faker_password(length: int = 10, special_chars: bool = True, digits: bool = True, upper_case: bool = True,
                   lower_case: bool = True):
    """
    功能: 生成指定长度的随机密码，可自定义字符组合规则。
    length	int	10	密码长度
    special_chars	bool	True	是否包含特殊字符 !@#$%^&*()_+
    digits	bool	True	是否包含数字 0-9
    upper_case	bool	True	是否包含大写字母 A-Z
    lower_case	bool	True	是否包含小写字母 a-z
    返回值类型: INT, eg: 1
    """
    return _faker.password(length=length, special_chars=special_chars, digits=digits, upper_case=upper_case,
                           lower_case=lower_case)


def faker_uuid4() -> str:
    """
    功能: 随机返回uuid4字符串
    返回值类型: STR, eg: e3e70682-c209-4cac-a29f-6fbed82c07cd
    """
    return _faker.uuid4()


def faker_null_boolean():
    """
    功能: 随机返回True或False或None
    truth_probability = 100 返回 True， 0 返回False
    返回值类型: True, False, None
    """
    return _faker.null_boolean()


"""
faker_lorem
"""


def faker_text(max_nb_chars: int = 200):
    """
    功能: 生成一个 自然语言文本字符串，根据指定长度自动选择最佳生成策略。
    max_nb_chars	int	200	文本长度
    返回值类型: STR, eg: 当然一些注册进行.
    """
    return _faker.text(max_nb_chars=max_nb_chars)


def faker_word() -> str:
    """
    功能: 生成一个 随机单词
    返回值类型: STR, eg: 测试
    """
    return _faker.word()


"""
py-built-func
"""


def add(value: int = 1, other_value: int = 1) -> int:
    """
    计算两数之和
    value: int 数字
    other_value: int 数字
    return int 两数之和
    """
    return value + other_value


def sub(value: int = 1, other_value: int = 1) -> int:
    """
    计算两数之差
    value: int 数字
    other_value: int 数字
    return int 两数之和
    """
    return value - other_value


def multiply(value: int = 2, other_value: int = 2):
    """
    功能：计算两数之积
    """
    return value * other_value


def divide(value: int = 9, other_value: int = 3):
    """
    功能：计算两数之积
    """
    return value / other_value


def py_sum(sum_map: list = [1, 2]):
    """
    功能：计算数组之和
    """
    return sum(sum_map)


def py_max(max_map: list = [1, 2]):
    """
    功能：计算数组最大值
    """
    return max(max_map)


def py_min(min_map: list):
    """
    功能：计算数组最大值
    """
    return min(min_map)


@action_group('内置函数')
def py_abs(value: int = -1):
    """
    求绝对值
    value: int
    return int
    """
    return abs(value)


@action_group('内置函数')
def py_list_len(value: list) -> int:
    """
    求数组的长度
    value: list 数组
    return int 数组长度
    """
    return len(value)


@action_group('内置函数')
def py_str_len(value: str) -> int:
    """
    求字符串的长度
    value: str 字符串
    return int 字符串长度
    """
    return len(value)


@action_group('内置函数')
def url_quote(value: str = 'test', plus: bool = False, encode: str = 'utf-8'):
    """
    功能：url编码
    value str 需要url编码的值
    plus bool True: 将空格转为+  False不将空格转为+
    encode: str = 'utf-8'
    """
    return quote_plus(value, encoding=encode) if plus else quote(value, encoding=encode)


@action_group('内置函数')
def url_unquote(value: str = 'test', plus: bool = False, encode: str = 'utf-8'):
    """
    功能：url解密
    value str 需要url编码的值
    plus bool True: 将空格转为+  False不将空格转为+
    encode: str = 'utf-8'
    """
    return unquote_plus(value, encoding=encode) if plus else unquote(value, encoding=encode)


@action_group('内置函数')
def base64_encode(data: str = 'test') -> str:
    """
    base64 编码
    data: str 需要编辑的字符串
    return str 返回编码后的字符串
    """
    return base64.b64encode(data.encode()).decode()


@action_group('内置函数')
def base64_decode(data: str = 'tests') -> str:
    """
    base64 解码
    data: str 需要解码的字符串
    return str 返回解码后的字符串
    """
    return base64.b64decode(data.encode()).decode()


@action_group('内置函数')
def dict_to_json(data: dict = {1: 1}) -> str:
    """
    字典对象转成json字符串
    data: dict 需要转成字符串的字典
    return str json字符串
    """
    return json.dumps(data)


@action_group('内置函数')
def json_to_dict(data: str = 'tests') -> str:
    """
    json字符串转成python dict对象
    data: str 需要转成字典的字符串
    return dict 返回字典
    """
    return json.loads(data)


@action_group('内置函数')
def hash_encrypt(text: str = 'encrypt_msg', salt: str = '', encode: str = 'utf-8', algorithm: str = 'md5'):
    """
    MD5 加密（哈希）函数
    text: 要加密的字符串
    salt 加盐的字符串
    encode 字符编码
    algorithm 加密算法 md5/sha1/sha256
    return: MD5 哈希值（32位十六进制字符串）
    """
    # 创建 MD5 哈希对象
    if algorithm == 'md5':
        hash_obj = md5(salt.encode(encode)) if salt else md5()
    elif algorithm == 'sha1':
        hash_obj = sha1(salt.encode(encode)) if salt else sha1()
    else:
        hash_obj = sha256(salt.encode(encode)) if salt else sha256()
    # 更新哈希对象（需要将字符串编码为字节）
    hash_obj.update(text.encode(encode))

    # 获取十六进制哈希值
    return hash_obj.hexdigest()


faker_function_map = _get_module_functions('core.system_function.faker')
faker_function_map = {k: v for k, v in faker_function_map.items() if not k.startswith('_')}

system_func_actions = [{'id': key, 'name': key,
                        'script': inspect.getsource(value),
                        'params': _get_function_params(value),
                        'desc': [new_str.strip() for new_str in value.__doc__.strip().split('\n')],
                        'group': value.__dict__.get('group')}
                       for key, value in faker_function_map.items()
                       if hasattr(value, 'group')]

faker_function_doc = {key: [new_str for new_str in value.__doc__.strip().split('\n')]
                      for key, value in faker_function_map.items()}

faker_function_doc_two = {key: inspect.getsource(value) for key, value in faker_function_map.items()}

# faker_function_list = [{"id": func_name, "name": func_name}
#                        for func_name in faker_function_map.keys()]


faker_function_list = [
    {
        "name": '伪造数据',
        "id": 'faker',
        "children": [
            {
                "name": '字符串生成器',
                "id": 'faker_base',
                "children": [
                    {
                        "id": "faker_bothify",
                        "name": "faker_bothify"
                    },
                    {
                        "id": "faker_hexify",
                        "name": "faker_hexify"
                    },
                    {
                        "id": "faker_language_code",
                        "name": "faker_language_code"
                    },
                    {
                        "id": "faker_lexify",
                        "name": "faker_lexify"
                    },
                    {
                        "id": "faker_locale",
                        "name": "faker_locale"
                    },
                    {
                        "id": "faker_numerify",
                        "name": "faker_numerify"
                    },
                    {
                        "id": "faker_random_choices",
                        "name": "faker_random_choices"
                    },
                    {
                        "id": "faker_random_digit",
                        "name": "faker_random_digit"
                    },
                    {
                        "id": "faker_random_digit_above_two",
                        "name": "faker_random_digit_above_two"
                    },
                    {
                        "id": "faker_random_digit_not_null",
                        "name": "faker_random_digit_not_null"
                    },
                    {
                        "id": "faker_random_digit_not_null_or_empty",
                        "name": "faker_random_digit_not_null_or_empty"
                    },
                    {
                        "id": "faker_random_digit_or_empty",
                        "name": "faker_random_digit_or_empty"
                    },
                    {
                        "id": "faker_random_element",
                        "name": "faker_random_element"
                    },
                    {
                        "id": "faker_random_elements",
                        "name": "faker_random_elements"
                    },
                    {
                        "id": "faker_random_int",
                        "name": "faker_random_int"
                    },
                    {
                        "id": "faker_random_letter",
                        "name": "faker_random_letter"
                    },
                    {
                        "id": "faker_random_letters",
                        "name": "faker_random_letters"
                    },
                    {
                        "id": "faker_random_lowercase_letter",
                        "name": "faker_random_lowercase_letter"
                    },
                    {
                        "id": "faker_random_number",
                        "name": "faker_random_number"
                    },
                    {
                        "id": "faker_random_sample",
                        "name": "faker_random_sample"
                    },
                    {
                        "id": "faker_randomize_nb_elements",
                        "name": "faker_randomize_nb_elements"
                    },
                ]
            },
            {
                "name": '地址信息',
                "id": 'faker_address',
                "children": [
                    {
                        "id": "faker_address",
                        "name": "faker_address"
                    },
                    {
                        "id": "faker_building_number",
                        "name": "faker_building_number"
                    },
                    {
                        "id": "faker_city",
                        "name": "faker_city"
                    },
                    {
                        "id": "faker_city_suffix",
                        "name": "faker_city_suffix"
                    },
                    {
                        "id": "faker_country",
                        "name": "faker_country"
                    },
                    {
                        "id": "faker_country_code",
                        "name": "faker_country_code"
                    },
                    {
                        "id": "faker_current_country",
                        "name": "faker_current_country"
                    },
                    {
                        "id": "faker_current_country_code",
                        "name": "faker_current_country_code"
                    },
                    {
                        "id": "faker_postcode",
                        "name": "faker_postcode"
                    },
                    {
                        "id": "faker_street_address",
                        "name": "faker_street_address"
                    },
                    {
                        "id": "faker_street_name",
                        "name": "faker_street_name"
                    },
                    {
                        "id": "faker_street_suffix",
                        "name": "faker_street_suffix"
                    },
                ]
            },
            {
                "name": '车辆信息',
                "id": 'faker_automotive',
                "children": [
                    {
                        "id": "faker_license_plate",
                        "name": "faker_license_plate"
                    },
                    {
                        "id": "faker_vin",
                        "name": "faker_vin"
                    },
                ]
            },
            {
                "name": '银行信息',
                "id": 'faker_bank',
                "children": [
                    {
                        "id": "faker_aba",
                        "name": "faker_aba"
                    },
                    {
                        "id": "faker_bank_country",
                        "name": "faker_bank_country"
                    },
                    {
                        "id": "faker_bban",
                        "name": "faker_bban"
                    },
                    {
                        "id": "faker_iban",
                        "name": "faker_iban"
                    },
                ]
            },
            {
                "name": '手机信息',
                "id": 'faker_phone_number',
                "children": [
                    {
                        "id": "faker_country_calling_code",
                        "name": "faker_country_calling_code"
                    },
                    {
                        "id": "faker_msisdn",
                        "name": "faker_msisdn"
                    },
                    {
                        "id": "faker_phone_number",
                        "name": "faker_phone_number"
                    },
                ]
            },
            {
                "name": '个人信息',
                "id": 'faker_person',
                "children": [
                    {
                        "id": "faker_ssn",
                        "name": "faker_ssn"
                    },
                    {
                        "id": "faker_first_name",
                        "name": "faker_first_name"
                    },
                    {
                        "id": "faker_first_name_female",
                        "name": "faker_first_name_female"
                    },
                    {
                        "id": "faker_first_name_male",
                        "name": "faker_first_name_male"
                    },
                    {
                        "id": "faker_language_name",
                        "name": "faker_language_name"
                    },
                    {
                        "id": "faker_last_name",
                        "name": "faker_last_name"
                    },
                    {
                        "id": "faker_last_name_female",
                        "name": "faker_last_name_female"
                    },
                    {
                        "id": "faker_last_name_male",
                        "name": "faker_last_name_male"
                    },
                    {
                        "id": "faker_name",
                        "name": "faker_name"
                    },
                    {
                        "id": "faker_name_female",
                        "name": "faker_name_female"
                    },
                    {
                        "id": "faker_name_male",
                        "name": "faker_name_male"
                    },
                ]
            },
            {
                "name": '公司信息',
                "id": 'faker_company',
                "children": [
                    {
                        "id": "faker_bs",
                        "name": "faker_bs"
                    },
                    {
                        "id": "faker_catch_phrase",
                        "name": "faker_catch_phrase"
                    },
                    {
                        "id": "faker_company",
                        "name": "faker_company"
                    },
                    {
                        "id": "faker_company_suffix",
                        "name": "faker_company_suffix"
                    },
                ]
            },
            {
                "name": '工作信息',
                "id": 'faker_job',
                "children": [
                    {
                        "id": "faker_job",
                        "name": "faker_job"
                    },
                ]
            },
            {
                "name": '时间信息',
                "id": 'faker_date_time',
                "children": [
                    {
                        "id": "faker_date",
                        "name": "faker_date"
                    },
                    {
                        "id": "faker_date_between",
                        "name": "faker_date_between"
                    },
                    {
                        "id": "faker_date_this_month",
                        "name": "faker_date_this_month"
                    },
                    {
                        "id": "faker_date_this_year",
                        "name": "faker_date_this_year"
                    },
                    {
                        "id": "faker_date_time",
                        "name": "faker_date_time"
                    },
                    {
                        "id": "faker_date_time_between",
                        "name": "faker_date_time_between"
                    },
                    {
                        "id": "faker_date_time_this_month",
                        "name": "faker_date_time_this_month"
                    },
                    {
                        "id": "faker_date_time_this_year",
                        "name": "faker_date_time_this_year"
                    },
                    {
                        "id": "faker_day_of_month",
                        "name": "faker_day_of_month"
                    },
                    {
                        "id": "faker_year",
                        "name": "faker_year"
                    },
                    {
                        "id": "faker_month",
                        "name": "faker_month"
                    },
                ]
            },
            {
                "name": '网络信息',
                "id": 'faker_internet',
                "children": [
                    {
                        "id": "faker_company_email",
                        "name": "faker_company_email"
                    },
                    {
                        "id": "faker_email",
                        "name": "faker_email"
                    },
                    {
                        "id": "faker_domain_name",
                        "name": "faker_domain_name"
                    },
                    {
                        "id": "faker_http_method",
                        "name": "faker_http_method"
                    },
                    {
                        "id": "faker_image_url",
                        "name": "faker_image_url"
                    },
                    {
                        "id": "faker_ipv4",
                        "name": "faker_ipv4"
                    },
                    {
                        "id": "faker_ipv4_private",
                        "name": "faker_ipv4_private"
                    },
                    {
                        "id": "faker_ipv4_public",
                        "name": "faker_ipv4_public"
                    },
                    {
                        "id": "faker_ipv6",
                        "name": "faker_ipv6"
                    },
                    {
                        "id": "faker_mac_address",
                        "name": "faker_mac_address"
                    },
                    {
                        "id": "faker_port_number",
                        "name": "faker_port_number"
                    },
                    {
                        "id": "faker_uri",
                        "name": "faker_uri"
                    },
                    {
                        "id": "faker_uri_path",
                        "name": "faker_uri_path"
                    },
                    {
                        "id": "faker_url",
                        "name": "faker_url"
                    },
                    {
                        "id": "faker_user_name",
                        "name": "faker_user_name"
                    },
                ]
            },
            {
                "name": '颜色信息',
                "id": 'faker_color',
                "children": [
                    {
                        "id": "faker_color_name",
                        "name": "faker_color_name"
                    },
                    {
                        "id": "faker_rgb_css_color",
                        "name": "faker_rgb_css_color"
                    },
                    {
                        "id": "faker_hex_color",
                        "name": "faker_hex_color"
                    },
                ]
            },
            {
                "name": 'Python基本类型数据伪造器',
                "id": 'faker_python',
                "children": [
                    {
                        "id": "faker_pyint",
                        "name": "faker_pyint"
                    },
                    {
                        "id": "faker_pybool",
                        "name": "faker_pybool"
                    },
                    {
                        "id": "faker_pystr",
                        "name": "faker_pystr"
                    },
                ]
            },
            {
                "name": '其他信息',
                "id": 'faker_misc',
                "children": [
                    {
                        "id": "faker_uuid4",
                        "name": "faker_uuid4"
                    },
                    {
                        "id": "faker_null_boolean",
                        "name": "faker_null_boolean"
                    },
                    {
                        "id": "faker_password",
                        "name": "faker_password"
                    },
                ]
            },
            {
                "name": '文本信息',
                "id": 'faker_lorem',
                "children": [
                    {
                        "id": "faker_text",
                        "name": "faker_text"
                    },
                    {
                        "id": "faker_word",
                        "name": "faker_word"
                    },
                ]
            },
        ]
    },
    {
        "name": '内置函数',
        "id": 'py_built_func',
        "children": [
            {
                "id": "add",
                "name": "add(加法)"
            },
            {
                "id": "sub",
                "name": "sub(减法)"
            },
            {
                "id": "multiply",
                "name": "multiply(乘法)"
            },
            {
                "id": "divide",
                "name": "divide(除法)"
            },
            {
                "id": "py_len",
                "name": "py_len(计算长度)"
            },
            {
                "id": "py_min",
                "name": "py_min(最小值)"
            },
            {
                "id": "py_max",
                "name": "py_max(最大值)"
            },
            {
                "id": "py_abs",
                "name": "py_abs(绝对值)"
            },
            {
                "id": "py_sum",
                "name": "py_sum(求和)"
            },
            {
                "id": "hash_encrypt",
                "name": "hash_encrypt(哈希加密)"
            },
            {
                "id": "url_quote",
                "name": "url_quote(url编码)"
            },
            {
                "id": "url_unquote",
                "name": "url_unquote(url解码)"
            },
            {
                "id": "dict_to_json",
                "name": "字典对象转成json字符串"
            },
            {
                "id": "json_to_dict",
                "name": "json字符串转成字典"
            },
            {
                "id": "base64_encode",
                "name": "base64 编码"
            },
            {
                "id": "base64_decode",
                "name": "base64 解码"
            },
            {
                "id": "rsa_public_encrypt",
                "name": "使用rsa公钥加密字符串数据"
            },
            {
                "id": "rsa_private_decrypt",
                "name": "rsa使用私钥解密数据"
            },
            {
                "id": "rsa_private_sign",
                "name": "使用私钥对数据进行签名"
            },
            {
                "id": "rsa_public_encrypt_pem",
                "name": "aes加密算法"
            }
        ]
    }
]
