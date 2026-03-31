Este projeto consiste em uma API para gerenciamento de solicitações de serviços públicos urbanos. O sistema permite que cidadãos registrem pedidos e que administradores filtrem e acompanhem demandas específicas.

Funcionalidades

O sistema oferece suporte para os seguintes tipos de serviços:

-Troca de lâmpada
-Conserto de bueiro
-Asfaltar rua
-Capinar rua
-Retirar lixo

A API permite filtrar solicitações por tipo de serviço através de rotas específicas.

Exemplo de filtro disponível:
GET /api/solicitacoes/consertarbueiro

Essa rota retorna todas as solicitações relacionadas ao serviço de conserto de bueiro.