from django.urls import path
from .views import CallbackRequestCreateView, PropertyInquiryCreateView

urlpatterns = [
    path("valuation/", PropertyInquiryCreateView.as_view(), name="inquiry-valuation-create"),
    path("callback/", CallbackRequestCreateView.as_view(), name="inquiry-callback-create"),
]

