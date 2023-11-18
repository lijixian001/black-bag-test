from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from utils.base import BasePageNumberPagination
from apps.tests.filters import CaseFilter, StepFilter
from apps.tests.models import Case, Step
from apps.interfaces.models import Api
from apps.tests.serializers import CaseSerializers, StepSerializers
from utils.base_view import BaseModelViewSet
from apps.envs.models import Plant, Module


@api_view(['GET'])
def action_keys(request: Request):
    project_id = request.query_params.get('project')
    plants = Plant.objects.all().filter(project=project_id).values()
    for plant_obj in plants:
        plant_obj['children'] = Module.objects.all().filter(plant=plant_obj['id']).values()
        if not plant_obj['children']:
            plant_obj['disabled'] = True
        for module_obj in plant_obj['children']:
            module_obj['children'] = Api.objects.all().filter(module=module_obj['id']).values()
            if not module_obj['children']:
                module_obj['disabled'] = True
    data = [
        {
            "name": 'api',
            "children": plants
        },
        {
            "name": 'selenium',
            "children": [
                {
                    "name": 'get',
                },
                {
                    "name": 'click',
                },
                {
                    "name": 'send',
                },
            ]
        },
    ]
    return Response(data=data, status=200)


class CaseViewSet(BaseModelViewSet):
    serializer_class = CaseSerializers
    queryset = Case.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = CaseFilter


class StepViewSet(BaseModelViewSet):
    serializer_class = StepSerializers
    queryset = Step.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = StepFilter
