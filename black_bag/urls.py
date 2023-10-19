from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.users.urls')),
    path('user/', include('apps.projects.urls')),
    path('restframework/', include('rest_framework.urls')),
]
