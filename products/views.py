from django.shortcuts import render, get_object_or_404
from .models import Products

# Create your views here.

def home(request):
    return render(request, "products/home.html")

def product_list(request):
 products = Products.objects.all().order_by("-created_at")

 return render(
 request,
 "products/products_list.html",
 {"products":products}
)

def product_detail(request, product_id):
    product = get_object_or_404(Products, id=product_id)

    return render(
        request,
        "products/product_detail.html",
        {"product": product}
    )
