# envios/admin.py
from django.contrib import admin
from .models import Encomienda


@admin.register(Encomienda)
class EncomiendaAdmin(admin.ModelAdmin):
    list_display  = ('codigo', 'remitente', 'destinatario', 'ruta', 'peso_kg', 'estado', 'fecha_envio')
    list_filter   = ('estado', 'ruta')
    search_fields = ('codigo', 'remitente__nombre', 'destinatario__nombre')
