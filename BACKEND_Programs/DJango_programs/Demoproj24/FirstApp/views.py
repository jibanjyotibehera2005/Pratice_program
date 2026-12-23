from django.shortcuts import render
from pymongo import MongoClient
from django.http import HttpResponse
# Create your views here.

client = MongoClient("mongodb://localhost:27017")
db = client["CompDb"]
coll = db['employee']


def insert_employee(request):
    emp = [{
        "empid": 1001,
        "ename": "Smith",
        "job": "Clerk",
        "salary": 800,
        "deptid": 20
    }]

    coll.insert_one(emp)
    return HttpResponse ("<h3 style='color:green'>document inserted sucessfully in collection</h3>") 

from django.http import HttpResponse

def show_docs(request):
    emps = coll.find()
    res = ""

    for emp in emps:
        res += (
            str(emp["empid"]) + " " +
            emp["ename"] + " " +
            emp["job"] + " " +
            str(emp["salary"]) + " " +
            str(emp["deptid"]) + "<br>"
        )

    return HttpResponse(res)
