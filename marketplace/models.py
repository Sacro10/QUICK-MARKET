"""Database tables of the marketplace."""

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse


class Listing(models.Model):
    """An item for sale on QUICK MARKET."""

    class Category(models.TextChoices):
        PHONES = "phones", "Phones"
        LAPTOPS = "laptops", "Laptops"
        CONSOLES = "consoles", "Consoles"
        ACCESSORIES = "accessories", "Accessories"
        OTHER = "other", "Other"

    class Condition(models.TextChoices):
        NEW = "new", "New"
        LIKE_NEW = "like_new", "Used - like new"
        GOOD = "good", "Used - good"
        FAIR = "fair", "Used - fair"

    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,  # a seller with listings can't be deleted by accident
        related_name="listings",
    )
    title = models.CharField(max_length=120)
    category = models.CharField(max_length=20, choices=Category.choices)
    condition = models.CharField(max_length=20, choices=Condition.choices)
    price = models.PositiveIntegerField(
        validators=[MinValueValidator(100)],
        help_text="Price in FCFA, whole francs only.",
    )
    city = models.CharField(max_length=60)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="listings/%Y/%m/")
    is_active = models.BooleanField(
        default=True,
        help_text="Untick to hide the listing (sold or withdrawn).",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]  # newest first

    def __str__(self):
        return f"{self.title} ({self.price:,} FCFA)"

    def get_absolute_url(self):
        return reverse("marketplace:listing_detail", args=[self.pk])
