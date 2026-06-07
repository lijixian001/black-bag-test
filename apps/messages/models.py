from django.db import models
from django_eventstream import send_event

from utils.base import BaseModel


class Message(BaseModel):
    """
    消息通知模型
    用于存储系统发送给用户的消息通知
    """
    class MessageType(models.IntegerChoices):
        SYSTEM = 1, '系统通知'
        TASK = 2, '任务通知'
        ALERT = 3, '告警通知'

    user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='messages',
        verbose_name='接收用户'
    )
    project = models.ForeignKey(
        'projects.Project',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='关联项目'
    )
    title = models.CharField(max_length=200, verbose_name='消息标题')
    content = models.TextField(verbose_name='消息内容', blank=True, default='')
    message_type = models.IntegerField(
        verbose_name='消息类型',
        choices=MessageType.choices,
        default=MessageType.SYSTEM
    )
    is_read = models.BooleanField(verbose_name='是否已读', default=False)
    read_time = models.DateTimeField(verbose_name='阅读时间', null=True, blank=True)
    related_url = models.CharField(
        max_length=500,
        verbose_name='关联链接',
        blank=True,
        default=''
    )

    class Meta:
        db_table = 'tb_message'
        verbose_name = '消息通知'
        verbose_name_plural = verbose_name
        ordering = ['-create_time']

    def __str__(self):
        return f"{self.user.username} - {self.title}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        
        # 只在创建新消息时触发 SSE 事件推送
        if is_new:
            channel = f'messages_{self.user_id}'
            send_event(channel, 'message', {
                'id': self.id,
                'title': self.title,
                'content': self.content,
                'message_type': self.message_type,
                'is_read': self.is_read,
                'related_url': self.related_url,
                'create_time': self.create_time.strftime('%Y-%m-%d %H:%M:%S'),
            })