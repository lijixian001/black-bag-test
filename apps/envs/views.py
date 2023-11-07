from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view
from rest_framework.response import Response

from utils.base import BasePageNumberPagination
from utils.base_view import BaseModelViewSet
from apps.envs.models import (
    Env,
    EnvDb,
    EnvPlant,
    EnvService,
    Service,
    Plant,
    Module,
    Page,
    Headers
)
from apps.envs.serializers import (
    EnvSerializers,
    HeadersSerializers,
    ServiceSerializers,
    EnvServiceSerializers,
    PlantSerializers,
    EnvPlantSerializers,
    ModuleSerializers,
    PageSerializers
)
from apps.envs.filters import (
    EnvFilter,
    HeadersFilter,
    ServiceFilter,
    EnvServiceFilter,
    PlantFilter,
    EnvPlantFilter,
    ModuleFilter,
    PageFilter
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


class HeadersViewSet(BaseModelViewSet):
    serializer_class = HeadersSerializers
    queryset = Headers.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = HeadersFilter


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


class ModuleViewSet(BaseModelViewSet):
    serializer_class = ModuleSerializers
    queryset = Module.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = ModuleFilter


class PageViewSet(BaseModelViewSet):
    serializer_class = PageSerializers
    queryset = Page.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = PageFilter


@api_view(['POST'])
def get_all_plant_module(request):
    all_plant = []
    plants = Plant.objects.all().filter(is_delete=False).values()
    for plant in plants:
        plant['children'] = Module.objects.all().filter(is_delete=False, plant=plant['id']).values()
        all_plant.append(plant)
    return Response(all_plant)
