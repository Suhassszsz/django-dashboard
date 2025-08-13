from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line includes the URL patterns from your dashboard app
    path('', include('dashboard.urls')),
]

