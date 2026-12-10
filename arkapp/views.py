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
    context ={}
    return render(request, 'arkapp/cart.html', context)

def chekout(request):
    context ={}
    return render(request, 'arkapp/checkout.html', context)