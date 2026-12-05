from django.test import TestCase
from django.urls import reverse
from .models import AcquiredProperty, FAQItem, Testimonial


class PropertiesAPITestCase(TestCase):
    def setUp(self):
        AcquiredProperty.objects.create(
            slug="test-hamburg-building",
            city="Hamburg",
            region="Eimsbüttel",
            image_key="case-hamburg",
            property_type="multi_family",
            units_count=12,
            living_area_sqm=940,
            annual_rent_eur=148000,
            closing_days=16,
            year_acquired=2025,
            title_en="Classic Brick Multi-Family House",
            title_nl="Klassiek Bakstenen Meergezinspand",
            summary_en="Direct off-market acquisition with all 12 leases seamlessly continued.",
            summary_nl="Directe off-market aankoop waarbij alle 12 huurcontracten naadloos zijn overgenomen.",
            highlight_en="Notarized in 16 days",
            highlight_nl="Notarieel gepasseerd in 16 dagen",
        )
        Testimonial.objects.create(
            author_name="Hendrik van Dijk",
            role_en="Private Landlord",
            role_nl="Particuliere Verhuurder",
            city="Düsseldorf",
            quote_en="Discreet, fair, and completely free of broker friction.",
            quote_nl="Discreet, eerlijk en volledig zonder makelaarsgedoe.",
            property_summary_en="8-unit apartment building",
            property_summary_nl="Appartementencomplex met 8 eenheden",
        )
        FAQItem.objects.create(
            category="tenants",
            question_en="What happens to my current tenants?",
            question_nl="Wat gebeurt er met mijn huidige huurders?",
            answer_en="All existing lease agreements remain fully intact.",
            answer_nl="Alle bestaande huurovereenkomsten blijven volledig intact.",
        )

    def test_acquisitions_endpoint(self):
        res = self.client.get(reverse("acquisitions-list"))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.json()), 1)

    def test_testimonials_endpoint(self):
        res = self.client.get(reverse("testimonials-list"))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.json()), 1)

    def test_faqs_endpoint(self):
        res = self.client.get(reverse("faqs-list"))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.json()), 1)

