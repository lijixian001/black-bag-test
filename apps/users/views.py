from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.permissions import AllowAny
from rest_framework.validators import ValidationError
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.permissions import IsAuthenticated
from rest_framework.utils.serializer_helpers import ReturnList
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView
from apps.users.models import Permission, Role, RolePermission, User, Group, Navigation
from apps.projects.models import Project
from apps.users.serializers import (
    LoginSerializer,
    MyTokenRefreshSerializer,
    UserSerializers,
    GroupSerializer,
    PermissionSerializer,
    RoleSerializer,
    RolePermissionSerializer,
    NavigationSerializer,
    UserNameSerializers
)
from utils.base_view import BaseModelViewSet, BaseCreateModelViewSet
from utils.base import BasePageNumberPagination
from apps.users.filters import PermissionFilter, RoleFilter, UserFilter, GroupFilter, NavigationFilter


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


class MyTokenRefreshView(TokenRefreshView):
    serializer_class = MyTokenRefreshSerializer


class UserViewSet(BaseModelViewSet):
    serializer_class = UserSerializers
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = UserFilter

    def get_queryset(self):
        # 只在list操作时排除超级管理员
        if self.action == 'list':
            return super().get_queryset().exclude(username="admin")
        return super().get_queryset()


class GroupViewSet(BaseModelViewSet):
    serializer_class = GroupSerializer
    queryset = Group.objects.all()
    permission_classes = [AllowAny]
    authentication_classes = []
    # pagination_class = BasePageNumberPagination
    filterset_class = GroupFilter

    # def list(self, request, *args, **kwargs):
    #     response = super().list(request, *args, **kwargs)
    #     for index, group_obj in enumerate(response.data):
    #         navigation_obj = Navigation.objects.filter(is_delete=False, group=group_obj['id'])
    #         response.data[index]['navagition'] = NavigationSerializer(navigation_obj, many=True).data
    #     print(response.data, 'test')
    #     return response


class NavigationViewSet(BaseModelViewSet):
    serializer_class = NavigationSerializer
    queryset = Navigation.objects.all()
    permission_classes = [AllowAny]
    authentication_classes = []
    # pagination_class = BasePageNumberPagination
    filterset_class = NavigationFilter


class UserRegister(BaseCreateModelViewSet):
    serializer_class = UserSerializers
    queryset = User.objects.all()


