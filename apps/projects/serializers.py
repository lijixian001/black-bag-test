from rest_framework import serializers

from .models import Project
from utils.base import BaseSerializer


class ProjectSerializer(BaseSerializer):

    class Meta:
        model = Project
        fields = ['id', 'create_time', 'name', 'leader', 'desc', 'update_time', 'create_by_name', 'update_by_name']


# class InterfaceToStepSerializer(serializers.ModelSerializer):
#
#     class Meta:
#         model = TestStep
#         fields = ['id', 'title']
#
#
# class InterfaceSerializer(BaseSerializer):
#
#     steps = InterfaceToStepSerializer(source='teststep_set', many=True, read_only=True)
#
#     class Meta:
#         model = Interface
#         fields = '__all__'

