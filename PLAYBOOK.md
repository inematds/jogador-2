# PLAYBOOK: da pasta vazia ao seu filme pronto

Guia (o que é, com imagens): https://inematds.github.io/jogador-2/guia/ · Manual técnico: [README.md](README.md)

## 1. O que você vai construir

Um curta de animação de 90 a 100 segundos, em 16:9, com música cantada e sem falas. No fim há dois arquivos: o filme e
um Short vertical. Tudo roda no seu computador; só as imagens, os clipes e a música saem de serviços de IA.

```text
sua história ──> roteiro em cenas ──> três estilos ──> fichas ──> quadro inicial de cada cena
                      │                                                   │
                      ├──> letra ──> música ──> segundo de cada verso     ├──> clipe (Agnes ou Magnific)
                      └──> telas do jogo, em código                       │
                                     └───────────> corte pela letra <─────┘
                                                         │
                                       ensaio com quadros parados ──> filme 16:9 e Short 9:16
```

## 2. Antes de começar

| Precisa de | Para quê | Custo em 22/12/2026 |
|---|---|---|
| Codex CLI, com login da assinatura | fichas e quadros | cota da assinatura |
| Claude Code ou o próprio Codex | dirigir a construção | cota da assinatura |
| Chave do Agnes | clipes em 720p | US$ 0 por clipe. Uma chave basta |
| ou créditos no Magnific, com o Claude Code | clipes em até 2K | 110 créditos por segundo no MiniMax H3 |
| Chave da Kie | música no Suno | cerca de US$ 0,06 por pedido, com duas versões |
| Transcritor com tempo por palavra | segundo de cada verso | na sua máquina |
| Python 3.12 e ffmpeg 6.1 | telas, sons e montagem | US$ 0 |

Palavras que aparecem aqui: **terminal** é a janela onde se digitam os comandos; **CLI** é o programa que roda nela;
**chave** é a senha que liga um programa a um serviço; **MCP** é o conector que liga o Claude Code a um serviço;
**ensaio** (`--animatico`) é o filme com quadros parados; **LUFS** é a medida de volume.

Testado em Linux, em 22/12/2026. Os passos marcados com ✅ rodaram num clone limpo, com ambiente Python novo. Os outros
gastam cota ou crédito: rodaram na produção do filme, e não foram repetidos para este manual.

## 3. A árvore final

```text
jogador-2/
├── .env                      # as suas chaves (nunca publique)
├── roteiro/
│   ├── ROTEIRO.md            # história, personagens e cenas, em português
│   ├── cenas.py              # fonte das cenas: quadro inicial + movimento
│   ├── cenas.json            # gerado por cenas.py; os geradores leem daqui
│   ├── musicas.json          # estilo, voz e letra de cada música
│   ├── corte-<filme>.json    # ordem e duração das cenas no filme
│   └── curto-<filme>.json    # o mesmo, para o Short vertical
├── kit/                      # os programas (veja a tabela no README)
└── output/                   # tudo o que é gerado; fica fora do git
    ├── quadros/ficha/        # fichas dos personagens
    ├── quadros/S01.png …     # quadro inicial de cada cena
    ├── agnes/ · magnific/    # clipes de cada gerador
    ├── musica/<filme>/       # as versões da música e o tempo dos versos
    ├── montagem/             # ensaios com quadros parados
    └── entrega/              # filme e Short prontos
```

## 4. Passos

Quem faz: 🧠 você, com a IA · ⚙️ script · 🤖 IA geradora (gasta cota ou crédito).

### Passo 1. Baixar o kit e preparar o Python (⚙️) ✅

```bash
git clone https://github.com/inematds/jogador-2.git && cd jogador-2
python3 -m venv .venv && . .venv/bin/activate
pip install numpy opencv-python-headless pillow
export JOGADOR2_SAIDA=$PWD/output
```

Conferência: `python3 kit/telas.py amostra output/ui` → imprime `U01` a `U07` e grava sete PNG. Abra um deles: é a tela
do jogo, com o texto certo.

### Passo 2. Pôr as chaves (🧠)

```bash
cp .env.example .env     # preencha KIE_API_KEY e AGNES_API_KEY
```

Quem usa o Magnific não põe chave. Ligue o conector no Claude Code e entre na sua conta:

