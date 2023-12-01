from django.db import models

from utils.base import BaseModel


class Report(BaseModel):

    project = models.ForeignKey('projects.Project', on_delete=models.PROTECT)
    name = models.CharField(verbose_name='套件名称', max_length=50)
    all_case_number = models.IntegerField(verbose_name='总用例数')
    success_case_number = models.IntegerField(verbose_name='成功用例数')
    error_case_number = models.IntegerField(verbose_name='错误用例数')
    fail_case_number = models.IntegerField(verbose_name='失败用例数')

    class Meta:
        ordering = ['-create_time']
        db_table = 'tb_report'
        verbose_name = '报告表'
        verbose_name_plural = verbose_name
