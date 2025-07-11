

class EnvServiceNotExistException(Exception):
    def __init__(self):
        error_msg = '请在【环境管理->服务列表->服务环境列表】下添加对应的服务域名和环境的映射'
        super().__init__(error_msg)
        self.__doc__ = '该服务对应的环境不存在'
