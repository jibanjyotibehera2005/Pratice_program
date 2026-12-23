from django import forms

class EmployForm(forms.Form):
    empid=forms.IntegerField(label_suffix="",label="Employee Id")
    ename=forms.CharField(max_length=12, label_suffix="", label="Employee Name")
    job=forms.CharField(max_length=12, label_suffix="", label="Employee Job")
    salary=forms.FloatField(label_suffix="", label="Employee Salary")
    deptid=forms.IntegerField(label_suffix="", label="Department Id")