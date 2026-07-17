from django.urls import path
from . import views

urlpatterns = [
     path("customer/home/", views.home, name="customer_home"),
]