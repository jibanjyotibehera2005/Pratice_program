from django.shortcuts import render

# Create your views here.
def f1(request):
    emp_info=[
        {'empid':1001,'ename':'smith','salary':23000,'deptid':20},
        {'empid':1009,'ename':'martin','salary':11000,'deptid':10},
        {'empid':1003,'ename':'ford','salary':22000,'deptid':30},
        {'empid':1002,'ename':'Adams','salary':18000,'deptid':20},
        {'empid':1005,'ename':'Jones','salary':15000,'deptid':30}
    ]
    einfo_ms=sorted(emp_info,key=lambda x:(x['deptid'],x['salary']))
    return render (request,'show.html',{'einfo':einfo_ms})
