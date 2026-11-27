from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Evento, Cadeira

def lista_eventos(request):
    eventos = Evento.objects.all().order_by('data', 'horario')
    return render(request, 'eventos.html', {'eventos': eventos})

def mapa_cadeiras(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    cadeiras = evento.cadeiras.all().order_by('id')
    minhas_cadeiras = []
    if request.user.is_authenticated:
        minhas_cadeiras = cadeiras.filter(usuario=request.user)
    return render(request, 'mapa_cadeiras.html', {
        'evento': evento,
        'cadeiras': cadeiras,
        'minhas_cadeiras': minhas_cadeiras
    })

@login_required(login_url='/login/')
def reservar_cadeira(request, cadeira_id):
    cadeira = get_object_or_404(Cadeira, id=cadeira_id)
    if not cadeira.reservada:
        cadeira.reservada = True
        cadeira.usuario = request.user
        cadeira.save()
        messages.success(request, f'Cadeira {cadeira.codigo} reservada com sucesso!')
    else:
        messages.danger(request, 'Essa cadeira já está ocupada.')
    return redirect('mapa_cadeiras', evento_id=cadeira.evento.id)

@login_required(login_url='/login/')
def cancelar_reserva(request, cadeira_id):
    cadeira = get_object_or_404(Cadeira, id=cadeira_id)
    if cadeira.usuario == request.user:
        cadeira.reservada = False
        cadeira.usuario = None
        cadeira.save()
        messages.warning(request, f'Reserva da cadeira {cadeira.codigo} cancelada.')
    return redirect('mapa_cadeiras', evento_id=cadeira.evento.id)

def cadastro_usuario(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        matricula = request.POST.get('matricula')
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        if User.objects.filter(username=matricula).exists():
            messages.danger(request, 'Esta matrícula do SUAP já está cadastrada.')
            return redirect('cadastro')

        user = User.objects.create_user(
            username=matricula,
            email=email,
            password=senha,
            first_name=nome
        )
        login(request, user)
        messages.success(request, 'Cadastro realizado com sucesso!')
        return redirect('lista_eventos')

    return render(request, 'cadastro.html')

def login_usuario(request):
    if request.method == 'POST':
        matricula = request.POST.get('matricula')
        senha = request.POST.get('senha')
        user = authenticate(request, username=matricula, password=senha)
        if user is not None:
            login(request, user)
            return redirect('lista_eventos')
        else:
            messages.danger(request, 'Matrícula ou senha inválidos.')
    return render(request, 'login.html')

def logout_usuario(request):
    logout(request)
    return redirect('login')