from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from inquiries.models import CallbackRequest, PropertyInquiry
from properties.models import AcquiredProperty


class ApiOverviewTestCase(TestCase):
    def test_root_endpoint(self):
        res = self.client.get(reverse("api-root"))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["status"], "running")

    def test_health_endpoint(self):
        res = self.client.get(reverse("api-health"))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["status"], "ok")

    def test_overview_endpoint(self):
        res = self.client.get(reverse("api-overview"))
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertIn("metrics", data)
        self.assertIn("acquisitions", data)
        self.assertIn("testimonials", data)
        self.assertIn("faqs", data)


class AdminAPITestCase(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser(
            username="admin_test",
            email="admin@huurbaken.de",
            password="StrongPassword123!",
        )
        self.inquiry = PropertyInquiry.objects.create(
            property_type="multi_family",
            city_or_postal="40545 Düsseldorf",
            units_count=6,
            monthly_rental_income="7200.00",
            owner_name="Test Owner",
            owner_email="owner@example.nl",
            owner_phone="+31 6 12345678",
            preferred_language="nl",
            privacy_accepted=True,
        )
        self.callback = CallbackRequest.objects.create(
            owner_name="Test Caller",
            phone="+49 211 999888",
            city="Düsseldorf",
            privacy_accepted=True,
        )

    def _auth_headers(self):
        login_res = self.client.post(
            reverse("admin-auth-login"),
            data={"username": "admin_test", "password": "StrongPassword123!"},
            content_type="application/json",
        )
        self.assertEqual(login_res.status_code, 200)
        token = login_res.json()["token"]
        return {"HTTP_AUTHORIZATION": f"Token {token}"}

    def test_admin_endpoints_require_auth(self):
        res = self.client.get(reverse("admin-dashboard"))
        self.assertEqual(res.status_code, 401)

    def test_admin_dashboard_and_status_updates(self):
        headers = self._auth_headers()
        dash = self.client.get(reverse("admin-dashboard"), **headers)
        self.assertEqual(dash.status_code, 200)
        self.assertEqual(dash.json()["summary"]["total_inquiries"], 1)
        self.assertEqual(dash.json()["summary"]["total_callbacks"], 1)

        # Update inquiry status dynamically
        patch_res = self.client.patch(
            reverse("admin-inquiries-detail", args=[self.inquiry.id]),
            data={"status": "offer_sent"},
            content_type="application/json",
            **headers,
        )
        self.assertEqual(patch_res.status_code, 200)
        self.assertEqual(patch_res.json()["status"], "offer_sent")

        # Update callback status dynamically
        cb_res = self.client.patch(
            reverse("admin-callbacks-detail", args=[self.callback.id]),
            data={"status": "completed"},
            content_type="application/json",
            **headers,
        )
        self.assertEqual(cb_res.status_code, 200)
        self.assertEqual(cb_res.json()["status"], "completed")

    def test_admin_dynamic_metrics_and_acquisitions_crud(self):
        headers = self._auth_headers()
        metrics_res = self.client.patch(
            reverse("admin-metrics"),
            data={"acquired_volume_millions": 510},
            content_type="application/json",
            **headers,
        )
        self.assertEqual(metrics_res.status_code, 200)
        self.assertEqual(metrics_res.json()["acquired_volume_millions"], 510)

        # Confirm public overview reflects dynamic metric immediately
        pub = self.client.get(reverse("api-overview"))
        self.assertEqual(pub.json()["metrics"]["acquired_volume_millions"], 510)

        # Create acquisition dynamically
        acq_res = self.client.post(
            reverse("admin-acquisitions-list"),
            data={
                "slug": "cologne-test-case",
                "city": "Cologne",
                "region": "Lindenthal",
                "image_key": "case-hamburg",
                "property_type": "multi_family",
                "units_count": 10,
                "living_area_sqm": 850,
                "annual_rent_eur": 120000,
                "closing_days": 15,
                "year_acquired": 2026,
                "title_en": "Lindenthal Apartment Building",
                "title_nl": "Lindenthal Appartementencomplex",
                "summary_en": "Direct acquisition.",
                "summary_nl": "Directe aankoop.",
                "highlight_en": "Closed in 15 days",
                "highlight_nl": "Afgerond in 15 dagen",
                "is_featured": True,
                "display_order": 4,
            },
            content_type="application/json",
            **headers,
        )
        self.assertEqual(acq_res.status_code, 201)
        self.assertEqual(AcquiredProperty.objects.count(), 1)
