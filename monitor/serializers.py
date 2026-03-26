from rest_framework import serializers

from .models import EnergyData, FanState


class EnergyDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnergyData
        fields = ["id", "voltage", "current", "power", "energy", "created_at"]
        read_only_fields = ["id", "created_at"]


class FanStateSerializer(serializers.ModelSerializer):
    class Meta:
        model = FanState
        fields = ["id", "state", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_state(self, value: str) -> str:
        value_lower = value.lower().strip()
        if value_lower not in {FanState.STATE_ON, FanState.STATE_OFF}:
            raise serializers.ValidationError("State must be 'on' or 'off'.")
        return value_lower