```bash
claude mcp add --transport http magnific https://mcp.magnific.com
claude                   # dentro dele, digite /mcp e faça o login do magnific
```

Conferência: `python3 kit/musica.py saldo` → o número de créditos da Kie. Para o Magnific, `python3 kit/magnific.py saldo`
→ o número de créditos de lá. Consultar o saldo não gasta crédito. O login do Magnific não foi repetido para este manual.

### Passo 3. Ensaiar a montagem sem gastar nada (⚙️) ✅

Antes de pagar qualquer coisa, prove que a sua máquina monta o filme. Este trecho cria 22 quadros lisos e um som contínuo
no lugar da música, numa pasta separada:

```bash
export JOGADOR2_SAIDA=$PWD/output/ensaio
python3 - <<'PY'
import json, os, subprocess
from pathlib import Path
from PIL import Image, ImageDraw
S = Path(os.environ["JOGADOR2_SAIDA"]); (S / "quadros").mkdir(parents=True, exist_ok=True)
for c in json.load(open("roteiro/cenas.json")):
    im = Image.new("RGB", (1920, 1080), (24, 32, 52))
    ImageDraw.Draw(im).text((880, 480), c["id"], fill=(250, 204, 21), font_size=96)
    im.save(S / "quadros" / f"{c['id']}.png")
m = S / "musica" / json.load(open("roteiro/corte-pai.json"))["musica"]; m.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "sine=frequency=220:duration=100", str(m)], check=True)
PY
python3 kit/monta.py pai --animatico --trecho 0 15
bash kit/confere.sh output/ensaio/montagem/pai-animatico.mp4
export JOGADOR2_SAIDA=$PWD/output
```

Conferência: `monta.py` termina em `97.4s rc 0` (o número é a duração do filme inteiro) e `confere.sh` mostra:

```text
pai-animatico.mp4 | 1920,1080,24/1 | 18s | I: -14.0 LUFS | Peak: -7.2 dBFS | 5 MB | preto: nenhum
```

Aqui, esses 19 segundos de filme levaram 1 min 47 s. O trecho passa de 15 s porque a cena que começou vai até o fim.

### Passo 4. Transformar a história em cenas (🧠)

Pedido para a IA que dirige:

```text
Leia roteiro/ROTEIRO.md e roteiro/cenas.py para entender o formato. Agora escreva o roteiro da MINHA história: (escreva aqui). No fim, a pessoa deve sentir: (escreva aqui).

Regras: 90 a 100 segundos, sem nenhuma fala. Uma tabela com quem são as pessoas e o que nunca muda em cada uma: rosto, cabelo, roupa e um detalhe. De 18 a 22 cenas, cada uma com uma ação só, de 2 a 6 segundos. Uma promessa aberta no começo e respondida na última cena. Escreva também os textos de tela e a letra da música.

Mostre o roteiro em português e espere o meu sim. Depois do sim, troque as cenas de roteiro/cenas.py. Para cada cena: quais fichas entram, o quadro inicial (o que se vê parado, em inglês) e o movimento (o que muda, em inglês). Só entra a ficha de quem aparece na cena. Cada figurante é descrito por extenso.
```

Uma cena de verdade, a 8, em `cenas.json`:

```json
{
 "id": "S08", "filme_s": 4.0, "gera_s": 6, "refs": ["pai", "campo"],
 "quadro": "STYLE: … Medium close-up of the father sitting on the ground of a snowy trench at night … a phone lights his tired face with soft golden light …",
 "movimento": "He looks at the phone and slowly recognises what he sees. His lips tremble into a smile, his eyes fill with tears, and he touches the small white star patch on his chest with his fingertips. Snow falls gently. Slow push-in. …"
}
```

Conferência: `python3 roteiro/cenas.py` → `22 cenas, 84.0 s` no nosso filme; no seu, o seu total. ✅

### Passo 5. Escolher o estilo (🤖 desenha, 🧠 escolhe)

Desenhe a mesma cena em três estilos. Só a primeira frase do pedido muda:

```text
A: STYLE: still from an original theatrical 3D animated feature film. Sophisticated stylization, slightly large eyes, believable proportions, real wool fibres, real skin translucency, fine dust in the air, physically based light.
B: STYLE: still from an original handcrafted stop-motion film. Puppet with wool-felt hair and hand-painted resin face, real knitted miniature sweater, tiny stitched jacket, miniature set built by hand, macro lens, visible craftsmanship.
C: STYLE: still from an original painterly 3D animated film. Three-dimensional volumes with visible hand-painted brush strokes on skin, cloth and light, graphic shapes, expressive edges, illustrated-book richness.
```

