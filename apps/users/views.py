from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.permissions import IsAuthenticated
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


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    # def post(self, request, *args, **kwargs):
    #
    #     serializer = self.get_serializer(data=request.data)
    #
    #     # if not serializer.is_valid():
    #     #     return Response({'error': '账号或密码错误'}, status=status.HTTP_401_UNAUTHORIZED)
    #
    #     return Response(serializer.validated_data, status=status.HTTP_200_OK)


class MyTokenRefreshView(TokenRefreshView):
    serializer_class = MyTokenRefreshSerializer


class RegisterView(CreateAPIView):
    # authentication_classes = [None]
    serializer_class = UserRegisterSerializers


class PermissionView(ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAuthenticated]






