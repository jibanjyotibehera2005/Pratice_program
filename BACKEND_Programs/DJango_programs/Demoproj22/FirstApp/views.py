from django.shortcuts import render
from .models import JobApp
from .forms import JobForm
from django.http import HttpResponse

# Create your views here.

def job_app_view(request):
    if request.method=="POST":
       print("Request thru POST Method")
       form=JobForm(request.POST, request.FILES)
       print(request.POST)
       print(request.FILES)
       if form.is_valid():
           print("Form is validated Successfully")
           print(form.cleaned_data)
           an = form.cleaned_data['aname']
           em = form.cleaned_data['email']
           ph = form.cleaned_data['phone']
           qn = form.cleaned_data['qualification']
           ex = form.cleaned_data['expr']
           res = form.cleaned_data['resume']
           jd = JobApp(aname=an, email=em, phone=ph, qualification=qn, expr=ex, resume=res)
           jd.save()
           return HttpResponse("""<h3 style='color:green'>Job Application Form Submitted Successfully</h3>
           <a href='/japp/'> Click here for next applicant </a>
           """)
    else:
        print("Request thru get method")
        form=JobForm()
    return render(request,'job_app.html',{'form':form})
