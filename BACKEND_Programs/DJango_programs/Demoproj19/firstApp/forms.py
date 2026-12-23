from django import forms

class UserInfo(forms.Form):
    uname=forms.CharField()
    mailid=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput())
    retypepass=forms.CharField(widget=forms.PasswordInput())


    def clean(self):
        super().clean()
        print("From overridden method :",self.cleaned_data)
        pwd=self.cleaned_data['password']
        rpwd=self.cleaned_data['retypepass']
        if pwd!=rpwd:
            raise forms.ValidationError("Password and Retype Password - mismatch")

    def clean_name(self):
        un = self.cleaned_data['uname']
        if len(un)<6:
            raise forms.ValidationError("Name should be with 6 or more character")
        return un