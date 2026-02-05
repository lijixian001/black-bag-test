from django.db import models
from django_celery_beat.models import PeriodicTask, CrontabSchedule

from utils.base import BaseModel


class Suite(BaseModel):
    class AutoType(models.IntegerChoices):
        API = 1, 'API'
        WEB_UI = 2, "WEB_UI"
        APP_UI = 3, 'APP_UI'

    class PlanType(models.IntegerChoices):
        FUNCTION = 1, '功能用例'
        AUTO = 2, "脚本用例"

    class PlanModel(models.IntegerChoices):
        STATIC = 1, '静态模式'
        Dynamic = 2, "动态模式"

    plant_type = models.IntegerField(verbose_name='计划类型', default=PlanType.AUTO, choices=PlanType.choices)
    plant_model = models.IntegerField(verbose_name='计划模式', default=PlanModel.Dynamic, choices=PlanModel.choices)
    auto_type = models.IntegerField(verbose_name='脚本用例类型', default=AutoType.API, choices=AutoType.choices)
    name = models.CharField(verbose_name='计划名称', max_length=50)
    desc = models.CharField(verbose_name='计划描述', max_length=200)
    rerun_times = models.IntegerField(verbose_name='脚本用例失败重试次数', default=0)
    web_executor = models.ForeignKey('envs.EnvWebExecutor', verbose_name='所属web执行器节点', on_delete=models.DO_NOTHING,
                                     null=True, blank=True, default=None)
    app_executor = models.ForeignKey('envs.EnvAppExecutor', verbose_name='所属app执行器节点', on_delete=models.DO_NOTHING,
                                     null=True, blank=True, default=None)
    project = models.ForeignKey('projects.Project', on_delete=models.PROTECT)
    push_msg = models.BooleanField(default=True, verbose_name='用例执行完是否推送消息', help_text='用例执行完是否推送消息')
    dynamic_conditions = models.JSONField(verbose_name='动态模式筛选用例条件')
    static_case_ids = models.JSONField(verbose_name='静态模式用例ID集合', default=list, null=True, blank=True)
    start_time = models.DateTimeField(help_text='计划开始时间', auto_now_add=True, verbose_name='计划开始时间')
    end_time = models.DateTimeField(help_text='计划结束时间', auto_now=True, verbose_name='计划开始时间')


class Meta:
    ordering = ['-create_time']
    db_table = 'tb_suite'
    verbose_name = '计划表'
    verbose_name_plural = verbose_name


class CrontabTask(BaseModel):
    """
    定时任务模型
    """
    project = models.ForeignKey('projects.Project', verbose_name='所属项目', on_delete=models.CASCADE)
    desc = models.TextField(verbose_name='定时任务描述', null=True, blank=True)
    suite = models.ForeignKey(Suite, verbose_name='套件名称', on_delete=models.CASCADE)
    env = models.ForeignKey('envs.Env', verbose_name='环境名称', on_delete=models.PROTECT)
    crontab = models.CharField('定时策略', max_length=256)
    enabled = models.BooleanField(default=True, verbose_name='启用', help_text='是否启用')
    periodic_task = models.OneToOneField(PeriodicTask, on_delete=models.PROTECT, null=True, blank=True)
    is_async = models.BooleanField(default=False, help_text='是否并发执行', verbose_name='是否并发执行')
    count = models.IntegerField(verbose_name='并发数', default=1)

    class Meta:
        db_table = 'tb_crontab_task'
        verbose_name = '定时任务'
        verbose_name_plural = verbose_name
        ordering = ['-create_time']



