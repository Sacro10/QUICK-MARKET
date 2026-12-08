"""
URL routes for QUICK MARKET: which web address shows which page.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Admin panel: where you will manage listings, orders and disputes.
    path("admin/", admin.site.urls),
    # Homepage, shop and selling pages.
    path("", include("marketplace.urls")),
]
