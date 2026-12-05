"""
URL configuration for rental project (Huurbaken).
"""

from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path

admin.site.site_header = "Huurbaken Acquisition Portal"
admin.site.site_title = "Huurbaken Admin"
admin.site.index_title = "Property Owner Leads & Portfolio Administration"


def api_root(request):
    return JsonResponse(
        {
            "service": "Huurbaken Rental API (Django Backend)",
            "status": "running",
            "frontend_url": "http://localhost:5173",
            "admin_panel_url": "http://localhost:5174",
            "endpoints": {
                "health": "/api/health/",
                "overview": "/api/overview/",
                "acquisitions": "/api/properties/acquisitions/",
                "testimonials": "/api/properties/testimonials/",
                "faqs": "/api/properties/faqs/",
                "submit_valuation": "/api/inquiries/valuation/",
                "submit_callback": "/api/inquiries/callback/",
                "admin": "/admin/",
            },
        }
    )


urlpatterns = [
    path("", api_root, name="api-root"),
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
]

