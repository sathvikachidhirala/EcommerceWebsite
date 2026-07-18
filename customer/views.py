from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password

from admins.models import Users
from customer.models import Customer


from django.contrib.auth.hashers import check_password

def login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = Users.objects.get(username=username)

            if check_password(password, user.password):

                request.session['user_id'] = user.user_id
                request.session['role'] = user.role
                request.session['name'] = user.name

                if user.role == "Customer":
                    return redirect("customer_home")

                elif user.role == "Employee":
                    return redirect("employee_home")

                elif user.role == "Admin":
                    return redirect("admin_home")

            else:
                messages.error(request, "Invalid Password")

        except Users.DoesNotExist:
            messages.error(request, "Username does not exist")

    return render(request, "login.html")

def home(request):
    return render(request, "home.html")


def register(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        username = request.POST.get("username")
        password = request.POST.get("password")

        address = request.POST.get("address")
        city = request.POST.get("city")
        state = request.POST.get("state")
        pincode = request.POST.get("pincode")

        customer_pic = request.FILES.get("customer_pic")

        if Users.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("customer_register")

        if Users.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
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

    return render(request, "register.html")

def logout(request):

    request.session.flush()

    return redirect("customer_login")