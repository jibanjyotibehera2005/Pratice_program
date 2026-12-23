from django.shortcuts import render
from .models import Employee

# Create your views here.

def emp_all_view(request):
    emps = Employee.objects.all()
    return render(request,'emps_info.html',{'emps':emps})
