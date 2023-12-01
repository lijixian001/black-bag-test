from django.contrib import admin
from django.urls import path, include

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
    path('restframework/', include('rest_framework.urls')),
]
