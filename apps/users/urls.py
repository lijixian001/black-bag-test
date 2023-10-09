from django.urls import path
from .views import LoginView, MyTokenRefreshView, RegisterView

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('token/refresh/', MyTokenRefreshView.as_view(), name='token_refresh'),
    path('register/', RegisterView.as_view(), name='register'),
]