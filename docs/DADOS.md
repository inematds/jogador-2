# DADOS: fatos medidos do projeto (fonte do guia, README, posts e vídeos)

## O filme
"JOGADOR 2", animação 3D sem falas, 16:9, 91 a 98 s. Um menino termina o jogo que fez para jogar com o pai, soldado no front, na noite em que a guerra
começa. O jogo tem uma regra: ninguém vence sozinho. Sem sinal, o celular do pai acha o jogador mais próximo: 90 metros, o soldado inimigo.
Fecho: "Neste Natal, seja o Jogador 2 de alguém." Três versões da mesma noite, cada uma cortada pela letra da sua música:

| Filme | Olhar | Música | Clipes | Canal |
|---|---|---|---|---|
| Jogador Dois | o menino | balada orquestral, voz feminina, coral infantil | Magnific (MiniMax H3, 2K; cena 8 no Seedance 2.6 Pro) | INEMA FTD |
| Noventa Metros | o pai | violão, voz masculina, coro de soldados | Agnes (agnes-video-2.5-flash, 720p) | INEMA TDS |
| Oito Bilhões de Luzes | o mundo | orquestra, coral, órgão | Magnific (MiniMax H3, 2K; cena 8 no Seedance 2.6 Pro) | INEMA LOOPY |

## Como foi feito (22/12/2026, começou 07:00)
1. Roteiro em cenas (roteiro/ROTEIRO.md): 22 cenas filmadas + 7 telas do jogo. 2. Três músicas no Suno (V6.1, pela Kie), letra nossa, 98 s pedidos.
3. Ficha dos personagens e 22 quadros iniciais no Codex (image_gen, assinatura), mediana de 75 s por imagem. 4. MESMO quadro + MESMO prompt nos dois motores.
5. Telas do jogo e textos em código (kit/telas.py), nunca pela IA. 6. Tempo de cada verso medido (Whisper) → corte por filme (roteiro/corte-*.json).
7. Montagem num comando (kit/monta.py): cor, grão, transições, som do jogo sintetizado, −14 LUFS.

## Custos medidos
- Suno/Kie: 12 créditos por pedido (2 versões) = 36 no total (1 crédito Kie = US$ 0,005 → US$ 0,06 por música).
- Agnes: US$ 0 por clipe (a API registra uso zero e não informa se a conta tem plano). Fila: os 22 clipes entraram todos pela chave principal; as três de reserva só responderam "fila cheia", e a API não diz o motivo. Depois de 16 clipes (~90 s) entra em cota: 1 pedido a cada 5 min. Tempo de geração 66 a 183 s por clipe (mediana 112 s nos 22 clipes, pelos horários da própria API).
- Magnific: filme inteiro (20 cenas) = **17.040 créditos**: 19 cenas no MiniMax H3 2K (110 créditos/s, 104 s = 11.440) + a cena 8 no Seedance 2.6 Pro (5.600), porque o H3 falhou 3 vezes nela, sem cobrar.
  Com os testes: **25.640 créditos**, conferido no saldo da conta.
- Kling: ficou de fora deste projeto.

## Teste do abraço (cena 19, mesmo quadro, mesmo prompt, Magnific)
| Modelo | Resolução | Créditos | O que saiu |
|---|---|---|---|
| MiniMax H3 | 2K, 6 s | 660 | o melhor: pulo, abraço, pai fecha os olhos, lágrima desce, rosto igual |
| Seedance 2.6 Pro | 1080p, 5 s | 5.600 | excelente: abraço, neve caindo do ombro, lágrima discreta |
| Seedance 2.6 Flash | 1080p, 5 s | 1.800 | bom, mas o menino some dentro da jaqueta |
| Veo 3.1 | 1080p, 6 s | 1.200 | mudou o rosto do pai e desfez o abraço no fim |
O mais caro (8,5×) não foi o melhor.

## O que deu errado (contar no guia)
- 1ª fonte das telas: o "2" parecia um "Z"; trocada (Jersey 10). - Estrela vermelha no uniforme lembrava símbolo político; virou retalho de lã com estrela branca.
- O menino apareceu no abrigo entre as outras crianças (referência puxou o rosto); quadro refeito. - Pai em pose de herói; refeito de costas, pequeno.
- `magnific.py` gravou o nome da cena por cima do id da geração (FALHAS.md). - Limite de ~17 vídeos simultâneos no Magnific; cota diária no Agnes.

## Medidas dos clipes (docs/medidas.json, kit/compara.py mede; mediana das cenas em comum, mesmo quadro e mesmo pedido)
- Resolução: Agnes 1280×720; Magnific 2560×1440 (H3) e 1920×1080 (Seedance). 24 qps nos dois.
- 20 cenas em comum. Nitidez (variância do Laplaciano, em 1280×720): Agnes 295; Magnific 570 (mediana das 20). Não vale para toda cena: na 8, feita no Seedance, a ordem se inverte (461 × 293). Movimento médio parecido (0,56 × 0,65 px por quadro). Os dois começam fiéis ao quadro desenhado (PSNR 29,8 × 31,9 dB).
- O que o olho vê: o Agnes acompanha a emoção tão bem quanto o Magnific (lágrima, sorriso, mão); perde em detalhe fino (poros, trama do tecido) e em planos muito abertos.
- Nos vídeos lado a lado, a cena 8 do Magnific é do Seedance 2.6 Pro; as outras, do MiniMax H3.
