from django.shortcuts import render
#from django.conf import settings
# Create your views here.
def f1(request):
    #print("Base Directory of Project is......,"settings.BASE_DIR)
    return render(request,'home.html')
