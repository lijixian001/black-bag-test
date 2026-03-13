from django.db import models

from utils.base import BaseModel



class Project(BaseModel):

    class MsgPushType(models.IntegerChoices):
        FeiShu = 1, '飞书'
        DingDing = 2, '钉钉'
        Email = 3, '邮箱'
    name = models.CharField(max_length=50, help_text='项目名称')
    desc = models.CharField(max_length=200, help_text='项目描述', verbose_name='项目描述')
    msg_push_type = models.IntegerField(verbose_name='消息推送类型', default=MsgPushType.DingDing, choices=MsgPushType.choices)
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


class AiConfig(BaseModel):
    """
    AI 大模型接入配置表
    用于存储项目下各个 AI 供应商的 API 配置信息
    """
    # 关联项目（必填）
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='ai_configs',      # 便于反向查询：project.ai_configs.all()
        verbose_name='所属项目',
        help_text='配置所属的项目'
    )

    # 供应商显示名称（如 'DeepSeek', '腾讯混元'）
    provider_name = models.CharField(
        max_length=100,
        verbose_name='供应商名称',
        help_text='前端显示的供应商名称'
    )

    # API 密钥（敏感信息，建议加密存储，此处仅做基本设计）
    api_key = models.CharField(
        max_length=512,                   # 根据实际密钥长度调整
        verbose_name='API Key',
        help_text='调用 API 所需的密钥'
    )

    # API 地址
    api_url = models.URLField(
        max_length=500,
        verbose_name='API URL',
        help_text='API 的请求地址'
    )

    # 模型名称
    model_name = models.CharField(
        max_length=100,
        db_index=True,
        verbose_name='模型名称',
        help_text='使用的具体模型，如 deepseek-chat'
    )

    # 启用状态（可用于控制配置是否生效）
    is_active = models.BooleanField(
        default=True,
        verbose_name='是否启用',
        help_text='勾选表示该配置可用，否则不可用'
    )

    class Meta:
        db_table = 'tb_project_ai_config'           # 保持与原有代码一致
        verbose_name = 'AI大模型接入配置'
        verbose_name_plural = verbose_name
        # 联合唯一约束：同一个项目下，不允许相同的供应商+模型重复配置（可根据业务需求调整）
        unique_together = [['project', 'provider_name', 'model_name']]
        # 索引优化
        indexes = [
            models.Index(fields=['project', 'is_active']),
        ]

    def __str__(self):
        return f"{self.project.name} - {self.provider_name} - {self.model_name}"







