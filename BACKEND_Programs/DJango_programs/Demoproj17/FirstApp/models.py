from django.db import models
import uuid
# Create your models here.
class Product(models.Model):
    sno = models.AutoField(primary_key=True)
    pid = models.IntegerField()
    pname = models.CharField(max_length=12)
    stock = models.IntegerField()
    def __str__(self):
        return f"{self.pid} - {self.pname}"
class student(models.Model):
    rollno=models.UUIDField(default=uuid.uuid4)
    sname=models.CharField(max_length=10)
    marks=models.IntegerField()