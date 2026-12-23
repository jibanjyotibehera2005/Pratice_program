from django.shortcuts import render
from . import forms

def fv(request):
    form = forms.EmployForm()
    return render(request, 'emp_form.html', {'form': form})
