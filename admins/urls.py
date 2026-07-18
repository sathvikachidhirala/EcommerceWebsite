from django.urls import path
from . import views

urlpatterns = [

    path('', views.login, name="admin_login"),

    path('home/', views.home, name="admin_home"),

    path('logout/', views.logout, name="admin_logout"),

    path("add-employee/", views.add_employee, name="add_employee"),
    path("employees/", views.view_employees, name="view_employees"),

]