from django.db import models
from django.utils import timezone
from datetime import timedelta


class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad_maxima = models.PositiveIntegerField()
    habilitada = models.BooleanField(default=True)
    disponible = models.BooleanField(default=True)  # reservada / disponible

    def __str__(self):
        return f"{self.nombre} (capacidad: {self.capacidad_maxima})"

    def hay_reserva_activa(self):
        ahora = timezone.now()
        return self.reservas.filter(
            fecha_hora_inicio__lte=ahora,
            fecha_hora_termino__gt=ahora
        ).exists()

    def actualizar_disponibilidad(self):
        self.disponible = self.habilitada and not self.hay_reserva_activa()
        self.save(update_fields=['disponible'])


class Reserva(models.Model):
    rut = models.CharField(max_length=12)
    sala = models.ForeignKey(Sala, related_name='reservas', on_delete=models.CASCADE)
    fecha_hora_inicio = models.DateTimeField(auto_now_add=True)
    fecha_hora_termino = models.DateTimeField()

    def __str__(self):
        return f"Reserva de {self.sala.nombre} - {self.rut}"

    def save(self, *args, **kwargs):
        # al crear la reserva, por defecto dura 2 horas
        if not self.pk and not self.fecha_hora_termino:
            self.fecha_hora_inicio = timezone.now()
            self.fecha_hora_termino = self.fecha_hora_inicio + timedelta(hours=2)

        super().save(*args, **kwargs)
        self.sala.actualizar_disponibilidad()
