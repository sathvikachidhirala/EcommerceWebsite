from django.db import models
from admins.models import Users
from employee.models import Product

class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        Users,
        on_delete=models.CASCADE,
        db_column='user_id'
    )
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    pincode = models.CharField(max_length=10)
    customer_pic = models.ImageField(upload_to='customers/')

    class Meta:
        db_table = "customers"

    def __str__(self):
        return self.user.name
    
class Cart(models.Model):
    cart_id = models.AutoField(primary_key=True)

    customer = models.OneToOneField(
        Customer,
        on_delete=models.CASCADE,
        db_column='customer_id'
    )

    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "cart"

    def __str__(self):
        return self.customer.user.name
    
class CartItem(models.Model):
    cart_item_id = models.AutoField(primary_key=True)

    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        db_column='product_id'
    )

    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = "cart_items"

    def __str__(self):
        return f"{self.product.product_name} ({self.quantity})"
    
class Order(models.Model):

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Accepted', 'Accepted'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
    )

    order_id = models.AutoField(primary_key=True)

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        db_column="customer_id"
    )

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    order_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "orders"

    def __str__(self):
        return str(self.order_id)


class OrderItem(models.Model):

    order_item_id = models.AutoField(primary_key=True)

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "order_items"

    def __str__(self):
        return self.product.product_name