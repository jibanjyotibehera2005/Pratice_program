from django.shortcuts import render
from . import forms
# Create your views here.

def emp_vals_view(request):
    if request.method == "POST":
        print("Form submitted for request to POST Method")

        form = forms.EmployForm(request.POST)

        if form.is_valid():
            print("All data submitted is valid")
            print(form.cleaned_data)

            print("Employee Id =", form.cleaned_data['empid'])
            print("Surname =", form.cleaned_data['sname'])
            print("Last Name =", form.cleaned_data['lname'])
            print("Job =", form.cleaned_data['job'])
            print("Salary =", form.cleaned_data['salary'])
            print("Email Id =", form.cleaned_data['mail'])
            print("DeptId =", form.cleaned_data['deptid'])

        else:
            print("Submitted data has some issues")

    else:
        print("Request!!!... is thru GET Method")
        form = forms.EmployForm()

    return render(request, 'eform.html', {'form': form})