from django.db import models
from admins.models import Users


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