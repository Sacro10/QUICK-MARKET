"""
URL routes for QUICK MARKET: which web address shows which page.
"""

from django.contrib import admin
from django.http import HttpResponse
from django.urls import path


def home(request):
    # Temporary placeholder until the real homepage moves into Django.
    return HttpResponse("QUICK MARKET is running on Django.")


urlpatterns = [
    # Admin panel: where you will manage listings, orders and disputes.
    path("admin/", admin.site.urls),
    path("", home, name="home"),
]
