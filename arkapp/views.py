from django.shortcuts import render
from .models import Custormer,Order, OrderItem, Product, ShippingAddress

# Create your views here.
def store(request):
    products = Product.objects.all()
    context ={
        "products":products,
    }
    return render(request, 'arkapp/store.html', context)

def cart(request):

    if request.user.is_authenticated:
        custormer = request.user.custormer
        order, created = Order.objects.get_or_create(custormer=custormer, complete = False)
        items = order.orderitem_set.all()
    else:
        items=[]
        order = {
            'get_cat_total':0,
            'get_cat_items':0
        }
    context ={
        "items":items,
        "order":order,
    }
    return render(request, 'arkapp/cart.html', context)

def chekout(request):
    if request.user.is_authenticated:
        custormer = request.user.custormer
        order, created = Order.objects.get_or_create(custormer=custormer, complete = False)
        items = order.orderitem_set.all()
    else:
        items=[]
        order = {
            'get_cat_total':0,
            'get_cat_items':0
        }
    context ={
        "items":items,
        "order":order,
    }
    return render(request, 'arkapp/checkout.html', context)