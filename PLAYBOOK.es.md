# PLAYBOOK: de una carpeta vacía a tu película lista

Guía (qué es, con imágenes): https://inematds.github.io/jogador-2/guia/es/ · Manual técnico: [README.es.md](README.es.md)

## 1. Qué vas a crear

Un corto animado de 90 a 100 segundos, en 16:9, con una canción y sin diálogos. Al final tendrás dos archivos: la película y
un Short vertical. Todo se ejecuta en tu computadora. Solo las imágenes, los clips y la canción se generan con servicios de IA.

```text
tu historia ──> guion por escenas ──> tres estilos ──> fichas ──> cuadro inicial de cada escena
                      │                                                │
                      ├──> letra ──> canción ──> segundo de cada verso  ├──> clip (Agnes o Magnific)
                      └──> pantallas del juego, en código              │
                                     └───────────> corte según la letra <┘
                                                         │
                                       ensayo con cuadros fijos ──> película 16:9 y Short 9:16
```

## 2. Antes de empezar

| Qué necesitas | Para qué | Costo al 22/12/2026 |
|---|---|---|
| Codex CLI, con la sesión iniciada en tu cuenta de suscripción | fichas de personaje y cuadros | cuota de la suscripción |
| Claude Code o el propio Codex | dirigir la producción | cuota de la suscripción |
| Clave de Agnes | clips en 720p | US$ 0 por clip. Basta con una clave |
| o créditos en Magnific, con Claude Code | clips de hasta 2K | 110 créditos por segundo en MiniMax H3 |
| Clave de Kie | música en Suno | unos US$ 0,06 por instrucción, con dos versiones |
| Transcriptor con marcas de tiempo por palabra | ubicar cada verso en el segundo correspondiente | en tu equipo |
| Python 3.12 y ffmpeg 6.1 | pantallas, sonidos y montaje | US$ 0 |

Términos que aparecen aquí: **terminal** es la ventana donde escribes los comandos; **CLI** es el programa que se ejecuta en esa ventana;
**clave** es la contraseña que conecta un programa con un servicio; **MCP** es el conector que vincula Claude Code con un servicio;
**ensayo** (`--animatico`) es la película con cuadros fijos; **LUFS** es la medida del volumen.

Probado en Linux el 22/12/2026. Los pasos marcados con ✅ se ejecutaron en un clon limpio, con un entorno de Python nuevo. Los demás
consumen cuota o créditos: se ejecutaron durante la producción de la película y no se repitieron para este manual.

## 3. El árbol final

```text
jogador-2/
├── .env                      # tus claves (nunca las publiques)
├── roteiro/
│   ├── ROTEIRO.md            # historia, personajes y escenas, en portugués
│   ├── cenas.py              # fuente de las escenas: cuadro inicial + movimiento
│   ├── cenas.json            # lo genera cenas.py; los generadores lo leen
│   ├── musicas.json          # estilo, voz y letra de cada canción
│   ├── corte-<filme>.json    # orden y duración de las escenas en la película
│   └── curto-<filme>.json    # lo mismo, para el Short vertical
├── kit/                      # los programas (consulta la tabla en el README)
└── output/                   # todo lo que se genera queda fuera de git
    ├── quadros/ficha/        # fichas de personaje
    ├── quadros/S01.png …     # cuadro inicial de cada escena
    ├── agnes/ · magnific/    # clips de cada generador
    ├── musica/<filme>/       # versiones de la canción y tiempos de los versos
    ├── montagem/             # ensayos con cuadros fijos
    └── entrega/              # película y Short listos
```

## 4. Pasos

Quién lo hace: 🧠 tú, con la IA · ⚙️ script · 🤖 IA generadora (consume cuota o crédito).

### Paso 1. Descarga el kit y prepara Python (⚙️) ✅

```bash
git clone https://github.com/inematds/jogador-2.git && cd jogador-2
python3 -m venv .venv && . .venv/bin/activate
pip install numpy opencv-python-headless pillow
export JOGADOR2_SAIDA=$PWD/output
```

