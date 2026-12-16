from django.shortcuts import render,redirect

# Create your views here.
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
import json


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

def inspect_body(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            return HttpResponse("Invalid JSON data", status=400)

        if not isinstance(data, dict):
            return HttpResponse("Expected a JSON object", status=400)
        
        print("Raw body:", request.body)
        print("Parsed data:", data)
        print("Data type:", type(data))

        city = data.get("city")
        unit = data.get("unit")

        return HttpResponse(
            f"City: {city}, Unit: {unit}",
            content_type="text/plain"
        )

    return HttpResponse("Only POST is allowed", status=405)

def city_weather(request, city):
    weather_data = {
        "Mumbai": 28,
        "Delhi": 22,
        "Pune": 25
    }

    city = city.title()

    if city not in weather_data:
        return JsonResponse({
            "error": "City not found",
            "city": city
        }, status=404)

    response = JsonResponse({
        "city": city,
        "temperature": weather_data[city],
        "unit": "celsius"
    }, status=200)

    response["X-Weather-Source"] = "Demo"

    return response

def forecast(request, city, days):
    print("City type:", type(city))
    print("Days type:", type(days))

    return HttpResponse(
        f"Showing {days}-day forecast for {city}",
        content_type="text/plain"
    )

def default_weather(request):
    return redirect("weather:city_weather", city="Mumbai")