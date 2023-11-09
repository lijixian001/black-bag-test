from utils.base import BaseSerializer
from apps.tests.models import Case, Step

from rest_framework import serializers


class CaseSerializers(BaseSerializer):
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)

    class Meta:
        model = Case
        fields = '__all__'


class StepSerializers(BaseSerializer):
    module_name = serializers.CharField(source='module.name', read_only=True)
    plant_name = serializers.CharField(source='module.plant.name', read_only=True)

    class Meta:
        model = Step
        fields = '__all__'
