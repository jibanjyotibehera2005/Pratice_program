from django.contrib import admin
from .models import JobApp

# Register your models here.


@admin.register(JobApp)
class JobAdmin(admin.ModelAdmin):
    list_display=['aname','email','phone','qualification','expr','resume']
