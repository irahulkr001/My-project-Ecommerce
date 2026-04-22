from django.shortcuts import render, redirect
from django.views import View
from django.db.models import Q
# Create your views here.
from shop.models import Product
class SearchView(View):
    def get(self, request):
        query = request.GET.get('q')
        print(query)
        b=Product.objects.filter(Q(name__icontains=query)|
                                 Q(description__icontains=query)|
                                 Q(price__icontains=query))
        context = {'products':b}
        return render(request,'searchbook.html',context)