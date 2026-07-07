from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User

# Create your views here.

def blog_index(request):
    return render(request,"blog/index.html")

def test(request):
    return render(request, "blog/header.html")

def login(request):
    return render(request,"blog/login.html")
def signup(request):
    return render(request,"blog/signup.html")