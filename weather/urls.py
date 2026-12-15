from django.urls import path
from . import views

app_name = "weather"

urlpatterns = [
    path("", views.home, name="Home"),
    path("aqi/", views.aqi, name="AQI"),
    path("",views.Home, name="Home"),
    path("aqi/",views.AQI, name="AQI"),
    path("save-city/", views.save_city, name="save_city"),
    path("test/", views.test_method, name="test_method"),
    path("inspect-body/", views.inspect_body, name="inspect_body"),
    path("current-weather/<str:city>/", views.city_weather, name="city_weather"),
    path("forecast/<str:city>/<int:days>/", views.forecast, name="forecast"),
]



