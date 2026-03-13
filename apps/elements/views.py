import json
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework.permissions import IsAuthenticated
from utils.base import BasePageNumberPagination
from apps.elements.filters import ElementFilter
from apps.elements.models import Element
from apps.elements.serializers import ElementSerializers
from utils.base_view import BaseModelViewSet


class ElementViewSet(BaseModelViewSet):
    serializer_class = ElementSerializers
    queryset = Element.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = ElementFilter


@api_view(['POST'])
def import_element(request: Request):
    """
    处置json导出过程中，json类型转化成数组
    """
    data = request.data.get('value')
    try:
        data = json.loads(data)
    except Exception:
        return Response(data={"msg": "格式错误，请传入 JSON 对象或数组"}, status=400)

    # 1. 非空校验
    if not data:
        return Response(data={"msg": "导入内容不能为空"}, status=400)

    # # 2. 格式校验
    # if not isinstance(data, (dict, list)):
    #     return Response(data={"msg": "格式错误，请传入 JSON 对象或数组"}, status=400)

    # 3. 执行导入
    if isinstance(data, list):
        for element_obj in data:
            try:
                Element.objects.create(project_id=element_obj["project"], module_id=element_obj["module"],
                                       name=element_obj["name"], type=element_obj["type"], web=element_obj.get("web", []),
                                       ios=element_obj.get("ios", []), android=element_obj.get("android", []),
                                       create_by=request.user, update_by=request.user)
            except Exception as e:
                pass

    else:
        Element.objects.create(project_id=data["project"], module_id=data["module"],
                               name=data["name"], type=data["type"], web=data.get("web", []),
                               ios=data.get("ios", []), android=data.get("android", []),
                               create_by=request.user, update_by=request.user)

    # 4. 统计
    total = len(data) if isinstance(data, list) else 1

    return Response(data={
        "msg": f"导入完成",
        "total": total,
    }, status=200)