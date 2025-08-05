from django.db import models

# Create your models here.
class Days(models.Model):
    day = models.CharField(max_length=15)
    temp = models.FloatField(null=True)
    rain = models.BooleanField(null=True)
