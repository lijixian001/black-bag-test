from django.urls import path
from .views import LoginView, MyTokenRefreshView

urlpatterns = [
    path('login', LoginView.as_view(), name='login'),
    path('token/refresh', MyTokenRefreshView.as_view(), name='token_refresh')
]