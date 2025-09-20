

from django.shortcuts import render, redirect
from .models import Usuario , Produto

def home(request):
    return render(request, 'usuarios/home.html')




from django.shortcuts import render, redirect
from .models import Usuario



def cadastro_view(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        confirmar_senha = request.POST.get('confirmar_senha')

        # Passo 1: Verificação de campos vazios
        if not nome or not email or not senha or not confirmar_senha:
            return render(request, 'usuarios/cadastro.html', {'error': 'Por favor, preencha todos os campos.'})

        # Passo 2: Verificação de senhas iguais
        if senha == confirmar_senha:
            novo_usuario = Usuario()
            novo_usuario.nome = nome
            novo_usuario.email = email
            novo_usuario.senha = senha
            novo_usuario.save()

            request.session["usuario_id"] = novo_usuario.id_usuario
            
            return redirect('pagina_inicial') 
        else:
            return render(request, 'usuarios/cadastro.html', {'error': 'As senhas não coincidem.'})

    return render(request, 'usuarios/cadastro.html')


def listagem_usuarios(request):
    usuarios = {
        'usuarios': Usuario.objects.all()
    }
    return render(request, 'usuarios/listagem_usuarios.html', usuarios)

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        senha = request.POST.get("senha")
    
        try:
            usuario = Usuario.objects.get(email=email , senha=senha)
            request.session["usuario_id"] = usuario.id_usuario
            return redirect("pagina_inicial")
        except Usuario.DoesNotExist:
            return render(request , "usuarios/login.html",{"error":"Email ou senha invalido"})
    return render(request,"usuarios/login.html")


def pagina_inicial(request):
    usuario_id = request.session.get("usuario_id")
    if not usuario_id:
        return redirect("login")
    
    usuario = Usuario.objects.get(id_usuario=usuario_id)

    if request.method == 'POST':
        nome_produto = request.POST.get('nome_produto')
        quantidade = request.POST.get('quantidade')

        if nome_produto and quantidade and quantidade.isdigit():
            Produto.objects.create(
                usuario=usuario,
                nome=nome_produto,
                quantidade=int(quantidade)
            )
        return redirect('pagina_inicial') 

    produtos = Produto.objects.filter(usuario=usuario)
    
    contexto = {
        'usuario': usuario,
        'produtos': produtos,
    }
    
    return render(request,"usuarios/pagina_inicial.html", contexto)

def logout_view(request):
    request.session.flush()
    return redirect("home")