from django.shortcuts import render
from.models import Employee
from django.http import HttpResponse
# Create your views here.
def emp_srch(request, eno):
    try:
        emp = Employee.objects.get(empid=eno)
        return render(request, 'disp_emp.html', {'emp': emp})

    except:
        return HttpResponse(
            "<h3 style='color:red'>EmployeeId Not Found</h3>"
        )