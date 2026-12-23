
from django.contrib import admin
from django.urls import path
from FirstApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('FindEmp/<int:eno>', views.emp_srch),
]