from django.contrib import admin

# Register your models here.
from shop.models import Categories
admin.site.register(Categories)
from shop.models import Product
admin.site.register(Product)