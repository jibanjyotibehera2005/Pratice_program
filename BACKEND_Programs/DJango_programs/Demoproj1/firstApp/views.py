from django.shortcuts import render
from django.http import  HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("<h2>Welcome to Djangos first Application <br> This is 2nd line of a view <br>"+request.path+"<br>"+request.get_host()+"<br>"+request.method+"<br>"+"</h2>")
