from django.urls import path
from . import views

urlpatterns = [
    path('admins/home/', views.home, name='admins_home'),
]