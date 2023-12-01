from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.reports import views

route = DefaultRouter()
route.register('report', views.ReportViewSet)


urlpatterns = [
    path('', include(route.urls), name='report'),
]
