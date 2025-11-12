from django.db import models

class Cargo(models.Model):
    cargo_type = models.CharField()
    total_cargo_value = models.CharField()
    has_insurance = models.BooleanField()
    total_distance_km = models.IntegerField()
