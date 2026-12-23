from django.db import models

# Create your models here.

class Employ(models.Model):
    empid=models.IntegerField()
    ename=models.CharField()
    job=models.CharField()
    salary=models.FloatField()
    deptid=models.IntegerField()
