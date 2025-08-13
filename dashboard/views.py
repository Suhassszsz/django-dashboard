from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """
    A simple view function that returns an HTTP response with a greeting.
    """
    return HttpResponse("Hello, Django from the new project!")

