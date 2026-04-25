# rutas/models.py
from django.db import models


class Ruta(models.Model):

    class EstadoChoices(models.TextChoices):
        ACTIVA   = 'AC', 'Activa'
        INACTIVA = 'IN', 'Inactiva'

    nombre      = models.CharField(max_length=100)
    origen      = models.CharField(max_length=100)
    destino     = models.CharField(max_length=100)
    distancia_km = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    estado      = models.CharField(
                      max_length=2,
                      choices=EstadoChoices.choices,
                      default=EstadoChoices.ACTIVA
                  )

    def __str__(self):
        return f"{self.origen} → {self.destino}"

    class Meta:
        verbose_name        = 'Ruta'
        verbose_name_plural = 'Rutas'
        ordering            = ['origen', 'destino']