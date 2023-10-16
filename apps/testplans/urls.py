from rest_framework.routers import DefaultRouter
from testplans import views

router = DefaultRouter()
router.register('test_steps', views.TestStepViewSet)

urlpatterns = router.urls
