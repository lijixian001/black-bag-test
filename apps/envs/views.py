from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from utils.base import BasePageNumberPagination
from apps.envs.models import (
    Env,
    EnvDb,
    EnvPlant
)
from apps.envs.serializers import (
    EnvSerializers,
)
from apps.envs.filters import (
    EnvFilter
)


class EnvViewSet(ModelViewSet):
    serializer_class = EnvSerializers
    queryset = Env.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = EnvFilter
