from django.urls import path

from .views import (
    DashboardView,
    EnergyDataCreateAPIView,
    EnergyLatestAPIView,
    EnergyRecentAPIView,
    FanControlAPIView,
)

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path("api/energy/", EnergyDataCreateAPIView.as_view(), name="energy-create"),
    path("api/energy/latest/", EnergyLatestAPIView.as_view(), name="energy-latest"),
    path("api/energy/recent/", EnergyRecentAPIView.as_view(), name="energy-recent"),
    path("api/control/", FanControlAPIView.as_view(), name="fan-control"),
]
