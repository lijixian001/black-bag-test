import inspect
import base64
import json
import importlib
from urllib.parse import quote_plus, unquote
from datetime import datetime, timedelta
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA1, MD5
from base64 import b64encode, b64decode
from faker import Faker
from Crypto.Cipher import PKCS1_v1_5
from Crypto.PublicKey import RSA


_faker = Faker('zh-CN')


MAX_ENCRYPT_BLOCK = 117  # RSA with PKCS1_v1_5 can encrypt 117 bytes at a time for 1024-bit key

MAX_DECRYPT_BLOCK = 128  # RSA 1024-bit密钥解密块大小

def _get_module_functions(module_path):
    return dict(inspect.getmembers(importlib.import_module(module_path), inspect.isfunction))


def cicp_decrypt(biz_content: str, private_key: str):
    """
    使用私钥解密数据

    :param biz_content: Base64编码的加密数据
    :param private_key: Base64编码的私钥
    :return: 解密后的字符串
    :raises: RuntimeError 如果解密失败
    """
    try:
        encrypted_data = b64decode(biz_content)
        decrypted_bytes = _cicp_decrypt(encrypted_data, private_key)
        return json.loads(unquote(decrypted_bytes.decode('utf-8')))
    except Exception as e:
        raise RuntimeError("解密失败") from e


def _cicp_decrypt(encrypted_data: str, private_key: str):
    """
    使用私钥解密字节数据

    :param encrypted_data: 加密的字节数据
    :param private_key: Base64编码的私钥
    :return: 解密后的字节数据
    """
    # 解码Base64私钥并重建私钥对象
    private_key = b64decode(private_key)
    private_key_obj = RSA.import_key(private_key)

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

    # 合并所有解密部分
    return b''.join(decrypted_parts)


def cicp_sign(private_key: str, request_body: str):
    """
    使用私钥对数据进行签名

    :param request_body: 要签名的字符串数据
    :param private_key: Base64编码的私钥
    :return: Base64编码的签名结果
    :raises: RuntimeError 如果签名失败
    """
    try:
        data_bytes = request_body.encode('utf-8')
        signature_bytes = _cicp_sign(data_bytes, private_key)
        return b64encode(signature_bytes).decode('utf-8')
    except Exception as e:
        raise RuntimeError("签名失败") from e


def _cicp_sign(data, private_key):
    """
    使用私钥对字节数据进行签名

    :param data: 要签名的字节数据
    :param private_key: Base64编码的私钥
    :return: 签名结果的字节数据
    """
    private_key_obj = RSA.import_key(b64decode(private_key))

    # 创建哈希对象
    hash_obj = SHA1.new(data)

    # 使用PKCS#1 v1.5方案进行签名
    signer = pkcs1_15.new(private_key_obj)
    signature = signer.sign(hash_obj)

    return signature


def get_formatted_time(days: int=0, hours: int=0, minutes: int=0, seconds: int=0, fmt: str="%Y-%m-%d %H:%M:%S"):
    """
    获取格式化的时间（自动去除微秒部分）

    参数:
        days: 调整的天数（正数为未来，负数为过去）
        hours: 调整的小时数
        minutes: 调整的分钟数
        seconds: 调整的秒数
        fmt: 返回时间的格式化字符串，默认 "%Y-%m-%d %H:%M:%S"

    返回:
        格式化后的时间字符串
    """
    # 计算时间增量
    delta = timedelta(
        days=days,
        hours=hours,
        minutes=minutes,
        seconds=seconds
    )

    # 获取当前时间并加上增量，然后去除微秒
    current_time = datetime.now() + delta
    current_time = current_time.replace(microsecond=0)
    return current_time.strftime(fmt)

def cicp_encrypt(public_key: str, request: dict):
    """
    使用公钥加密字符串数据
    :param request: 要加密的字符串
    :param public_key: Base64编码的公钥
    :return: Base64编码的加密结果
    """
    request = json.dumps(request, ensure_ascii=False, separators=(',', ':'),  sort_keys=True)

    # 2. URL Encoding (模拟Java的URLEncoder.encode())
    request = quote_plus(request, safe='', encoding='utf-8')
    data_bytes = request.encode('utf-8')
    encrypted_bytes = _cicp_encrypt(data_bytes, public_key)
    return b64encode(encrypted_bytes).decode('utf-8')


