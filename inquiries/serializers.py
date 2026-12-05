import re
from rest_framework import serializers
from .models import CallbackRequest, PropertyInquiry


PHONE_PATTERN = re.compile(r"^[+\d\s().\-/]{7,30}$")


class PropertyInquirySerializer(serializers.ModelSerializer):
    website = serializers.CharField(required=False, allow_blank=True, write_only=True)

    class Meta:
        model = PropertyInquiry
        fields = [
            "id",
            "reference_code",
            "property_type",
            "city_or_postal",
            "units_count",
            "monthly_rental_income",
            "tenancy_status",
            "owner_name",
            "owner_email",
            "owner_phone",
            "preferred_contact",
            "preferred_language",
            "notes",
            "privacy_accepted",
            "created_at",
            "website",
        ]
        read_only_fields = ["id", "reference_code", "created_at"]

    def validate_website(self, value: str) -> str:
        if value.strip():
            raise serializers.ValidationError("Spam submission detected.")
        return value

    def validate_owner_name(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError("Please provide your full name.")
        return cleaned

    def validate_city_or_postal(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError("Please provide a city or postal code.")
        return cleaned

    def validate_owner_phone(self, value: str) -> str:
        cleaned = value.strip()
        if not PHONE_PATTERN.match(cleaned):
            raise serializers.ValidationError(
                "Please enter a valid telephone number (e.g. +49 211 1234567)."
            )
        return cleaned

    def validate_units_count(self, value: int) -> int:
        if value < 1 or value > 5000:
            raise serializers.ValidationError("Units count must be between 1 and 5000.")
        return value

    def validate_privacy_accepted(self, value: bool) -> bool:
        if not value:
            raise serializers.ValidationError(
                "You must accept the privacy notice so we may contact you."
            )
        return value

    def create(self, validated_data):
        validated_data.pop("website", None)
        return super().create(validated_data)


class PropertyInquiryAdminSerializer(serializers.ModelSerializer):
    """Admin serializer exposing full lead fields & editable status/notes."""

    class Meta:
        model = PropertyInquiry
        fields = [
            "id",
            "reference_code",
            "property_type",
            "city_or_postal",
            "units_count",
            "monthly_rental_income",
            "tenancy_status",
            "owner_name",
            "owner_email",
            "owner_phone",
            "preferred_contact",
            "preferred_language",
            "notes",
            "privacy_accepted",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "reference_code", "created_at", "updated_at"]


class CallbackRequestAdminSerializer(serializers.ModelSerializer):
    """Admin serializer exposing full callback details & editable status."""

    class Meta:
        model = CallbackRequest
        fields = [
            "id",
            "reference_code",
            "owner_name",
            "phone",
            "email",
            "city",
            "preferred_time",
            "preferred_language",
            "privacy_accepted",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "reference_code", "created_at", "updated_at"]


class CallbackRequestSerializer(serializers.ModelSerializer):
    website = serializers.CharField(required=False, allow_blank=True, write_only=True)

    class Meta:
        model = CallbackRequest
        fields = [
            "id",
            "reference_code",
            "owner_name",
            "phone",
            "email",
            "city",
            "preferred_time",
            "preferred_language",
            "privacy_accepted",
            "created_at",
            "website",
        ]
        read_only_fields = ["id", "reference_code", "created_at"]

    def validate_website(self, value: str) -> str:
        if value.strip():
            raise serializers.ValidationError("Spam submission detected.")
        return value

    def validate_owner_name(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError("Please enter your name.")
        return cleaned

    def validate_phone(self, value: str) -> str:
        cleaned = value.strip()
        if not PHONE_PATTERN.match(cleaned):
            raise serializers.ValidationError("Please enter a valid telephone number.")
        return cleaned

    def validate_privacy_accepted(self, value: bool) -> bool:
        if not value:
            raise serializers.ValidationError(
                "Please confirm privacy consent so we can call you back."
            )
        return value

    def create(self, validated_data):
        validated_data.pop("website", None)
        return super().create(validated_data)


class PropertyInquiryAdminSerializer(serializers.ModelSerializer):
    """Admin serializer exposing full lead fields & editable status/notes."""

    class Meta:
        model = PropertyInquiry
        fields = [
            "id",
            "reference_code",
            "property_type",
            "city_or_postal",
            "units_count",
            "monthly_rental_income",
            "tenancy_status",
            "owner_name",
            "owner_email",
            "owner_phone",
            "preferred_contact",
            "preferred_language",
            "notes",
            "privacy_accepted",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "reference_code", "created_at", "updated_at"]


class CallbackRequestAdminSerializer(serializers.ModelSerializer):
    """Admin serializer exposing full callback details & editable status."""

    class Meta:
        model = CallbackRequest
        fields = [
            "id",
            "reference_code",
            "owner_name",
            "phone",
            "email",
            "city",
            "preferred_time",
            "preferred_language",
            "privacy_accepted",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "reference_code", "created_at", "updated_at"]

