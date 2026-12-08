"""
Automated checks for the marketplace pages. Run them with:

    python manage.py test
"""

import shutil
import tempfile

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Listing

# The smallest valid image (1x1 GIF), so tests don't need real photos.
TINY_GIF = (
    b"GIF89a\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\xff\xff\xff!\xf9\x04"
    b"\x01\x00\x00\x00\x00,\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02D\x01\x00;"
)

# Photos saved during tests go to a temporary folder, not your media/ folder.
TEST_MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEST_MEDIA)
class MarketplacePagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.seller = get_user_model().objects.create_user("seller", password="not-used-123")
        cls.laptop = cls.make_listing("Dell XPS 15", Listing.Category.LAPTOPS, 500000)
        cls.console = cls.make_listing("PS5 white", Listing.Category.CONSOLES, 365000)
        cls.sold = cls.make_listing("Sold iPhone", Listing.Category.PHONES, 90000, is_active=False)

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEST_MEDIA, ignore_errors=True)

    @classmethod
    def make_listing(cls, title, category, price, is_active=True):
        return Listing.objects.create(
            seller=cls.seller,
            title=title,
            category=category,
            condition=Listing.Condition.GOOD,
            price=price,
            city="Douala",
            is_active=is_active,
            image=SimpleUploadedFile("photo.gif", TINY_GIF, content_type="image/gif"),
        )

    def test_homepage_shows_active_listings_with_formatted_prices(self):
        response = self.client.get(reverse("marketplace:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dell XPS 15")
        self.assertContains(response, "500,000 FCFA")
        self.assertNotContains(response, "Sold iPhone")

    def test_shop_lists_only_active_listings(self):
        response = self.client.get(reverse("marketplace:shop"))
        self.assertContains(response, "Dell XPS 15")
        self.assertContains(response, "PS5 white")
        self.assertNotContains(response, "Sold iPhone")

    def test_shop_category_filter(self):
        response = self.client.get(reverse("marketplace:shop"), {"category": "laptops"})
        self.assertContains(response, "Dell XPS 15")
        self.assertNotContains(response, "PS5 white")

    def test_unknown_category_shows_everything(self):
        response = self.client.get(reverse("marketplace:shop"), {"category": "nonsense"})
        self.assertContains(response, "Dell XPS 15")
        self.assertContains(response, "PS5 white")

    def test_listing_page_shows_details(self):
        response = self.client.get(self.laptop.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dell XPS 15")
        self.assertContains(response, "Used - good")
        self.assertContains(response, "Douala")

    def test_hidden_listing_page_is_not_found(self):
        response = self.client.get(self.sold.get_absolute_url())
        self.assertEqual(response.status_code, 404)

    def test_admin_listing_screen_loads_for_staff(self):
        admin_user = get_user_model().objects.create_superuser("boss", password="not-used-123")
        self.client.force_login(admin_user)
        response = self.client.get(reverse("admin:marketplace_listing_changelist"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Dell XPS 15")
        self.assertContains(response, "Sold iPhone")  # staff see hidden listings too
