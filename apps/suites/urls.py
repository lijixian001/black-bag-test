from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.suites import views

route = DefaultRouter()
route.register('suite', views.SuiteViewSet)


urlpatterns = [
    path('suite/run/', views.run_suite_case),
    path('', include(route.urls), name='suite'),
]
