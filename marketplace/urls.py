"""Web addresses of the marketplace pages."""

from django.urls import path

from . import views

app_name = "marketplace"

urlpatterns = [
    path("", views.home, name="home"),
]
