from django.db import models
from utils.base import BaseModel


class Api(BaseModel):

    class BodyType(models.IntegerChoices):
        Json = 1, 'JSON'
        Data = 2, 'Form-data'

    service = models.ForeignKey('envs.Service', verbose_name='所属服务', on_delete=models.PROTECT)
    module = models.ForeignKey('envs.ServiceModule', on_delete=models.PROTECT)
    name = models.CharField(verbose_name='接口名称', max_length=50)
    url = models.CharField(verbose_name='请求地址', max_length=200)
    method = models.CharField(verbose_name='请求方法', max_length=10)
    headers = models.JSONField(verbose_name='请求头')
    body_type = models.IntegerField(verbose_name='body类型', default=BodyType.Json, choices=BodyType.choices)
    json = models.JSONField(verbose_name='json/application')
    api_json_type = models.CharField(verbose_name='json根类型', default='object', max_length=15)
    api_response_type = models.CharField(verbose_name='response根类型', default='object', max_length=15)
    data = models.JSONField(verbose_name='form-data')
    params = models.JSONField(verbose_name='查询参数')
    response = models.JSONField(verbose_name='数据返回体')

    class Meta:
        db_table = 'tb_api'
        verbose_name = '接口表'
        verbose_name_plural = verbose_name
        ordering = ['-update_time']


class ApiMock(BaseModel):

    class BodyType(models.IntegerChoices):
        Json = 1, 'JSON'
        Data = 2, 'Form-data'

    class ResBodyType(models.IntegerChoices):
        Json = 1, 'JSON'
        Doc = 2, '跟随API文档'

    api = models.ForeignKey(Api, verbose_name='所属接口', on_delete=models.PROTECT)
    name = models.CharField(verbose_name='mock名称', max_length=50)
    desc = models.CharField(verbose_name='mock描述', max_length=200)
    is_enable = models.BooleanField(default=False, help_text='是否启用', verbose_name='是否启用')
    headers = models.JSONField(verbose_name='请求头')
    json = models.JSONField(verbose_name='json/application', default=[])
    status_code = models.IntegerField(verbose_name='mock响应状态码', default=200)
    timeout = models.IntegerField(verbose_name='mock延长响应时间', default=0)
    json_tree = models.JSONField(verbose_name='json_tree', default=[])
    body_type = models.IntegerField(verbose_name='body类型', default=BodyType.Json, choices=BodyType.choices)
    response_type = models.IntegerField(verbose_name='resbody类型', default=ResBodyType.Doc, choices=ResBodyType.choices)
    api_json_type = models.CharField(verbose_name='json根类型', default='object', max_length=15)
    api_response_type = models.CharField(verbose_name='response根类型', default='object', max_length=15)
    data = models.JSONField(verbose_name='form-data')
    params = models.JSONField(verbose_name='查询参数')
    response = models.JSONField(verbose_name='数据返回体', default=[])
    response_tree = models.JSONField(verbose_name='数据返回体', default=[])

    class Meta:
        db_table = 'tb_api_mock'
        verbose_name = '接口Mock表'
        verbose_name_plural = verbose_name
        ordering = ['-update_time']