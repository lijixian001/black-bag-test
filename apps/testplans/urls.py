from rest_framework.routers import DefaultRouter
from testplans import views

router = DefaultRouter()
router.register('test_steps', views.TestStepViewSet)
router.register('test_scenes', views.TestSceneViewSet)
router.register('upload', views.UploadFileViewSet)

urlpatterns = router.urls
