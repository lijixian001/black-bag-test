from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.reports import views

route = DefaultRouter()
route.register('func', views.ReportViewSet, basename='report_func')
route.register('locust', views.LocustReportViewSet, basename='report_locust')


urlpatterns = [
    path('report/', include(route.urls), name='report'),
]