class RolePermissionViewSet(BaseModelViewSet):
    queryset = RolePermission.objects.all()
    serializer_class = RolePermissionSerializer
    permission_classes = [IsAuthenticated]

    def _update_role_permission(self, role_permission, user_id):
        has_permission = role_permission['has_permission']
        has_read_permission = role_permission['has_read_permission']
        has_edit_permission = role_permission['has_edit_permission']
        has_add_permission = role_permission['has_add_permission']
        has_delete_permission = role_permission['has_delete_permission']
        role_id = self.kwargs.get('pk')
        permission_id = role_permission['id']
        role_permission_obj = RolePermission.objects.all().filter(role_id=role_id, permission_id=permission_id)

        if role_permission_obj:
            role_permission_obj = role_permission_obj[0]
            role_permission_obj.has_permission = has_permission
            role_permission_obj.has_read_permission = has_read_permission
            role_permission_obj.has_edit_permission = has_edit_permission
            role_permission_obj.has_add_permission = has_add_permission
            role_permission_obj.has_delete_permission = has_delete_permission
            role_permission_obj.create_by = user_id
            role_permission_obj.save()
        else:
            self._create_role_permission(has_permission, role_id, permission_id, has_read_permission,
                                         has_edit_permission, has_add_permission, has_delete_permission, user_id)

    @staticmethod
    def _create_role_permission(has_permission, role_id, permission_id, has_read_permission, has_edit_permission,
                                has_add_permission, has_delete_permission, user_id):
        RolePermission.objects.create(has_permission=has_permission, role_id=role_id, permission_id=permission_id,
                                      has_read_permission=has_read_permission, has_edit_permission=has_edit_permission,
                                      has_delete_permission=has_delete_permission, has_add_permission=has_add_permission,
                                      create_by=user_id, update_by=user_id)

    def create(self, request, *args, **kwargs):
        role_name = request.data['role_name']
        if Role.objects.all().filter(name=role_name):
            raise ValidationError({'msg': '角色名已存在'})
        role = Role.objects.create(name=role_name, create_by=self.request.user, update_by=self.request.user)
        for role_permission in request.data['items']:
            self._create_role_permission(role_permission['has_permission'],
                                         role.id, role_permission['id'],
                                         role_permission['has_read_permission'],
                                         role_permission['has_edit_permission'],
                                         role_permission['has_add_permission'],
                                         role_permission['has_delete_permission'],
                                         self.request.user)
            for children_role_permission in role_permission['children']:
                self._create_role_permission(children_role_permission['has_permission'], role.id,
                                             children_role_permission['id'],
                                             children_role_permission['has_read_permission'],
                                             children_role_permission['has_edit_permission'],
                                             children_role_permission['has_add_permission'],
                                             children_role_permission['has_delete_permission'],
                                             self.request.user)

        return Response({'data': role.id}, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        role_obj = Role.objects.all().get(id=self.kwargs.get('pk'))
        role_name = request.data['role_name']
        if Role.objects.all().filter(name=role_name) and role_obj.name != role_name:
            raise ValidationError({'msg': '角色名已存在11'})
        role_obj.name = role_name
        role_obj.update_by = self.request.user
        role_obj.save()
        for role_permission in request.data['items']:
            self._update_role_permission(role_permission, self.request.user)
            for children_role_permission in role_permission['children']:
                self._update_role_permission(children_role_permission, self.request.user)

        return Response({'data': role_obj.id}, status=status.HTTP_201_CREATED)


class RoleViewSet(BaseModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = RoleFilter

    @staticmethod
    def _get_permissions(role_id, is_add):
        path_permissions = {}
        permissions = list(Permission.objects.all().filter(is_delete=False).values())
        permissions.sort(key=lambda x: x['level'])
        results = {}
        for permission_obj in permissions:
            path_permissions[permission_obj['path']] = permission_obj['id']
            if role_id:
                role_permission_obj = RolePermission.objects.all().filter(role=role_id, permission=permission_obj['id'])
                if not role_permission_obj:
                    permission_obj['has_permission'] = False
                    permission_obj['has_read_permission'] = False
                    permission_obj['has_edit_permission'] = False
                    permission_obj['has_add_permission'] = False
                    permission_obj['has_delete_permission'] = False
                else:
                    role_permission_obj = role_permission_obj[0]
                    if not role_permission_obj.has_permission and not is_add:
                        continue
                    permission_obj['role_permission_id'] = role_permission_obj.id
                    permission_obj['has_permission'] = role_permission_obj.has_permission
                    permission_obj['has_read_permission'] = role_permission_obj.has_read_permission
                    permission_obj['has_edit_permission'] = role_permission_obj.has_edit_permission
                    permission_obj['has_add_permission'] = role_permission_obj.has_add_permission
                    permission_obj['has_delete_permission'] = role_permission_obj.has_delete_permission
                if permission_obj['level'] == 1:
                    results[permission_obj['id']] = permission_obj
                    results[permission_obj['id']]['children'] = []
                else:
                    results[permission_obj['parent']]['children'].append(permission_obj)
            # 项目创建者或者超级管理员有全部角色
            else:
                permission_obj['has_permission'] = True
                permission_obj['has_read_permission'] = True
                permission_obj['has_edit_permission'] = True
                permission_obj['has_add_permission'] = True
                permission_obj['has_delete_permission'] = True
                if permission_obj['level'] == 1:
                    results[permission_obj['id']] = permission_obj
                    results[permission_obj['id']]['children'] = []
                else:
                    results[permission_obj['parent']]['children'].append(permission_obj)
        return results, path_permissions

    def retrieve(self, request, *args, **kwargs):
        role_id = int(self.kwargs.get('pk'))
        project_id = self.request.query_params.get('project_id')
        is_add = self.request.query_params.get('is_add', True)
        is_add = False if is_add == 'false' else True
        all_permissions, path_permissions = self._get_permissions(role_id, is_add)
        
        # 当 role_id 为 0 或空时，直接返回权限信息，不查询角色
        if not role_id:
            user = request.user
            project_obj = Project.objects.all().get(id=project_id)
            if user.is_superuser:
                return Response(status=200, data={'role_permissions': all_permissions.values(),
                                                  'pathPermissions': path_permissions})
            elif project_obj.create_by_id == user.id:
                return Response(status=200, data={'role_permissions': all_permissions.values(),
                                                  'pathPermissions': path_permissions})
            else:
                return Response(status=403, data={'error': '您没有权限查看项目权限'})
        else:
            # 正常查询角色信息
            response = super().retrieve(request, *args, **kwargs)
            response.data['role_permissions'] = all_permissions.values()
            response.data['pathPermissions'] = path_permissions
            return response


class PermissionView(BaseModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = BasePageNumberPagination
    filterset_class = PermissionFilter

    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        if request.query_params.get('back_list'):
            return response
        response.data['results'].sort(key=lambda x: x['level'])
        results = {}
        for permission_obj in response.data['results']:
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


@api_view(['POST'])
def modify_pwd(request: Request):
    user_id = request.data.get('id')
    password = request.data.get('password')
    password_confirm = request.data.get('password_confirm')

    if password and password_confirm != password:
        return Response(data={'password': ['密码和确认密码不一致']}, status=400)

    user_obj = User.objects.get(id=user_id)

    user_obj.set_password(password)

    user_obj.save()

    return Response(data='成功', status=200)


@api_view(['GET'])
def get_usernames(request: Request):
    """获取所有用户的id和username列表"""
    # 获取所有用户
    users = User.objects.all()

    # 使用你的序列化器
    serializer = UserNameSerializers(users, many=True)

    return Response(data=serializer.data, status=200)


@api_view(['GET'])
@authentication_classes([])  # 明确设置空认证类，禁用所有认证
def get_online_users_count(request: Request):
    """
    获取平台在线用户数
    
    根据用户表的is_active字段判断在线状态
    此接口无需认证
    """
    # 统计活跃用户数量
    online_users_count = User.objects.filter(is_online=True, is_delete=False).count()
    
    return Response({
        'count': online_users_count,
    }, status=200)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request: Request):
    """
    用户登出接口 - 适用于 JWT 认证
    
    注意：JWT 是无状态的，真正的登出需要在客户端删除 token
    这里主要执行一些服务器端的清理操作
    """
    user = request.user
    
    # 1. 设置用户为离线状态
    user.is_online = False
    user.save()
    
    # 返回登出成功信息
    return Response({
        'message': '登出成功，请在客户端删除 JWT token',
        'success': True,
        'user_id': user.id,
        'username': user.username
    }, status=200)


