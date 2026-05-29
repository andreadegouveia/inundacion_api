from django.contrib.gis.db import models


class Refugio(models.Model):

    nombre = models.CharField(max_length=150)

    tipo = models.CharField(max_length=50)

    capacidad = models.IntegerField()

    geom = models.PointField(srid=25830)

    def __str__(self):
        return self.nombre
    
class ZonaInundable(models.Model):

    nombre = models.CharField(max_length=150)

    nivel_riesgo = models.CharField(max_length=50)

    periodo_retorno = models.IntegerField()

    geom = models.PolygonField(srid=25830)

    def __str__(self):

        return self.nombre

class RutaEvacuacion(models.Model):

    nombre = models.CharField(max_length=150)

    tipo = models.CharField(max_length=50)

    estado = models.CharField(max_length=50)

    geom = models.LineStringField(srid=25830)

    def __str__(self):

        return self.nombre