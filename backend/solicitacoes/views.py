from django.http import JsonResponse
from .models import Solicitacao

def listar_solicitacoes(request):
    solicitacoes = Solicitacao.objects.all().values()
    return JsonResponse(list(solicitacoes), safe=False)

def consertar_bueiro(request):
    consertarbueiro = Solicitacao.objects.filter(servico = 'CONSERTAR_BUEIRO').values()
    return JsonResponse(list(consertarbueiro), safe=False)