def _cicp_encrypt(data, public_key):
    """
    使用公钥加密字节数据

    :param data: 要加密的字节数据
    :param public_key: Base64编码的公钥
    :return: 加密后的字节数据
    """
    public_key = b64decode(public_key)
    pub_key = RSA.import_key(public_key)

    # 创建加密器
    cipher = PKCS1_v1_5.new(pub_key)

    # 分段加密
    input_len = len(data)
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

    # 合并所有加密部分
    return b''.join(encrypted_parts)


def bo_hai_decrypt(private_key: str, biz_content: str):
    """
    使用私钥解密数据

    :param biz_content: Base64编码的加密数据
    :param private_key: Base64编码的私钥
    :return: 解密后的字符串
    :raises: RuntimeError 如果解密失败
    """
    try:
        encrypted_data = b64decode(biz_content)
        decrypted_bytes = _decrypt_by_private_key(encrypted_data, private_key)
        return decrypted_bytes.decode('utf-8')
    except Exception as e:
        raise RuntimeError("解密失败") from e


def _decrypt_by_private_key(encrypted_data, private_key):
    """
    使用私钥解密字节数据
    :param encrypted_data: 加密的字节数据
    :param private_key: Base64编码的私钥
    :return: 解密后的字节数据
    """
    # 解码Base64私钥并重建私钥对象
    private_key = b64decode(private_key)
    private_key_obj = RSA.import_key(private_key)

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

    # 合并所有解密部分
    return b''.join(decrypted_parts)


def bo_hai_encrypt(public_key: str, request: dict):
    """
    使用公钥加密字符串数据

    :param request: 要加密的字符串
    :param public_key: Base64编码的公钥
    :return: Base64编码的加密结果
    """
    request = json.dumps(request, ensure_ascii=False)
    # request = str(request)
    data_bytes = request.encode('utf-8')
    encrypted_bytes = _encrypt_by_public_key(data_bytes, public_key)
    return b64encode(encrypted_bytes).decode('utf-8')


def _encrypt_by_public_key(data, public_key):
    """
    使用公钥加密字节数据

    :param data: 要加密的字节数据
    :param public_key: Base64编码的公钥
    :return: 加密后的字节数据
    """
    # 解码Base64公钥并重建公钥对象
    public_key = b64decode(public_key)
    pub_key = RSA.import_key(public_key)

    # 创建加密器
    cipher = PKCS1_v1_5.new(pub_key)

    # 分段加密
    input_len = len(data)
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

    # 合并所有加密部分
    return b''.join(encrypted_parts)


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


def bo_hai_sign(private_key: str, request_body: dict):
    """
    使用私钥对数据进行签名
    :param request_body: 要签名的字符串数据
    :param private_key: Base64编码的私钥
    :return: Base64编码的签名结果
    :raises: RuntimeError 如果签名失败
    """
    try:
        request_body = _get_sign_content(request_body)
        data_bytes = request_body.encode('utf-8')
        signature_bytes = _sign(data_bytes, private_key)
        return b64encode(signature_bytes).decode('utf-8')
    except Exception as e:
        raise RuntimeError("签名失败") from e


def _sign(data, private_key):
    """
    使用私钥对字节数据进行签名

    :param data: 要签名的字节数据
    :param private_key: Base64编码的私钥
    :return: 签名结果的字节数据
    """
    # 解码Base64私钥并重建私钥对象
    private_key = b64decode(private_key)
    private_key_obj = RSA.import_key(private_key)

    # 创建哈希对象
    hash_obj = MD5.new(data)

    # 使用PKCS#1 v1.5方案进行签名
    signer = pkcs1_15.new(private_key_obj)
    signature = signer.sign(hash_obj)

    return signature



def faker_encrypt_pwd(password: str ='pwd', base64_key: str ='key'):
    """
    函数作用: aes加密算法
    函数参数名: password, 默认值: pwd, 入数类型: str
    函数参数名: base64_key, 默认值: key, 入数类型: str
    返回值类型: Str, 返回值样式: 1
    """
    base64_key = base64_key.strip()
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


def faker_ssn():
    """
    函数作用: 用来生成一个身份证号码
    函数参数名: 无
    返回值类型: Str,返回值样式: 410825199508127216
    """
    return _faker.ssn()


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


faker_function_map = _get_module_functions('core.system_function.faker')
faker_function_map = {k: v for k, v in faker_function_map.items() if not k.startswith('_')}


faker_function_doc = {key: [new_str for new_str in value.__doc__.strip().split('\n')]
                      for key, value in faker_function_map.items()}

faker_function_doc_two = {key: inspect.getsource(value) for key, value in faker_function_map.items()}

faker_function_list = [{"id": func_name, "name": func_name}
                       for func_name in faker_function_map.keys()]




