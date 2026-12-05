from django.contrib import admin
from .models import CallbackRequest, PropertyInquiry


@admin.register(PropertyInquiry)
class PropertyInquiryAdmin(admin.ModelAdmin):
    list_display = (
        "reference_code",
        "owner_name",
        "city_or_postal",
        "property_type",
        "units_count",
        "preferred_language",
        "status",
        "created_at",
    )
    list_filter = ("status", "property_type", "preferred_language", "preferred_contact")
    search_fields = ("reference_code", "owner_name", "owner_email", "owner_phone", "city_or_postal")
    readonly_fields = ("reference_code", "created_at", "updated_at")


@admin.register(CallbackRequest)
class CallbackRequestAdmin(admin.ModelAdmin):
    list_display = (
        "reference_code",
        "owner_name",
        "phone",
        "city",
        "preferred_time",
        "preferred_language",
        "status",
        "created_at",
    )
    list_filter = ("status", "preferred_time", "preferred_language")
    search_fields = ("reference_code", "owner_name", "phone", "city")
    readonly_fields = ("reference_code", "created_at", "updated_at")

