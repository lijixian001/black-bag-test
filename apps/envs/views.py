from rest_framework.permissions import IsAuthenticated

from utils.base import BasePageNumberPagination
from utils.base_view import BaseModelViewSet
from apps.envs.models import (
    Env,
    EnvDb,
    EnvPlant,
    EnvService,
    Service,
    Plant
)
from apps.envs.serializers import (
    EnvSerializers,
    ServiceSerializers,
    EnvServiceSerializers,
    PlantSerializers,
    EnvPlantSerializers
)
from apps.envs.filters import (
    EnvFilter,
    ServiceFilter,
    EnvServiceFilter,
    PlantFilter,
    EnvPlantFilter
)


class EnvViewSet(BaseModelViewSet):
    serializer_class = EnvSerializers
    queryset = Env.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = EnvFilter


class ServiceViewSet(BaseModelViewSet):
    serializer_class = ServiceSerializers
    queryset = Service.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = ServiceFilter


class EnvServiceViewSet(BaseModelViewSet):
    serializer_class = EnvServiceSerializers
    queryset = EnvService.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = EnvServiceFilter


class PlantViewSet(BaseModelViewSet):
    serializer_class = PlantSerializers
    queryset = Plant.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = PlantFilter


class EnvPlantViewSet(BaseModelViewSet):
    serializer_class = EnvPlantSerializers
    queryset = EnvPlant.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = EnvPlantFilter