Este trecho grava a lista de pedidos. Troque o texto de `cena` e complete os três estilos: ✅

```bash
python3 - <<'PY'
import json, os
from pathlib import Path
E = Path(os.environ["JOGADOR2_SAIDA"]).resolve() / "quadros/estilo"; E.mkdir(parents=True, exist_ok=True)
cena = "A 9-year-old boy … sits on the floor of his small dark bedroom at night …"      # a cena inteira, em inglês
estilos = {"A": "STYLE: still from an original theatrical 3D animated feature film. …",
           "B": "STYLE: still from an original handcrafted stop-motion film. …",
           "C": "STYLE: still from an original painterly 3D animated film. …"}
L = [{"saida": f"{E}/{n}.png", "prompt": f"{e}\n\n{cena}", "refs": []} for n, e in estilos.items()]
(E / "lote.json").write_text(json.dumps(L, ensure_ascii=False, indent=1)); print(len(L), "estilos a desenhar")
PY
```

```bash
python3 kit/imagem.py lote output/quadros/estilo/lote.json 3
ESTILO=A        # a letra do estilo que você escolheu
mkdir -p output/quadros/ficha && cp output/quadros/estilo/$ESTILO.png output/quadros/ficha/menino-quarto.png
```

O estilo escolhido vira a referência de tudo o que vem depois. No nosso filme, ele também é o quadro da cena 2.

Conferência: uma linha por imagem, no formato `A.png ok 70s`. No nosso caso, foram cerca de 75 segundos por imagem.

### Passo 6. Fazer a ficha de cada personagem (🤖 desenha, 🧠 confere)

Uma ficha mostra a pessoa de frente, de costas e de perto. O pedido que fez a do menino:

```text
STYLE: exactly the same rendering style as the attached frame: original theatrical 3D animated feature film, sophisticated stylization, slightly large eyes, believable proportions, real cloth fibres, skin translucency.

CHARACTER SHEET of the boy from the attached frame, on a plain neutral mid-grey studio background with soft even light. Three views side by side, same scale: full body front standing, full body three-quarter back view, and a large close-up of the face looking at camera with a small hopeful smile. Same curly dark-brown hair, light-brown skin, big brown eyes, red wool sweater with one small white star, oversized olive-green military field jacket with rolled sleeves, dark trousers, grey wool socks.
```

O nome da ficha é o que aparece em `refs`, nas cenas. O cenário que se repete também ganha ficha; o nosso é `campo`. O
caminho da referência tem de ser completo, porque o Codex abre na pasta da imagem: ✅

```bash
python3 - <<'PY'
import json, os
from pathlib import Path
F = Path(os.environ["JOGADOR2_SAIDA"]).resolve() / "quadros/ficha"; F.mkdir(parents=True, exist_ok=True)
fichas = {"menino": "STYLE: … CHARACTER SHEET of the boy …", "pai": "STYLE: … CHARACTER SHEET of the boy's FATHER …",
          "outro": "STYLE: … CHARACTER SHEET of THE OTHER SOLDIER …", "campo": "STYLE: … WIDE ESTABLISHING LANDSCAPE …"}
L = [{"saida": f"{F}/{n}.png", "prompt": p, "refs": [f"{F}/menino-quarto.png"]} for n, p in fichas.items()]
(F / "lote.json").write_text(json.dumps(L, ensure_ascii=False, indent=1)); print(len(L), "fichas a desenhar")
PY
python3 kit/imagem.py lote output/quadros/ficha/lote.json 4
```

Conferência, com os olhos: mesmo rosto nas três vistas, roupa igual, nenhum símbolo que possa ser lido como outra coisa.
A nossa primeira estrela vermelha lembrava um símbolo político e foi trocada.

### Passo 7. Desenhar o quadro inicial de cada cena (🤖 desenha, 🧠 confere)

Primeiro, copie as cenas que usam uma imagem que já existe (`"quadro": null` em `cenas.json`):

```bash
cp output/quadros/ficha/campo.png output/quadros/S01.png
cp output/quadros/ficha/menino-quarto.png output/quadros/S02.png
```

