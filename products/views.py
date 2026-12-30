from django.shortcuts import render
from django.http import HttpResponse
from .models import Products

# Create your views here.

def home(request):
 return HttpResponse("Hello from Anu Django Quest app!")

def product_list(request):
 products = Products.objects.all().order_by("-created_at")

 return render(
 request,
 "products/products_list.html",
 {"products":products}
)