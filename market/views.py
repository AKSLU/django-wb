from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Order

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


def buy_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Order.objects.create(product=product, quantity=1)
    return redirect('product_list')

def order_history(request):
    orders = Order.objects.all().order_by('-ordered_at')
    return render(request, 'order_history.html', {'orders': orders})

