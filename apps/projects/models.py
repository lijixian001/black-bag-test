from django.db import models

from utils.base import BaseModel


class Project(BaseModel):
    name = models.CharField(max_length=50, help_text='项目名称')
    desc = models.CharField(max_length=200, help_text='项目描述', verbose_name='项目描述')
    url = models.CharField(max_length=200, help_text='机器人消息发送地址', blank=True, default='')
    user = models.ManyToManyField('users.User')

    class Meta:
        db_table = 'tb_project'
        verbose_name = '项目表'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class ProjectAppeal(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE)
    status = models.BooleanField(verbose_name='审核状态', default=False)

    class Meta:
        db_table = 'tb_project_appeal'
        verbose_name = '项目成员申请表'

    # def info(self):
    #     """
    #     返回项目信息
    #     """
    #     return [
    #         {'name': '测试环境数量', 'value': self.test_envs.count()},
    #         {'name': '测试场景数量', 'value': self.test_scenes.count()},
    #         {'name': '测试计划数量', 'value': self.test_plans.count()},
    #         {'name': '接口数量', 'value': self.interfaces.count()},
    #         {'name': '定时任务数量', 'value': 0},
    #         {'name': '执行记录数量', 'value': Record.objects.filter(plan__project=self).count()},
    #     ]
    #
    # def bugs(self):
    #     """
    #     返回项目的bugs统计信息
    #     """
    #     return [
    #         {'name': 'Bug总数量', 'value': self.bug_set.count()},
    #         {'name': '未处理Bug数', 'value': self.bug_set.filter(status='未处理').count()},
    #         {'name': '处理中Bug数', 'value': self.bug_set.filter(status='处理中').count()},
    #         {'name': '处理完Bug数量', 'value': self.bug_set.filter(status='处理完').count()},
    #         {'name': '无效Bug数', 'value': self.bug_set.filter(status='无效bug').count()},
    #     ]
    #


# class TestEnv(BaseModel):
#     name = models.CharField(max_length=50, help_text='环境名称', verbose_name='环境名称')
#     project = models.ForeignKey(Project, on_delete=models.CASCADE, help_text='项目ID', related_name='test_envs')
#     global_variable = models.JSONField(help_text='全局变量', verbose_name='全局变量', default=dict, null=True)
#     debug_global_variable = models.JSONField(help_text='debug模式全局变量', verbose_name='debug模式')
#     db = models.JSONField(help_text='数据库配置', verbose_name='数据库配置', default=list, null=True)
#     host = models.CharField(help_text='base_url地址', verbose_name='base_url地址', max_length=100, blank=True)
#     headers = models.JSONField(help_text='请求头', verbose_name='请求头', default=dict, null=True)
#     global_func = models.TextField(help_text='用例工具文件', verbose_name='用例工具文件',
#                                    default=open('utils/global_func.py', 'r', encoding='utf-8').read(),
#                                    blank=True)


# class Interface(BaseModel):
#
#     CHOICES = [
#         (1, '项目接口'),
#         (2, '外部接口')
#     ]
#     project = models.ForeignKey(Project, on_delete=models.CASCADE, help_text='项目ID', verbose_name=
#                                 '项目ID', related_name='interfaces')
#     name = models.CharField(max_length=50, help_text='接口名称', verbose_name='接口名称')
#     url = models.CharField(max_length=200, help_text='接口路径', verbose_name='接口路径')
#     method = models.CharField(max_length=50, help_text='请求方法', verbose_name='请求方法')
#     type = models.CharField(verbose_name='接口类型', help_text='接口类型', max_length=40, choices=CHOICES)
#
#     def __str__(self):
#         return self.url
#
#     class Meta:
#         db_table = 'tb_interface'

