from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField

# Create your models here.

class Employee(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    empid = models.IntegerField()
    ename = models.CharField(max_length=12)
    job = models.CharField(max_length=10)
    salary = models.IntegerField()
    deptid = models.IntegerField()