A lista sai das cenas. Só entra a cena cujas referências já existem: ✅

```bash
python3 - <<'PY'
import json, os
from pathlib import Path
Q = Path(os.environ["JOGADOR2_SAIDA"]) / "quadros"; Q.mkdir(parents=True, exist_ok=True)
L = [{"saida": f"{Q}/{c['id']}.png", "prompt": c["quadro"], "refs": [f"{Q}/ficha/{r}.png" for r in c["refs"]]}
     for c in json.load(open("roteiro/cenas.json")) if c["quadro"]]
pronta = [x for x in L if all(Path(r).exists() for r in x["refs"])]
(Q / "lote.json").write_text(json.dumps(pronta, ensure_ascii=False, indent=1))
print(len(pronta), "quadros a desenhar,", len(L) - len(pronta), "esperando referência")
PY
```

```bash
python3 kit/imagem.py lote output/quadros/lote.json 5
```

Conferência: `19 quadros a desenhar, 1 esperando referência`, no nosso filme. Quem espera é a cena 7: a referência dela é
o quadro da cena 6, que dá o estilo sem levar o rosto do menino para o meio dos figurantes. Copie esse quadro e rode de
novo os dois blocos acima:

```bash
cp output/quadros/S06.png output/quadros/ficha/vovo.png
```

Agora sai `20 quadros a desenhar, 0 esperando referência`, e só a cena 7 é desenhada: o programa pula o que já existe.
Para refazer uma cena, apague o PNG dela e rode de novo.

Olhe quadro por quadro antes de seguir. Erro visto aqui custa uma imagem; visto depois, custa imagem, clipe e montagem.

### Passo 8. Fazer a música (🤖 canta, 🧠 escolhe)

Escreva título, voz, estilo e letra em `roteiro/musicas.json`. Cada `envia` gasta crédito, mesmo repetido, e devolve
duas versões:

```bash
python3 kit/musica.py envia pai
python3 kit/musica.py colhe pai
python3 kit/onda.py output/musica/pai/*.mp3
```

Conferência: `onda.py` desenha o volume de cada versão, uma letra a cada 2 segundos. As duas do nosso filme do pai:

```text
pai-1.mp3                 97.2s |++******=#*+#++-+***++++#######*+**-*++########- |  (1 letra = 2 s)
pai-2.mp3                 97.3s |+*+*#*=**+*++=#**++==+*#****###*++******#**###*+:|  (1 letra = 2 s)
```

Os arquivos chegam com um código no nome, como `pai-<código>-2.mp3`. Escolha a versão, dê a ela um nome curto e ponha
esse nome no campo `musica` do corte, por exemplo `pai/pai-2.mp3`.

### Passo 9. Medir o segundo de cada verso (⚙️)

Use um transcritor que grave `words.json`, uma lista de `{"word", "start", "end"}`. Usamos o
[inemavox](https://github.com/inematds/inemavox), que é outro projeto, com ambiente Python próprio (pasta `venv`, a partir do
`requirements.txt` dele). Peça à sua IA para instalar e testar: essa instalação não foi repetida para este manual, e qualquer
transcritor que dê o tempo por palavra serve. Com ele pronto, abra um segundo terminal na pasta do inemavox. Troque `/caminho` pela pasta onde o `jogador-2` está:

```bash
venv/bin/python transcrever_v1.py --in /caminho/jogador-2/output/musica/pai/pai-2.mp3 --outdir /caminho/jogador-2/output/musica/pai/versos --src pt --whisper-model large-v3 --words
```

De volta ao terminal do `jogador-2`:

```bash
python3 kit/letra.py output/musica/pai/versos/words.json
```

Conferência, com o começo do nosso filme do pai:

```text
 12.86 Tem neve no meu rosto
 15.66 E um medo que não passa
 18.96 Levo a estrela que você costurou
 22.70 Por dentro da coraça
 27.42 Aí o teu jogo acendeu
```

O transcritor troca uma palavra ou outra na voz cantada. O que importa aqui é o segundo.

### Passo 10. Cortar pela letra e ver o ensaio (🧠 decide, ⚙️ monta)

O corte é uma lista em `roteiro/corte-<filme>.json`. `S` é cena, `U` é tela do jogo:

