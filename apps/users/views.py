from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.permissions import IsAuthenticated
from rest_framework.utils.serializer_helpers import ReturnList
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView
from apps.users.models import Permission, Role, RolePermission
from apps.users.serializers import (
    LoginSerializer,
    MyTokenRefreshSerializer,
    UserRegisterSerializers,
    PermissionSerializer,
    RoleSerializer,
    RolePermissionSerializer
)
from utils.base_view import BaseModelViewSet
from utils.base import BasePageNumberPagination
from apps.users.filters import PermissionFilter, RoleFilter


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


class MyTokenRefreshView(TokenRefreshView):
    serializer_class = MyTokenRefreshSerializer


class RegisterView(CreateAPIView):
    # authentication_classes = [None]
    serializer_class = UserRegisterSerializers


class RolePermissionViewSet(BaseModelViewSet):
    queryset = RolePermission.objects.all()
    serializer_class = RolePermissionSerializer
    permission_classes = [IsAuthenticated]


class RoleViewSet(BaseModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = RoleFilter

    def retrieve(self, request, *args, **kwargs):
        response = super().retrieve(request, *args, **kwargs)
        role_permissions = response.data['role_permissions']
        role_permissions.sort(key=lambda x: x['permission']['level'])
        results = {}
        for permission_obj in role_permissions:
            if permission_obj['permission']['level'] == 1:
                results[permission_obj['permission']['id']] = permission_obj
                results[permission_obj['permission']['id']]['children'] = []
            else:
                results[permission_obj['permission']['parent']]['children'].append(permission_obj)
        response.data['role_permissions'] = results
        return response


class PermissionView(BaseModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    # permission_classes = [IsAuthenticated]
    filterset_class = PermissionFilter

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        if request.query_params.get('back_list'):
            return response
        all_count = len(response.data)
        response.data.sort(key=lambda x: x['level'])
        results = {}
        for permission_obj in response.data:
            permission_obj['count'] = all_count
            permission_obj['has_permission'] = False
            permission_obj['has_read_permission'] = False
            permission_obj['has_edit_permission'] = False
            permission_obj['has_add_permission'] = False
            permission_obj['has_delete_permission'] = False
            if permission_obj['level'] == 1:
                results[permission_obj['id']] = permission_obj
                results[permission_obj['id']]['children'] = []
            else:
                results[permission_obj['parent']]['children'].append(permission_obj)
        response.data = results.values()
        return response






