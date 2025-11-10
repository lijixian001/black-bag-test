import re

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError

from utils.base import BaseModel


class User(AbstractUser, BaseModel):
    email = models.EmailField(help_text='邮箱', unique=True)
    role = models.ForeignKey('Role', help_text='所属角色', on_delete=models.DO_NOTHING)
    menu_background_color = models.CharField('左侧菜单背景颜色', max_length=25, default='rgba(255, 255, 255, 0.85)')
    menu_text_color = models.CharField('左侧菜单文字颜色', max_length=25, default='rgba(4, 4, 4, 0.85)')
    active_text_color = models.CharField('左侧菜单高亮颜色', max_length=25, default='rgba(0, 123, 255, 1)')
    tag_background_color = models.CharField('顶部背景颜色', max_length=25, default='rgba(255, 255, 255, 0.85)')
    el_tag_background_color = models.CharField('标签背景颜色', max_length=25, default='rgba(255, 255, 255, 0.85)')
    tag_text_color = models.CharField('左侧菜单文字颜色', max_length=25, default='rgba(4, 4, 4, 0.85)')
    height_tag_background_color = models.CharField('高亮标签背景颜色', max_length=25, default='rgba(0, 123, 255, 1)')
    body_background_color = models.CharField('主部背景颜色', max_length=25, default='rgba(248, 245, 245, 0.85)')

    class Meta:
        db_table = 'tb_user'
        verbose_name = '用户表'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.username

    REQUIRED_FIELDS = ['email']


# class UserProject(BaseModel):
#     user = models.ForeignKey(User, on_delete=models.PROTECT)
#     project = models.ForeignKey('projects.Project', on_delete=models.DO_NOTHING)
#     is_leader = models.BooleanField(default=False, help_text='是否是项目负责人')
#
#     class Meta:
#         db_table = 'tb_user_project'
#         verbose_name = '用户项目表'
#         verbose_name_plural = verbose_name
class Group(BaseModel):
    name = models.CharField('分组名称', help_text='分组名称', max_length=20)
    sort = models.IntegerField('排序值', default=0)

    class Meta:
        db_table = 'tb_group'
        verbose_name = '分组表'
        verbose_name_plural = verbose_name
        ordering = ['sort']


class Navigation(BaseModel):
    group = models.ForeignKey(Group, on_delete=models.PROTECT)
    name = models.CharField('导航名称', help_text='导航名称', max_length=20)
    color = models.CharField('背景颜色', help_text='背景颜色', max_length=30)
    icon_url = models.URLField(verbose_name='图标地址')
    url = models.URLField(verbose_name='跳转地址')

    class Meta:
        db_table = 'tb_navigation'
        verbose_name = '导航表'
        verbose_name_plural = verbose_name


class Role(BaseModel):
    name = models.CharField('角色名称', help_text='角色名称', max_length=20, unique=True)
    permission = models.ManyToManyField('Permission', help_text='所属角色', through='RolePermission')

    def users(self):
        return self.user_set.count()

    def permissions(self):
        return RolePermission.objects.filter(role_id=self, has_permission=True).count()

    class Meta:
        db_table = 'tb_role'
        verbose_name = '角色表'
        verbose_name_plural = verbose_name


class RolePermission(BaseModel):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey('Permission', on_delete=models.DO_NOTHING)
    has_permission = models.BooleanField('是否有权限', default=False)
    has_read_permission = models.BooleanField('是否有读的权限', default=False)
    has_edit_permission = models.BooleanField('是否有编辑权限', default=False)
    has_add_permission = models.BooleanField('是否有新增权限', default=False)
    has_delete_permission = models.BooleanField('是否有删除权限', default=False)

    class Meta:
        db_table = 'tb_role_permission'
        verbose_name = '角色权限表'
        verbose_name_plural = verbose_name


class Permission(BaseModel):
    class MenuLevel(models.IntegerChoices):
        FIRST_MENU = 1, '一级菜单'
        SECOND_MENU = 2, '二级菜单'

    name = models.CharField('菜单名称', max_length=20, help_text='权限名称')
    level = models.IntegerField(choices=MenuLevel.choices, default=MenuLevel.FIRST_MENU, help_text='菜单类型')
    parent = models.IntegerField('父ID', help_text='父ID', default=0)
    path = models.CharField('菜单跳转路径', max_length=50, help_text='菜单跳转路径')
    icon = models.CharField('菜单图标', max_length=20, help_text='菜单图标')

    class Meta:
        db_table = 'tb_permission'
        verbose_name = '权限表'
        verbose_name_plural = verbose_name