```json
{"musica": "pai/pai-2.mp3", "filme": "pai", "motor": "agnes", "itens": [
  {"id": "S01", "dur": 4.2, "de": 0.1},
  {"id": "S21", "dur": 6.1, "de": 0.1, "vel": 1.1},
  {"id": "S13", "dur": 4.5, "clarao": 0.4, "vel": 1.1, "de": 0.1}]}
```

| Campo | O que faz |
|---|---|
| `dur` | quantos segundos a cena fica no filme |
| `de` | em que segundo do clipe ela começa |
| `vel` | velocidade; 1.1 é 10% mais rápido |
| `funde`, `clarao` | troca suave para a cena; clarão no fim dela |

Pedido para a IA que dirige:

```text
Leia o tempo dos versos e o roteiro/corte-pai.json, para entender o formato. Escreva o corte do meu filme: cada cena entra junto com o verso que fala dela. A soma das durações é igual à duração da música. Rode o ensaio com quadros parados, tire um quadro de cada troca com kit/tira.py e me diga em que segundo a imagem e a letra não combinam.
```

```bash
python3 kit/monta.py pai --animatico
```

Conferência: `output/montagem/pai-animatico.mp4 97.4s rc 0`. Assista com som. É a última hora barata de mudar o filme.

### Passo 11. Fazer os clipes no Agnes (🤖)

```bash
python3 kit/agnes.py tudo S08      # uma cena, para testar
python3 kit/agnes.py tudo          # todas; o que já existe é pulado
```

Conferência: `S08 enviado 6s AGNES_API_KEY tentativa 1` e, depois, `S08 baixado em 2.1 min` (os números variam). Cada
clipe levou de 66 a 183 segundos depois de aceito. A conta aceitou 16 clipes seguidos e passou a um pedido a cada 5
minutos; o programa espera sozinho.

### Passo 12. Ou fazer os clipes no Magnific (🤖, gasta créditos)

O plano diz o modelo, a resolução e os segundos de cada cena. O mínimo do MiniMax H3 é 5 segundos: ✅

```bash
python3 - <<'PY'
import json, os
from pathlib import Path
P = Path(os.environ["JOGADOR2_SAIDA"]) / "magnific"; P.mkdir(parents=True, exist_ok=True)
L = [{"id": c["id"], "nome": c["id"], "slug": "minimax-video-3_0", "res": "2K", "seg": max(5, c["gera_s"])} for c in json.load(open("roteiro/cenas.json"))]
(P / "plano.json").write_text(json.dumps(L, indent=1)); s = sum(x["seg"] for x in L); print(len(L), "clipes,", s, "segundos,", s * 110, "créditos a 110 por segundo")
PY
```

Conferência: `22 clipes, 121 segundos, 13310 créditos a 110 por segundo`. Tire do plano as cenas que o seu corte não usa.
Confira o preço do dia na sua conta e só então rode:

```bash
python3 kit/magnific.py sobe                               # manda os quadros
python3 kit/magnific.py gera output/magnific/plano.json 4  # GASTA CRÉDITOS, uma geração por cena
python3 kit/magnific.py baixa                              # espera e baixa
```

Se uma cena falhar, o programa diz o motivo e não pede de novo sozinho. O comando abaixo reenvia as que falharam **e também
as do plano que ainda não foram pedidas**. Ele gasta créditos: deixe no plano só as cenas que você quer pagar.

```bash
python3 kit/magnific.py gera output/magnific/plano.json --de-novo
```

Teste antes a cena mais difícil, em mais de um modelo. No nosso abraço, o modelo mais barato (660 créditos) saiu melhor
que o mais caro (5.600).

### Passo 13. Olhar os clipes (🧠)

```bash
python3 kit/folha.py output/folha.jpg 6 output/agnes/*.mp4        # ou output/magnific/*.mp4
```

Conferência: uma linha por clipe, com seis quadros. Procure rosto que muda, dedo a mais, roupa que troca de tecido e
objeto que aparece do nada. ✅ (o programa; com o vídeo do ensaio)

### Passo 14. Montar o filme e o Short (⚙️)

```bash
python3 kit/monta.py pai
python3 kit/curto.py pai
bash kit/confere.sh output/entrega/pai.mp4 output/entrega/short-pai.mp4
```

