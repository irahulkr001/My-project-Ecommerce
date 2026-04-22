from django.shortcuts import render, redirect
from django.utils.decorators import method_decorator

# Create your views here.
from django.views import View

from shop.models import Product
from cart.models import Cart

from cart.forms import OrderForm
import razorpay

from django.views.decorators.csrf import csrf_exempt

class AddToCart(View):
    def get(self, request, i):
        u=request.user
        p=Product.objects.get(id=i)

        try:
            c=Cart.objects.get(user=u,product=p)
            c.quantity=c.quantity+1
            c.save()
        except:
            c=Cart.objects.create(user=u,product=p,quantity=1)
            c.save()
        return redirect('cart:viewcart')

class ViewCart(View):
    def get(self, request):
        u = request.user
        c = Cart.objects.filter(user=u)

        total = 0
        for i in c:
            total += (i.quantity * i.product.price)

        context = {'cart': c, 'total': total}
        return render(request, 'cart.html', context)
class Cartdecrement(View):
    def get(self,request,i):

        try:
            c = Cart.objects.get(id=i)
            if c.quantity>0:
                c.quantity-=1
                c.save()
            else:
                c.delete()
        except:
            pass
        return redirect('cart:viewcart')

class Cartremove(View):
    def get(self,request,i):

        try:
            c = Cart.objects.get(id=i)
            c.delete()

        except:
            pass
        return redirect('cart:viewcart')
import uuid
class Checkout(View):
    def get(self, request):
        form_instance=OrderForm()
        context = {'form': form_instance}
        return render(request, 'checkout.html',context)
    def post(self,request):
        global context
        form_instance=OrderForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.save(commit=False)
            #user
            user=request.user
            u.user=user

            #total amount
            c=Cart.objects.filter(user=user)
            total=0
            for i in c:
                total += (i.quantity * i.product.price)
            u.order_amount=int(total)
            u.save()
            if(u.payment_method == 'onlinepayment'):
                #creates a razorpay client connection using keys
                client=razorpay.Client(auth=('rzp_test_SeUjlrgg3fTHZt','6G2etN60BRCiWHAZZ1PUbg1g'))
                #creates a new order in razorpay
                response_payment=client.order.create({'amount':u.order_amount*100,'currency':'INR'})
                print(response_payment)
                #retrieve the order id from response payment
                id=response_payment['id']
                #adds to the order record stored in our db table
                u.order_ID=id
                u.save()
                context={'payment':response_payment}
            else:#cash on delivery
                id=uuid.uuid4().hex[:14]
                i='order_COD'+id
                u.order_ID=i
                u.is_ordered = True
                u.save()
                #cart
                c=Cart.objects.filter(user=user)
                for i in c:
                    items=Orderitems.objects.create(order=u,product=i.product,quantity=i.quantity)
                    items.save()
                    c.delete()
                return render(request,'payment.html')


            #order_id
            #is_ordered
            return render(request, 'payment.html',context)
from cart.models import Order, Orderitems
@ method_decorator(csrf_exempt,name='dispatch')
class PaymentSuccess(View):
    def post(self,request):
        response=request.POST
        print(response)
        #After successful payment mark the order as True
        id=response['razorpay_order_id']
        o=Order.objects.get(order_ID=id)
        o.is_ordered = True
        o.save()
        #Fetch the cart items selected by user
        c=Cart.objects.filter(user=o.user)
        for i in c:
            items=Orderitems.objects.create(order=o,product=i.product,quantity=i.quantity)
            items.save()

        #delete the cart
        c.delete()

        return render(request,'paymentsuccess.html')

class Ordersummery(View):
    def get(self,request):
        u=request.user
        o=Order.objects.filter(user=u,is_ordered=True)
        context={'orders':o}
        return render(request,'ordersummery.html',context)