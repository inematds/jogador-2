# Jogador 2

[![Jogador 2: Direct your own Christmas film with AI](guia/assets/banner-en.jpg)](https://inematds.github.io/jogador-2/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**Jogador 2 is a Christmas short made three times with AI, and the kit that made all three versions.** It’s for anyone
with a story to tell and no camera, cast, or studio. You tell the story and approve each step. The AI writes the script,
draws the frames, animates the scenes, and sings the song. The tools in this repository put the film together. Here
you’ll find the prompts for each scene, the game screens, the edit, what it cost, and what went wrong. You’ll need a
Codex subscription and accounts with the video and music generators.

## 📖 User guide

The full guide includes images for each step and a comparison of the generators. **https://inematds.github.io/jogador-2/guia/en/**

🎬 Films (in Portuguese): [Jogador Dois](https://www.youtube.com/watch?v=YgHc6O8Q0Uc) (the boy, INEMA FTD) · [Noventa Metros](https://www.youtube.com/watch?v=xFqBw8KIu0Y) (the father, INEMA TDS) · [Oito Bilhões de Luzes](https://www.youtube.com/watch?v=hK2gwwbducM) (the world, INEMA LOOPY)

- Build from scratch, from an empty folder to a finished film: [PLAYBOOK.en.md](PLAYBOOK.en.md)
- The script for our film: [roteiro/ROTEIRO.md](roteiro/ROTEIRO.md) (in Portuguese)
- All the measurements: [docs/DADOS.md](docs/DADOS.md) (in Portuguese)

## Getting started without coding

Open Claude Code or Codex in a folder of your own and paste the text below. Just fill in your story.

```text
Read the repository at https://github.com/inematds/jogador-2, including the README, the PLAYBOOK, and the roteiro folder. Explain in plain language what the kit does, what I need, and how much it costs. Wait for my approval before installing anything, creating an account, or spending money.

My story: (write it here in one or two sentences)
By the end, the viewer should feel: (write it here)

Do one step at a time and wait for my approval after each one:
1. The script broken down into scenes, with on-screen text and song lyrics.
2. The same scene in three styles so I can pick one.
3. The character sheet for each character.
4. The first frame of each scene.
5. The song and the timestamp in seconds for the start of each lyric line.
6. The clips, starting with the US$0 generator.
7. The edit, with each scene timed to its matching lyric line.

Before spending anything, tell me the service, the quantity, and the total cost, then wait for my approval. This also applies to retries.

Check every image and clip before showing it to me. At the end, tell me what went wrong and what you changed.
```

## The three films

| Film | Who tells the story | Music | Clips | Duration |
|---|---|---|---|---|
| Jogador Dois (Player Two) | the boy | orchestral ballad with female vocals and a children’s choir | Magnific in 2K, with scene 8 in 1080p | 98 s |
| Noventa Metros (Ninety Meters) | the father | acoustic guitar, male vocals, and a soldiers’ chorus | Agnes in 720p | 97 s |
| Oito Bilhões de Luzes (Eight Billion Lights) | the world | orchestra, choir, and organ | Magnific in 2K, with scene 8 in 1080p | 91 s |

The scenes are almost identical. Each song’s lyrics shaped the cut.

## How much it cost

Measured for this project on December 22, 2026. Claude and Codex subscription costs are excluded.

| Step | Cost |
|---|---|
| Script, lyrics, character sheets, and 22 frames | Subscription quotas |
| Music (Suno via Kie) | 12 credits per prompt, about US$0.06, for two versions |
| Clips in Agnes | US$0 per clip |
| Clips in Magnific, 20 scenes used across both films | 17,040 credits, or 25,640 including tests |
| Game screens, sounds, and editing | US$0, on your machine |

In Magnific, MiniMax H3 generated 19 scenes (11,440 credits). Seedance 2.6 Pro generated scene 8 (5,600 credits) after MiniMax H3 failed on that scene three times at no charge.

## What it doesn’t do

- It doesn’t get everything right on the first try. We redid some frames, and one scene failed three times in one generator.
- It doesn’t guarantee the same price tomorrow. Check before giving approval.
- It doesn’t make characters speak. The game screen and the music tell the story.
- It doesn’t transcribe the song. A separate transcription tool provides the timing for the lyrics.
- It doesn’t determine usage rights. Read the generators’ terms before publishing or selling your film.

## How much it costs

The guide and the kit are free. You need a Codex subscription and Kie credits for music: about US$0.06 per prompt on December 22, 2026. The clips cost US$0 on Agnes on that date. On Magnific, they use credits and require Claude Code.

- **🧠 AI:** Writes the script and the lyrics and draws the characters and frames. On Magnific, Claude Code also sends the requests. All of it counts against your plan's limit.
- **⚙️ Software, no AI:** Draws the game screens, creates the sounds, cuts to the music, and puts the film together. It runs on your computer and uses no AI.
- **🔌 External service:** Kie, for music: uses credits. Agnes, for clips: US$0 per clip on December 22, 2026, with a request limit. Magnific, optional: uses credits per clip.

## What’s in the kit

This kit helps you direct your own Christmas film with AI, from story to final edit, with ready-to-use prompts, game screens, and scripts so you can tell your own story. Here’s what you get:

**What goes into the film**

- **[Script and scene prompts](roteiro/)**: includes the story, the characters, and 22 scenes, with all the motion prompts and nearly all the image prompts.
- **[Still frame generator](kit/imagem.py)**: asks Codex to draw character sheets and still frames for scenes, one at a time or from a list, and skips any that already exist.
- **[Song lyrics and music prompt](kit/musica.py)**: sends the lyrics, style, and vocal directions to Suno through Kie and downloads the versions it generates. the kit includes three sets of lyrics, and each submission uses credits.
- **[Clips made with Agnes](kit/agnes.py)**: submits each scene’s still frame and motion prompt, waits in the queue, and downloads the finished clips.
- **[Clips made with Magnific](kit/magnific.py)**: uses Claude Code to submit the still frames, request each clip, and download the results. generating clips uses credits, and failed requests need to be retried manually.
- **[Game screens](kit/telas.py)**: renders all seven game screens in code with the exact on-screen text, without using AI to generate images.
- **[Film edit](kit/monta.py)**: combines clips, game screens, music, and game sounds into a widescreen film and can also make a rough cut using still frames.
- **[Vertical cut](kit/curto.py)**: makes a vertical video for phones with its own edit, redesigned game screens, and on-screen lyrics.

**What else comes with the kit**

- **[Step-by-step guide](PLAYBOOK.en.md)**: walks you through 15 steps from an empty folder to a finished film, with prompts to copy, checks along the way, and fixes for common problems.
- **[Tools for cutting to the music](kit/letra.py)**: shows the track’s audio levels and when each line of the song starts, with word-level timing from a separate transcription tool.
- **[Clip and film checks](kit/confere.sh)**: reports runtime, file size, audio levels, and sections with a black screen. two other scripts combine still frames into a single image.
- **[Comparison and test results (in Portuguese)](docs/DADOS.md)**: collects costs and test results from December 22, 2026, and includes the script that puts two clips of the same scene side by side.

---

## Technical Setup

### Prerequisites

- Python 3.12 (the version we tested) with `numpy`, `opencv-python-headless`, and `pillow`.
- `ffmpeg` with `libx264`. Tested with version 6.1.
- Codex CLI, signed in with your subscription. It draws the character sheets and frames.
- An [Agnes](https://agnes-ai.com) key **or** [Magnific](https://magnific.com) credits for the clips.
- Claude Code, required only if you use Magnific. It connects through the MCP connector at `https://mcp.magnific.com` without a key.
- A [Kie](https://kie.ai) key for the music in Suno.
- A transcription tool that provides word-level timestamps. We use [inemavox](https://github.com/inematds/inemavox), which runs
  Whisper locally.
- Tested on Linux on December 22, 2026. Assembling the video requires no GPU.

### Download and set up

```bash
git clone https://github.com/inematds/jogador-2.git
cd jogador-2
python3 -m venv .venv && . .venv/bin/activate
pip install numpy opencv-python-headless pillow
cp .env.example .env                      # fill in KIE_API_KEY and AGNES_API_KEY; never publish .env
export JOGADOR2_SAIDA=$PWD/output         # where images, clips, music, and films are saved
```

One Agnes key is enough. The other three are backups. All 22 of our clips went through on the first key. The backup keys only
returned “queue full,” and the service doesn’t say why. The program keeps retrying until the clip goes through.

| Variable | Purpose |
|---|---|
| `JOGADOR2_SAIDA` | output folder. Defaults to `~/projetos/output/jogador-2` |
| `JOGADOR2_ENV` | alternate key file to use in place of the root `.env` |
| `KIE_API_KEY` | music (Suno via Kie) |
| `AGNES_API_KEY` (and `_2`, `_3`, `_4`) | clips in Agnes |

### Check the installation for free

```bash
python3 kit/telas.py amostra output/ui    # draws the 7 game screens
```

Expected output: `U01` through `U07`, one per line, and seven PNG files in `output/ui/`. The rehearsal for the full edit, with placeholder frames and
music, is in step 3 of the [PLAYBOOK](PLAYBOOK.en.md).

### Where to change the model

| Step | Where |
|---|---|
| Character sheets and frames | `model` in the Codex settings |
| Music | `modelo` in `roteiro/musicas.json` |
| Clips in Agnes | Hardcoded in `kit/agnes.py` |
| Clips in Magnific | `slug` in the clip plan. The Claude model that makes the call is hardcoded in `kit/magnific.py`. |
| Lyric timing | The model option in your transcription tool |

### Files

| File | What it’s for |
|---|---|
| `roteiro/ROTEIRO.md` | the story, characters, and scenes |
| `roteiro/cenas.py` → `cenas.json` | the first frame and motion for each scene, the single source for all generators |
| `roteiro/musicas.json` | style, voice, and lyrics for the three songs |
| `roteiro/corte-*.json` | scene order and duration for each film |
| `roteiro/curto-*.json` | the vertical cut of each film |
| `kit/imagem.py` | character sheets and frames generated with Codex |
| `kit/agnes.py` · `kit/magnific.py` | clips, with one script per generator |
| `kit/musica.py` · `kit/onda.py` · `kit/letra.py` | music, volume curve, and lyric timing |
| `kit/telas.py` · `kit/som.py` | game screens and sounds made with code |
| `kit/monta.py` · `kit/curto.py` | assemble the 16:9 film and the 9:16 Short |
| `kit/folha.py` · `kit/tira.py` · `kit/confere.sh` | check frames, timestamps, volume, and black screens |
| `kit/compara.py` | side-by-side videos and measurements for each generator |
| `kit/comum.py` | keys, HTTP, and saving the raw response |
| `docs/DADOS.md` · `docs/medidas.json` | costs, tests, and measurements |
| `FALHAS.md` | what broke and the smallest fix |
| `guia/` | the guide page in Portuguese, English, and Spanish |

### How it works under the hood

1. `roteiro/cenas.json` stores the frame prompt and the motion prompt for each scene. Both video generators receive
   the same frame and the same motion prompt.
2. The clip and music scripts save the raw response from the service before reading it. The image and clip scripts
   skip existing outputs, so rerunning them generates nothing new and incurs no extra charges. The music script
   runs every time, and each `envia` uses credit.
3. The game screens are a function of time. The same input produces the same frame. AI generates none of the
   text in the film.
4. `kit/monta.py` reads the cut, applies the same color treatment and grain throughout, mixes the game sounds
   with the music, and sets the final loudness to −14 LUFS.

## The process, from start to finish

Who does what: 🧠 you, in a session with the AI · ⚙️ script · 🤖 generative AI (uses quota or credits).

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Tell the story and approve the script, on-screen text, and lyrics | paste the prompt from "Getting started without coding" | 🧠 |
| 2 | Save the scenes | edit `roteiro/cenas.py` and run `python3 roteiro/cenas.py` | 🧠 ⚙️ |
| 3 | Draw samples in three styles and pick one | `python3 kit/imagem.py lote output/quadros/estilo/lote.json 3` | 🤖 🧠 |
| 4 | Draw a character sheet for each character | `python3 kit/imagem.py lote output/quadros/ficha/lote.json 4` | 🤖 🧠 |
| 5 | Draw the first frame of each scene | `python3 kit/imagem.py lote output/quadros/lote.json 5` | 🤖 🧠 |
| 6 | Make the music | `python3 kit/musica.py envia pai` and then `python3 kit/musica.py colhe pai` | 🤖 |
| 7 | Pick a version and time the lyric lines | `python3 kit/onda.py <musica.mp3>` and `python3 kit/letra.py <words.json>` | ⚙️ 🧠 |
| 8 | Plan the cut around the lyrics and watch the rehearsal with still frames | `python3 kit/monta.py pai --animatico` | 🧠 ⚙️ |
| 9 | Make the clips in Agnes (US$0) | `python3 kit/agnes.py tudo` | 🤖 |
| 10 | Or make them in Magnific (uses credits) | `python3 kit/magnific.py sobe`, `gera output/magnific/plano.json 4`, and `baixa` | 🤖 |
| 11 | Review each clip | `python3 kit/folha.py output/folha.jpg 6 output/agnes/*.mp4` (or `output/magnific/*.mp4`) | 🧠 |
| 12 | Assemble the film | `python3 kit/monta.py pai` (for Magnific clips, add `--motor magnific`) | ⚙️ |
| 13 | Assemble the vertical Short | `python3 kit/curto.py pai` | ⚙️ |
| 14 | Check the volume, size, and any black frames | `bash kit/confere.sh output/entrega/pai.mp4` | ⚙️ |

Steps 3, 4, and 5 use a list of prompts. The format and the actual prompts are in the [PLAYBOOK](PLAYBOOK.en.md).

## How to use your own story

1. Rewrite `roteiro/ROTEIRO.md`. Describe who the characters are, what stays the same about them, and what we see in each scene.
2. Replace the scenes in `roteiro/cenas.py`. Include character sheets in the prompt only for characters who appear in the scene.
3. Replace the screen text in `kit/telas.py`. If your story has no game, remove screens `U01` through `U07` from the cut.
4. Write the lyrics in `roteiro/musicas.json` and make the song before editing.
5. Rebuild `roteiro/corte-<filme>.json` with the timestamp in seconds for each line of lyrics. Watch the rehearsal before spending money on clips.

## License

- **Code** (`kit/`, `roteiro/*.py`): [MIT](LICENSE) license.
- **Film, images, lyrics, and music:** owned by INEMA.CLUB and excluded from the MIT license.
- **Jersey 10 font:** OFL license, available in [`kit/fontes/OFL-Jersey10.txt`](kit/fontes/OFL-Jersey10.txt).

A project by [INEMA.CLUB](https://inema.club).