O campo `motor` diz de que pasta vêm os clipes: `agnes` ou `magnific`. No filme, troque sem editar com
`python3 kit/monta.py pai --motor magnific`. No Short, troque o campo `motor` em `roteiro/curto-pai.json`.

Se faltar um clipe, `monta.py` para e diz qual, como em `faltam clipes em …: S09`. Gere o clipe, ou use `--animatico` para
ver o filme com os quadros parados.

O Short tem corte próprio, em `roteiro/curto-<filme>.json`: `mus_de` é o segundo em que a música começa, `letra` são os
versos na tela, `foco` é o ponto da cena que fica no centro e `txt` são os textos por cima. Pedido para a IA que dirige:

```text
Leia roteiro/curto-pai.json, roteiro/corte-pai.json e o tempo dos versos. Escreva o Short vertical da minha história, com 45 a 55 segundos. Diga qual trecho da música entra e por quê. Para cada cena: duração, ponto da imagem que fica no centro e o texto por cima, se houver. Os versos aparecem na tela no segundo em que são cantados. Tire todos os textos do filme original. Se a minha história não tem o jogo, não use a cena S16 nem as telas U: o programa escreve nelas os textos do jogo.
```

Conferência: `rc 0`, volume perto de −14 LUFS, 1920×1080 no filme e 1080×1920 no Short.

### Passo 15. Comparar geradores (⚙️, opcional)

Com os clipes dos dois geradores prontos, `python3 kit/compara.py lado S04` põe a mesma cena lado a lado, e
`python3 kit/compara.py mede` mede nitidez, movimento e fidelidade ao quadro. Os nossos resultados estão em
[docs/DADOS.md](docs/DADOS.md).

## 5. Agendamento e monitoramento

Não há serviço nem agendamento: cada passo roda quando você manda. O que demora são as filas dos geradores. Para largar
o Agnes rodando e guardar o que ele diz:

```bash
nohup python3 kit/agnes.py tudo > output/agnes.log 2>&1 &
tail -f output/agnes.log
```

Para parar, `Ctrl+C` no `tail` e `kill` no número que o `nohup` mostrou. Rodar de novo continua do ponto em que parou: o
que foi pedido fica em `output/agnes/<cena>.task`.

## 6. Quando der errado

| O que acontece | Por quê | O que fazer |
|---|---|---|
| O mesmo rosto aparece nos figurantes | a ficha do personagem foi junto no pedido | mande só a ficha de quem está na cena; descreva cada figurante |
| Pose de cartaz numa cena íntima | o pedido fala da ação e esquece o sentimento | escreva o que a pessoa sente e de onde a câmera olha |
| Texto errado dentro da imagem | IA de imagem erra letra | proíba texto no pedido e escreva por `kit/telas.py` |
| Um número da tela parece outra letra | a fonte engana | olhe no tamanho do filme; troque a fonte em `kit/telas.py` |
| "não encontrado" num clipe pago | o número do pedido se perdeu | a resposta crua está em `output/magnific/cru/`, com o número de cada geração |
| "fila cheia" no Agnes | limite do serviço, que não diz o motivo | deixe rodando; o programa espera e tenta de novo |
| `falta a chave …` | `.env` vazio ou fora da raiz | preencha o `.env` ou aponte outro com `JOGADOR2_ENV` |
| Uma cena falha sempre no mesmo modelo | não descobrimos a causa; foi a nossa cena 8 | troque o `slug` dela no plano e rode `gera` com `--de-novo` |
| `faltam clipes em …` na montagem | o corte usa uma cena que ainda não tem clipe | gere o clipe, ou use `--animatico` |
| `clipe sem quadro` na montagem | `de` passa do fim do clipe | diminua `de` no corte |

O registro de falhas do projeto está em [FALHAS.md](FALHAS.md).

## 7. Próximos passos

- **Outra história:** refaça do passo 4 em diante. As telas do jogo são opcionais: sem elas, tire os itens `U` do corte.
  Troque também os textos que a função `sobre`, em `kit/telas.py`, escreve por cima das cenas `S01`, `S15`, `S16` e `S17`.
- **Outra língua:** troque a letra em `musicas.json` e os textos em `kit/telas.py`. As imagens não têm texto e servem.
- **Outro gerador de vídeo:** crie `kit/<gerador>.py` que leia `cenas.json` e grave `output/<gerador>/<cena>.mp4`. A
  montagem aceita com `--motor <gerador>`.
