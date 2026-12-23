from django.shortcuts import render

# Create your views here.
def f1(Request):
    names={'names':['smith','allen','rehan','rida','martin']}
    return render (Request,'show.html',context=names)
