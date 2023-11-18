from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.tests import views

route = DefaultRouter()
route.register('case', views.CaseViewSet)
route.register('step', views.StepViewSet)


urlpatterns = [
    path('test/', include(route.urls), name='test'),
    path('test/actions', views.action_keys)
]
