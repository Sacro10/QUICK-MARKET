"""
URL routes for QUICK MARKET: which web address shows which page.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Admin panel: where you manage listings, orders and disputes.
    path("admin/", admin.site.urls),
    # Homepage, shop and selling pages.
    path("", include("marketplace.urls")),
]

if settings.DEBUG:
    # On your computer, serve uploaded photos (listing images) too.
    # The live server handles uploads differently; that is set up on deploy day.
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
