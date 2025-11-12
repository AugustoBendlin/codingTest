from django.db import models

class Operation(models.Model):
    origin = models.CharField()
    destiny = models.CharField()
    route_weather_forecast = models.IntegerField()
    level_up = models.IntegerField()