Para comprobarlo, ejecuta `python3 kit/telas.py amostra output/ui` → imprime de `U01` a `U07` y guarda siete archivos PNG. Abre uno de ellos y verifica que la pantalla
del juego muestre el texto correcto.

### Paso 2. Agrega las claves (🧠)

```bash
cp .env.example .env     # completa KIE_API_KEY y AGNES_API_KEY
```

Si usas Magnific, no necesitas una clave. Activa el conector en Claude Code e inicia sesión en tu cuenta:

```bash
claude mcp add --transport http magnific https://mcp.magnific.com
claude                   # una vez dentro, escribe /mcp e inicia sesión en Magnific
```

Para verificar: `python3 kit/musica.py saldo` → la cantidad de créditos de Kie. Para Magnific, `python3 kit/magnific.py saldo`
→ la cantidad de créditos de Magnific. Consultar el saldo no consume créditos. No se volvió a iniciar sesión en Magnific para este manual.

### Paso 3. Ensaya el montaje sin gastar nada (⚙️) ✅

Antes de pagar, comprueba que tu computadora puede montar la película. Este fragmento crea 22 cuadros de color uniforme y un sonido continuo
en lugar de la música, en una carpeta separada:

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

Para verificarlo, fíjate en que `monta.py` termina con `97.4s rc 0` (el número indica la duración de toda la película) y `confere.sh` muestra:

```text
pai-animatico.mp4 | 1920,1080,24/1 | 18s | I: -14.0 LUFS | Peak: -7.2 dBFS | 5 MB | preto: nenhum
```

Aquí, montar esos 19 segundos de película tomó 1 min 47 s. El fragmento supera los 15 s porque la escena que ya empezó se reproduce hasta el final.

### Paso 4. Convertir la historia en escenas (🧠)

Instrucción para la IA que dirige:

```text
Lee roteiro/ROTEIRO.md y roteiro/cenas.py para entender el formato. Ahora escribe el guion de MI historia: (escribe aquí). Al final, la persona debe sentir: (escribe aquí).

Reglas: de 90 a 100 segundos, sin diálogo. Una tabla con quién es cada personaje y qué rasgos conserva siempre: rostro, cabello, ropa y un detalle. De 18 a 22 escenas, con una sola acción por escena, de 2 a 6 segundos. Plantea una promesa al inicio y cúmplela en la última escena. Escribe también los textos en pantalla y la letra de la canción.

Muéstrame el guion en portugués y espera mi aprobación. Cuando te dé el visto bueno, reemplaza las escenas de roteiro/cenas.py. Para cada escena: qué fichas de personaje se usan, el cuadro inicial (lo que se ve sin movimiento, en inglés) y el movimiento (lo que cambia, en inglés). Incluye solo las fichas de los personajes que aparecen en la escena. Describe en detalle a cada extra.
```

Una escena real, la 8, en `cenas.json`:

```json
{
 "id": "S08", "filme_s": 4.0, "gera_s": 6, "refs": ["pai", "campo"],
 "quadro": "STYLE: … Medium close-up of the father sitting on the ground of a snowy trench at night … a phone lights his tired face with soft golden light …",
 "movimento": "He looks at the phone and slowly recognises what he sees. His lips tremble into a smile, his eyes fill with tears, and he touches the small white star patch on his chest with his fingertips. Snow falls gently. Slow push-in. …"
}
```

Comprobación: `python3 roteiro/cenas.py` → `22 cenas, 84.0 s` para nuestra película. Para la tuya, verás tu propio total. ✅

### Paso 5. Elegir el estilo (🤖 dibuja, 🧠 elige)

Dibuja la misma escena en tres estilos. Solo cambia la primera frase de la instrucción:

