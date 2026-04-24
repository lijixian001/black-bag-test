from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.interfaces import views


router = DefaultRouter()
router.register('api', views.ApiViewSet, basename='api')
router.register('mock', views.ApiMockViewSet, basename='mock')

urlpatterns = [
    path('interface/', include(router.urls), name='interface'),
    path('json_to_list/', views.json_obj_to_list),
    path('import_api/', views.import_api),
    path('api_run/', views.api_run),
    path('mock_api_run/', views.mock_api_run),
]


