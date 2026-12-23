from django.shortcuts import render

# Create your views here.
def home(request):
    return render (request,'home.html')
def add(request):
    a=int(request.GET['n1'])
    b=int(request.GET['n2'])
    c=a+b
    return render(request,'show.html',{'result':c})
