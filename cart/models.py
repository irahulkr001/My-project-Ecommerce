from django.contrib.auth.models import User
from django.db import models
from shop.models import Product
# Create your models here.
class Cart(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    date_added = models.DateField(auto_now_add=True)
    def subtotal(self):
        return self.quantity * self.product.price
    def __str__(self):
        return self.user.username

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order_amount = models.IntegerField(null=True)
    order_ID= models.CharField(max_length=100, null=True)
    order_date = models.DateField(auto_now_add=True)
    payment_method= models.CharField(max_length=100, null=True)
    address = models.TextField(null=True)
    phone_number = models.CharField(max_length=15, null=True)
    is_ordered = models.BooleanField(default=False)
    delivery_status=models.CharField(max_length=100, default='pending',null=True)
    def __str__(self):
        return str(self.order_ID)

class Orderitems(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)


    quantity=models.IntegerField()
    def __str__(self):
        return str(self.order.order_ID)