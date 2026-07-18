from django.urls import path
from . import views

urlpatterns = [

    path('', views.login, name="admin_login"),

    path('home/', views.home, name="admin_home"),

    path('logout/', views.logout, name="admin_logout"),

    path("add-employee/", views.add_employee, name="add_employee"),
    path("employees/", views.view_employees, name="view_employees"),
    path("edit-employee/<int:employee_id>/", views.edit_employee, name="edit_employee"),

    path("add-category/", views.add_category, name="add_category"),
    path("categories/", views.view_categories, name="view_categories"),
    path("edit-category/<int:category_id>/", views.edit_category, name="edit_category"),
    path("delete-category/<int:category_id>/", views.delete_category, name="delete_category"),

    # Product
    path("add-product/", views.add_product, name="add_product"),
    path("products/", views.view_products, name="view_products"),
    path("edit-product/<int:product_id>/", views.edit_product, name="edit_product"),
    path("delete-product/<int:product_id>/", views.delete_product, name="delete_product"),

    path("orders/", views.view_orders, name="view_orders"),
]