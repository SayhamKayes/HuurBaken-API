from rest_framework.response import Response
from rest_framework.views import APIView
from properties.models import AcquiredProperty, FAQItem, SiteMetrics, Testimonial
from properties.serializers import (
    AcquiredPropertySerializer,
    FAQItemSerializer,
    SiteMetricsSerializer,
    TestimonialSerializer,
)


class HealthCheckView(APIView):
    """Lightweight health check for monitoring and frontend readiness."""

    def get(self, request):
        return Response(
            {
                "status": "ok",
                "service": "huurbaken-rental-api",
                "languages": ["nl", "en"],
            }
        )


class SiteOverviewView(APIView):
    """Dynamic bilingual payload for the Huurbaken public frontend."""

    def get(self, request):
        metrics = SiteMetrics.get_solo()
        acquisitions = AcquiredProperty.objects.filter(is_featured=True)
        testimonials = Testimonial.objects.all()
        faqs = FAQItem.objects.all()

        return Response(
            {
                "metrics": SiteMetricsSerializer(metrics).data,
                "acquisitions": AcquiredPropertySerializer(acquisitions, many=True).data,
                "testimonials": TestimonialSerializer(testimonials, many=True).data,
                "faqs": FAQItemSerializer(faqs, many=True).data,
            }
        )
