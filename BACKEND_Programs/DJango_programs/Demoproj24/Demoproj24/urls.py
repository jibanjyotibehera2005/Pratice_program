
from django.contrib import admin
from django.urls import path
from FirstApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('insdoc',views.insert_employee),
    path('sdocs',views.show_docs)
]
