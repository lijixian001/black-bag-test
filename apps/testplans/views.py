from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import TestStep, TestPlan, TestScene, SceneData
from .serializers import TestStepSerializers, TestStepDetailSerializers


class TestStepViewSet(ModelViewSet):
    queryset = TestStep.objects.all()
    serializer_class = TestStepSerializers
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'retrieve' or self.action == 'list':
            return TestStepDetailSerializers
        return super().get_serializer_class()
