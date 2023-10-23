from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.users.views import (
    LoginView,
    MyTokenRefreshView,
    RegisterView,
    PermissionView,
    RoleViewSet,
    RolePermissionViewSet
)


router = DefaultRouter()
router.register('permission', PermissionView)
router.register('role', RoleViewSet)
router.register('role_permission', RolePermissionViewSet)

urlpatterns = [
    path('user/login/', LoginView.as_view(), name='login'),
    path('token/refresh/', MyTokenRefreshView.as_view(), name='token_refresh'),
    path('user/register/', RegisterView.as_view(), name='register'),
    path('user/', include(router.urls), name='user')
]
