from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user/', include('apps.users.urls')),
    path('', include('apps.projects.urls')),
    path('restframework/', include('rest_framework.urls')),
    path('', include('apps.testplans.urls'))

]
