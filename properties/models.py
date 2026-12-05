from django.db import models
from core.models import TimeStampedModel


class AcquiredProperty(TimeStampedModel):
    """Test data representing completed off-market acquisitions by Huurbaken."""

    PROPERTY_TYPES = [
        ("apartment", "Rented Apartment"),
        ("single_family", "Rented Home"),
        ("multi_family", "Multi-Family Building"),
        ("mixed_use", "Mixed-Use Building"),
        ("portfolio", "Residential Portfolio"),
    ]

    slug = models.SlugField(unique=True)
    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    image_key = models.CharField(max_length=60, default="case-hamburg")
    property_type = models.CharField(max_length=32, choices=PROPERTY_TYPES)
    units_count = models.PositiveIntegerField(default=1)
    living_area_sqm = models.PositiveIntegerField(default=120)
    annual_rent_eur = models.PositiveIntegerField(default=36000)
    closing_days = models.PositiveIntegerField(default=18)
    year_acquired = models.PositiveIntegerField(default=2025)

    title_en = models.CharField(max_length=200)
    title_nl = models.CharField(max_length=200)
    summary_en = models.TextField()
    summary_nl = models.TextField()
    highlight_en = models.CharField(max_length=180)
    highlight_nl = models.CharField(max_length=180)

    is_featured = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-year_acquired"]
        verbose_name = "Acquired Property"
        verbose_name_plural = "Acquired Properties"

    def __str__(self) -> str:
        return f"{self.title_en} ({self.city})"


class Testimonial(TimeStampedModel):
    """Bilingual seller testimonials (test data)."""

    author_name = models.CharField(max_length=120)
    role_en = models.CharField(max_length=150)
    role_nl = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    quote_en = models.TextField()
    quote_nl = models.TextField()
    property_summary_en = models.CharField(max_length=180)
    property_summary_nl = models.CharField(max_length=180)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order"]

    def __str__(self) -> str:
        return f"{self.author_name} — {self.city}"


class FAQItem(TimeStampedModel):
    """Bilingual frequently asked questions for property owners."""

    CATEGORY_CHOICES = [
        ("process", "Process"),
        ("tenants", "Tenants & Leases"),
        ("valuation", "Valuation & Costs"),
        ("legal", "Legal & Discretion"),
    ]

    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default="process")
    question_en = models.CharField(max_length=280)
    question_nl = models.CharField(max_length=280)
    answer_en = models.TextField()
    answer_nl = models.TextField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order"]
        verbose_name = "FAQ Item"
        verbose_name_plural = "FAQ Items"

    def __str__(self) -> str:
        return self.question_en


class SiteMetrics(TimeStampedModel):
    """Singleton dynamic headline KPIs shown on the Huurbaken homepage."""

    acquired_volume_millions = models.PositiveIntegerField(default=420)
    units_acquired = models.PositiveIntegerField(default=2850)
    response_hours = models.PositiveIntegerField(default=24)
    avg_closing_days = models.PositiveIntegerField(default=18)
    broker_commission_percent = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Site Metrics"
        verbose_name_plural = "Site Metrics"

    @classmethod
    def get_solo(cls) -> "SiteMetrics":
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self) -> str:
        return f"Huurbaken KPIs (€{self.acquired_volume_millions}M+)"

