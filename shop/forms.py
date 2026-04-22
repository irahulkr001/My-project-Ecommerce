from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from shop.models import Product


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2','first_name', 'last_name')
    def __init__(self, *args, **kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():
            field.help_text = None

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

from shop.models import Categories

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Categories
        fields = '__all__'

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields =['name','description','image','stock','price','category']

class StockForm(forms.ModelForm):
    class Meta:
        model = Product
        fields =['stock']