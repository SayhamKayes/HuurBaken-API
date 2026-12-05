from django.urls import include, path
from .admin_views import (
    AdminAcquisitionDetailView,
    AdminAcquisitionListCreateView,
    AdminCallbackDetailView,
    AdminCallbackListView,
    AdminDashboardView,
    AdminFAQDetailView,
    AdminFAQListCreateView,
    AdminInquiryDetailView,
    AdminInquiryListView,
    AdminLoginView,
    AdminLogoutView,
    AdminMeView,
    AdminSiteMetricsView,
    AdminTestimonialDetailView,
    AdminTestimonialListCreateView,
)
from .views import HealthCheckView, SiteOverviewView

urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="api-health"),
    path("overview/", SiteOverviewView.as_view(), name="api-overview"),
    path("properties/", include("properties.urls")),
    path("inquiries/", include("inquiries.urls")),
    # Dedicated Admin Panel API (consumed by standalone Admin app on separate port/domain)
    path("admin/auth/login/", AdminLoginView.as_view(), name="admin-auth-login"),
    path("admin/auth/logout/", AdminLogoutView.as_view(), name="admin-auth-logout"),
    path("admin/auth/me/", AdminMeView.as_view(), name="admin-auth-me"),
    path("admin/dashboard/", AdminDashboardView.as_view(), name="admin-dashboard"),
    path("admin/inquiries/", AdminInquiryListView.as_view(), name="admin-inquiries-list"),
    path("admin/inquiries/<int:pk>/", AdminInquiryDetailView.as_view(), name="admin-inquiries-detail"),
    path("admin/callbacks/", AdminCallbackListView.as_view(), name="admin-callbacks-list"),
    path("admin/callbacks/<int:pk>/", AdminCallbackDetailView.as_view(), name="admin-callbacks-detail"),
    path("admin/acquisitions/", AdminAcquisitionListCreateView.as_view(), name="admin-acquisitions-list"),
    path("admin/acquisitions/<int:pk>/", AdminAcquisitionDetailView.as_view(), name="admin-acquisitions-detail"),
    path("admin/testimonials/", AdminTestimonialListCreateView.as_view(), name="admin-testimonials-list"),
    path("admin/testimonials/<int:pk>/", AdminTestimonialDetailView.as_view(), name="admin-testimonials-detail"),
    path("admin/faqs/", AdminFAQListCreateView.as_view(), name="admin-faqs-list"),
    path("admin/faqs/<int:pk>/", AdminFAQDetailView.as_view(), name="admin-faqs-detail"),
    path("admin/metrics/", AdminSiteMetricsView.as_view(), name="admin-metrics"),
]
