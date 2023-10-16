from utils.models import BaseSerializer
from rest_framework import serializers
from .models import TestStep, TestPlan, TestScene, UploadFileModel
from projects.serializers import InterfaceSerializer


class TestStepSerializers(BaseSerializer):

    class Meta:
        model = TestStep
        fields = '__all__'


class TestStepDetailSerializers(BaseSerializer):
    interface = InterfaceSerializer()

    class Meta:
        model = TestStep
        fields = '__all__'


class UploadFileSerializer(BaseSerializer):
    file = serializers.FileField(write_only=True)
    info = serializers.JSONField(read_only=True)

    class Meta:
        model = UploadFileModel
        fields = '__all__'


class TestSceneSerializers(BaseSerializer):

    class Meta:
        model = TestScene
        fields = '__all__'
