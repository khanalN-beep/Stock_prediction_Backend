from django.urls import path
from . import views  # make sure views.py exists

urlpatterns = [
    path('register/', views.register, name='register'),
    # path('login/', views.login_view, name='login'),
]
