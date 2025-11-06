from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Donante  # Asegúrate de queS el modelo Donante exista
from .forms import DonanteForm  # Necesitarás un formulario
#inicio
def inicio(request):
    return render(request,'donaciones/inicio.html')
# Listar donantes
def listar_donantes(request):
    donantes = Donante.objects.all()
    return render(request, 'donaciones/listar_donantes.html', {'donantes': donantes})

# Crear un donante
def crear_donante(request):
    if request.method == 'POST':
        form = DonanteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_donantes')
    else:
        form = DonanteForm()
    return render(request, 'donaciones/crear_donante.html', {'form': form})

# Editar un donante
def editar_donante(request, id):
    donante = get_object_or_404(Donante, pk=id)
    if request.method == 'POST':
        form = DonanteForm(request.POST, instance=donante)
        if form.is_valid():
            form.save()
            return redirect('listar_donantes')
    else:
        form = DonanteForm(instance=donante)
    return render(request, 'donaciones/editar_donante.html', {'form': form})

# Eliminar un donante
def eliminar_donante(request, id):
    donante = get_object_or_404(Donante, pk=id)
    if request.method == 'POST':
        donante.delete()
        return redirect('listar_donantes')
    return render(request, 'donaciones/eliminar_donante.html', {'donante': donante})

from .models import Causa  # Asegúrate de que el modelo Causa exista
from .forms import CausaForm  # Necesitarás un formulario para Causa



# Listar Causas
def listar_causas(request):
    causas = Causa.objects.all()
    return render(request, 'donaciones/listar_causas.html', {'causas': causas})

# Crear una causa
def crear_causa(request):
    if request.method == 'POST':
        form = CausaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_causas')
    else:
        form = CausaForm()
    return render(request, 'donaciones/crear_causa.html', {'form': form})

# Editar una causa
def editar_causa(request, id):
    causa = get_object_or_404(Causa, pk=id)
    if request.method == 'POST':
        form = CausaForm(request.POST, instance=causa)
        if form.is_valid():
            form.save()
            return redirect('listar_causas')
    else:
        form = CausaForm(instance=causa)
    return render(request, 'donaciones/editar_causa.html', {'form': form})

# Eliminar una causa
def eliminar_causa(request, id):
    causa = get_object_or_404(Causa, pk=id)
    if request.method == 'POST':
        causa.delete()
        return redirect('listar_causas')
    return render(request, 'donaciones/eliminar_causa.html', {'causa': causa})

from django.shortcuts import render, get_object_or_404, redirect
from .models import Donacion  # Asegúrate de que el modelo Donacion exista
from .forms import DonacionForm  # Necesitarás un formulario para Donacion

# Listar donaciones
def listar_donaciones(request):
    donaciones = Donacion.objects.all()
    return render(request, 'donaciones/listar_donaciones.html', {'donaciones': donaciones})

# Crear una donación
def crear_donacion(request):
    if request.method == 'POST':
        form = DonacionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_donaciones')
    else:
        form = DonacionForm()
    return render(request, 'donaciones/crear_donacion.html', {'form': form})

# Editar una donación
def editar_donacion(request, id):
    donacion = get_object_or_404(Donacion, pk=id)
    if request.method == 'POST':
        form = DonacionForm(request.POST, instance=donacion)
        if form.is_valid():
            form.save()
            return redirect('listar_donaciones')
    else:
        form = DonacionForm(instance=donacion)
    return render(request, 'donaciones/editar_donacion.html', {'form': form})

# Eliminar una donación
def eliminar_donacion(request, id):
    donacion = get_object_or_404(Donacion, pk=id)
    if request.method == 'POST':
        donacion.delete()
        return redirect('listar_donaciones')
    return render(request, 'donaciones/eliminar_donacion.html', {'donacion': donacion})
