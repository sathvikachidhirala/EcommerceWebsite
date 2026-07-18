from django.db import models
from admins.models import Users


class Employee(models.Model):
    employee_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        Users,
        on_delete=models.CASCADE,
        db_column='user_id'
    )
    designation = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    address = models.CharField(max_length=200)
    joining_date = models.DateField()
    employee_pic = models.ImageField(upload_to='employees/')

    class Meta:
        db_table = "employees"

    def __str__(self):
        return self.user.name
    
class Category(models.Model):
    STATUS_CHOICES = (
        ("Active", "Active"),
        ("Inactive", "Inactive"),
    )

    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    category_pic = models.ImageField(upload_to="categories/")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")

    class Meta:
        db_table = "categories"

    def __str__(self):
        return self.category_name
class Product(models.Model):

    STATUS_CHOICES = (
        ("Available", "Available"),
        ("Out of Stock", "Out of Stock"),
    )

    product_id = models.AutoField(primary_key=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        db_column="category_id"
    )

    product_name = models.CharField(max_length=100)

    description = models.TextField()

    brand = models.CharField(max_length=100)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    discount = models.PositiveIntegerField(default=0)

    quantity = models.PositiveIntegerField()

    productimage = models.ImageField(upload_to="products/")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Available"
    )

    class Meta:
        db_table = "products"

    def __str__(self):
        return self.product_name