from django.db import models

# Create your models here
class Employee(models.Model):
    empid = models.IntegerField()
    ename = models.CharField(max_length=15)
    job = models.CharField(max_length=15)
    salary = models.FloatField()
    deptid = models.IntegerField() 
    #dname=models.CharField(max_length=12,default='')
    def __str__(self):
        return self.ename
# class Product(models.Model):
#     prodid = models.IntegerField()
#     prodname = models.CharField(max_length=15)
#     stock = models.FloatField()
 
# class Student(models.Model):
#       rollno=models.AutoField(primary_key=True)
#       Sname=models.CharField(max_length=12)   