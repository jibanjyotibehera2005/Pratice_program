
from django.contrib import admin
from django.urls import path
from FirstApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('insdata/',views.emp_ins_view, name='insdata')
]
