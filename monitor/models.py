from django.db import models


class EnergyData(models.Model):
    voltage = models.FloatField()
    current = models.FloatField()
    power = models.FloatField()
    energy = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"EnergyData({self.power} W @ {self.created_at:%Y-%m-%d %H:%M:%S})"


class FanState(models.Model):
    STATE_ON = "on"
    STATE_OFF = "off"
    STATE_CHOICES = [(STATE_ON, "On"), (STATE_OFF, "Off")]

    state = models.CharField(max_length=3, choices=STATE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"FanState({self.state} @ {self.created_at:%Y-%m-%d %H:%M:%S})"
