# clientes/admin.py
from django.contrib import admin
from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display  = ('nombre', 'apellido', 'tipo_documento', 'num_documento', 'telefono', 'email')
    list_filter   = ('tipo_documento',)
    search_fields = ('nombre', 'apellido', 'num_documento', 'email')
