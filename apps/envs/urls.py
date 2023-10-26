from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.envs import views

route = DefaultRouter()
route.register('env', views.EnvViewSet)
# route.register('interfaces', views.InterfaceViewSet)
# route.register('environments', views.TestEnvViewSet)

urlpatterns = [
    path('env/', include(route.urls), name='env')
]
