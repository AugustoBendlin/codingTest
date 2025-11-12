from django.db import models

class TransportCompany(models.Model):
    traffic_accident_year_history = models.IntegerField()
    level_up = models.IntegerField()