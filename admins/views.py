from django.shortcuts import render, redirect
from admins.models import Users
from django.contrib import messages
from django.contrib.auth.hashers import check_password,make_password
from employee.models import Employee, Category, Product

def login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:

            user = Users.objects.get(username=username)

            if check_password(password, user.password):

                if user.role != "Admin":
                    messages.error(request, "You are not an Admin")
                    return redirect("admin_login")

                request.session["user_id"] = user.user_id
                request.session["name"] = user.name
                request.session["role"] = user.role

                return redirect("admin_home")

            else:
                messages.error(request, "Invalid Password")

        except Users.DoesNotExist:
            messages.error(request, "Invalid Username")

    return render(request, "login.html")


def home(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    return render(request, "home.html")


def logout(request):

    request.session.flush()

    return redirect("admin_login")

def add_employee(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        username = request.POST.get("username")
        password = request.POST.get("password")

        designation = request.POST.get("designation")
        salary = request.POST.get("salary")
        address = request.POST.get("address")
        joining_date = request.POST.get("joining_date")

        employee_pic = request.FILES.get("employee_pic")

        # Check duplicate username
        if Users.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("add_employee")

        # Check duplicate email
        if Users.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("add_employee")

        # Create user
        user = Users.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            username=username,
            password=make_password(password),
            role="Employee",
            status="Active"
        )

        # Create employee
        Employee.objects.create(
            user=user,
            designation=designation,
            salary=salary,
            address=address,
            joining_date=joining_date,
            employee_pic=employee_pic
        )

        messages.success(request, "Employee Added Successfully")

        return redirect("add_employee")

    return render(request, "employees/add_employee.html")

from employee.models import Employee

def view_employees(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    employees = Employee.objects.select_related("user").all()

    return render(
        request,
        "employees/view_employees.html",
        {
            "employees": employees
        }
    )