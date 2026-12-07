from django.shortcuts import render

# Create your views here.
def store(request):
    context ={}
    return render(request, 'arkapp/store.html', context)

def cart(request):
    context ={}
    return render(request, 'arkapp/cart.html', context)

def chekout(request):
    context ={}
    return render(request, 'arkapp/checkout.html', context)