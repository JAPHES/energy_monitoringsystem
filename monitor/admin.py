from django.contrib import admin

from .models import EnergyData, FanState


@admin.register(EnergyData)
class EnergyDataAdmin(admin.ModelAdmin):
    list_display = ("id", "voltage", "current", "power", "energy", "created_at")
    list_filter = ("created_at",)
    search_fields = ("id",)


@admin.register(FanState)
class FanStateAdmin(admin.ModelAdmin):
    list_display = ("id", "state", "created_at")
    list_filter = ("state", "created_at")
