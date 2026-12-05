from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import CallbackRequestSerializer, PropertyInquirySerializer


class PropertyInquiryCreateView(APIView):
    """Accept a property owner's valuation & contact details."""

    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = PropertyInquirySerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"status": "error", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        inquiry = serializer.save()
        lang = inquiry.preferred_language
        message = (
            f"Hartelijk dank, {inquiry.owner_name}. Uw aanvraag ({inquiry.reference_code}) "
            f"is discreet ontvangen. Een senior acquisitiemanager neemt binnen 24 uur contact met u op."
            if lang == "nl"
            else f"Thank you, {inquiry.owner_name}. Your inquiry ({inquiry.reference_code}) "
            f"has been received discreetly. A senior acquisition manager will contact you within 24 hours."
        )
        return Response(
            {
                "status": "success",
                "reference_code": inquiry.reference_code,
                "message": message,
                "data": PropertyInquirySerializer(inquiry).data,
            },
            status=status.HTTP_201_CREATED,
        )


class CallbackRequestCreateView(APIView):
    """Accept a quick callback request from a property owner."""

    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = CallbackRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"status": "error", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        callback = serializer.save()
        lang = callback.preferred_language
        message = (
            f"Bedankt, {callback.owner_name}. Uw terugbelverzoek ({callback.reference_code}) "
            f"staat ingepland. Wij bellen u op het gewenste moment."
            if lang == "nl"
            else f"Thank you, {callback.owner_name}. Your callback request ({callback.reference_code}) "
            f"is scheduled. We will call you during your preferred window."
        )
        return Response(
            {
                "status": "success",
                "reference_code": callback.reference_code,
                "message": message,
                "data": CallbackRequestSerializer(callback).data,
            },
            status=status.HTTP_201_CREATED,
        )

