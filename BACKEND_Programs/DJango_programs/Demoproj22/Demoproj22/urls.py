
from django.contrib import admin
from django.urls import path
from FirstApp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('japp/', views.job_app_view)
]

if settings.DEBUG:
    urlpatterns+=static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
