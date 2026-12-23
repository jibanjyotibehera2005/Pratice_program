from django.shortcuts import render

# Create your views here.
def f1(request):
    lst=[12,98,43,15,10]
    return render(request,'show.html',{'vals':lst})
