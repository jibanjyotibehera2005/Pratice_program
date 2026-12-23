from django import forms


class EmpForm(forms.Form):
    empid = forms.IntegerField(
        label_suffix="",
        label="Employee Id"
    )