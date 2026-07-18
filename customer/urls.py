from django.urls import path
from . import views

urlpatterns = [

    path("", views.customer_login, name="customer_login"),

    path("register/", views.customer_register, name="customer_register"),

    path("home/", views.customer_home, name="customer_home"),

    path("logout/", views.customer_logout, name="customer_logout"),

    path("add-to-cart/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/", views.view_cart, name="view_cart"),

    path("increase/<int:item_id>/", views.increase_quantity, name="increase_quantity"),
    path("decrease/<int:item_id>/", views.decrease_quantity, name="decrease_quantity"),
    path("remove/<int:item_id>/", views.remove_cart_item, name="remove_cart_item"),

    path("checkout/", views.checkout, name="checkout"),
path("orders/", views.my_orders, name="my_orders"),
]