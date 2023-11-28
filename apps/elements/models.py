from django.db import models
from utils.base import BaseModel
from apps.interfaces.models import Api


class Element(BaseModel):

    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE)
    page = models.ForeignKey('envs.Page', on_delete=models.PROTECT)
    name = models.CharField(verbose_name='元素名称', max_length=20, unique=True, error_messages={'unique': '元素名称已存在'})
    service = models.ManyToManyField('Service', through='EnvService')
    plant = models.ManyToManyField('Plant', through='EnvPlant')
    db = models.ManyToManyField('Db', through='EnvDb')

    class Meta:
        db_table = 'tb_element'
        verbose_name = '元素表'
        verbose_name_plural = verbose_name
