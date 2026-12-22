# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-22 | `kit/magnific.py` gravava o nome da cena ("S19") por cima do identificador da geração, e a consulta dizia "não encontrado" com 4 clipes pagos em andamento | chave própria `criacao`; os ids reais estavam na resposta crua gravada antes de ler | infra |
