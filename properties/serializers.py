from rest_framework import serializers
from .models import AcquiredProperty, FAQItem, SiteMetrics, Testimonial


class AcquiredPropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = AcquiredProperty
        fields = [
            "id",
            "slug",
            "city",
            "region",
            "image_key",
            "property_type",
            "units_count",
            "living_area_sqm",
            "annual_rent_eur",
            "closing_days",
            "year_acquired",
            "title_en",
            "title_nl",
            "summary_en",
            "summary_nl",
            "highlight_en",
            "highlight_nl",
            "is_featured",
            "display_order",
        ]


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = [
            "id",
            "author_name",
            "role_en",
            "role_nl",
            "city",
            "quote_en",
            "quote_nl",
            "property_summary_en",
            "property_summary_nl",
            "display_order",
        ]


class FAQItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQItem
        fields = [
            "id",
            "category",
            "question_en",
            "question_nl",
            "answer_en",
            "answer_nl",
            "display_order",
        ]


class SiteMetricsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteMetrics
        fields = [
            "acquired_volume_millions",
            "units_acquired",
            "response_hours",
            "avg_closing_days",
            "broker_commission_percent",
            "updated_at",
        ]
        read_only_fields = ["updated_at"]

