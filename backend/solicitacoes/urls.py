from django.urls import path
from .views import listar_solicitacoes, consertar_bueiro

urlpatterns = [
    path('solicitacoes/', listar_solicitacoes),
    path('solicitacoes/consertarbueiro', consertar_bueiro),
]