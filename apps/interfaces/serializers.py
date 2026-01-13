from rest_framework import serializers
from django.db.models import Q
from utils.base import BaseSerializer
from apps.interfaces.models import Api, ApiMock
from apps.tests.models import Step, Case, CaseSteps
from apps.tests.serializers import CaseNameSerializer
from core.run_case import StepType


class ApiSerializers(BaseSerializer):
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    status_name = serializers.CharField(source='get_status_display', read_only=True)
    service = serializers.PrimaryKeyRelatedField(read_only=True, help_text="服务ID（根据模块自动获取）")
    case_info = serializers.SerializerMethodField()

    class Meta:
        model = Api
        fields = '__all__'

    def get_case_info(self, obj):
        step_ids = Step.objects.filter(Q(keyword=obj.id, type=StepType.Request, is_delete=False) |
                                       Q(keyword=obj.id, type=StepType.ComStep, is_delete=False,
                                         com_step_type=StepType.Request)).values_list('id', flat=True)

        case_ids = set(CaseSteps.objects.filter(is_delete=False, step_id__in=step_ids).values_list('case_id', flat=True))
        case_obj_set = Case.objects.filter(id__in=case_ids)
        case_serializer = CaseNameSerializer(case_obj_set, many=True)
        return case_serializer.data

    def validate(self, attrs):
        """
        通过所属模块设置接口所属服务的值
        """
        # 获取模块和服务
        module = attrs.get('module')
        attrs['service'] = module.service

        return attrs


class ApiMockSerializers(BaseSerializer):

    class Meta:
        model = ApiMock
        fields = '__all__'

