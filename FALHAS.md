# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-22 | `kit/magnific.py` gravava o nome da cena ("S19") por cima do identificador da geração, e a consulta dizia "não encontrado" com 4 clipes pagos em andamento | chave própria `criacao`; os ids reais estavam na resposta crua gravada antes de ler | infra |
| 2026-12-22 | `kit/agnes.py` com uma chave só parava na primeira fila cheia (503): a troca de chave caía num nome vazio e o script encerrava | a lista guarda só as chaves preenchidas; testado sem rede com 1, 4 e 0 chaves | infra |
| 2026-12-22 | `kit/monta.py` trocava clipe ausente pelo quadro parado sem avisar e terminava com sucesso (achado do revisor; os 6 vídeos finais foram conferidos: todos com clipe de verdade) | a montagem para e lista os clipes que faltam; quadro parado só com `--animatico` | infra |
| 2026-12-22 | `kit/magnific.py gera` respondia "ja gerado" para cena que tinha falhado | avisa que falhou, com o motivo, e só pede de novo com `--de-novo`; `baixa` lista as que falharam | infra |
