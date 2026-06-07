from django.contrib import admin
from django.conf import settings
from black_bag.settings import MEDIA_URL, MEDIA_ROOT
from django.conf.urls.static import static
from apps.interfaces import views
from django.urls import path, include, re_path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.users.urls')),
    path('', include('apps.projects.urls')),
    path('', include('apps.envs.urls')),
    path('', include('apps.interfaces.urls')),
    path('', include('apps.scripts.urls')),
    path('', include('apps.tests.urls')),
    path('', include('apps.elements.urls')),
    path('', include('apps.suites.urls')),
    path('', include('apps.reports.urls')),
    path('', include('apps.tools.urls')),
    path('', include('apps.messages.urls')),
    # SSE 事件流路由（使用 django-eventstream）
    path('events/', include('django_eventstream.urls')),
    re_path(r'^api_mock(?P<sub_path>.*)$', views.api_mock_view),
    path('restframework/', include('rest_framework.urls')),
]

urlpatterns += static(MEDIA_URL, document_root=MEDIA_ROOT)
