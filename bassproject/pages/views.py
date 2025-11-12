from django.shortcuts import render
from .models import Login
from .forms import LoginForm
# from django.http import HttpResponse
# Create your views here.

def index(request):
    x={'name':'Bassam' ,'alt':49}
    return render(request ,'pages/index.html',x )
    # return HttpResponse('index page')

def abaut(request):
     if request.method=='POST':
       dataForm = LoginForm(request.POST)
       if dataForm.is_valid():
         dataForm.save()  
     
    #   username=request.GET.get('username')
    #   password=request.GET.get('password')
    #   date=Login(username=username,password=password)
    #   date.save()


     return render(request ,'pages/abaut.html',{'lf':LoginForm})












