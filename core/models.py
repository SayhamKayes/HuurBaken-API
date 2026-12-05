import secrets
import string
from django.db import models
from django.utils import timezone


def generate_reference_code(prefix: str = "HB") -> str:
    """Generate a human-friendly unique reference code such as HB-2026-4821."""
    year = timezone.now().year
    digits = "".join(secrets.choice(string.digits) for _ in range(4))
    return f"{prefix}-{year}-{digits}"


class TimeStampedModel(models.Model):
    """Abstract base model adding created_at and updated_at timestamps."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

