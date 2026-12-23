from django.contrib import admin
from .models import Employ

# Register your models here.

@admin.register(Employ)
class EmployAdmin(admin.ModelAdmin):
    list_display=['id','empid','ename','job','salary','deptid']