```text
A: STYLE: still from an original theatrical 3D animated feature film. Sophisticated stylization, slightly large eyes, believable proportions, real wool fibres, real skin translucency, fine dust in the air, physically based light.
B: STYLE: still from an original handcrafted stop-motion film. Puppet with wool-felt hair and hand-painted resin face, real knitted miniature sweater, tiny stitched jacket, miniature set built by hand, macro lens, visible craftsmanship.
C: STYLE: still from an original painterly 3D animated film. Three-dimensional volumes with visible hand-painted brush strokes on skin, cloth and light, graphic shapes, expressive edges, illustrated-book richness.
```

Este fragmento guarda la lista de instrucciones. Cambia el texto de `cena` y completa los tres estilos: ✅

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
ESTILO=A        # la letra del estilo que elegiste
mkdir -p output/quadros/ficha && cp output/quadros/estilo/$ESTILO.png output/quadros/ficha/menino-quarto.png
```

El estilo elegido sirve de referencia para todo lo que sigue. En nuestra película, también es el cuadro de la escena 2.

Verifica que aparezca una línea por imagen con el formato `A.png ok 70s`. En nuestro caso, cada imagen tardó unos 75 segundos.

### Paso 6. Hacer la ficha de cada personaje (🤖 dibuja, 🧠 revisa)

Una ficha muestra a la persona de frente, de espaldas y de cerca. Esta es la instrucción que generó la ficha del niño:

```text
STYLE: exactly the same rendering style as the attached frame: original theatrical 3D animated feature film, sophisticated stylization, slightly large eyes, believable proportions, real cloth fibres, skin translucency.

