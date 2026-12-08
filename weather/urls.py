from django.urls import path
from . import views

urlpatterns = [
    path("",views.Home, name="Home"),
    path("aqi/",views.AQI, name="AQI")
]
