from rest_framework import serializers

from .models import Project, Interface, TestEnv
from testplans.models import TestStep


class ProjectSerializer(serializers.ModelSerializer):

    create_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', required=False, read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'create_time', 'name', 'leader', 'desc', 'info', 'bugs']


class InterfaceToStepSerializer(serializers.ModelSerializer):

    class Meta:
        model = TestStep
        fields = ['id', 'title']


class InterfaceSerializer(serializers.ModelSerializer):
    steps = InterfaceToStepSerializer(source='teststep_set', many=True, read_only=True)

    class Meta:
        model = Interface
        fields = '__all__'


class TestEnvSerializer(serializers.ModelSerializer):

    class Meta:
        model = TestEnv
        fields = '__all__'
