from rest_framework.permissions import IsAuthenticated

from utils.base import BasePageNumberPagination
from utils.base_view import BaseModelViewSet
from apps.envs.models import (
    Env,
    EnvDb,
    EnvPlant,
    Service
)
from apps.envs.serializers import (
    EnvSerializers,
    ServiceSerializers
)
from apps.envs.filters import (
    EnvFilter,
    ServiceFilter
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
