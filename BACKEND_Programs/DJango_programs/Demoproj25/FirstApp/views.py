
from django.shortcuts import render
from .models import Employee
from django.http import HttpResponse


# Create your views here.

def insert_employee(request):
    Employee.objects.create(
        empid=1002,
        ename="Silan",
        job="Manager",
        salary=8000,
        deptid=30
    )

    return HttpResponse("<h3 style='color:maroon'> Document inserted successfully into collection </h3>")


def show_documents(request):
    emps = Employee.objects.all()
    return render(request,'display.html',{'emps':emps})
