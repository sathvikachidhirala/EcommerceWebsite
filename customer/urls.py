from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='customer_login'),
    path('register/', views.register, name='customer_register'),
    path('home/', views.home, name='customer_home'),
    path("logout/", views.logout, name="customer_logout"),
]