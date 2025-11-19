from django.contrib import admin
from .models import Sala, Reserva


@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad_maxima', 'habilitada', 'disponible')
    list_filter = ('habilitada', 'disponible')
    search_fields = ('nombre',)


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('rut', 'sala', 'fecha_hora_inicio', 'fecha_hora_termino')
    list_filter = ('sala',)
    search_fields = ('rut',)
