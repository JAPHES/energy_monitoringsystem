from __future__ import annotations

from django.utils import timezone
from django.views.generic import TemplateView
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import EnergyData, FanState
from .serializers import EnergyDataSerializer, FanStateSerializer


class DashboardView(TemplateView):
    template_name = "monitor/dashboard.html"


class EnergyDataCreateAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request, *args, **kwargs):
        serializer = EnergyDataSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        energy_data = serializer.save()
        return Response(
            {
                "success": True,
                "message": "Energy data saved.",
                "data": EnergyDataSerializer(energy_data).data,
            },
            status=status.HTTP_201_CREATED,
        )


class EnergyLatestAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request, *args, **kwargs):
        latest = EnergyData.objects.order_by("-created_at").first()
        if not latest:
            return Response(
                {"success": False, "message": "No energy data available."},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(
            {
                "success": True,
                "data": EnergyDataSerializer(latest).data,
                "server_time": timezone.now(),
            }
        )


class EnergyRecentAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request, *args, **kwargs):
        try:
            limit = int(request.query_params.get("limit", 50))
        except ValueError:
            limit = 50
        limit = max(1, min(limit, 200))
        recent = EnergyData.objects.order_by("-created_at")[:limit]
        serialized = EnergyDataSerializer(recent, many=True).data
        return Response({"success": True, "count": len(serialized), "data": serialized})


class FanControlAPIView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request, *args, **kwargs):
        serializer = FanStateSerializer(data={"state": request.data.get("fan", "")})
        serializer.is_valid(raise_exception=True)
        fan_state = serializer.save()
        return Response(
            {
                "success": True,
                "message": f"Fan turned {fan_state.state}.",
                "data": FanStateSerializer(fan_state).data,
            }
        )
