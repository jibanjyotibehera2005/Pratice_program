from django.contrib import admin
from.models import Employee 
# Register your models here.
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['id', 'empid', 'ename', 'deptid', 'job', 'salary']
#     list_display_links = ['ename', 'deptid']
#     list_filter = ['deptid', 'job']
#     list_editable = ['salary']
#     list_per_page = 2
#     ordering = ['id']
#     empty_value_display = ['Unknown']
#     # ordering = ['deptid']       # Arranges deptid in ascending order
#     # ordering = ['deptid', 'job'] # Arranges deptid and job in ascending order
#     # ordering = ['-deptid']      # Arranges deptid in descending order
# admin.site.register(Employee, EmployeeAdmin)
