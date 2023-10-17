import os

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from django.conf import settings

from .models import TestStep, TestPlan, TestScene, SceneData, UploadFileModel
from .serializers import TestStepSerializers, TestStepDetailSerializers, UploadFileSerializer, TestSceneSerializers
from .filters import TestStepFilter
from utils.models import BasePageNumberPagination


class TestStepViewSet(ModelViewSet):
    queryset = TestStep.objects.all()
    serializer_class = TestStepSerializers
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = TestStepFilter

    def get_serializer_class(self):
        if self.action == 'retrieve' or self.action == 'list':
            return TestStepDetailSerializers
        return super().get_serializer_class()


class UploadFileViewSet(ModelViewSet):
    serializer_class = UploadFileSerializer
    queryset = UploadFileModel.objects.all()
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        size = self.request.data['file'].size
        name = self.request.data['file'].name
        if size > 1024 * 300:
            raise ValidationError({'mgs': '文件大小不能超过300kb'})
        file_type = self.request.data['file'].content_type
        path = str(settings.MEDIA_ROOT / name)
        info = [name, path, file_type]
        serializer.save(info=info)

    def perform_destroy(self, instance):
        os.remove(instance.file.path)
        instance.delete()


class TestSceneViewSet(ModelViewSet):

    queryset = TestScene.objects.all()
    serializer_class = TestSceneSerializers
    permission_classes = [IsAuthenticated]
    filterset_fields = ['testplan', 'project']


