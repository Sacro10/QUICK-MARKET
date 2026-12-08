"""Web addresses of the marketplace pages."""

from django.urls import path

from . import views

app_name = "marketplace"

urlpatterns = [
    path("", views.home, name="home"),
    path("shop/", views.shop, name="shop"),
    path("shop/<int:pk>/", views.listing_detail, name="listing_detail"),
]
