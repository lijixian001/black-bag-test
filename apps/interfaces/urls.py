from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.interfaces import views


router = DefaultRouter()
router.register('api', views.ApiViewSet)

urlpatterns = [
    path('interface/', include(router.urls), name='interface')
]
