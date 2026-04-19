from rest_framework import serializers

from .models import EnergyData, FanState


class EnergyDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = EnergyData
        fields = ["id", "voltage", "current", "created_at"]
        read_only_fields = ["id", "current", "created_at"]

    def validate_voltage(self, value: float) -> float:
        if value < 0:
            raise serializers.ValidationError("Voltage cannot be negative.")
        return value

    def create(self, validated_data):
        voltage = validated_data["voltage"]
        validated_data["current"] = voltage / EnergyData.RESISTANCE_OHMS
        return super().create(validated_data)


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
