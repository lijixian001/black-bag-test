from django.db import models
from utils.base import BaseModel


class Api(BaseModel):
    service = models.ForeignKey('envs.Service', verbose_name='所属服务', on_delete=models.PROTECT)
    module = models.ForeignKey('envs.ServiceModule', on_delete=models.PROTECT)
    name = models.CharField(verbose_name='接口名称', max_length=50)
    url = models.CharField(verbose_name='请求地址', max_length=200)
    method = models.CharField(verbose_name='请求方法', max_length=10)
    headers = models.JSONField(verbose_name='请求头')
    json = models.JSONField(verbose_name='json/application')
    api_json_type = models.CharField(verbose_name='json根类型', default='object', max_length=15)
    api_data_type = models.CharField(verbose_name='json根类型', default='object', max_length=15)
    data = models.JSONField(verbose_name='form-data')
    params = models.JSONField(verbose_name='查询参数')
    extract = models.JSONField(verbose_name='数据提取')
    check = models.JSONField(verbose_name='数据断言')
    response = models.JSONField(verbose_name='数据返回体')

    class Meta:
        db_table = 'tb_api'
        verbose_name = '接口表'
        verbose_name_plural = verbose_name
        ordering = ['-update_time']
