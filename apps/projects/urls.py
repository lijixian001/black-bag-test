from rest_framework.routers import DefaultRouter
from django.urls import path, include

from apps.projects import views

route = DefaultRouter()
route.register('projects', views.ProjectViewSet, basename='projects')
route.register('ai_model_setting', views.AiConfigViewSet, basename='ai_model_setting')
route.register('project_appeal', views.ProjectAppealViewSet, basename='project_appeal')
route.register('project_msg_push', views.ProjectMsgPushViewSet, basename='project_msg_push')
route.register('project_members', views.ProjectMemberViewSet, basename='project_members')

# urlpatterns = route.urls


urlpatterns = [
    path('', include(route.urls), name='project'),
    path('check_permission/', views.check_project_permission, name='check_project_permission'),
]
