from django.shortcuts import render
from . import forms

# Create your views here.


def uinfo_view(request):
    if request.method=="POST":
        print("Request!!!.. thru POST Method")
        form=forms.UserInfo(request.POST)
        if form.is_valid():
            print("Form is validated for all fields")
            print("UserName =",form.cleaned_data['uname'])
            print("Email Id =",form.cleaned_data['mailid'])
            print("Password =",form.cleaned_data['password'])
            print("Retype Password =",form.cleaned_data['retypepass'])
        else:
            print("All fields data is not supplied")
    else:
        print("Request!!!.. thru GET Method")
        form = forms.UserInfo()
    return render(request,'uinfo.html',{'form':form})
