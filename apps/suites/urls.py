from rest_framework.routers import DefaultRouter
from django.urls import path, include

from apps.suites import views

route = DefaultRouter()
route.register('suite', views.SuiteViewSet)
route.register('task', views.CrontabTaskView)
route.register('plan', views.TestPlanViewSet)
route.register('plan_case', views.TestPlanFuncCaseViewSet)
route.register('plan_case_comment', views.TestPlanFuncCaseCommentViewSet)


urlpatterns = [
    path('suite/run/', views.run_suite_case),
    path('', include(route.urls), name='suite'),
]
