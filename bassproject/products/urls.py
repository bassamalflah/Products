
from django.urls import path
from . import views

urlpatterns = [
  path('oneproduct',views.oneproduct ,name='oneproduct'),
  path('',views.allproducts ,name='allproducts')

 ]
