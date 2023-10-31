from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.envs import views

route = DefaultRouter()
route.register('env', views.EnvViewSet)
route.register('service', views.ServiceViewSet)
route.register('env_service', views.EnvServiceViewSet)
route.register('plant', views.PlantViewSet)
route.register('env_plant', views.EnvPlantViewSet)
route.register('module', views.ModuleViewSet)
# route.register('environments', views.TestEnvViewSet)

urlpatterns = [
    path('env/', include(route.urls), name='env')
]
