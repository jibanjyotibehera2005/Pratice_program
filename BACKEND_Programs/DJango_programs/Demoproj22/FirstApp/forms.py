from django import forms
from .models import JobApp

class JobForm(forms.ModelForm):
    class Meta:
        model = JobApp
        fields = '_all_'
        #exclude = ['expr']
        labels = {'aname':'Applicant Name','expr':'Experience'}
        widgets = {'aname':forms.TextInput(attrs={'placeholder':'Enter aplicants name'})}
        error_messages = {'aname':{'required':'Application name is must'},
                          'qualification':{'required':'Qualification is '
                          'must'}}
        #ordering = ['expr']
        #fields=['aname','email','phone','qualification','resume']
        #db_table='JobApp'
        #verbose_name='JobApp''