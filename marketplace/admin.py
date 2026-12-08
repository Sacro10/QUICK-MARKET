from django.contrib import admin
from django.utils.html import format_html

from .models import Listing


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ["thumbnail", "title", "category", "price", "city", "seller", "is_active", "created_at"]
    list_display_links = ["thumbnail", "title"]
    list_editable = ["is_active"]
    list_filter = ["is_active", "category", "condition", "city"]
    search_fields = ["title", "description", "seller__username"]
    readonly_fields = ["created_at", "updated_at"]

    @admin.display(description="Photo")
    def thumbnail(self, listing):
        if not listing.image:
            return "-"
        return format_html(
            '<img src="{}" alt="" style="width:48px;height:48px;object-fit:cover;border-radius:6px">',
            listing.image.url,
        )
