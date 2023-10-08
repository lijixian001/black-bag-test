from rest_framework.routers import DefaultRouter

from projects import views

route = DefaultRouter()
route.register('projects', views.ProjectViewSet)

urlpatterns = route.urls
