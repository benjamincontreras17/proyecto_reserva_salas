from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Sala
from .forms import ReservaForm


def actualizar_disponibilidad_salas():
    for sala in Sala.objects.all():
        sala.actualizar_disponibilidad()


def lista_salas(request):
    actualizar_disponibilidad_salas()
    salas = Sala.objects.all().order_by('nombre')
    return render(request, 'salas/lista_salas.html', {'salas': salas})


def detalle_sala(request, sala_id):
    sala = get_object_or_404(Sala, pk=sala_id)
    ahora = timezone.now()
    reserva_activa = sala.reservas.filter(
        fecha_hora_inicio__lte=ahora,
        fecha_hora_termino__gt=ahora
    ).first()

    contexto = {
        'sala': sala,
        'reserva_activa': reserva_activa,
    }
    return render(request, 'salas/detalle_sala.html', contexto)


def crear_reserva(request, sala_id=None):
    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_salas')
    else:
        if sala_id:
            sala = get_object_or_404(Sala, pk=sala_id)
            form = ReservaForm(initial={'sala': sala})
        else:
            form = ReservaForm()

    return render(request, 'salas/crear_reserva.html', {'form': form})
