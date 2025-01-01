import uuid
import json
import copy
from functools import lru_cache
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from utils.base_view import BaseModelViewSet
from utils.base import BasePageNumberPagination

from apps.interfaces.models import Api
from apps.interfaces.serializers import ApiSerializers
from rest_framework.permissions import IsAuthenticated
from apps.interfaces.filters import ApiFilter


class ApiViewSet(BaseModelViewSet):
    serializer_class = ApiSerializers
    queryset = Api.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = ApiFilter


@api_view(['POST'])
def json_obj_to_list(request: Request):
    """
    处置json导出过程中，json类型转化成数组
    """
    json_data = request.data.get('json_data')
    json_data = json.loads(json_data)
    base_json_params = request.data.get('json_params')
    table_data = []
    _json_to_dict(table_data, json_data, base_json_params, 0)
    return Response(data=table_data, status=200)


def _json_to_dict(table_data, json_data, base_json_params, level):
    if type(json_data) is dict:
        for key, value in json_data.items():
            base_json_params = copy.copy(base_json_params)
            base_json_params['id'] = uuid.uuid4()
            base_json_params['name'] = key
            base_json_params['level'] = level
            if type(value) is dict:
                base_json_params['children'] = []
                base_json_params['type'] = 'Dict'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is list:
                base_json_params['children'] = []
                base_json_params['type'] = 'List'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is str:
                base_json_params['type'] = 'Str'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is int:
                base_json_params['type'] = 'Int'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is float:
                base_json_params['type'] = 'Float'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is bool:
                base_json_params['type'] = 'Bool'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            else:
                base_json_params['type'] = 'type error'
                base_json_params['value'] = value
                table_data.append(base_json_params)
    else:
        for index, value in enumerate(json_data):
            base_json_params = copy.copy(base_json_params)
            base_json_params['id'] = uuid.uuid4()
            base_json_params['name'] = index
            base_json_params['level'] = level
            if type(value) is dict:
                base_json_params['children'] = []
                base_json_params['type'] = 'Dict'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is list:
                base_json_params['children'] = []
                base_json_params['type'] = 'List'
                table_data.append(base_json_params)
                _json_to_dict(base_json_params['children'], value, base_json_params, level + 1)
            elif type(value) is str:
                base_json_params['type'] = 'Str'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is int:
                base_json_params['type'] = 'Int'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is float:
                base_json_params['type'] = 'Float'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            elif type(value) is bool:
                base_json_params['type'] = 'Bool'
                base_json_params['value'] = value
                table_data.append(base_json_params)
            else:
                base_json_params['type'] = 'type error'
                base_json_params['value'] = value
                table_data.append(base_json_params)




