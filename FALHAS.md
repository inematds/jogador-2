# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-22 | `kit/magnific.py` gravava o nome da cena ("S19") por cima do identificador da geração, e a consulta dizia "não encontrado" com 4 clipes pagos em andamento | chave própria `criacao`; os ids reais estavam na resposta crua gravada antes de ler | infra |
| 2026-12-22 | `kit/agnes.py` com uma chave só parava na primeira fila cheia (503): a troca de chave caía num nome vazio e o script encerrava | a lista guarda só as chaves preenchidas; testado sem rede com 1, 4 e 0 chaves | infra |
