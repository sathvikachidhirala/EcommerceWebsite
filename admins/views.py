from urllib import request

from django.shortcuts import render, redirect
from admins.models import Users
from django.contrib import messages
from django.contrib.auth.hashers import check_password,make_password
from employee.models import Employee, Category, Product
from django.shortcuts import get_object_or_404
from customer.models import Order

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

    return render(request, "admin_login.html")


def home(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    return render(request, "admin_home.html")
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
def edit_employee(request, employee_id):

    if "user_id" not in request.session:
        return redirect("admin_login")

    employee = Employee.objects.select_related("user").get(employee_id=employee_id)

    if request.method == "POST":

        employee.user.name = request.POST.get("name")
        employee.user.email = request.POST.get("email")
        employee.user.mobile = request.POST.get("mobile")

        employee.designation = request.POST.get("designation")
        employee.salary = request.POST.get("salary")
        employee.address = request.POST.get("address")
        employee.joining_date = request.POST.get("joining_date")

        if request.FILES.get("employee_pic"):
            employee.employee_pic = request.FILES.get("employee_pic")

        employee.user.save()
        employee.save()

        messages.success(request, "Employee Updated Successfully")

        return redirect("view_employees")

    return render(
        request,
        "employees/edit_employee.html",
        {
            "employee": employee
        }
    )
def add_category(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    if request.method == "POST":

        category_name = request.POST["category_name"]
        description = request.POST["description"]
        status = request.POST["status"]
        category_pic = request.FILES["category_pic"]

        if Category.objects.filter(category_name=category_name).exists():
            messages.error(request, "Category already exists")
            return redirect("add_category")

        Category.objects.create(
            category_name=category_name,
            description=description,
            status=status,
            category_pic=category_pic
        )

        messages.success(request, "Category Added Successfully")
        return redirect("view_categories")

    return render(request, "categories/add_category.html")


def view_categories(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    categories = Category.objects.all()

    return render(
        request,
        "categories/view_categories.html",
        {"categories": categories}
    )


def edit_category(request, category_id):

    if "user_id" not in request.session:
        return redirect("admin_login")

    category = get_object_or_404(Category, category_id=category_id)

    if request.method == "POST":

        category.category_name = request.POST["category_name"]
        category.description = request.POST["description"]
        category.status = request.POST["status"]

        if "category_pic" in request.FILES:
            category.category_pic = request.FILES["category_pic"]

        category.save()

        messages.success(request, "Category Updated Successfully")
        return redirect("view_categories")

    return render(
        request,
        "categories/edit_category.html",
        {"category": category}
    )


def delete_category(request, category_id):

    if "user_id" not in request.session:
        return redirect("admin_login")

    category = get_object_or_404(Category, category_id=category_id)

    category.delete()

    messages.success(request, "Category Deleted Successfully")

    return redirect("view_categories")
# ===========================
# PRODUCT CRUD
# ===========================

def add_product(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    categories = Category.objects.filter(status="Active")

    if request.method == "POST":

        category = Category.objects.get(category_id=request.POST["category"])

        product_name = request.POST["product_name"]
        description = request.POST["description"]
        brand = request.POST["brand"]
        price = request.POST["price"]
        discount = request.POST["discount"]
        quantity = request.POST["quantity"]
        status = request.POST["status"]
        productimage = request.FILES["productimage"]

        if Product.objects.filter(product_name=product_name).exists():
            messages.error(request, "Product already exists")
            return redirect("add_product")

        Product.objects.create(
            category=category,
            product_name=product_name,
            description=description,
            brand=brand,
            price=price,
            discount=discount,
            quantity=quantity,
            status=status,
            productimage=productimage
        )

        messages.success(request, "Product Added Successfully")
        return redirect("view_products")

    return render(
        request,
        "products/add_product.html",
        {"categories": categories}
    )


def view_products(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    products = Product.objects.select_related("category").all()

    return render(
        request,
        "products/view_products.html",
        {"products": products}
    )


def edit_product(request, product_id):

    if "user_id" not in request.session:
        return redirect("admin_login")

    product = get_object_or_404(Product, product_id=product_id)

    categories = Category.objects.filter(status="Active")

    if request.method == "POST":

        product.category = Category.objects.get(
            category_id=request.POST["category"]
        )

        product.product_name = request.POST["product_name"]
        product.description = request.POST["description"]
        product.brand = request.POST["brand"]
        product.price = request.POST["price"]
        product.discount = request.POST["discount"]
        product.quantity = request.POST["quantity"]
        product.status = request.POST["status"]

        if "productimage" in request.FILES:
            product.productimage = request.FILES["productimage"]

        product.save()

        messages.success(request, "Product Updated Successfully")

        return redirect("view_products")

    return render(
        request,
        "products/edit_product.html",
        {
            "product": product,
            "categories": categories
        }
    )


def delete_product(request, product_id):

    if "user_id" not in request.session:
        return redirect("admin_login")

    product = get_object_or_404(Product, product_id=product_id)

    product.delete()

    messages.success(request, "Product Deleted Successfully")

    return redirect("view_products")

def view_orders(request):

    if "user_id" not in request.session:
        return redirect("admin_login")

    orders = Order.objects.select_related(
        "customer__user"
    ).all().order_by("-order_date")

    return render(
        request,
        "orders/view_orders.html",
        {
            "orders": orders
        }
    )