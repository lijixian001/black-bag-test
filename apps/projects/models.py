from django.db import models

from reports.models import Record


class Project(models.Model):
    name = models.CharField(max_length=50, help_text='项目名称')
    leader = models.CharField(max_length=10, help_text='负责人')
    desc = models.CharField(max_length=200, help_text='项目描述', verbose_name='项目描述')
    create_time = models.DateTimeField(help_text='创建时间', auto_now_add=True)

    class Meta:
        db_table = 'project'
        verbose_name = '项目表'

    def __str__(self):
        return self.name

    def info(self):
        """
        返回项目信息
        """
        return [
            {'name': '执行环境', 'value': self.test_envs.count()},
            {'name': '测试场景', 'value': self.test_scenes.count()},
            {'name': '测试计划', 'value': self.test_plans.count()},
            {'name': '接口数量', 'value': self.interfaces.count()},
            {'name': '定时任务', 'value': 0},
            {'name': '执行记录', 'value': Record.objects.filter(plan__project=self).count()},
        ]

    def bugs(self):
        """
        返回项目的bugs统计信息
        """
        return [
            {'name': '未处理bug', 'value': self.bug_set.filter(status='未处理').count()},
            {'name': '处理中bug', 'value': self.bug_set.filter(status='处理中').count()},
            {'name': '处理完bug', 'value': self.bug_set.filter(status='处理完').count()},
            {'name': '无效bug', 'value': self.bug_set.filter(status='无效bug').count()},
        ]


class TestEnv(models.Model):
    name = models.CharField(max_length=50, help_text='环境名称', verbose_name='环境名称')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, help_text='项目ID', related_name='test_envs')
    global_variable = models.JSONField(help_text='全局变量', verbose_name='全局变量', default=dict, null=True)
    debug_global_variable = models.JSONField(help_text='debug模式全局变量', verbose_name='debug模式')
    db = models.JSONField(help_text='数据库配置', verbose_name='数据库配置', default=list, null=True)
    host = models.CharField(help_text='base_url地址', verbose_name='base_url地址', max_length=100, blank=True)
    headers = models.JSONField(help_text='请求头', verbose_name='请求头', default=dict, null=True)
    global_func = models.TextField(help_text='用例工具文件', verbose_name='用例工具文件',
                                   default=open('utils/global_func.py', 'r', encoding='utf-8').read(),
                                   blank=True)


class Interface(models.Model):

    CHOICES = [
        (1, '项目接口'),
        (2, '外部接口')
    ]
    project = models.ForeignKey(Project, on_delete=models.CASCADE, help_text='项目ID', verbose_name=
                                '项目ID', related_name='interfaces')
    name = models.CharField(max_length=50, help_text='接口名称', verbose_name='接口名称')
    url = models.CharField(max_length=200, help_text='接口路径', verbose_name='接口路径')
    method = models.CharField(max_length=50, help_text='请求方法', verbose_name='请求方法')
    type = models.CharField(verbose_name='接口类型', help_text='接口类型', max_length=40, choices=CHOICES)

    def __str__(self):
        return self.url

    class Meta:
        db_table = 'tb_interface'

