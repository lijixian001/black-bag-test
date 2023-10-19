from rest_framework.routers import DefaultRouter

from apps.projects import views

route = DefaultRouter()
route.register('projects', views.ProjectViewSet)
# route.register('interfaces', views.InterfaceViewSet)
# route.register('environments', views.TestEnvViewSet)

urlpatterns = route.urls
