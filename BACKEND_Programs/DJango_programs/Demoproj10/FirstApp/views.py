from django.shortcuts import render

# Create your views here.
def f1(request):
    emp_info=[
        {'empid':1001,'ename':'smith','salary':13000},
        {'empid':1009,'ename':'martin','salary':11000},
        {'empid':1003,'ename':'ford','salary':22000},
        {'empid':1002,'ename':'Adams','salary':18000},
        {'empid':1005,'ename':'Jones','salary':15000}
    ]
    return render (request,'show.html',{'einfo':emp_info})
