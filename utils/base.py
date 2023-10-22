from django.db import models
from rest_framework.renderers import JSONRenderer
from rest_framework.request import Request
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from rest_framework import serializers


class BaseSerializer(serializers.ModelSerializer):
    create_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', required=False, read_only=True)
    update_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', required=False, read_only=True)
    is_delete = serializers.BooleanField(read_only=True, required=False)


class BaseModel(models.Model):
    is_delete = models.BooleanField('逻辑删除', help_text='逻辑删除', default=False)
    create_time = models.DateTimeField(help_text='创建时间', auto_now_add=True, verbose_name='创建时间')
    update_time = models.DateTimeField(help_text='更新时间', auto_now=True, verbose_name='更新时间')

    class Meta:
        abstract = True


class BasePageNumberPagination(PageNumberPagination):
    page_size = 10
    max_page_size = 100
    page_size_query_param = 'size'
    page_query_param = 'page'


class CustomRender(JSONRenderer):

    def render(self, data, accepted_media_type=None, renderer_context=None):
        """
        重写render方法，并在该方法内自定义返回数据格式
        """
        status_code = renderer_context['response'].status_code
        response = {
            "code": status_code,
            "msg": "ok" if status_code in [status.HTTP_200_OK, status.HTTP_201_CREATED] else "error",
        }
        if data:
            if 'results' in data:
                response.update(data)
            elif isinstance(data, list):
                response['results'] = data
            else:
                response['result'] = data

        return super().render(response, accepted_media_type=accepted_media_type, renderer_context=renderer_context)



