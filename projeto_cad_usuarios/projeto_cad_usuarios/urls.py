# Seu arquivo: projeto_cad_usuarios/urls.py

from django.urls import path
from app_cad_usuarios import views

urlpatterns = [
    # Rota para a página inicial (que agora é a página de boas-vindas)
    path('', views.home, name='home'),

    # Rota para a página de cadastro
    path('cadastro/', views.cadastro_view, name='cadastro'),

    # Rota para exibir a listagem de usuários após o cadastro
    path('usuarios/', views.listagem_usuarios, name='listagem_usuarios'),

    # Rotas de login e logout
    path('login/', views.login_view, name='login'),
    path('pagina_inicial/', views.pagina_inicial, name='pagina_inicial'),
    path('logout/', views.logout_view, name='logout'),
]