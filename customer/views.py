from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password, make_password
from django.shortcuts import get_object_or_404
from admins.models import Users
from .models import Customer,Cart, CartItem
from employee.models import Product
from customer.models import Order, OrderItem
from customer.models import Order
def customer_register(request):

    if request.method == "POST":

        name = request.POST["name"]
        email = request.POST["email"]
        mobile = request.POST["mobile"]
        username = request.POST["username"]
        password = request.POST["password"]

        address = request.POST["address"]
        city = request.POST["city"]
        state = request.POST["state"]
        pincode = request.POST["pincode"]

        customer_pic = request.FILES["customer_pic"]

        if Users.objects.filter(username=username).exists():

            messages.error(request, "Username already exists")
            return redirect("customer_register")

        user = Users.objects.create(

            name=name,
            email=email,
            mobile=mobile,
            username=username,
            password=make_password(password),
            role="Customer",
            status="Active"

        )

        Customer.objects.create(

            user=user,
            address=address,
            city=city,
            state=state,
            pincode=pincode,
            customer_pic=customer_pic

        )

        messages.success(request, "Registration Successful")

        return redirect("customer_login")

    return render(request, "customer_register.html")


def customer_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:

            user = Users.objects.get(username=username)

            if check_password(password, user.password):

                if user.role != "Customer":
                    messages.error(request, "You are not a Customer")
                    return redirect("customer_login")

                request.session["customer_id"] = user.user_id
                request.session["customer_name"] = user.name

                return redirect("customer_home")

            else:
                messages.error(request, "Invalid Password")

        except Users.DoesNotExist:

            messages.error(request, "Invalid Username")

    return render(request, "customer_login.html")


def customer_home(request):

    if "customer_id" not in request.session:
        return redirect("customer_login")

    products = Product.objects.filter(status="Available")

    return render(
        request,
        "customer_home.html",
        {
            "products": products
        }
    )


def customer_logout(request):

    request.session.flush()

    return redirect("customer_login")

def add_to_cart(request, product_id):

    if "customer_id" not in request.session:
        return redirect("customer_login")

    customer = get_object_or_404(
        Customer,
        user_id=request.session["customer_id"]
    )

    product = get_object_or_404(
        Product,
        product_id=product_id
    )

    cart, created = Cart.objects.get_or_create(
        customer=customer
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, "Product Added To Cart")

    return redirect("customer_home")


def view_cart(request):

    if "customer_id" not in request.session:
        return redirect("customer_login")

    customer = get_object_or_404(
        Customer,
        user_id=request.session["customer_id"]
    )

    cart = Cart.objects.filter(customer=customer).first()

    cart_items = []

    total = 0

    if cart:

        cart_items = CartItem.objects.filter(cart=cart)

        for item in cart_items:

            total += item.product.price * item.quantity

    return render(
        request,
        "cart/view_cart.html",
        {
            "cart_items": cart_items,
            "total": total
        }
    )

def increase_quantity(request, item_id):

    item = CartItem.objects.get(cart_item_id=item_id)
    item.quantity += 1
    item.save()

    return redirect("view_cart")


def decrease_quantity(request, item_id):

    item = CartItem.objects.get(cart_item_id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect("view_cart")


def remove_cart_item(request, item_id):

    item = CartItem.objects.get(cart_item_id=item_id)
    item.delete()

    return redirect("view_cart")

def checkout(request):

    if "customer_id" not in request.session:
        return redirect("customer_login")

    customer = Customer.objects.get(
        user_id=request.session["customer_id"]
    )

    cart = Cart.objects.get(customer=customer)

    cart_items = CartItem.objects.filter(cart=cart)

    if not cart_items.exists():

        messages.error(request, "Cart is Empty")

        return redirect("view_cart")

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    order = Order.objects.create(
        customer=customer,
        total_amount=total
    )

    for item in cart_items:

        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    cart_items.delete()

    messages.success(request, "Order Placed Successfully")

    return redirect("my_orders")


def my_orders(request):

    if "customer_id" not in request.session:
        return redirect("customer_login")

    customer = Customer.objects.get(
        user_id=request.session["customer_id"]
    )

    orders = Order.objects.filter(customer=customer).order_by("-order_date")

    return render(
        request,
        "orders/my_orders.html",
        {
            "orders": orders
        }
    )