from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.users.views import LoginView, MyTokenRefreshView, RegisterView, PermissionView


router = DefaultRouter()
router.register('permission', PermissionView)

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('token/refresh/', MyTokenRefreshView.as_view(), name='token_refresh'),
    path('register/', RegisterView.as_view(), name='register'),
    path('', include(router.urls), name='permission')
]
