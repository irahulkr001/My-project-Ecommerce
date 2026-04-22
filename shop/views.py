from django.shortcuts import render,redirect

# Create your views here.
from django.views import View
from shop.models import Categories

from shop.models import Product


class Category(View):
    def get(self, request):
        c=Categories.objects.all()
        context={'categories':c}
        return render(request,'category.html',context)

from shop.forms import SignUpForm
class Register(View):
    def get(self, request):
        form_instance=SignUpForm()
        context={'form':form_instance}
        return render(request,'register.html',context)
    def post(self,request):
        form_instance=SignUpForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:login')
from shop.forms import LoginForm
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
class Login(View):
    def get(self, request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'login.html',context)
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('shop:home')
            else:
                messages.error(request, 'Invalid username or password Try again.')
                return redirect('shop:login')


class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('shop:login')

class Products(View):
    def get(self, request,i):
        c=Categories.objects.get(id=i)
        context={'category':c}
        return render(request,'product.html',context)
from shop.forms import CategoryForm
class AddCategory(View):
    def get(self,request):
        form_instance=CategoryForm()
        context={'form':form_instance}
        return render(request,'add_category.html',context)
    def post(self,request):
        form_instance=CategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('shop:home')
from shop.forms import ProductForm
class AddProduct(View):
    def get(self,request):
        form_instance=ProductForm()
        context={'form':form_instance}
        return render(request,'add_product.html',context)
    def post(self,request):
        form_instance=ProductForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:home')

class Productdetails(View):
    def get(self, request, i):
        c=Product.objects.get(id=i)
        context={'product':c}
        return render(request,'product_detail.html',context)
from shop.forms import StockForm
class AddStock(View):
    def get(self,request,i):
        b=Product.objects.get(id=i)
        form_instance=StockForm(instance=b)
        context={'form':form_instance}
        return render(request,'add_stock.html',context)
    def post(self,request,i):
        p=Product.objects.get(id=i)
        form_instance=StockForm(request.POST,instance=p)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('shop:home')
