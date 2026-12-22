#!/usr/bin/env python3
"""Short 9:16 de cada filme: corte próprio, telas do jogo redesenhadas para a vertical, letra na tela.
uso: curto.py <menino|pai|mundo> [--trecho a b] [--saida arq.mp4]     lê roteiro/curto-<filme>.json"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import telas as T
T.L, T.A, T.MX, T.MY = 1080, 1920, 540, 700
import monta as M
from comum import RAIZ, SAIDA
from som import trilha
CREME, OURO, CINZA, RUIM, Q = T.CREME, T.OURO, T.CINZA, T.RUIM, T.QPS
C = 540


def convite(t, d, **k):
    i = T.fundo(t); q = max(.9, d - 1.0); f = T.rampa(t, q, q + .2); T.luz(i, C, 560, t, 1 - .45 * f, .9)
    for n, (s, c) in enumerate((("pai, terminei", CREME), ("o nosso jogo.", CREME), ("joga comigo?", OURO))): T.texto(i, s, C, 860 + n * 130, 118, c, letras=T.digita(t, .05 + n * .30, 44))
    T.texto(i, "não entregue", C, 1290, 92, RUIM, alfa=f, halo=.9); return i


def todos(t, d, **k):
    i = T.fundo(t); ok = d * .62; sel = t >= d * .32; T.luz(i, C, 560, t, 1, 1.0); T.texto(i, "CONVIDAR", C, 860, 84, CINZA)
    for n, (s, y) in enumerate((("pai", 1010), ("todo mundo", 1170))):
        on = (n == 1) == sel; T.texto(i, ("> " if on else "") + s, C, y, 148 if on else 118, (CREME if n == 1 and t >= ok and int(t * 16) % 2 else OURO) if on else CINZA, halo=.8 if on else .1)
    if t >= ok:
        r = (t - ok) / (d - ok); y, x = np.ogrid[0:T.A, 0:T.L]; dist = np.sqrt((x - C) ** 2 + (y - 560) ** 2).astype(np.float32)
        for k, g in ((1.0, .9), (.72, .5), (.46, .3)): i += (np.exp(-((dist - r * 1750 * k) / (26 + 60 * r)) ** 2) * g * (1 - .45 * r))[..., None] * (np.array(OURO, np.float32) / 255)
    return i


def noventa(t, d, **k):
    i = T.fundo(t); ya, yb = 1060, 330; T.luz(i, C, ya, t, 1, .9); p = T.rampa(t, d * .30, d * .42)
    y, x = np.ogrid[0:T.A, 0:T.L]; dist = np.sqrt((x - C) ** 2 + (y - ya) ** 2).astype(np.float32)
    for n in range(3): r = (t * .62 + n / 3) % 1; i += (np.exp(-((dist - r * 1100) / 9) ** 2) * .16 * (1 - r))[..., None] * (np.array(OURO, np.float32) / 255)
    if p < 1: T.texto(i, "SEM SINAL", C, 1360, 110, RUIM, alfa=(1 - p) * (.55 + .45 * (int(t * 5) % 2)))
    if p > 0:
        T.luz(i, C, yb, t + 1.1, p, .9)
        for n in range(18):
            if n / 18 < p * 1.05: yy = int(ya - 90 - (ya - yb - 180) * n / 18); i[yy - 16:yy, C - 4:C + 4] += np.array(OURO, np.float32) / 255 * .55
        T.texto(i, "JOGADOR MAIS PRÓXIMO", C, 1290, 88, alfa=p); T.texto(i, "90 METROS", C, 1450, 196, OURO, alfa=T.rampa(t, d * .40, d * .50), halo=.9)
    return i


def juntos(t, d, **k):
    i = T.fundo(t); k = T.rampa(t, 0, d * .5); s = 300 * (1 - k); g = 1 + 1.5 * np.exp(-((t - d * .5) / .16) ** 2)
    T.luz(i, C - s, 700, t, g if k < 1 else 1.5 * g, 1 + .5 * k); T.luz(i, C + s, 700, t, g * (1 - .6 * k), 1)
    T.texto(i, "NINGUÉM VENCE", C, 1080, 142, alfa=T.rampa(t, .1, .4), halo=.8); T.texto(i, "SOZINHO", C, 1230, 176, OURO, alfa=T.rampa(t, .1, .4), halo=.8); return i


def conectado(t, d, **k):
    i = T.fundo(t); c = d * .34; k = T.rampa(t, c - .35, c + .25); T.luz(i, C - 95 * k, 700, t, 1); T.luz(i, C + 95 + 600 * (1 - k), 700, t + .8, k); a = t >= c
    T.texto(i, "JOGADOR 2" if a else "AGUARDANDO", C, 1060, 172 if a else 130, OURO if a else CREME, halo=.8 + 1.4 * np.exp(-(t - c) * 5) if a else .5)
    T.texto(i, "CONECTADO" if a else "JOGADOR 2" + T.pontos(t), C, 1230, 172 if a else 150, OURO if a else CREME); return i


def fecho(t, d, **k):
    i = T.fundo(t); T.luz(i, C - 70, 480, t, 1, .9); T.luz(i, C + 70, 480, t + .8, 1, .9)
    T.texto(i, "Quem é o seu", C, 800, 128, alfa=T.rampa(t, .1, .5)); T.texto(i, "Jogador 2?", C, 970, 206, OURO, alfa=T.rampa(t, .4, .9), halo=.8)
    T.texto(i, "Filme completo aqui no canal.", C, 1200, 72, CREME, alfa=T.rampa(t, 1.3, 1.8), halo=.2)
    T.texto(i, "O guia e o kit para fazer o seu", C, 1330, 62, CINZA, alfa=T.rampa(t, 1.8, 2.3), halo=.1); T.texto(i, "estão grátis no inema.club", C, 1410, 62, CINZA, alfa=T.rampa(t, 1.8, 2.3), halo=.1); return i


TELAS = {"U02": convite, "U03": todos, "U04": noventa, "U05": juntos, "U06": conectado, "U07": fecho}


def dividido(arq, de, vel, n, centros):
    """Plano aberto na vertical: duas metades 9:8, cada uma seguindo uma pessoa. centros = [[x, y] de cima, [x, y] de baixo] em fração do quadro."""
    v = "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if vel < .97 else "fps=24"; z = .56     # altura do recorte
    par = "".join(f"[p{k}]crop=ih*{z}*1.125:ih*{z}:min(max(iw*{x}-ih*{z}*0.5625\\,0)\\,iw-ih*{z}*1.125):min(max(ih*{y}-ih*{z}*0.5\\,0)\\,ih-ih*{z}),scale=1080:956:flags=lanczos[q{k}];" for k, (x, y) in enumerate(centros))
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{de:.3f}", "-i", str(arq), "-filter_complex", f"[0:v]setpts=(PTS-STARTPTS)/{vel},{v},split[p0][p1];{par}[q0]pad=1080:964:0:0:black[c];[c][q1]vstack", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    yield from le(cmd, n, arq)


def quadros(arq, de, vel, n, foco):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{de:.3f}", "-i", str(arq), "-vf", f"setpts=(PTS-STARTPTS)/{vel},{'minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if vel < .97 else 'fps=24'},scale=-2:1920:flags=lanczos,crop=1080:1920:(iw-1080)*{foco}:0", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    yield from le(cmd, n, arq)


def le(cmd, n, arq):
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE); u = None
    for _ in range(n):
        b = p.stdout.read(1080 * 1920 * 3)
        if len(b) == 1080 * 1920 * 3: u = np.frombuffer(b, np.uint8).reshape(1920, 1080, 3)
        if u is None: raise SystemExit(f"clipe sem quadro: {arq}")
        yield u
    p.stdout.close(); p.wait()


def escreve(img, linhas, t, d):
    """linhas = [[texto, y, tamanho, "ouro"|"creme", entra_em]]"""
    for s, y, tam, cor, em in linhas:
        while T.fonte(tam).getlength(s) > 960: tam -= 4                 # nunca encosta na borda
        a = T.rampa(t, em, em + .18) * (1 - T.rampa(t, d - .2, d))
        if a <= 0: continue
        som = np.zeros((T.A, T.L, 3), np.float32); T.texto(som, s, C, y, tam, (255, 255, 255), "c", a, 0); img[:] = img * (1 - .82 * M.cv2.GaussianBlur(som, (0, 0), 20)); T.texto(img, s, C, y, tam, OURO if cor == "ouro" else CREME, "c", a, .5)


def monta(filme, saida, trecho=None):
    D = json.loads((RAIZ / "roteiro" / f"curto-{filme}.json").read_text()); t = 0
    for it in D["itens"]: it["ini"] = t; t += it["dur"]
    saida = Path(saida); saida.parent.mkdir(parents=True, exist_ok=True); wav = saida.with_suffix(".wav"); trilha(D, SAIDA / "musica" / D["musica"], t, wav)
    a, b = trecho or (0, t); cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(Q), "-i", "-", "-ss", str(a), "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", str(saida)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); n0 = 0
    for it in D["itens"]:
        n, i = round(it["dur"] * Q), it["id"]
        if it["ini"] + it["dur"] <= a or it["ini"] >= b: n0 += n; continue
        fr = (T.acaba(TELAS[i](k / Q, it["dur"]), n0 + k) for k in range(n)) if i.startswith("U") else (M.grade(q, n0 + k) for k, q in enumerate((dividido if "divide" in it else quadros)(SAIDA / D["motor"] / f"{i}.mp4", it.get("de", 0), it.get("vel", 1), n, it.get("divide") or it.get("foco", .5))))
        for k, q in enumerate(fr):
            s = k / Q; q = np.clip(q, 0, 1)
            if i == "S16": v = T.rampa(s, .1, it["dur"] * .78) ** 6; escreve(q, [["JOGADORES ONLINE", 1290, 104, "creme", -1], [f"{int(2 + 7_999_999_998 * v):,}".replace(",", "."), 1440, 176, "ouro", -1]], s, it["dur"])
            escreve(q, it.get("txt", []), s, it["dur"])
            if not i.startswith("U") and not it.get("txt") and i != "S16":
                for ini, fim, *vs in D.get("letra", []):
                    if ini <= it["ini"] + s < fim: escreve(q, [[v, (925 if "divide" in it else 1370) + 104 * j, 96, "creme", -1] for j, v in enumerate(vs)], 1, 9)
            if (f := it.get("clarao")) and k > n - f * Q: z = T.suave(1 - (n - k) / (f * Q)); q = q * (1 - z) + np.array([1, .93, .70], np.float32) * z
            p.stdin.write((np.clip(q, 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        n0 += n
    p.stdin.close(); p.wait(); print(saida, f"{t:.1f}s", "rc", p.returncode)


if __name__ == "__main__":
    a = sys.argv[1:]; tr = tuple(map(float, a[a.index("--trecho") + 1:a.index("--trecho") + 3])) if "--trecho" in a else None
    monta(a[0], a[a.index("--saida") + 1] if "--saida" in a else SAIDA / "entrega" / f"short-{a[0]}.mp4", tr)
