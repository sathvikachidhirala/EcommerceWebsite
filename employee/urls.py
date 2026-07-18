from django.urls import path
from . import views

urlpatterns = [

    path("", views.employee_login, name="employee_login"),

    path("home/", views.employee_home, name="employee_home"),

    path("logout/", views.employee_logout, name="employee_logout"),

    path("products/", views.view_products, name="employee_products"),

    path("categories/", views.view_categories, name="employee_categories"),

    path("orders/", views.view_orders, name="employee_orders"),

    path(
        "update-order/<int:order_id>/<str:status>/",
        views.update_order_status,
        name="update_order_status",
    ),

]