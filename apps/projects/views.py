from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from rest_framework import filters

from apps.projects.models import Project
from apps.projects.serializers import ProjectSerializer
from apps.projects.filters import ProjectFilter
from utils.base import BasePageNumberPagination
from utils.base_view import BaseModelViewSet


class ProjectViewSet(BaseModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = ProjectFilter


# class InterfaceViewSet(ModelViewSet):
#     queryset = Interface.objects.all()
#     serializer_class = InterfaceSerializer
#     permission_classes = [IsAuthenticated]
#     filterset_class = InterfaceFilter
#     pagination_class = BasePageNumberPagination
#
#
# class TestEnvViewSet(ModelViewSet):
#     queryset = TestEnv.objects.all()
#     serializer_class = TestEnvSerializer
#     permission_classes = [IsAuthenticated]
