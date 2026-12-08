"""Pages of the marketplace."""

from django.shortcuts import render

# Sample listings for the homepage, until real listings are stored in the
# database. Prices are whole FCFA (the currency has no cents).
FEATURED = [
    {"name": "Alienware M15", "category": "Laptops", "price": 525000, "image": "img/alienware-m15.jpg"},
    {"name": "Asus ProArt 15", "category": "Laptops", "price": 415000, "image": "img/asus-proart-15.jpg"},
    {"name": "Dell XPS 15", "category": "Laptops", "price": 500000, "image": "img/dell-xps-15.jpg"},
    {"name": "HP Envy 15", "category": "Laptops", "price": 925000, "image": "img/hp-envy-15.jpg"},
    {"name": "PS5 white", "category": "Consoles", "price": 365000, "image": "img/ps5-white.jpg"},
    {"name": "PS5 black", "category": "Consoles", "price": 365000, "image": "img/ps5-black.jpg"},
]


def home(request):
    """The homepage: the safe-buying promise and featured listings."""
    return render(request, "marketplace/home.html", {"featured": FEATURED})
