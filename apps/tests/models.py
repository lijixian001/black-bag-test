from django.db import models

from utils.base import BaseModel


class Case(BaseModel):

    class CaseType(models.IntegerChoices):
        API = 1, 'API用例'
        UI = 2, 'UI用例'
    name = models.CharField(verbose_name='用例名称', max_length=20)
    type = models.IntegerField(verbose_name='用例类型', default=CaseType.API, choices=CaseType.choices)
    project = models.ForeignKey('projects.Project', on_delete=models.PROTECT)
    module = models.ForeignKey('envs.Module', on_delete=models.PROTECT)
    steps = models.JSONField(verbose_name='用例步骤')

    class Meta:
        db_table = 'tb_case'
        verbose_name = '用例表'
        verbose_name_plural = verbose_name


class Step(BaseModel):
    name = models.CharField(verbose_name='步骤名称', max_length=20)
    project = models.ForeignKey('projects.Project', on_delete=models.PROTECT)
    module = models.ForeignKey('envs.Module', on_delete=models.PROTECT)
    steps = models.JSONField(verbose_name='用例步骤')

    class Meta:
        db_table = 'tb_step'
        verbose_name = '步骤表'
        verbose_name_plural = verbose_name
