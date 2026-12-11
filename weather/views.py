from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.views.decorators.csrf import ensure_csrf_cookie


def Home(request):
    city = request.GET.get("city", "Mumbai")

    return HttpResponse(f"Showing weather for {city}")

def AQI(request):
    city = request.GET.get("city", "Delhi")
    
    return HttpResponse(f"Air Quality Index for {city}")

def save_city(request):
    if request.method == "POST":
        city = request.POST.get("city")
        unit = request.POST.get("unit")

        print(request.POST)

        return HttpResponse(
            f"Received city: {city}, Unit: {unit}",
            content_type="text/plain"
        )

    return HttpResponse("Only POST is allowed", status=405)

@ensure_csrf_cookie
def test_method(request):
    return HttpResponse(f"HTTP method received: {request.method}")