from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.envs import views

route = DefaultRouter()
route.register('env', views.EnvViewSet, basename='env')
route.register('params', views.EnvGlobalParamsSet, basename='params')
route.register('global', views.GlobalParamsSet, basename='global')
route.register('service', views.ServiceViewSet, basename='service')
route.register('db', views.DbViewSet, basename='db')
route.register('env_service', views.EnvServiceViewSet, basename='env_service')
route.register('env_db', views.EnvDbViewSet, basename='env_db')
route.register('plant', views.PlantViewSet, basename='plant')
route.register('env_plant', views.EnvPlantViewSet, basename='env_plant')
route.register('module', views.ModuleViewSet, basename='module')
route.register('service_module', views.ServiceModuleViewSet, basename='service_module')
route.register('page', views.PageViewSet, basename='page')
route.register('header', views.HeadersViewSet, basename='header')
route.register('cookie', views.CookiesViewSet, basename='cookie')
route.register('web_executor', views.EnvWebExecutorViewSet, basename='web_executor')
route.register('app_executor', views.EnvAppExecutorViewSet, basename='app_executor')


urlpatterns = [
    path('env/', include(route.urls), name='env'),
    path('env/allPlantModule/', views.get_all_plant_module, name='all_plant_module'),
    path('env/allServiceModule/', views.get_all_service_module, name='all_service_module'),
    path('env/allPlantModuleTwo/', views.get_all_plant_module_two, name='all_plant_module_two'),
    path('env/allServiceModuleTwo/', views.get_all_service_module_two, name='all_service_module_two'),
    path('env/allPlantModuleCase/', views.get_all_plant_module_case, name='all_plant_module_case'),
    path('env/allModulePage/', views.get_all_plant_module_page, name='all_plant_module_page'),
    path('env/allPlantElement/', views.get_all_plant_element, name='all_plant_element'),
    path('env/get_request_host/', views.get_request_host, name='get_request_host'),

]
