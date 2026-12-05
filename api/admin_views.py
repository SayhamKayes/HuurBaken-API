from django.contrib.auth import authenticate
from django.db.models import Count, Q, Sum
from rest_framework import generics, permissions, status
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from inquiries.models import CallbackRequest, PropertyInquiry
from inquiries.serializers import (
    CallbackRequestAdminSerializer,
    PropertyInquiryAdminSerializer,
)
from properties.models import AcquiredProperty, FAQItem, SiteMetrics, Testimonial
from properties.serializers import (
    AcquiredPropertySerializer,
    FAQItemSerializer,
    SiteMetricsSerializer,
    TestimonialSerializer,
)


class IsAdminStaff(permissions.BasePermission):
    """Allow access only to authenticated staff/superuser accounts."""

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)


class AdminLoginView(APIView):
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = str(request.data.get("username", "")).strip()
        password = str(request.data.get("password", ""))
        user = authenticate(request=request, username=username, password=password)
        if not user or not user.is_staff:
            return Response(
                {"detail": "Invalid admin credentials."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        token, _ = Token.objects.get_or_create(user=user)
        return Response(
            {
                "token": token.key,
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "first_name": user.first_name or "Admin",
                    "last_name": user.last_name or "",
                    "is_superuser": user.is_superuser,
                },
            }
        )


class AdminLogoutView(APIView):
    permission_classes = [IsAdminStaff]

    def post(self, request):
        Token.objects.filter(user=request.user).delete()
        return Response({"status": "logged_out"})


class AdminMeView(APIView):
    permission_classes = [IsAdminStaff]

    def get(self, request):
        user = request.user
        return Response(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name or "Admin",
                "last_name": user.last_name or "",
                "is_superuser": user.is_superuser,
            }
        )


class AdminDashboardView(APIView):
    permission_classes = [IsAdminStaff]

    def get(self, request):
        inquiries_qs = PropertyInquiry.objects.all()
        callbacks_qs = CallbackRequest.objects.all()

        inquiry_status_counts = {
            row["status"]: row["count"]
            for row in inquiries_qs.values("status").annotate(count=Count("id"))
        }
        callback_status_counts = {
            row["status"]: row["count"]
            for row in callbacks_qs.values("status").annotate(count=Count("id"))
        }

        aggregates = inquiries_qs.aggregate(
            total_units=Sum("units_count"),
            total_monthly_rent=Sum("monthly_rental_income"),
        )

        return Response(
            {
                "summary": {
                    "total_inquiries": inquiries_qs.count(),
                    "new_inquiries": inquiry_status_counts.get("new", 0),
                    "total_callbacks": callbacks_qs.count(),
                    "pending_callbacks": callback_status_counts.get("new", 0),
                    "total_units_offered": aggregates["total_units"] or 0,
                    "total_monthly_rent_eur": float(aggregates["total_monthly_rent"] or 0),
                    "acquisitions_count": AcquiredProperty.objects.count(),
                    "testimonials_count": Testimonial.objects.count(),
                    "faqs_count": FAQItem.objects.count(),
                },
                "inquiry_status_breakdown": {
                    "new": inquiry_status_counts.get("new", 0),
                    "contacted": inquiry_status_counts.get("contacted", 0),
                    "offer_sent": inquiry_status_counts.get("offer_sent", 0),
                    "closed": inquiry_status_counts.get("closed", 0),
                },
                "callback_status_breakdown": {
                    "new": callback_status_counts.get("new", 0),
                    "called": callback_status_counts.get("called", 0),
                    "completed": callback_status_counts.get("completed", 0),
                },
                "recent_inquiries": PropertyInquiryAdminSerializer(
                    inquiries_qs[:6], many=True
                ).data,
                "recent_callbacks": CallbackRequestAdminSerializer(
                    callbacks_qs[:6], many=True
                ).data,
                "site_metrics": SiteMetricsSerializer(SiteMetrics.get_solo()).data,
            }
        )


class AdminInquiryListView(generics.ListAPIView):
    permission_classes = [IsAdminStaff]
    serializer_class = PropertyInquiryAdminSerializer

    def get_queryset(self):
        qs = PropertyInquiry.objects.all()
        status_filter = self.request.query_params.get("status")
        type_filter = self.request.query_params.get("property_type")
        search = self.request.query_params.get("q", "").strip()

        if status_filter and status_filter != "all":
            qs = qs.filter(status=status_filter)
        if type_filter and type_filter != "all":
            qs = qs.filter(property_type=type_filter)
        if search:
            qs = qs.filter(
                Q(reference_code__icontains=search)
                | Q(owner_name__icontains=search)
                | Q(owner_email__icontains=search)
                | Q(owner_phone__icontains=search)
                | Q(city_or_postal__icontains=search)
            )
        return qs


class AdminInquiryDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminStaff]
    queryset = PropertyInquiry.objects.all()
    serializer_class = PropertyInquiryAdminSerializer


class AdminCallbackListView(generics.ListAPIView):
    permission_classes = [IsAdminStaff]
    serializer_class = CallbackRequestAdminSerializer

    def get_queryset(self):
        qs = CallbackRequest.objects.all()
        status_filter = self.request.query_params.get("status")
        search = self.request.query_params.get("q", "").strip()
        if status_filter and status_filter != "all":
            qs = qs.filter(status=status_filter)
        if search:
            qs = qs.filter(
                Q(reference_code__icontains=search)
                | Q(owner_name__icontains=search)
                | Q(phone__icontains=search)
                | Q(city__icontains=search)
            )
        return qs


class AdminCallbackDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminStaff]
    queryset = CallbackRequest.objects.all()
    serializer_class = CallbackRequestAdminSerializer


class AdminAcquisitionListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminStaff]
    queryset = AcquiredProperty.objects.all()
    serializer_class = AcquiredPropertySerializer


class AdminAcquisitionDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminStaff]
    queryset = AcquiredProperty.objects.all()
    serializer_class = AcquiredPropertySerializer


class AdminTestimonialListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminStaff]
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer


class AdminTestimonialDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminStaff]
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer


class AdminFAQListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminStaff]
    queryset = FAQItem.objects.all()
    serializer_class = FAQItemSerializer


class AdminFAQDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminStaff]
    queryset = FAQItem.objects.all()
    serializer_class = FAQItemSerializer


class AdminSiteMetricsView(APIView):
    permission_classes = [IsAdminStaff]

    def get(self, request):
        return Response(SiteMetricsSerializer(SiteMetrics.get_solo()).data)

    def patch(self, request):
        metrics = SiteMetrics.get_solo()
        serializer = SiteMetricsSerializer(metrics, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

