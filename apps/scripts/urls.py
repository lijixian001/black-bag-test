from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.scripts import views

route = DefaultRouter()
route.register('python', views.PythonScriptViewSet, basename='script_python')
route.register('enum', views.EnumScriptViewSet, basename='script_enum')
route.register('file', views.FileViewSet, basename='script_file')


urlpatterns = [
    path('script/', include(route.urls), name='python'),
]
