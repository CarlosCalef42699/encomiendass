# rutas/admin.py
from django.contrib import admin
from .models import Ruta


@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display  = ('nombre', 'origen', 'destino', 'distancia_km', 'estado')
    list_filter   = ('estado',)
    search_fields = ('nombre', 'origen', 'destino')
