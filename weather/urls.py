from django.urls import path
from . import views

urlpatterns = [
    path("",views.Home, name="Home"),
    path("aqi/",views.AQI, name="AQI"),
    path("save-city/", views.save_city, name="save_city"),
    path("test/", views.test_method, name="test_method"),
]



