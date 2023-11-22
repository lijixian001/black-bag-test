from utils.base import BaseSerializer
from apps.tests.models import Case, Step, CaseRunLog

from rest_framework import serializers


class CaseSerializers(BaseSerializer):
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)
    type_name = serializers.CharField(source='get_type_display', read_only=True)

    class Meta:
        model = Case
        fields = '__all__'


class StepSerializers(BaseSerializer):
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)

    class Meta:
        model = Step
        fields = '__all__'


class CaseRunLogsSerializers(BaseSerializer):

    result_value = serializers.CharField(source='get_result_display', read_only=True)

    class Meta:
        model = CaseRunLog
        fields = '__all__'
