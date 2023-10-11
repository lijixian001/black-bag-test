from django.db import models

from utils.models import BaseModel


class Bug(BaseModel):

    CHOICES = [
        ('未处理', '未处理'),
        ('处理中', '处理中'),
        ('处理完', '处理完'),
        ('无效bug', '无效bug')
    ]

    create_time = models.DateTimeField(verbose_name='创建时间', help_text='创建时间', auto_now_add=True)
    project = models.ForeignKey('projects.Project', on_delete=models.CASCADE, help_text='项目ID')
    interface = models.ForeignKey('projects.Interface', on_delete=models.CASCADE, help_text='接口ID')
    desc = models.TextField(help_text='bug描述', verbose_name='bug描述', max_length=300, blank=True)
    info = models.JSONField(help_text='测试报告', verbose_name='测试报告', default=dict, blank=True)
    status = models.CharField(verbose_name='状态', help_text='bug状态', max_length=40, choices=CHOICES)
    user = models.CharField(verbose_name='创建者', help_text='创建者', max_length=40)

    class Meta:
        db_table = 'tb_bug'
        verbose_name = 'bug表'
        verbose_name_plural = verbose_name


class BugHandle(BaseModel):

    create_time = models.DateTimeField(verbose_name='创建时间', help_text='创建时间', auto_now_add=True)
    bug = models.ForeignKey(Bug, on_delete=models.CASCADE, help_text='bug ID', verbose_name='bug ID')
    handle = models.TextField(help_text='处理操作', verbose_name='处理操作', blank=True)
    update_user = models.CharField(max_length=32, verbose_name='更新用户', blank=True, help_text='更新用户')

    class Meta:
        db_table = 'tb_bug_handle'
        verbose_name = 'bug操作记录表'
        verbose_name_plural = verbose_name
