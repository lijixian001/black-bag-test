from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.permissions import IsAuthenticated
from rest_framework.utils.serializer_helpers import ReturnList
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView
from apps.users.models import Permission
from apps.users.serializers import (
    LoginSerializer,
    MyTokenRefreshSerializer,
    UserRegisterSerializers,
    PermissionSerializer
)
from utils.base_view import BaseModelViewSet
from apps.users.filters import PermissionFilter


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


class MyTokenRefreshView(TokenRefreshView):
    serializer_class = MyTokenRefreshSerializer


class RegisterView(CreateAPIView):
    # authentication_classes = [None]
    serializer_class = UserRegisterSerializers


class PermissionView(BaseModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    # permission_classes = [IsAuthenticated]
    filterset_class = PermissionFilter

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        if request.query_params.get('back_list'):
            return response
        response.data.sort(key=lambda x: x['level'])
        results = {}
        for permission_obj in response.data:
            if permission_obj['level'] == 1:
                results[permission_obj['id']] = permission_obj
                results[permission_obj['id']]['children'] = []
            else:
                results[permission_obj['parent']]['children'].append(permission_obj)
        response.data = results
        return response






