from django.shortcuts import render
from .models import Meinproduct
# Create your views here.


def allproducts(request):
      return render(request ,'products/allproducts.html' ,{'pro':Meinproduct.objects.all()})


def oneproduct(request):
    return render(request ,'products/oneproduct.html')