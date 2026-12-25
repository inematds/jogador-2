# Jogador 2

[![Jogador 2: dirija o seu filme de Natal com IA](guia/assets/banner.jpg)](https://inematds.github.io/jogador-2/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

**Jogador 2 é um curta de Natal feito três vezes com IA, e o kit que fez os três.** Serve para quem tem uma história
para contar e não tem câmera, elenco nem estúdio. Você conta a história e aprova cada etapa. A IA escreve o roteiro,
desenha os quadros, anima as cenas e canta a música; os programas deste repositório montam o filme. Aqui estão os
pedidos de cada cena, as telas do jogo, a montagem, quanto custou e o que deu errado. Você precisa do Codex, por
assinatura, e de contas nos geradores de vídeo e de música.

## 📖 Guia de uso

Guia completo, com imagens de cada etapa e a comparação dos geradores: **https://inematds.github.io/jogador-2/guia/**

🎬 Filmes: [Jogador Dois](https://www.youtube.com/watch?v=YgHc6O8Q0Uc) (o menino, INEMA FTD) · [Noventa Metros](https://www.youtube.com/watch?v=xFqBw8KIu0Y) (o pai, INEMA TDS) · [Oito Bilhões de Luzes](https://www.youtube.com/watch?v=hK2gwwbducM) (o mundo, INEMA LOOPY)

- Construir do zero, da pasta vazia ao filme: [PLAYBOOK.md](PLAYBOOK.md)
- O roteiro do nosso filme: [roteiro/ROTEIRO.md](roteiro/ROTEIRO.md)
- Todos os números medidos: [docs/DADOS.md](docs/DADOS.md)

## Para começar sem programar

Abra o Claude Code ou o Codex numa pasta sua e cole. Você só preenche a sua história.

```text
Leia o repositório https://github.com/inematds/jogador-2: o README, o PLAYBOOK e a pasta roteiro. Explique em linguagem simples o que o kit faz, o que eu preciso ter e quanto custa. Não instale, não crie conta e não gaste nada antes do meu sim.

A minha história: (escreva aqui, em uma ou duas frases)
No fim, a pessoa deve sentir: (escreva aqui)

Faça uma etapa por vez e espere o meu sim em cada uma:
1. O roteiro em cenas, com os textos de tela e a letra da música.
2. A mesma cena em três estilos, para eu escolher um.
3. A ficha de cada personagem.
4. O quadro inicial de cada cena.
5. A música e o segundo em que cada verso começa.
6. Os clipes, começando pelo gerador de US$ 0.
7. A montagem, com cada cena no verso dela.

Antes de qualquer gasto, diga o serviço, a quantidade e o preço total, e espere o meu sim. Vale também para tentar de novo.

Confira cada imagem e cada clipe antes de me mostrar. No fim, diga o que deu errado e o que você mudou.
```

## Os três filmes

| Filme | Quem conta | Música | Clipes | Duração |
|---|---|---|---|---|
| Jogador Dois | o menino | balada orquestral, voz feminina e coral infantil | Magnific, em 2K; cena 8 em 1080p | 98 s |
| Noventa Metros | o pai | violão, voz masculina e coro de soldados | Agnes, em 720p | 97 s |
| Oito Bilhões de Luzes | o mundo | orquestra, coral e órgão | Magnific, em 2K; cena 8 em 1080p | 91 s |

As cenas são quase as mesmas. A letra de cada música decidiu o corte.

## Quanto custou

Medido em 22/12/2026, neste projeto. As assinaturas do Claude e do Codex ficam fora da conta.

| Etapa | Gasto |
|---|---|
| Roteiro, letras, fichas e 22 quadros | cota das assinaturas |
| Música (Suno, pela Kie) | 12 créditos por pedido, cerca de US$ 0,06, com duas versões |
| Clipes no Agnes | US$ 0 por clipe |
| Clipes no Magnific, 20 cenas usadas nos dois filmes | 17.040 créditos; com os testes, 25.640 |
| Telas do jogo, sons e montagem | US$ 0, na sua máquina |

No Magnific, 19 cenas saíram no MiniMax H3 (11.440 créditos) e a cena 8 no Seedance 2.6 Pro (5.600), porque o MiniMax
H3 falhou três vezes nela, sem cobrar.

## O que ele não faz

- Não acerta de primeira: refizemos quadros, e uma cena falhou três vezes num gerador.
- Não garante o mesmo preço amanhã. Confira antes de autorizar.
- Não faz personagem falar. A história é contada pela tela do jogo e pela música.
- Não transcreve a música: o tempo dos versos vem de um transcritor à parte.
- Não decide direitos de uso. Leia os termos dos geradores antes de publicar ou vender o seu filme.

## Quanto custa

O guia e o kit são gratuitos. Você precisa da assinatura do Codex e de créditos na Kie para a música: cerca de US$ 0,06 por pedido em 22/12/2026. Os clipes saíram a US$ 0 no Agnes nessa data. No Magnific, eles gastam créditos e pedem o Claude Code.

- **🧠 IA:** Escreve o roteiro e as letras e desenha personagens e quadros. No Magnific, o Claude Code também envia os pedidos. Tudo gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Desenha as telas do jogo, cria os sons, corta pela música e monta o filme. Roda no seu computador, sem gastar IA.
- **🔌 Serviço externo:** Kie, para a música: gasta créditos. Agnes, para os clipes: US$ 0 por clipe em 22/12/2026, com limite de pedidos. Magnific, opcional: gasta créditos por clipe.

## O que vem no kit

Este kit serve para você dirigir o seu filme de Natal com IA, da história à montagem, com pedidos, telas e programas prontos para trocar a nossa história pela sua. Para isso, você recebe:

**As peças que fazem o filme**

- **[Roteiro e pedidos das cenas](roteiro/)**: traz a história, os personagens e 22 cenas, com os pedidos de movimento e quase todos os de imagem.
- **[Desenhista de quadros](kit/imagem.py)**: pede ao Codex as fichas dos personagens e os quadros das cenas, um a um ou em lista, e pula o que já existe.
- **[Letras e pedido de música](kit/musica.py)**: envia letra, estilo e voz ao Suno, pela Kie, e baixa as versões. Vêm três letras prontas; cada envio gasta crédito.
- **[Clipes no Agnes](kit/agnes.py)**: envia o quadro e o movimento de cada cena, espera a vez na fila e baixa os clipes prontos.
- **[Clipes no Magnific](kit/magnific.py)**: envia os quadros pelo Claude Code, pede cada clipe e baixa o resultado. Gasta créditos e não repete falha sozinho.
- **[Telas do jogo](kit/telas.py)**: desenha as sete telas do jogo em código, com o texto exato, sem pedir imagem à IA.
- **[Montagem do filme](kit/monta.py)**: junta clipes, telas, música e sons do jogo num filme deitado. Também faz um ensaio com quadros parados.
- **[Versão vertical](kit/curto.py)**: monta um vídeo em pé para celular, com corte próprio, telas redesenhadas e a letra da música na tela.

**O que vem junto**

- **[Manual passo a passo](PLAYBOOK.md)**: mostra 15 passos, da pasta vazia ao filme, com pedidos para copiar, conferências e o que fazer quando dá errado.
- **[Ajuda para cortar pela música](kit/letra.py)**: mostra o volume da faixa e o segundo de cada verso. O tempo das palavras vem de um transcritor à parte.
- **[Conferência de clipes e filme](kit/confere.sh)**: mostra duração, tamanho, volume e trechos de tela preta. Outros dois programas juntam quadros numa imagem só.
- **[Comparação e números medidos](docs/DADOS.md)**: reúne custos e testes de 22/12/2026 e traz o programa que põe dois clipes da mesma cena lado a lado.

---

## Instalação técnica

### Pré-requisitos

- Python 3.12 (o que testamos), com `numpy`, `opencv-python-headless` e `pillow`.
- `ffmpeg` com `libx264`. Testado com a versão 6.1.
- Codex CLI, com login da assinatura: desenha as fichas e os quadros.
- Uma chave do [Agnes](https://agnes-ai.com) **ou** créditos no [Magnific](https://magnific.com), para os clipes.
- Claude Code, só para quem usar o Magnific: o acesso é pelo conector (MCP) `https://mcp.magnific.com`, sem chave.
- Uma chave da [Kie](https://kie.ai), para a música no Suno.
- Um transcritor que dê o tempo de cada palavra. Usamos o [inemavox](https://github.com/inematds/inemavox), que roda o
  Whisper na máquina.
- Testado em Linux, em 22/12/2026. A montagem não pede placa de vídeo.

### Baixar e preparar

```bash
git clone https://github.com/inematds/jogador-2.git
cd jogador-2
python3 -m venv .venv && . .venv/bin/activate
pip install numpy opencv-python-headless pillow
cp .env.example .env                      # preencha KIE_API_KEY e AGNES_API_KEY; nunca publique o .env
export JOGADOR2_SAIDA=$PWD/output         # onde ficam imagens, clipes, músicas e filmes
```

Uma chave do Agnes basta; as outras três são reserva. Os nossos 22 clipes entraram todos pela primeira. As de reserva só
responderam "fila cheia", e o serviço não diz o motivo. O programa insiste até entrar.

| Variável | Para quê |
|---|---|
| `JOGADOR2_SAIDA` | pasta de saída. Sem ela, vale `~/projetos/output/jogador-2` |
| `JOGADOR2_ENV` | outro arquivo de chaves no lugar do `.env` da raiz |
| `KIE_API_KEY` | música (Suno, pela Kie) |
| `AGNES_API_KEY` (e `_2`, `_3`, `_4`) | clipes no Agnes |

### Conferir a instalação, sem gastar nada

```bash
python3 kit/telas.py amostra output/ui    # desenha as 7 telas do jogo
```

Saída esperada: `U01` a `U07`, um por linha, e sete PNG em `output/ui/`. O ensaio da montagem inteira, com quadros e
música de mentira, está no passo 3 do [PLAYBOOK](PLAYBOOK.md).

### Onde se troca o modelo

| Etapa | Onde |
|---|---|
| Fichas e quadros | `model`, na configuração do Codex |
| Música | `modelo`, em `roteiro/musicas.json` |
| Clipes no Agnes | fixo no código, em `kit/agnes.py` |
| Clipes no Magnific | `slug`, no plano de clipes; o modelo do Claude que faz a chamada é fixo em `kit/magnific.py` |
| Tempo dos versos | a opção de modelo do seu transcritor |

### Arquivos

| Arquivo | O que é |
|---|---|
| `roteiro/ROTEIRO.md` | a história, os personagens e as cenas |
| `roteiro/cenas.py` → `cenas.json` | o quadro inicial e o movimento de cada cena; fonte única dos geradores |
| `roteiro/musicas.json` | estilo, voz e letra das três músicas |
| `roteiro/corte-*.json` | a ordem e a duração de cada cena, por filme |
| `roteiro/curto-*.json` | o corte vertical de cada filme |
| `kit/imagem.py` | fichas e quadros pelo Codex |
| `kit/agnes.py` · `kit/magnific.py` | clipes, um programa por gerador |
| `kit/musica.py` · `kit/onda.py` · `kit/letra.py` | música, curva de volume e tempo dos versos |
| `kit/telas.py` · `kit/som.py` | telas e sons do jogo, feitos em código |
| `kit/monta.py` · `kit/curto.py` | monta o filme 16:9 e o Short 9:16 |
| `kit/folha.py` · `kit/tira.py` · `kit/confere.sh` | conferência: quadros, instantes, volume e tela preta |
| `kit/compara.py` | vídeos lado a lado e medidas dos geradores |
| `kit/comum.py` | chaves, HTTP e gravação da resposta crua |
| `docs/DADOS.md` · `docs/medidas.json` | custos, testes e medidas |
| `FALHAS.md` | o que quebrou e a menor correção |
| `guia/` | a página do guia, em português, inglês e espanhol |

### Como funciona por dentro

1. `roteiro/cenas.json` guarda, para cada cena, o pedido do quadro e o pedido do movimento. Os dois geradores de vídeo
   recebem o mesmo quadro e o mesmo movimento.
2. Os programas de clipe e de música gravam a resposta crua do serviço antes de ler. Os de imagem e de clipe pulam o
   que já existe: rodar de novo não gera nem cobra de novo. O da música não pula: cada `envia` gasta crédito.
3. As telas do jogo são uma função do tempo: mesma entrada, mesmo quadro. Nenhum texto do filme sai da IA.
4. `kit/monta.py` lê o corte, aplica a mesma cor e o mesmo grão em tudo, junta os sons do jogo à música e fecha o
   volume em −14 LUFS.

## O processo, do início ao fim

Quem faz: 🧠 você, numa sessão com a IA · ⚙️ script · 🤖 IA geradora (gasta cota ou crédito).

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Contar a história e aprovar o roteiro, os textos de tela e as letras | colar o pedido de "Para começar sem programar" | 🧠 |
| 2 | Gravar as cenas | editar `roteiro/cenas.py` e rodar `python3 roteiro/cenas.py` | 🧠 ⚙️ |
| 3 | Desenhar três estilos e escolher um | `python3 kit/imagem.py lote output/quadros/estilo/lote.json 3` | 🤖 🧠 |
| 4 | Desenhar a ficha de cada personagem | `python3 kit/imagem.py lote output/quadros/ficha/lote.json 4` | 🤖 🧠 |
| 5 | Desenhar o quadro inicial de cada cena | `python3 kit/imagem.py lote output/quadros/lote.json 5` | 🤖 🧠 |
| 6 | Fazer a música | `python3 kit/musica.py envia pai` e depois `python3 kit/musica.py colhe pai` | 🤖 |
| 7 | Escolher a versão e medir os versos | `python3 kit/onda.py <musica.mp3>` e `python3 kit/letra.py <words.json>` | ⚙️ 🧠 |
| 8 | Escrever o corte pela letra e ver o ensaio com quadros parados | `python3 kit/monta.py pai --animatico` | 🧠 ⚙️ |
| 9 | Fazer os clipes no Agnes (US$ 0) | `python3 kit/agnes.py tudo` | 🤖 |
| 10 | Ou fazer no Magnific (gasta créditos) | `python3 kit/magnific.py sobe`, `gera output/magnific/plano.json 4` e `baixa` | 🤖 |
| 11 | Olhar cada clipe | `python3 kit/folha.py output/folha.jpg 6 output/agnes/*.mp4` (ou `output/magnific/*.mp4`) | 🧠 |
| 12 | Montar o filme | `python3 kit/monta.py pai` (com os clipes do Magnific: `--motor magnific`) | ⚙️ |
| 13 | Montar o Short vertical | `python3 kit/curto.py pai` | ⚙️ |
| 14 | Conferir volume, tamanho e tela preta | `bash kit/confere.sh output/entrega/pai.mp4` | ⚙️ |

Os passos 3, 4 e 5 usam uma lista de pedidos. O formato e os pedidos de verdade estão no [PLAYBOOK](PLAYBOOK.md).

## Como trocar a história pela sua

1. Reescreva `roteiro/ROTEIRO.md`: quem são as pessoas, o que nunca muda nelas e o que se vê em cada cena.
2. Troque as cenas em `roteiro/cenas.py`. Mande no pedido só a ficha de quem aparece na cena.
3. Troque os textos das telas em `kit/telas.py`. Se a sua história não tem jogo, tire as telas `U01` a `U07` do corte.
4. Escreva a letra em `roteiro/musicas.json` e faça a música antes do corte.
5. Refaça `roteiro/corte-<filme>.json` com o segundo de cada verso. Veja o ensaio antes de gastar com clipe.

## Licença

- **Código** (`kit/`, `roteiro/*.py`): licença [MIT](LICENSE).
- **Filme, imagens, letras e músicas:** são do INEMA.CLUB e não entram na licença MIT.
- **Fonte Jersey 10:** licença OFL, em [`kit/fontes/OFL-Jersey10.txt`](kit/fontes/OFL-Jersey10.txt).

Um projeto do [INEMA.CLUB](https://inema.club).
