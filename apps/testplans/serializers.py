from utils.models import BaseSerializer

from .models import TestStep, TestPlan, TestScene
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
