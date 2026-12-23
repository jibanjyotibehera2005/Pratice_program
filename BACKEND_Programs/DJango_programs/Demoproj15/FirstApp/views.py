from django.shortcuts import render

import datetime

# Create your views here.

def f1(request):

    return render(request, 'deri.html', {'dt': datetime.datetime.now()})
