from django.urls import path
from .views import AcquiredPropertyListView, FAQItemListView, TestimonialListView

urlpatterns = [
    path("acquisitions/", AcquiredPropertyListView.as_view(), name="acquisitions-list"),
    path("testimonials/", TestimonialListView.as_view(), name="testimonials-list"),
    path("faqs/", FAQItemListView.as_view(), name="faqs-list"),
]

