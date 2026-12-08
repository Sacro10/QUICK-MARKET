"""
Add sample listings (the laptops and consoles from the old homepage) so a
fresh database has something to show:

    python manage.py load_sample_listings

Safe to run more than once: samples that already exist are skipped.
For testing on your computer only; real listings come from real sellers.
"""

from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.files import File
from django.core.management.base import BaseCommand

from marketplace.models import Listing

SAMPLE_SELLER = "sample-seller"
DESCRIPTION = "Sample listing for testing the site."

# title, category, condition, price (FCFA), city, photo in static/img/
SAMPLES = [
    ("Alienware M15", "laptops", "good", 525000, "Douala", "alienware-m15.jpg"),
    ("Asus ProArt 15", "laptops", "like_new", 415000, "Douala", "asus-proart-15.jpg"),
    ("Dell XPS 15", "laptops", "good", 500000, "Yaoundé", "dell-xps-15.jpg"),
    ("HP Envy 15", "laptops", "like_new", 925000, "Douala", "hp-envy-15.jpg"),
    ("PS5 white", "consoles", "new", 365000, "Yaoundé", "ps5-white.jpg"),
    ("PS5 black", "consoles", "new", 365000, "Douala", "ps5-black.jpg"),
]


class Command(BaseCommand):
    help = "Add sample listings for testing (skips samples that already exist)."

    def handle(self, *args, **options):
        User = get_user_model()
        seller, created = User.objects.get_or_create(
            username=SAMPLE_SELLER,
            defaults={"first_name": "Sample", "last_name": "Seller"},
        )
        if created:
            seller.set_unusable_password()  # nobody can log in as this user
            seller.save()

        photos = Path(settings.BASE_DIR) / "static" / "img"
        added = 0
        # Newest listings show first, so add them in reverse order.
        for title, category, condition, price, city, photo in reversed(SAMPLES):
            if Listing.objects.filter(seller=seller, title=title).exists():
                continue
            listing = Listing(
                seller=seller,
                title=title,
                category=category,
                condition=condition,
                price=price,
                city=city,
                description=DESCRIPTION,
            )
            with open(photos / photo, "rb") as fh:
                listing.image.save(photo, File(fh), save=False)
            listing.save()
            added += 1

        self.stdout.write(self.style.SUCCESS(f"Added {added} sample listing(s)."))
