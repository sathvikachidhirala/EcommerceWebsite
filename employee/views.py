from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password

from admins.models import Users
from .models import Product, Category
from customer.models import Order


def employee_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:

            user = Users.objects.get(username=username)

            if check_password(password, user.password):

                if user.role != "Employee":
                    messages.error(request, "Invalid Employee")
                    return redirect("employee_login")

                request.session["employee_id"] = user.user_id
                request.session["employee_name"] = user.name

                return redirect("employee_home")

            else:
                messages.error(request, "Invalid Password")

        except Users.DoesNotExist:

            messages.error(request, "Invalid Username")

    return render(request, "employee_login.html")


def employee_home(request):

    if "employee_id" not in request.session:
        return redirect("employee_login")

    return render(request, "employee_home.html")


def employee_logout(request):

    request.session.flush()

    return redirect("employee_login")


def view_products(request):

    products = Product.objects.all()

    return render(
        request,
        "employee_products.html",
        {"products": products},
    )


def view_categories(request):

    categories = Category.objects.all()

    return render(
        request,
        "employee_categories.html",
        {"categories": categories},
    )


def view_orders(request):

    orders = Order.objects.all().order_by("-order_date")

    return render(
        request,
        "employee_orders.html",
        {"orders": orders},
    )


def update_order_status(request, order_id, status):

    order = get_object_or_404(Order, order_id=order_id)

    order.status = status

    order.save()

    return redirect("employee_orders")