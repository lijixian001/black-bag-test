from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.decorators import api_view
from utils.base import BasePageNumberPagination
from apps.suites.filters import SuiteFilter
from apps.suites.models import Suite
from apps.suites.serializers import SuiteSerializer
from utils.base_view import BaseModelViewSet
from core.run_suite import run_suite


class SuiteViewSet(BaseModelViewSet):
    serializer_class = SuiteSerializer
    queryset = Suite.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = SuiteFilter


@api_view(['POST'])
def run_suite_case(request: Request):
    run_suite(request.data, request.user.id)
    return Response(data='执行完成', status=200)
