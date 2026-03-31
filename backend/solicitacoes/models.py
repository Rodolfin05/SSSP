from django.db import models

class Solicitacao(models.Model):
    SERVICO_CHOICES = [
        ('TROCAR_LAMPADA', 'Trocar Lâmpada'),
        ('CONSERTAR_BUEIRO', 'Consertar Bueiro'),
        ('RETIRAR_LIXO', 'Retirar Lixo'),
        ('ASFALTAR_RUA', 'Asfaltar Rua'),
        ('CAPINAR_RUA', 'Capinar Rua'),
    ]

    STATUS_CHOICES = [
        ('SOLICITADA', 'Solicitada'),
        ('EM_ATENDIMENTO', 'Em Atendimento'),
        ('CONCLUIDA', 'Concluída'),
        ('CANCELADA', 'Cancelada'),
    ]

    servico = models.CharField(max_length=40, choices=SERVICO_CHOICES)
    endereco = models.TextField(default='Rua, número, bairro, cidade, ponto de referência')
    status = models.CharField(max_length=40, choices=STATUS_CHOICES, default='SOLICITADA')
    data_solicitacao = models.DateTimeField(auto_now_add=True)
    previsao_conclusao = models.DateField()

    def __str__(self):
        return self.servico