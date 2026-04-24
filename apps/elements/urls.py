from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.elements import views

route = DefaultRouter()
route.register('', views.ElementViewSet, basename='element')


urlpatterns = [
    path('element/', include(route.urls), name='element'),
    path('import_element/', views.import_element),
]
