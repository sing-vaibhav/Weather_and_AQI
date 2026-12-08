from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def Home(request):
    return HttpResponse("Welcome to Weather and AQI Application")
def AQI(request):
    return HttpResponse("Air Quality Index Dashboard")