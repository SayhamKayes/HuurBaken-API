from django.contrib import admin
from .models import AcquiredProperty, FAQItem, SiteMetrics, Testimonial


@admin.register(SiteMetrics)
class SiteMetricsAdmin(admin.ModelAdmin):
    list_display = (
        "acquired_volume_millions",
        "units_acquired",
        "response_hours",
        "avg_closing_days",
        "broker_commission_percent",
        "updated_at",
    )


@admin.register(AcquiredProperty)
class AcquiredPropertyAdmin(admin.ModelAdmin):
    list_display = ("title_en", "city", "property_type", "units_count", "closing_days", "year_acquired", "is_featured")
    list_filter = ("property_type", "is_featured", "year_acquired")
    search_fields = ("title_en", "title_nl", "city", "region")
    prepopulated_fields = {"slug": ("title_en",)}


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("author_name", "city", "property_summary_en", "display_order")
    search_fields = ("author_name", "city", "quote_en", "quote_nl")


@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ("question_en", "category", "display_order")
    list_filter = ("category",)
    search_fields = ("question_en", "question_nl")

