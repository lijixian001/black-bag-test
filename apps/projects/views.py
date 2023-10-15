from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from rest_framework import filters

from .models import Project, Interface, TestEnv
from .serializers import ProjectSerializer, InterfaceSerializer, TestEnvSerializer
from .filters import ProjectFilter, InterfaceFilter
from utils.models import BasePageNumberPagination


class ProjectViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    filterset_class = ProjectFilter


class InterfaceViewSet(ModelViewSet):
    queryset = Interface.objects.all()
    serializer_class = InterfaceSerializer
    permission_classes = [IsAuthenticated]
    filterset_class = InterfaceFilter
    pagination_class = BasePageNumberPagination


class TestEnvViewSet(ModelViewSet):
    queryset = TestEnv.objects.all()
    serializer_class = TestEnvSerializer
    permission_classes = [IsAuthenticated]
