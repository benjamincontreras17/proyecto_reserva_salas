from django import forms
from django.utils import timezone
from .models import Reserva


class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut', 'sala']
        widgets = {
            'rut': forms.TextInput(attrs={'placeholder': '12345678-9'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        sala = cleaned_data.get('sala')

        if sala:
            ahora = timezone.now()
            reservada = sala.reservas.filter(
                fecha_hora_inicio__lte=ahora,
                fecha_hora_termino__gt=ahora
            ).exists()

            if reservada:
                raise forms.ValidationError(
                    "La sala seleccionada ya se encuentra reservada en este momento."
                )

        return cleaned_data
