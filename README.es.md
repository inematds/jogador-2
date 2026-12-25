# Jogador 2

[![Jogador 2: dirige tu película navideña con IA](guia/assets/banner-es.jpg)](https://inematds.github.io/jogador-2/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**Jogador 2 es un corto navideño hecho tres veces con IA y el kit con el que se hicieron las tres versiones.** Sirve si tienes una historia
que contar y no tienes cámara, elenco ni estudio. Tú cuentas la historia y apruebas cada etapa. La IA escribe el guion,
dibuja los cuadros, anima las escenas y canta la canción. Los programas de este repositorio montan la película. Aquí encontrarás las
instrucciones de cada escena, las pantallas del juego, el montaje, cuánto costó y qué salió mal. Necesitas una suscripción a Codex
y cuentas en los generadores de video y música.

## 📖 Guía de uso

Guía completa, con imágenes de cada etapa y una comparación de los generadores en **https://inematds.github.io/jogador-2/guia/es/**

🎬 Películas (en portugués): [Jogador Dois](https://www.youtube.com/watch?v=YgHc6O8Q0Uc) (el niño, INEMA FTD) · [Noventa Metros](https://www.youtube.com/watch?v=xFqBw8KIu0Y) (el padre, INEMA TDS) · [Oito Bilhões de Luzes](https://www.youtube.com/watch?v=hK2gwwbducM) (el mundo, INEMA LOOPY)

- Construye desde cero, de la carpeta vacía a la película en [PLAYBOOK.es.md](PLAYBOOK.es.md)
- El guion de nuestra película en [roteiro/ROTEIRO.md](roteiro/ROTEIRO.md) (en portugués)
- Todos los datos medidos en [docs/DADOS.md](docs/DADOS.md) (en portugués)

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega el texto. Solo tienes que completar tu historia.

```text
Lee el README, el PLAYBOOK y la carpeta roteiro del repositorio https://github.com/inematds/jogador-2. Explica con palabras sencillas qué hace el kit, qué necesito tener y cuánto cuesta. No instales nada, no crees ninguna cuenta ni gastes nada hasta que te dé el sí.

Mi historia: (escribe aquí, en una o dos frases)
Al final, la persona debe sentir: (escribe aquí)

Haz una etapa a la vez y espera mi sí en cada una:
1. El guion por escenas, con los textos en pantalla y la letra de la canción.
2. La misma escena en tres estilos, para que yo elija uno.
3. La ficha de cada personaje.
4. El cuadro inicial de cada escena.
5. La música y el segundo en que empieza cada verso.
6. Los clips, empezando por el generador de US$ 0.
7. El montaje, con cada escena en el verso que le corresponde.

Antes de hacer cualquier gasto, dime el servicio, la cantidad y el precio total, y espera mi sí. Esto también vale si vuelves a intentarlo.

Revisa cada imagen y cada clip antes de mostrármelos. Al final, dime qué salió mal y qué cambiaste.
```

## Las tres películas

| Película | Quién cuenta la historia | Música | Clips | Duración |
|---|---|---|---|---|
| Jogador Dois (Jugador Dos) | el niño | balada orquestal, voz femenina y coro infantil | Magnific, en 2K; escena 8 en 1080p | 98 s |
| Noventa Metros (Noventa Metros) | el padre | guitarra acústica, voz masculina y coro de soldados | Agnes, en 720p | 97 s |
| Oito Bilhões de Luzes (Ocho mil millones de luces) | el mundo | orquesta, coro y órgano | Magnific, en 2K; escena 8 en 1080p | 91 s |

Las escenas son casi las mismas. La letra de cada canción definió el corte.

## Cuánto costó

Medido el 22/12/2026 en este proyecto. Las suscripciones de Claude y Codex quedan fuera de la cuenta.

| Etapa | Gasto |
|---|---|
| Guion, letras, fichas de personaje y 22 cuadros | cuota de las suscripciones |
| Música (Suno, a través de Kie) | 12 créditos por instrucción, unos US$ 0,06, con dos versiones |
| Clips en Agnes | US$ 0 por clip |
| Clips en Magnific, 20 escenas usadas en las dos películas | 17.040 créditos, o 25.640 con las pruebas |
| Pantallas del juego, sonidos y montaje | US$ 0, en tu computadora |

En Magnific, se generaron 19 escenas con MiniMax H3 (11.440 créditos) y la escena 8 con Seedance 2.6 Pro (5.600), porque MiniMax
H3 falló tres veces con esa escena, sin cobrar.

## Lo que no hace

- No acierta a la primera: volvimos a hacer algunos cuadros y una escena falló tres veces en un generador.
- No garantiza que mañana cueste lo mismo. Revisa el precio antes de autorizar.
- No hace que los personajes hablen. La historia se cuenta a través de la pantalla del juego y la música.
- No transcribe la música: los tiempos de los versos se obtienen con un transcriptor aparte.
- No determina los derechos de uso. Lee los términos de los generadores antes de publicar o vender tu película.

## Cuánto cuesta

La guía y el kit son gratuitos. Necesitas la suscripción a Codex y créditos en Kie para la música: unos US$ 0,06 por instrucción el 22/12/2026. Los clips salieron a US$ 0 en Agnes en esa fecha. En Magnific, gastan créditos y requieren Claude Code.

- **🧠 IA:** Escribe el guion y las letras, y dibuja personajes y cuadros. En Magnific, Claude Code también envía las instrucciones. Todo gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Dibuja las pantallas del juego, crea los sonidos, corta siguiendo la música y monta la película. Se ejecuta en tu computadora, sin gastar IA.
- **🔌 Servicio externo:** Kie, para la música: gasta créditos. Agnes, para los clips: US$ 0 por clip el 22/12/2026, con límite de instrucciones. Magnific, opcional: gasta créditos por clip.

## Qué incluye el kit

Este kit te ayuda a dirigir tu propia película navideña con IA, de la historia al montaje, con instrucciones, pantallas y programas listos para que reemplaces nuestra historia por la tuya. Para eso, recibes lo siguiente:

**Las piezas que hacen la película**

- **[Guion e instrucciones de las escenas](roteiro/)**: incluye la historia, los personajes y 22 escenas, con las instrucciones para animarlas y casi todas las necesarias para dibujar sus cuadros.
- **[Dibujo de cuadros](kit/imagem.py)**: le pide a Codex las fichas de los personajes y los cuadros de las escenas, uno por uno o en una lista, y se salta los que ya existen.
- **[Letras e instrucciones para la música](kit/musica.py)**: envía la letra, el estilo y la voz a Suno a través de Kie y descarga las versiones. Incluye tres letras listas para usar. Cada envío consume crédito.
- **[Clips con Agnes](kit/agnes.py)**: envía el cuadro y la instrucción para animarlo de cada escena, espera su turno en la fila y descarga los clips terminados.
- **[Clips con Magnific](kit/magnific.py)**: envía los cuadros a través de Claude Code, solicita cada clip y descarga el resultado. Consume créditos y, si falla, no vuelve a intentarlo automáticamente.
- **[Pantallas del juego](kit/telas.py)**: dibuja las siete pantallas del juego con código y con el texto exacto, sin pedirle imágenes a la IA.
- **[Montaje de la película](kit/monta.py)**: une los clips, las pantallas, la música y los sonidos del juego en una película en formato horizontal. También arma una versión de prueba con cuadros fijos.
- **[Versión vertical](kit/curto.py)**: monta un video vertical para celular, con su propia edición, pantallas rediseñadas y la letra de la canción en pantalla.

**Qué más incluye**

- **[Manual paso a paso](PLAYBOOK.es.md)**: te guía en 15 pasos desde una carpeta vacía hasta la película, con instrucciones para copiar, revisiones y consejos para cuando algo falla.
- **[Ayuda para editar al ritmo de la música](kit/letra.py)**: muestra el volumen de la pista y en qué segundo empieza cada verso. Un transcriptor aparte indica cuándo suena cada palabra.
- **[Revisión de los clips y la película](kit/confere.sh)**: muestra la duración, el tamaño, el volumen y los tramos con pantalla negra. Otros dos programas reúnen varios cuadros en una sola imagen.
- **[Comparación y mediciones (en portugués)](docs/DADOS.md)**: reúne los costos y los resultados de las pruebas del 22/12/2026 e incluye el programa que pone dos clips de la misma escena lado a lado.

---

## Instalación técnica

### Requisitos previos

- Python 3.12 (la versión que probamos), con `numpy`, `opencv-python-headless` y `pillow`.
- `ffmpeg` con `libx264`. Probado con la versión 6.1.
- Codex CLI, con la sesión iniciada en tu cuenta de suscripción, para dibujar las fichas de personaje y los cuadros.
- Una clave de [Agnes](https://agnes-ai.com) **o** créditos en [Magnific](https://magnific.com), para los clips.
- Claude Code, solo si usas Magnific. Entra por el conector (MCP) `https://mcp.magnific.com`, sin clave.
- Una clave de [Kie](https://kie.ai), para la música en Suno.
- Un transcriptor que indique el tiempo de cada palabra. Usamos [inemavox](https://github.com/inematds/inemavox), que ejecuta
  Whisper en tu equipo.
- Probado en Linux el 22/12/2026. El montaje no requiere tarjeta gráfica.

### Descargar y preparar

```bash
git clone https://github.com/inematds/jogador-2.git
cd jogador-2
python3 -m venv .venv && . .venv/bin/activate
pip install numpy opencv-python-headless pillow
cp .env.example .env                      # completa KIE_API_KEY y AGNES_API_KEY; nunca publiques el .env
export JOGADOR2_SAIDA=$PWD/output         # donde se guardan las imágenes, los clips, la música y las películas
```

Con una clave de Agnes basta. Las otras tres son de respaldo. Nuestros 22 clips entraron con la primera. Las de respaldo solo
respondieron «cola llena» y el servicio no dice por qué. El programa sigue intentando hasta que el clip entra.

| Variable | Para qué sirve |
|---|---|
| `JOGADOR2_SAIDA` | carpeta de salida. Si no la defines, se usa `~/projetos/output/jogador-2` |
| `JOGADOR2_ENV` | otro archivo de claves en lugar del `.env` de la raíz |
| `KIE_API_KEY` | música (Suno, a través de Kie) |
| `AGNES_API_KEY` (y `_2`, `_3`, `_4`) | clips en Agnes |

### Verifica la instalación sin gastar nada

```bash
python3 kit/telas.py amostra output/ui    # dibuja las 7 pantallas del juego
```

Salida esperada: de `U01` a `U07`, uno por línea, y siete PNG en `output/ui/`. El ensayo del montaje completo, con cuadros y
música de prueba, está en el paso 3 del [PLAYBOOK](PLAYBOOK.es.md).

### Dónde cambiar el modelo

| Etapa | Dónde |
|---|---|
| Fichas de personaje y cuadros | `model`, en la configuración de Codex |
| Música | `modelo`, en `roteiro/musicas.json` |
| Clips en Agnes | fijo en el código, en `kit/agnes.py` |
| Clips en Magnific | `slug`, en el plan de clips; el modelo de Claude que hace la llamada está fijado en `kit/magnific.py` |
| Tiempo de los versos | la opción de modelo de tu transcriptor |

### Archivos

| Archivo | Qué es |
|---|---|
| `roteiro/ROTEIRO.md` | la historia, los personajes y las escenas |
| `roteiro/cenas.py` → `cenas.json` | el cuadro inicial y el movimiento de cada escena, en una sola fuente para todos los generadores |
| `roteiro/musicas.json` | estilo, voz y letra de las tres canciones |
| `roteiro/corte-*.json` | el orden y la duración de cada escena, por película |
| `roteiro/curto-*.json` | el corte vertical de cada película |
| `kit/imagem.py` | fichas de personaje y cuadros generados con Codex |
| `kit/agnes.py` · `kit/magnific.py` | clips, un programa por generador |
| `kit/musica.py` · `kit/onda.py` · `kit/letra.py` | música, curva de volumen y tiempos de los versos |
| `kit/telas.py` · `kit/som.py` | pantallas y sonidos del juego, creados con código |
| `kit/monta.py` · `kit/curto.py` | monta la película en 16:9 y el Short en 9:16 |
| `kit/folha.py` · `kit/tira.py` · `kit/confere.sh` | revisión de cuadros, instantes, volumen y pantalla negra |
| `kit/compara.py` | videos lado a lado y mediciones de los generadores |
| `kit/comum.py` | claves, HTTP y guardado de la respuesta sin procesar |
| `docs/DADOS.md` · `docs/medidas.json` | costos, pruebas y mediciones |
| `FALHAS.md` | qué falló y cuál fue la corrección mínima |
| `guia/` | la página de la guía, en portugués, inglés y español |

### Cómo funciona por dentro

1. `roteiro/cenas.json` guarda, para cada escena, la instrucción del cuadro y la del movimiento. Los dos generadores de video
   reciben el mismo cuadro y el mismo movimiento.
2. Los programas de clips y de música guardan la respuesta del servicio tal como llega antes de leerla. Los de imagen y de clips omiten
   lo que ya existe: si los ejecutas otra vez, no vuelven a generar ni a cobrar. El de música sí vuelve a generar: cada `envia` consume crédito.
3. Las pantallas del juego dependen del tiempo: con la misma entrada obtienes el mismo cuadro. La IA no genera ningún texto de la película.
4. `kit/monta.py` lee el corte, aplica el mismo color y el mismo grano a todo, mezcla los sonidos del juego con la música y deja el
   volumen final en −14 LUFS.

## El proceso, de principio a fin

Quién lo hace: 🧠 tú, en una sesión con la IA · ⚙️ script · 🤖 IA generativa (consume cuota o créditos).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Cuenta la historia y aprueba el guion, los textos en pantalla y las letras | pega la instrucción de «Para empezar sin programar» | 🧠 |
| 2 | Guarda las escenas | edita `roteiro/cenas.py` y ejecuta `python3 roteiro/cenas.py` | 🧠 ⚙️ |
| 3 | Dibuja tres estilos y elige uno | `python3 kit/imagem.py lote output/quadros/estilo/lote.json 3` | 🤖 🧠 |
| 4 | Dibuja la ficha de cada personaje | `python3 kit/imagem.py lote output/quadros/ficha/lote.json 4` | 🤖 🧠 |
| 5 | Dibuja el cuadro inicial de cada escena | `python3 kit/imagem.py lote output/quadros/lote.json 5` | 🤖 🧠 |
| 6 | Crea la música | `python3 kit/musica.py envia pai` y luego `python3 kit/musica.py colhe pai` | 🤖 |
| 7 | Elige la versión y mide la duración de los versos | `python3 kit/onda.py <musica.mp3>` y `python3 kit/letra.py <words.json>` | ⚙️ 🧠 |
| 8 | Escribe el corte siguiendo la letra y mira el ensayo con cuadros fijos | `python3 kit/monta.py pai --animatico` | 🧠 ⚙️ |
| 9 | Genera los clips en Agnes (US$ 0) | `python3 kit/agnes.py tudo` | 🤖 |
| 10 | O genéralos en Magnific (consume créditos) | `python3 kit/magnific.py sobe`, `gera output/magnific/plano.json 4` y `baixa` | 🤖 |
| 11 | Revisa cada clip | `python3 kit/folha.py output/folha.jpg 6 output/agnes/*.mp4` (o `output/magnific/*.mp4`) | 🧠 |
| 12 | Monta la película | `python3 kit/monta.py pai` (con los clips de Magnific: `--motor magnific`) | ⚙️ |
| 13 | Monta el Short vertical | `python3 kit/curto.py pai` | ⚙️ |
| 14 | Revisa el volumen, el tamaño y si hay pantalla negra | `bash kit/confere.sh output/entrega/pai.mp4` | ⚙️ |

Los pasos 3, 4 y 5 usan una lista de instrucciones. El formato y las instrucciones que se usan están en el [PLAYBOOK](PLAYBOOK.es.md).

## Cómo cambiar la historia por la tuya

1. Reescribe `roteiro/ROTEIRO.md`: quiénes son los personajes, qué rasgos suyos nunca cambian y qué se ve en cada escena.
2. Cambia las escenas en `roteiro/cenas.py`. Incluye en la instrucción solo las fichas de los personajes que aparecen en la escena.
3. Cambia los textos de las pantallas en `kit/telas.py`. Si tu historia no tiene un juego, quita del corte las pantallas `U01` a `U07`.
4. Escribe la letra en `roteiro/musicas.json` y haz la música antes del corte.
5. Vuelve a armar `roteiro/corte-<filme>.json` con el segundo en que empieza cada verso. Mira el ensayo antes de gastar en clips.

## Licencia

- **Código** (`kit/`, `roteiro/*.py`): licencia [MIT](LICENSE).
- **Película, imágenes, letras y música:** pertenecen a INEMA.CLUB y quedan fuera de la licencia MIT.
- **Fuente Jersey 10:** licencia OFL, en [`kit/fontes/OFL-Jersey10.txt`](kit/fontes/OFL-Jersey10.txt).

Un proyecto de [INEMA.CLUB](https://inema.club).
