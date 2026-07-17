from django.urls import path
from . import views

urlpatterns = [
     path("home/", views.home, name="customer_home"),
]