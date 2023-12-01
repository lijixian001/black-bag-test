from django.db import models

from utils.base import BaseModel


class Suite(BaseModel):

    name = models.CharField(verbose_name='套件名称', max_length=50)
    project = models.ForeignKey('projects.Project', on_delete=models.PROTECT)
    conditions = models.JSONField(verbose_name='套件条件')

    class Meta:
        ordering = ['-create_time']
        db_table = 'tb_suite'
        verbose_name = '套件表'
        verbose_name_plural = verbose_name
