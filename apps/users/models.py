import re

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError

from utils.models import BaseModel


def validate_phone_number(phone):
    if not re.match(r'^1[3-9]\d{9}', phone):
        raise ValidationError('手机号码格式不正确')


class User(AbstractUser, BaseModel):
    phone = models.CharField('手机号码', unique=True, max_length=11, help_text='手机号码', null=True,
                             error_messages={'unique': '手机号码已注册'}, validators=[validate_phone_number])

    class Meta:
        db_table = 'user'
        verbose_name = '用户表'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.phone

    REQUIRED_FIELDS = ['phone']

