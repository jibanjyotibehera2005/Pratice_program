from django.shortcuts import render

# Create your views here.
def emp_view(request, eid):
    emp = {'eid': eid}
    return render(request, 'disp.html', context=emp)
