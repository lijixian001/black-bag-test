from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.users.views import (
    LoginView,
    MyTokenRefreshView,
    PermissionView,
    RoleViewSet,
    RolePermissionViewSet,
    UserViewSet,
    UserRegister,
    modify_pwd,
    color_setting,
    get_color_setting,
    GroupViewSet,
    NavigationViewSet,
    get_usernames,
)


router = DefaultRouter()
router.register('permission', PermissionView)
router.register('role', RoleViewSet)
router.register('role_permission', RolePermissionViewSet)
router.register('users', UserViewSet)
router.register('group', GroupViewSet)
router.register('navigation', NavigationViewSet)
router.register('register', UserRegister)

urlpatterns = [
    path('user/login/', LoginView.as_view(), name='login'),
    path('user/usernames/', get_usernames, name='usernames'),
    path('user/modify_pwd/', modify_pwd, name='modify_pwd'),
    path('user/color_setting/', color_setting, name='color_setting'),
    path('user/get_color_setting/', get_color_setting, name='get_color_setting'),
    path('token/refresh/', MyTokenRefreshView.as_view(), name='token_refresh'),
    path('user/', include(router.urls), name='user')
]
