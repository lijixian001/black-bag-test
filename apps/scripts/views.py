from rest_framework.permissions import IsAuthenticated

from utils.base import BasePageNumberPagination
from apps.scripts.filters import PythonScriptFilter, EnumScriptFilter
from apps.scripts.models import PythonScript, EnumScript
from apps.scripts.serializers import PythonScriptSerializers, EnumScriptSerializers
from utils.base_view import BaseModelViewSet


class PythonScriptViewSet(BaseModelViewSet):
    serializer_class = PythonScriptSerializers
    queryset = PythonScript.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = PythonScriptFilter


class EnumScriptViewSet(BaseModelViewSet):
    serializer_class = EnumScriptSerializers
    queryset = EnumScript.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = EnumScriptFilter
