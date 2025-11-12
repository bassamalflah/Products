
from django.urls import path
from . import views

urlpatterns=[
    path('',views.index ,name='index'),
    path('abaut',views.abaut ,name='abaut')
]





