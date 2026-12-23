from django.db import models


class JobApp(models.Model):
    aname = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    qualification=models.CharField(max_length=10)
    expr = models.IntegerField()
    da = models.DateField(auto_now_add=True)
    resume = models.FileField(upload_to='job_resumes/')
