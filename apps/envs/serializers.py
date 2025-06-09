from utils.base import BaseSerializer
from apps.envs.models import (
    Env,
    EnvGlobalParams,
    Service,
    Plant,
    EnvPlant,
    EnvDb,
    Db,
    EnvService,
    Module,
    Page,
    Headers,
    Cookies,
    EnvWebExecutor,
    EnvAppExecutor
)

from rest_framework import serializers


class EnvSerializers(BaseSerializer):

    class Meta:
        model = Env
        fields = '__all__'


class EnvGlobalParamsSerializers(BaseSerializer):
    env_name = serializers.CharField(source='env.name', read_only=True)

    class Meta:
        model = EnvGlobalParams
        fields = '__all__'


class EnvWebExecutorSerializers(BaseSerializer):
    type = serializers.IntegerField(error_messages={'required': '请选择执行机类型'})
    status_name = serializers.CharField(source='get_status_display', read_only=True)
    name = serializers.CharField(error_messages={'required': '请输入执行机名称'})
    url = serializers.CharField(error_messages={'required': '请输入执行机地址'})
    vnc_url = serializers.CharField(error_messages={'required': '请输入执行机VNC地址'})

    class Meta:
        model = EnvWebExecutor
        fields = '__all__'


class EnvAppExecutorSerializers(BaseSerializer):
    status_name = serializers.CharField(source='get_status_display', read_only=True)
    class Meta:
        model = EnvAppExecutor
        fields = '__all__'


class ServiceSerializers(BaseSerializer):

    class Meta:
        model = Service
        fields = '__all__'


class DbSerializers(BaseSerializer):

    class Meta:
        model = Db
        fields = '__all__'


class HeadersSerializers(BaseSerializer):
    service_name = serializers.CharField(source='service.name', read_only=True)

    class Meta:
        model = Headers
        fields = ['name', 'service_name', 'id', 'create_time', 'update_time', 'create_by_name', 'update_by_name',
                  'value', 'service', 'project']

    def validate_service(self, value):
        # 检查service是否已经在Headers表中存在
        if not self.instance:
            if Headers.objects.filter(service=value, is_delete=False).exists():
                raise serializers.ValidationError("该服务下已经存在通用请求体")
        return value


class CookiesSerializers(BaseSerializer):
    plant_name = serializers.CharField(source='plant.name', read_only=True)
    type_name = serializers.CharField(source='get_type_display', read_only=True)

    class Meta:
        model = Cookies
        fields = ['name', 'plant_name', 'id', 'create_time', 'update_time', 'create_by_name', 'update_by_name',
                  'value', 'plant', 'project', 'type_name', 'type']

    def validate_service(self, value):
        # 检查service是否已经在Headers表中存在
        if not self.instance:
            if Cookies.objects.filter(service=value).exists():
                raise serializers.ValidationError("该服务下已经存在Cookies")
        return value


class EnvServiceSerializers(BaseSerializer):
    env_name = serializers.CharField(source='env.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)

    class Meta:
        model = EnvService
        fields = ['env_name', 'service_name', 'id', 'create_time', 'update_time', 'create_by_name', 'update_by_name',
                  'env', 'service', 'host']


class EnvDbSerializers(BaseSerializer):
    env_name = serializers.CharField(source='env.name', read_only=True)
    db_name = serializers.CharField(source='db.name', read_only=True)
    type_name = serializers.CharField(source='get_type_display', read_only=True)

    class Meta:
        model = EnvDb
        fields = '__all__'


class PlantSerializers(BaseSerializer):

    class Meta:
        model = Plant
        fields = '__all__'


class EnvPlantSerializers(BaseSerializer):
    env_name = serializers.CharField(source='env.name', read_only=True)
    plant_name = serializers.CharField(source='plant.name', read_only=True)

    class Meta:
        model = EnvPlant
        fields = ['env_name', 'plant_name', 'id', 'create_time', 'update_time', 'create_by_name', 'update_by_name',
                  'env', 'plant', 'host', 'activity']


class ModuleSerializers(BaseSerializer):

    plant_name = serializers.CharField(source='plant.name', read_only=True)

    class Meta:
        model = Module
        fields = '__all__'


class PageSerializers(BaseSerializer):

    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)

    class Meta:
        model = Page
        fields = '__all__'
