from rest_framework import generics
from .models import AcquiredProperty, FAQItem, Testimonial
from .serializers import AcquiredPropertySerializer, FAQItemSerializer, TestimonialSerializer


class AcquiredPropertyListView(generics.ListAPIView):
    queryset = AcquiredProperty.objects.filter(is_featured=True)
    serializer_class = AcquiredPropertySerializer


class TestimonialListView(generics.ListAPIView):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer


class FAQItemListView(generics.ListAPIView):
    queryset = FAQItem.objects.all()
    serializer_class = FAQItemSerializer

