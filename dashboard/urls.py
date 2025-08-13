from django.urls import path
from . import views

urlpatterns = [
    # This path matches the root URL of the app
    path('', views.home, name='home'),
]

