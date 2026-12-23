from django.db import models

# Create your models here.
class Employee(models.Model):
    empid = models.IntegerField()
    ename = models.CharField(max_length=12)
    job = models.CharField(max_length=10)
    salary = models.FloatField()
    deptid = models.IntegerField()