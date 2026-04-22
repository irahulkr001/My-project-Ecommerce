from django.contrib import admin
from cart.models import Cart, Order, Orderitems

# Register your models here.
admin.site.register(Cart)
admin.site.register(Order)
admin.site.register(Orderitems)