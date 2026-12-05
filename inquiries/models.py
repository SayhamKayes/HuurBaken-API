from django.db import models
from core.models import TimeStampedModel, generate_reference_code


class PropertyInquiry(TimeStampedModel):
    """Primary conversion record: property owners leaving details for Huurbaken."""

    PROPERTY_TYPE_CHOICES = [
        ("apartment", "Rented Apartment"),
        ("single_family", "Rented Single-Family Home"),
        ("multi_family", "Multi-Family Building (Mehrfamilienhaus)"),
        ("mixed_use", "Mixed-Use Residential / Commercial"),
        ("portfolio", "Residential Portfolio"),
    ]

    TENANCY_STATUS_CHOICES = [
        ("fully_rented", "Fully rented"),
        ("partially_rented", "Partially rented"),
        ("long_term_tenants", "Long-term tenants (10+ years)"),
        ("mixed", "Mixed / Special lease terms"),
    ]

    CONTACT_PREFERENCE_CHOICES = [
        ("phone", "Phone"),
        ("email", "Email"),
        ("whatsapp", "WhatsApp"),
    ]

    LANGUAGE_CHOICES = [
        ("nl", "Dutch"),
        ("en", "English"),
    ]

    STATUS_CHOICES = [
        ("new", "New Lead"),
        ("contacted", "Contacted"),
        ("offer_sent", "Offer Sent"),
        ("closed", "Closed"),
    ]

    reference_code = models.CharField(max_length=24, unique=True, editable=False)
    property_type = models.CharField(max_length=32, choices=PROPERTY_TYPE_CHOICES)
    city_or_postal = models.CharField(max_length=140)
    units_count = models.PositiveIntegerField(default=1)
    monthly_rental_income = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True
    )
    tenancy_status = models.CharField(
        max_length=32, choices=TENANCY_STATUS_CHOICES, default="fully_rented"
    )

    owner_name = models.CharField(max_length=140)
    owner_email = models.EmailField()
    owner_phone = models.CharField(max_length=40)
    preferred_contact = models.CharField(
        max_length=20, choices=CONTACT_PREFERENCE_CHOICES, default="phone"
    )
    preferred_language = models.CharField(
        max_length=5, choices=LANGUAGE_CHOICES, default="nl"
    )
    notes = models.TextField(blank=True)
    privacy_accepted = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Property Inquiry"
        verbose_name_plural = "Property Inquiries"

    def save(self, *args, **kwargs):
        if not self.reference_code:
            code = generate_reference_code("HB")
            while PropertyInquiry.objects.filter(reference_code=code).exists():
                code = generate_reference_code("HB")
            self.reference_code = code
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.reference_code} — {self.owner_name} ({self.city_or_postal})"


class CallbackRequest(TimeStampedModel):
    """Quick callback request for owners who prefer a direct phone call."""

    PREFERRED_TIME_CHOICES = [
        ("morning", "Morning (09:00 – 12:00)"),
        ("afternoon", "Afternoon (12:00 – 17:30)"),
        ("evening", "Early Evening (17:30 – 19:30)"),
        ("anytime", "Anytime"),
    ]

    LANGUAGE_CHOICES = [
        ("nl", "Dutch"),
        ("en", "English"),
    ]

    STATUS_CHOICES = [
        ("new", "Pending Callback"),
        ("called", "Called"),
        ("completed", "Completed"),
    ]

    reference_code = models.CharField(max_length=24, unique=True, editable=False)
    owner_name = models.CharField(max_length=140)
    phone = models.CharField(max_length=40)
    email = models.EmailField(blank=True)
    city = models.CharField(max_length=120, blank=True)
    preferred_time = models.CharField(
        max_length=20, choices=PREFERRED_TIME_CHOICES, default="anytime"
    )
    preferred_language = models.CharField(
        max_length=5, choices=LANGUAGE_CHOICES, default="nl"
    )
    privacy_accepted = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Callback Request"
        verbose_name_plural = "Callback Requests"

    def save(self, *args, **kwargs):
        if not self.reference_code:
            code = generate_reference_code("CB")
            while CallbackRequest.objects.filter(reference_code=code).exists():
                code = generate_reference_code("CB")
            self.reference_code = code
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.reference_code} — {self.owner_name} ({self.phone})"

