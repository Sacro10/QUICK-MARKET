"""Pages of the marketplace."""

from django.shortcuts import get_object_or_404, render

from .models import Listing


def home(request):
    """The homepage: the safe-buying promise and the newest listings."""
    featured = Listing.objects.filter(is_active=True)[:8]
    return render(request, "marketplace/home.html", {"featured": featured})


def shop(request):
    """All listings for sale, optionally filtered by category (?category=laptops)."""
    listings = Listing.objects.filter(is_active=True)
    category = request.GET.get("category", "")
    if category in Listing.Category.values:
        listings = listings.filter(category=category)
    else:
        category = ""  # unknown or missing category: show everything
    return render(request, "marketplace/shop.html", {
        "listings": listings,
        "categories": Listing.Category.choices,
        "current_category": category,
    })


def listing_detail(request, pk):
    """One listing's page. Hidden (sold or withdrawn) listings are not found."""
    listing = get_object_or_404(Listing, pk=pk, is_active=True)
    return render(request, "marketplace/listing_detail.html", {"listing": listing})