CHARACTER SHEET of the boy from the attached frame, on a plain neutral mid-grey studio background with soft even light. Three views side by side, same scale: full body front standing, full body three-quarter back view, and a large close-up of the face looking at camera with a small hopeful smile. Same curly dark-brown hair, light-brown skin, big brown eyes, red wool sweater with one small white star, oversized olive-green military field jacket with rolled sleeves, dark trousers, grey wool socks.
```

En cada escena, `refs` indica el nombre de la ficha. El escenario que se repite también tiene su propia ficha. El nuestro es `campo`. Usa la ruta completa de la referencia, porque Codex se abre en la carpeta de la imagen: ✅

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

Revisa a simple vista que la cara y la ropa sean las mismas en las tres vistas y que ningún símbolo pueda interpretarse de otra manera.
Cambiamos nuestra primera estrella roja porque recordaba a un símbolo político.

### Paso 7. Dibujar el cuadro inicial de cada escena (🤖 dibuja, 🧠 revisa)

Primero, copia las escenas que usan una imagen que ya existe (`"quadro": null` en `cenas.json`):

```bash
cp output/quadros/ficha/campo.png output/quadros/S01.png
cp output/quadros/ficha/menino-quarto.png output/quadros/S02.png
```

La lista se genera a partir de las escenas. Solo se incluyen las que ya tienen todas sus referencias: ✅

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

En nuestra película, el resultado es `19 quadros a desenhar, 1 esperando referência`. La escena 7 queda en espera porque su referencia es
el cuadro de la escena 6, que aporta el estilo sin que aparezca la cara del niño entre los extras. Copia ese cuadro y vuelve a
ejecutar los dos bloques de arriba:

```bash
cp output/quadros/S06.png output/quadros/ficha/vovo.png
```

Ahora aparece `20 quadros a desenhar, 0 esperando referência` y solo se dibuja la escena 7. El programa omite los cuadros que ya existen.
Para rehacer una escena, borra su PNG y vuelve a ejecutar el programa.

Revisa cuadro por cuadro antes de seguir. Si detectas un error aquí, te cuesta una imagen. Si lo detectas después, te cuesta la imagen, el clip y el montaje.

### Paso 8. Hacer la música (🤖 canta, 🧠 elige)

Escribe el título, la voz, el estilo y la letra en `roteiro/musicas.json`. Cada `envia` consume crédito, aunque lo repitas, y devuelve
dos versiones:

```bash
python3 kit/musica.py envia pai
python3 kit/musica.py colhe pai
python3 kit/onda.py output/musica/pai/*.mp3
```

Para revisar, `onda.py` dibuja el volumen de cada versión con un carácter por cada 2 segundos. Estas son las dos versiones de nuestra película sobre el papá:

```text
pai-1.mp3                 97.2s |++******=#*+#++-+***++++#######*+**-*++########- |  (1 letra = 2 s)
pai-2.mp3                 97.3s |+*+*#*=**+*++=#**++==+*#****###*++******#**###*+:|  (1 letra = 2 s)
```

Los archivos llegan con un código en el nombre, como `pai-<código>-2.mp3`. Elige la versión, ponle un nombre corto y escribe
ese nombre en el campo `musica` del corte, por ejemplo `pai/pai-2.mp3`.

### Paso 9. Medir el segundo de cada verso (⚙️)

Usa un transcriptor que guarde `words.json`, una lista de `{"word", "start", "end"}`. Usamos
[inemavox](https://github.com/inematds/inemavox), que es otro proyecto con su propio entorno de Python (carpeta `venv`, creada a partir de su
`requirements.txt`). Pídele a tu IA que lo instale y lo pruebe: la instalación no se repitió para este manual y sirve cualquier
transcriptor que indique el tiempo de cada palabra. Una vez que esté listo, abre otra terminal en la carpeta de inemavox. Reemplaza `/caminho` por la carpeta donde está `jogador-2`:

```bash
venv/bin/python transcrever_v1.py --in /caminho/jogador-2/output/musica/pai/pai-2.mp3 --outdir /caminho/jogador-2/output/musica/pai/versos --src pt --whisper-model large-v3 --words
```

De vuelta en la terminal de `jogador-2`:

```bash
python3 kit/letra.py output/musica/pai/versos/words.json
```

Así puedes comprobarlo con el inicio de nuestra película sobre el papá:

```text
 12.86 Tem neve no meu rosto
 15.66 E um medo que não passa
 18.96 Levo a estrela que você costurou
 22.70 Por dentro da coraça
 27.42 Aí o teu jogo acendeu
```

Al transcribir el canto, el transcriptor cambia alguna que otra palabra. Aquí lo que importa es el segundo.

### Paso 10. Editar siguiendo la letra y ver el ensayo (🧠 decide, ⚙️ monta)

El corte es una lista en `roteiro/corte-<filme>.json`. `S` indica una escena y `U` indica una pantalla del juego.

```json
{"musica": "pai/pai-2.mp3", "filme": "pai", "motor": "agnes", "itens": [
  {"id": "S01", "dur": 4.2, "de": 0.1},
  {"id": "S21", "dur": 6.1, "de": 0.1, "vel": 1.1},
  {"id": "S13", "dur": 4.5, "clarao": 0.4, "vel": 1.1, "de": 0.1}]}
```

| Campo | Qué hace |
|---|---|
| `dur` | cuántos segundos dura la escena en la película |
| `de` | en qué segundo del clip empieza la escena |
| `vel` | velocidad. Con 1,1, la escena va un 10 % más rápido |
| `funde`, `clarao` | transición suave al entrar a la escena y destello al final |

Instrucción para la IA que dirige

```text
Revisa los tiempos de los versos y lee roteiro/corte-pai.json para entender el formato. Escribe el corte de mi película de modo que cada escena entre con el verso que habla de ella. La suma de las duraciones debe ser igual a la duración de la canción. Ejecuta el ensayo con cuadros fijos, extrae un cuadro de cada cambio con kit/tira.py y dime en qué segundo la imagen y la letra no encajan.
```

```bash
python3 kit/monta.py pai --animatico
```

Comprueba el resultado `output/montagem/pai-animatico.mp4 97.4s rc 0`. Míralo con sonido. Es tu última oportunidad de cambiar la película sin gastar mucho.

### Paso 11. Crear los clips en Agnes (🤖)

```bash
python3 kit/agnes.py tudo S08      # una escena, para probar
python3 kit/agnes.py tudo          # todas; omite las que ya existen
```

Verifica que aparezca `S08 enviado 6s AGNES_API_KEY tentativa 1` y, después, `S08 baixado em 2.1 min` (los números varían). Cada
clip tardó entre 66 y 183 segundos desde que se aceptó. La cuenta aceptó 16 clips seguidos y luego pasó a una instrucción cada 5
minutos. El programa espera automáticamente.

### Paso 12. O haz los clips en Magnific (🤖, gasta créditos)

El plan indica el modelo, la resolución y la duración de cada escena en segundos. El mínimo de MiniMax H3 es de 5 segundos: ✅

```bash
python3 - <<'PY'
import json, os
from pathlib import Path
P = Path(os.environ["JOGADOR2_SAIDA"]) / "magnific"; P.mkdir(parents=True, exist_ok=True)
L = [{"id": c["id"], "nome": c["id"], "slug": "minimax-video-3_0", "res": "2K", "seg": max(5, c["gera_s"])} for c in json.load(open("roteiro/cenas.json"))]
(P / "plano.json").write_text(json.dumps(L, indent=1)); s = sum(x["seg"] for x in L); print(len(L), "clipes,", s, "segundos,", s * 110, "créditos a 110 por segundo")
PY
```

Resultado esperado: `22 clipes, 121 segundos, 13310 créditos a 110 por segundo`. Quita del plan las escenas que no uses en tu corte.
Revisa el precio del día en tu cuenta antes de ejecutar estos comandos:

```bash
python3 kit/magnific.py sobe                               # sube los cuadros
python3 kit/magnific.py gera output/magnific/plano.json 4  # GASTA CRÉDITOS, una generación por escena
python3 kit/magnific.py baixa                              # espera y descarga
```

Si una escena falla, el programa te dice por qué y no vuelve a solicitarla automáticamente. El siguiente comando vuelve a solicitar las que fallaron **y también
solicita las del plan que aún no se han pedido**. El comando gasta créditos. Deja en el plan solo las escenas por las que quieras pagar.

```bash
python3 kit/magnific.py gera output/magnific/plano.json --de-novo
```

Prueba primero la escena más difícil con más de un modelo. En nuestra escena del abrazo, el modelo más barato (660 créditos) dio un mejor resultado
que el más caro (5.600).

### Paso 13. Revisar los clips (🧠)

```bash
python3 kit/folha.py output/folha.jpg 6 output/agnes/*.mp4        # o output/magnific/*.mp4
```

Revisión: una fila por clip, con seis cuadros. Busca caras que cambian, dedos de más, ropa que cambia de tela y
objetos que aparecen de la nada. ✅ (el programa; con el video del ensayo)

### Paso 14. Montar la película y el Short (⚙️)

```bash
python3 kit/monta.py pai
python3 kit/curto.py pai
bash kit/confere.sh output/entrega/pai.mp4 output/entrega/short-pai.mp4
```

El campo `motor` indica de qué carpeta salen los clips: `agnes` o `magnific`. Para la película, cámbialo sin editar el archivo con
`python3 kit/monta.py pai --motor magnific`. Para el Short, cambia el campo `motor` en `roteiro/curto-pai.json`.

Si falta un clip, `monta.py` se detiene e indica cuál, como en `faltam clipes em …: S09`. Genera el clip o usa `--animatico` para
ver la película con los cuadros estáticos.

El Short tiene su propio corte en `roteiro/curto-<filme>.json`: `mus_de` indica el segundo en que empieza la música, `letra` contiene los
versos en pantalla, `foco` indica el punto de la escena que queda en el centro y `txt` contiene los textos superpuestos. Instrucción para la IA que dirige:

```text
Lee roteiro/curto-pai.json, roteiro/corte-pai.json y los tiempos de los versos. Escribe el Short vertical de mi historia, de 45 a 55 segundos. Di qué fragmento de la canción usarías y por qué. Para cada escena, indica la duración, el punto de la imagen que queda en el centro y el texto superpuesto, si lo hay. Los versos aparecen en pantalla en el segundo en que se cantan. Quita todos los textos de la película original. Si en mi historia no aparece el juego, no uses la escena S16 ni las pantallas U, porque el programa escribe en ellas los textos del juego.
```

Verifica que el resultado sea `rc 0`, que el volumen esté cerca de −14 LUFS y que la resolución sea de 1920×1080 para la película y de 1080×1920 para el Short.

### Paso 15. Comparar generadores (⚙️, opcional)

Cuando tengas listos los clips de ambos generadores, `python3 kit/compara.py lado S04` muestra las dos versiones de la misma escena lado a lado, y
`python3 kit/compara.py mede` mide la nitidez, el movimiento y la fidelidad al cuadro. Nuestros resultados están en
[docs/DADOS.md](docs/DADOS.md) (en portugués).

## 5. Programación y monitoreo

No hay servicio ni programación: cada paso se ejecuta cuando tú lo indicas. Lo que tarda son las colas de los generadores. Para dejar
Agnes en ejecución y guardar lo que muestra:

```bash
nohup python3 kit/agnes.py tudo > output/agnes.log 2>&1 &
tail -f output/agnes.log
```

Para detenerlo, pulsa `Ctrl+C` en `tail` y ejecuta `kill` con el número que mostró `nohup`. Si lo vuelves a ejecutar, retoma desde donde se quedó:
la instrucción queda guardada en `output/agnes/<cena>.task`.

## 6. Cuando algo salga mal

| Qué pasa | Por qué | Qué hacer |
|---|---|---|
| La misma cara aparece en varios extras | la ficha de personaje se incluyó en la instrucción | envía solo la ficha de quien aparece en la escena y describe a cada extra |
| Pose de póster en una escena íntima | la instrucción describe la acción y se olvida de lo que siente el personaje | escribe qué siente la persona y desde dónde la enfoca la cámara |
| Texto incorrecto dentro de la imagen | la IA que genera imágenes se equivoca con las letras | prohíbe el texto en la instrucción y escríbelo con `kit/telas.py` |
| Un número de la pantalla parece una letra | la tipografía confunde | míralo al tamaño de la película y cambia la tipografía en `kit/telas.py` |
| "no encontrado" en un clip pagado | se perdió el número de la solicitud | la respuesta original está en `output/magnific/cru/`, con el número de cada generación |
| "cola llena" en Agnes | el servicio impone un límite y no dice por qué | déjalo corriendo, el programa espera y vuelve a intentarlo |
| `falta a chave …` | `.env` está vacío o fuera de la raíz | completa el `.env` o indica otro con `JOGADOR2_ENV` |
| Una escena falla siempre con el mismo modelo | no dimos con la causa. Nos pasó con la escena 8 | cambia su `slug` en el plan y ejecuta `gera` con `--de-novo` |
| `faltam clipes em …` en el montaje | el corte usa una escena que todavía no tiene clip | genera el clip o usa `--animatico` |
| `clipe sem quadro` en el montaje | `de` queda después del final del clip | reduce `de` en el corte |

El registro de fallas del proyecto está en [FALHAS.md](FALHAS.md) (en portugués).

## 7. Próximos pasos

- **Otra historia:** repite desde el paso 4. Las pantallas del juego son opcionales: si prescindes de ellas, quita los elementos `U` del corte.
  Cambia también los textos que la función `sobre`, en `kit/telas.py`, superpone a las escenas `S01`, `S15`, `S16` y `S17`.
- **Otro idioma:** cambia la letra en `musicas.json` y los textos en `kit/telas.py`. Puedes reutilizar las imágenes porque no tienen texto.
- **Otro generador de video:** crea `kit/<gerador>.py` para que lea `cenas.json` y guarde `output/<gerador>/<cena>.mp4`. El
  montaje admite ese generador con `--motor <gerador>`.
