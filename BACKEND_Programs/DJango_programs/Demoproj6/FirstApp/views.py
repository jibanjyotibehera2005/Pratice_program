from django.shortcuts import render

# Create your views here.
def f1(request):
    return render(request,'home.html')
def add(request):
    a=int(request.POST['n1'])
    b=int(request.POST['n2'])
    c=a+b
    return render(request,'show.html',{'result':c})
