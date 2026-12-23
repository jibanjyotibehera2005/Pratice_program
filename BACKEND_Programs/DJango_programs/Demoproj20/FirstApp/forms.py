
from django import forms
from django.core import validators


def sname_cap(value):
    if not value.isalpha() or not value.isupper():
        raise forms.ValidationError(
            "Please provide surname with capital letters only"
        )


class EmployForm(forms.Form):

    empid = forms.IntegerField(
        validators=[validators.integer_validator],
        error_messages={
            'invalid': 'Plz provide valid integer value',
            'required': 'Plz provide value for empid'
        }
    )

    sname = forms.CharField(
        validators=[
            validators.MaxLengthValidator(2),
            sname_cap
        ]
    )

    lname = forms.CharField(
        validators=[validators.MaxLengthValidator(10)],
        error_messages={
            'max_length': 'entered name is exceeding 10 chars',
            'required': 'plz provide input to emp name'
        }
    )

    job = forms.CharField(
        validators=[validators.MaxLengthValidator(10)],
        error_messages={
            'max_length': 'entered job is exceeding 10 chars',
            'required': 'plz provide input to job'
        }
    )

    salary = forms.FloatField(
        validators=[
            validators.MinValueValidator(10000),
            validators.MaxValueValidator(90000)
        ],
        error_messages={
            'min_value': 'salary should be greater than or equal to 10000',
            'max_value': 'salary should be less than or equal to 90000',
            'required': 'plz provide salary'
        }
    )

    mailid = forms.EmailField(
        validators=[validators.EmailValidator()],
        error_messages={
            'invalid': 'plz provide valid email id',
            'required': 'plz provide input to email id'
        }
    )

    deptid = forms.IntegerField(
        error_messages={
            'required': 'plz provide input to deptid'
        }
    )
