from django.urls import path
from django.contrib import admin
from FirstApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('insdoc/', views.insert_employee),
    path('showdocs/', views.show_documents),
]