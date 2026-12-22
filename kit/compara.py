#!/usr/bin/env python3
"""Compara os motores na mesma cena (mesmo quadro inicial, mesmo prompt).
uso: compara.py lado S04 S08 ...  → guia/assets/cmp-Sxx.mp4 (Agnes | Magnific)  |  compara.py mede  → docs/medidas.json  |  compara.py abraco"""
import json, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from comum import RAIZ, SAIDA
from telas import FONTE
AS = RAIZ / "guia/assets"; MOT = {"agnes": "AGNES", "magnific": "MAGNIFIC (MiniMax H3)"}
OUTRO = {"S08": "MAGNIFIC (Seedance 2.6 Pro)"}                     # o H3 recusou a S08 duas vezes


def etiqueta(txt, l=640, a=360):
    im = Image.new("RGBA", (l, a), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONTE, 34); w = d.textlength(txt, font=f)
    d.rectangle((12, a - 50, 28 + w, a - 10), fill=(8, 10, 18, 205)); d.text((20, a - 50), txt, font=f, fill=(250, 204, 21, 255)); p = SAIDA / f"montagem/et-{abs(hash(txt))}.png"; im.save(p); return p


def lado(sid):
    A, B = (SAIDA / m / f"{sid}.mp4" for m in MOT); AS.mkdir(parents=True, exist_ok=True); s = AS / f"cmp-{sid}.mp4"; e = [etiqueta(MOT["agnes"]), etiqueta(OUTRO.get(sid, MOT["magnific"]))]
    fc = "".join(f"[{k}:v]setpts=PTS-STARTPTS,fps=24,scale=640:360:force_original_aspect_ratio=increase:flags=lanczos,crop=640:360[v{k}];[v{k}][{k+2}:v]overlay=0:0[o{k}];" for k in (0, 1)) + "[o0][o1]hstack=shortest=1"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", A, "-i", B, "-i", e[0], "-i", e[1], "-filter_complex", fc, "-an", "-c:v", "libx264", "-crf", "23", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", s], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "2.2", "-i", s, "-frames:v", "1", "-q:v", "3", s.with_suffix(".jpg")], check=True); print(s.name, round(s.stat().st_size / 1e6, 2), "MB")


def mede1(x):
    m, sid = x; f = SAIDA / m / f"{sid}.mp4"
    if not f.exists(): return None
    c = cv2.VideoCapture(str(f)); q = []; k = 0
    while True:
        ok, im = c.read()
        if not ok: break
        if k % 4 == 0: q.append(im)
        k += 1
    g = [cv2.cvtColor(cv2.resize(i, (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for i in q]; p = [cv2.resize(i, (320, 180), interpolation=cv2.INTER_AREA) for i in g]
    fl = [float(np.linalg.norm(cv2.calcOpticalFlowFarneback(a, b, None, .5, 3, 15, 3, 5, 1.2, 0), axis=2).mean()) * 4 / 4 for a, b in zip(p, p[1:])]     # px (em 1280) por quadro
    ini = cv2.cvtColor(cv2.resize(cv2.imread(str(SAIDA / "quadros" / f"{sid}.png")), (1280, 720), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    e = float(((g[0].astype(float) - ini) ** 2).mean()); return dict(motor=m, cena=sid, largura=int(c.get(3)), altura=int(c.get(4)), segundos=round(k / c.get(5), 2), nitidez=round(float(np.mean([cv2.Laplacian(i, cv2.CV_64F).var() for i in g])), 1), movimento=round(float(np.mean(fl)), 2), psnr_quadro1=round(10 * np.log10(65025 / max(e, 1e-6)), 1))


def mede():
    C = [c["id"] for c in json.loads((RAIZ / "roteiro/cenas.json").read_text()) if c["id"] <= "S20"]
    with ProcessPoolExecutor(6) as ex: R = [r for r in ex.map(mede1, [(m, s) for s in C for m in MOT]) if r]
    par = {s for s in C if sum(r["cena"] == s for r in R) == 2}; res = {m: {k: round(float(np.median([r[k] for r in R if r["motor"] == m and r["cena"] in par])), 2) for k in ("nitidez", "movimento", "psnr_quadro1")} for m in MOT}
    (RAIZ / "docs/medidas.json").write_text(json.dumps({"data": "2026-12-22", "cenas_comparadas": sorted(par), "mediana": res, "clipes": R}, ensure_ascii=False, indent=1)); print(len(par), "cenas", json.dumps(res, ensure_ascii=False))


def abraco():
    L = [("minimaxh3", "MiniMax H3 2K · 660 créditos"), ("seedance26pro", "Seedance 2.6 Pro · 5.600 créditos"), ("seedance26flash", "Seedance 2.6 Flash · 1.800 créditos"), ("veo31", "Veo 3.1 · 1.200 créditos")]; fx = []; f = ImageFont.truetype(FONTE, 40)
    for a, t in L:
        c = cv2.VideoCapture(str(SAIDA / f"magnific/T19-{a}.mp4")); n = int(c.get(7)); q = []
        for k in (0, .28, .55, .97): c.set(1, int(k * (n - 1))); q.append(cv2.resize(c.read()[1], (400, 225), interpolation=cv2.INTER_AREA))
        im = Image.fromarray(cv2.cvtColor(np.hstack(q), cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im); w = d.textlength(t, font=f); d.rectangle((8, 8, 28 + w, 54), fill=(8, 10, 18)); d.text((18, 8), t, font=f, fill=(250, 204, 21)); fx.append(np.asarray(im))
    AS.mkdir(parents=True, exist_ok=True); Image.fromarray(np.vstack(fx)).save(AS / "teste-abraco.jpg", quality=86); print("teste-abraco.jpg")


if __name__ == "__main__":
    a = sys.argv[1:]; {"lado": lambda: [lado(s) for s in a[1:]], "mede": mede, "abraco": abraco}[a[0]]()
