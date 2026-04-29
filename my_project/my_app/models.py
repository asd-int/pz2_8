from django.db import models

# Create your models here.


class Serial(models.Model):
    name = models.CharField(max_length=100)
    seasons = models.IntegerField()
    series = models.IntegerField()
    raiting = models.DecimalField(max_digits=2, decimal_places=1)

class Films(models.Model):
    name = models.CharField(max_length=100)
    zanr = models.CharField(max_length=100)
    rezziser = models.CharField(max_length=100)
    time = models.IntegerField()

