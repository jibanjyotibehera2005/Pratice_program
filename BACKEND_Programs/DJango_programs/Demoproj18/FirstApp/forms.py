
from django import forms

class EmployForm(forms.Form):

    empid = forms.IntegerField(required=True)

    fname = forms.CharField(
        max_length=12,
        initial="NareshIT",
        label="FirstN"
    )

    mname = forms.CharField(disabled=True)

    lname = forms.CharField(
        max_length=12,
        widget=forms.TextInput(
            attrs={'placeholder': 'Enter last name'}
        )
    )

    gender = forms.ChoiceField(
        choices=[
            ('male', 'male'),
            ('female', 'female')
        ],
        widget=forms.RadioSelect()
    )

    skills = forms.ChoiceField(
        choices=[
            ('lang', 'python'),
            ('db', 'database'),
            ('wd', 'django')
        ]
    )

    projects = forms.MultipleChoiceField(
        choices=[
            ('ui', 'UITech'),
            ('lang', 'Python'),
            ('wd', 'django'),
            ('api', 'RestApi')
        ]
    )

    hiredate = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    job = forms.CharField(
        max_length=12,
        help_text="Enter Designation"
    )

    salary = forms.FloatField(
        widget=forms.PasswordInput()
    )

    commission = forms.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    deptid = forms.IntegerField()

    address = forms.CharField(
        widget=forms.Textarea(
            attrs={
                'rows': 4,
                'cols': 35,
                'placeholder': 'Enter Address of 4 rows and 25 cols'
            }
        )
    )

    fileinfo = forms.FileField(
        help_text="Select file to upload"
    )

    ephoto = forms.ImageField(
        help_text="Select Image"
    )
