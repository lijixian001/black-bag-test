from django.db import models

from utils.base import BaseModel


class PythonScript(BaseModel):
    name = models.CharField(verbose_name='函数名称', max_length=20, unique=True, error_messages={'unique': '函数名称不能重复'})
    desc = models.CharField(verbose_name='函数描述', max_length=300)
    package = models.TextField(verbose_name='导包信息')
    script = models.TextField(verbose_name='函数体')
    project = models.ForeignKey('projects.Project', on_delete=models.PROTECT)
    module = models.ForeignKey('envs.Module', on_delete=models.PROTECT)

    class Meta:
        db_table = 'tb_python'
        verbose_name = 'python函数表'
        verbose_name_plural = verbose_name
