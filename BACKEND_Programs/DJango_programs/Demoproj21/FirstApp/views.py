from django.shortcuts import render
from . import forms
from .models import Employ
from django.http import HttpResponse
from django.urls import reverse

# Create your views here.
def emp_ins_view(request):
    if request.method=="POST":
        print("Hi!!! request thru POST method")
        form=forms.EmployForm(request.POST)
        if form.is_valid():
            print("Recieved all valid data")
            print(form.cleaned_data)
            eid=form.cleaned_data['empid']
            en=form.cleaned_data['ename']
            des=form.cleaned_data['job']
            pay=form.cleaned_data['salary']
            dno=form.cleaned_data['deptid']
            e=Employ(empid=eid, ename=en, job=des, salary=pay, deptid=dno)
            e.save()
            #return HttpResponse("""<h3 style='color:green'>Data successfully stored into table of database </h3>
            #<a href='/insdata/'>click here to insert another employee data </a>""")
            return HttpResponse(
                f'<h3> Data Succesfully stored into table of database</h3>'
                f'<a href={reverse('insdata')}>Click here to insert new employ data</a>'
            )

    else:
        print("Hello!!! default request thru GET method")
        form=forms.EmployForm()
    return render(request,'emp_form.html',{'form':form})