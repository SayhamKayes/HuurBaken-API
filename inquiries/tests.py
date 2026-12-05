from django.test import TestCase
from django.urls import reverse
from .models import CallbackRequest, PropertyInquiry


class InquiriesAPITestCase(TestCase):
    def test_create_property_inquiry_success(self):
        payload = {
            "property_type": "multi_family",
            "city_or_postal": "40545 Düsseldorf",
            "units_count": 8,
            "monthly_rental_income": "9400.00",
            "tenancy_status": "fully_rented",
            "owner_name": "Jan Jansen",
            "owner_email": "jan@example.nl",
            "owner_phone": "+31 6 12345678",
            "preferred_contact": "phone",
            "preferred_language": "nl",
            "notes": "Long-term tenants, quiet sale preferred.",
            "privacy_accepted": True,
        }
        res = self.client.post(
            reverse("inquiry-valuation-create"),
            data=payload,
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 201)
        body = res.json()
        self.assertEqual(body["status"], "success")
        self.assertTrue(body["reference_code"].startswith("HB-"))
        self.assertEqual(PropertyInquiry.objects.count(), 1)

    def test_create_property_inquiry_requires_privacy(self):
        payload = {
            "property_type": "apartment",
            "city_or_postal": "Hamburg",
            "units_count": 1,
            "owner_name": "Anna Weber",
            "owner_email": "anna@example.de",
            "owner_phone": "+49 40 1234567",
            "preferred_language": "en",
            "privacy_accepted": False,
        }
        res = self.client.post(
            reverse("inquiry-valuation-create"),
            data=payload,
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 400)
        self.assertIn("privacy_accepted", res.json()["errors"])

    def test_create_callback_request_success(self):
        payload = {
            "owner_name": "Pieter de Groot",
            "phone": "+49 211 987654",
            "city": "Köln",
            "preferred_time": "afternoon",
            "preferred_language": "nl",
            "privacy_accepted": True,
        }
        res = self.client.post(
            reverse("inquiry-callback-create"),
            data=payload,
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(CallbackRequest.objects.count(), 1)

