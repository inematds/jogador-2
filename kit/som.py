#!/usr/bin/env python3
"""Trilha final: a música manda; por baixo, vento no front e os sons do jogo, feitos em código. Sai em −14 LUFS."""
import json, re, subprocess
from pathlib import Path
import numpy as np

SR = 48000
tt = lambda s: np.arange(int(s * SR)) / SR


def le(arq, de=0.0):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(de), "-i", str(arq), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def nota(f, s, forma="quad", cai=6.0):
    t = tt(s); w = np.sin(2 * np.pi * f * t); w = np.sign(w) * .5 if forma == "quad" else (2 / np.pi) * np.arcsin(w) if forma == "tri" else w
    return w * np.exp(-t * cai) * np.minimum(1, t / .004)


def eco(x, atraso=.17, volta=.35, n=4):
    d = int(atraso * SR); y = np.zeros(len(x) + d * n)
    for k in range(n + 1): y[d * k:d * k + len(x)] += x * volta ** k
    return y


def junta(notas):
    y = np.zeros(int(SR * (max(i + len(n) / SR for i, n in notas) + .01)))
    for i, n in notas: a = int(i * SR); y[a:a + len(n)] += n
    return y


def filtra(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X * (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)), len(x))


def vento(s, sem=3):
    r = np.random.default_rng(sem); t = tt(s); x = filtra(r.normal(0, 1, len(t)), 180, 620); m = .55 + .45 * np.sin(2 * np.pi * t / 5.3 + 1) * np.sin(2 * np.pi * t / 3.1)
    return x / np.abs(x).max() * m * np.minimum(1, np.minimum(t / 1.2, (s - t) / 1.2)).clip(0)


blip = lambda f=1320: nota(f, .035, cai=70)
nega = lambda: junta([(0, nota(330, .16, cai=9)), (.15, nota(233, .32, cai=7))])
baque = lambda: np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-tt(.7) * 18)) / SR) * np.exp(-tt(.7) * 5)
envia = lambda: eco(junta([(k * .055, nota(f, .22, "tri", 9)) for k, f in enumerate((523, 659, 784, 1047, 1319, 1568))]), .13, .4, 5)
radar = lambda: eco(nota(1175, .5, "sen", 7), .31, .42, 4)
conecta = lambda: eco(junta([(0, nota(784, .16, "tri", 8)), (.13, nota(1047, .16, "tri", 8)), (.26, nota(1568, .9, "tri", 3.2))]), .19, .36, 5)


def eventos(it):
    """(instante dentro do item, som, volume)"""
    d, i = it["dur"], it["id"] + it.get("parte", ""); dig = lambda ini, n, cps, v=.035: [(ini + k / cps, blip(1245 + 60 * (k % 3)), v) for k in range(n)]
    return {"S01": [(0, vento(d + 2.5), .16)] + dig(.2, 21, 26) + dig(1.2, 30, 30), "U01": dig(.25, 20, 22), "U02": dig(.1, 27, 26) + dig(1.15, 13, 20) + [(d - 1.12, nega(), .10)],
            "U02a": dig(.1, 27, 26) + dig(1.15, 13, 20), "U02b": [(.30, nega(), .10)],
            "U03": [(d * .42, blip(880), .12), (d * .70, baque(), .55), (d * .70, envia(), .20)], "S08": [(0, vento(d), .07), (.15, radar(), .05)], "S09": [(0, vento(d, 5), .10)],
            "U04": [(k, radar(), .10) for k in np.arange(0, d * .5, 1 / .62)] + [(d * .50, baque(), .50)], "S11": [(0, vento(d, 7), .10)], "S12": [(0, vento(d, 9), .09)],
            "U05": [(d * .5, baque(), .40), (d * .5, envia(), .10)], "U06": [(d * .34, conecta(), .30)]}.get(i, [])


def trilha(C, musica, dur, saida):
    n = int(dur * SR); m = le(musica, C.get("mus_de", 0)); x = np.zeros((n, 2)); ini = int(C.get("mus_ini", 0) * SR); k = min(n - ini, len(m)); x[ini:ini + k] = m[:k]
    cauda = int(C.get("mus_cai", 1.2) * SR); x[-cauda:] *= np.linspace(1, 0, cauda)[:, None] ** 1.5
    for it in C["itens"]:
        for q, s, v in ([] if C.get("sem_sons") else eventos(it)):
            a = int((it["ini"] + q) * SR); b = min(n, a + len(s)); x[a:b] += (s[:b - a] * v)[:, None]
    bruto = Path(saida).with_suffix(".bruto.wav"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", str(bruto)], input=x.astype(np.float32).tobytes(), check=True)
    alvo = "loudnorm=I=-14:TP=-1.2:LRA=14"; r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(bruto), "-af", alvo + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(re.search(r"\{[^{}]+\}\s*$", r.strip())[0]); med = f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(bruto), "-af", alvo + med, "-ar", str(SR), str(saida)], check=True); bruto.unlink()
