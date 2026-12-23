from django.contrib import admin
from django.urls import path
from FirstApp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # path('Employee/<eid>', views.emp_view)  # Default str type

    # path('Employee/<int:eid>', views.emp_view)  # Integer type

    path('Employee/<str:eid>', views.emp_view)  # String type - all special characters are allowed, including spaces

    # path('Employee/<slug:eid>', views.emp_view)  # String type - only hyphens are allowed, no spaces
]
