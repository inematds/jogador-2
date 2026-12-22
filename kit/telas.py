#!/usr/bin/env python3
"""As telas do jogo, desenhadas em código (nunca pela IA). Cada tela é uma função do tempo: mesma entrada, mesmo quadro.
uso: telas.py amostra <pasta>   → um PNG por tela, para conferir texto e desenho"""
import sys
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

L, A, QPS = 1920, 1080, 24
FONTE = str(Path(__file__).parent / "fontes/Jersey10-Regular.ttf")
CREME, OURO, CINZA, RUIM = (244, 241, 232), (250, 204, 21), (122, 134, 158), (239, 98, 98)
suave = lambda x: float(np.clip(x, 0, 1)) ** 2 * (3 - 2 * float(np.clip(x, 0, 1)))
rampa = lambda t, a, b: suave((t - a) / max(b - a, 1e-6))


@lru_cache(None)
def fonte(tam):
    return ImageFont.truetype(FONTE, round(tam * 1.24))


@lru_cache(None)
def brilho(r):
    y, x = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32); d = np.sqrt(x * x + y * y) / r
    g = np.exp(-(d * 7) ** 2) * 1.0 + np.exp(-(d * 3.0) ** 2) * .34 + np.exp(-(d * 1.55) ** 2) * .10
    return (g * np.clip((1 - d) / .35, 0, 1))[..., None].astype(np.float32)


def soma(img, spr, cx, cy, cor, ganho):
    h, w = spr.shape[:2]; x0, y0 = int(cx) - w // 2, int(cy) - h // 2
    xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + w, L), min(y0 + h, A)
    if xa < xb and ya < yb:
        img[ya:yb, xa:xb] += spr[ya - y0:yb - y0, xa - x0:xb - x0] * (np.array(cor, np.float32) / 255 * ganho)


def luz(img, x, y, t=0, forca=1.0, tam=1.0, cor=OURO):
    """Uma pessoa no jogo: miolo de pixel e halo que respira."""
    resp = 1 + .07 * np.sin(t * 2 * np.pi / 2.6)
    soma(img, brilho(int(330 * tam)), x, y, cor, .95 * forca * resp)
    b = max(3, int(8 * tam)); c = np.array([1, .97, .86], np.float32) * forca
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        xa, ya = int(x + dx * b - b / 2), int(y + dy * b - b / 2)
        if 0 <= xa < L - b and 0 <= ya < A - b: img[ya:ya + b, xa:xa + b] = np.maximum(img[ya:ya + b, xa:xa + b], c)


NEVE = np.random.default_rng(24).random((150, 5)).astype(np.float32)


def fundo(t):
    y = np.linspace(0, 1, A, dtype=np.float32)[:, None, None]
    img = np.repeat((1 - y) * np.array([.016, .024, .052], np.float32) + y * np.array([.028, .040, .078], np.float32), L, 1).copy()
    for x, y0, v, s, a in NEVE:
        p = 4 if s < .7 else 6
        yy = int(((y0 + t * (.018 + .05 * v)) % 1) * A) // p * p; xx = int((x + .006 * np.sin(t * .8 + a * 9)) % 1 * (L - p)) // p * p
        img[yy:yy + p, xx:xx + p] += .05 + .20 * a
    return img


def texto(img, s, x, y, tam, cor=CREME, alinha="c", alfa=1.0, halo=.55, letras=None):
    """letras = quantas já foram digitadas; o alinhamento usa a frase inteira, então nada anda enquanto digita."""
    if alfa <= 0 or not s: return
    f = fonte(tam); caixa = f.getbbox(s); w = caixa[2]
    x0 = x - w // 2 if alinha == "c" else x - w if alinha == "d" else x
    m = Image.new("L", (L, tam * 2), 0); ImageDraw.Draw(m).text((x0, tam // 6), s if letras is None else s[:max(0, letras)], font=f, fill=255)
    a = np.asarray(m, np.float32) / 255; y0 = int(y - tam * .85); ya, yb = max(y0, 0), min(y0 + a.shape[0], A)
    a = a[ya - y0:yb - y0]; g = cv2.GaussianBlur(a, (0, 0), tam * .28) * halo; c = np.array(cor, np.float32) / 255
    r = img[ya:yb]; r += g[..., None] * c * .8 * alfa; r[:] = r * (1 - a[..., None] * alfa) + c * a[..., None] * alfa


@lru_cache(None)
def _tubo():
    y, x = np.mgrid[0:A, 0:L].astype(np.float32); u, v = x / L * 2 - 1, y / A * 2 - 1; k = 1 + .022 * (u * u + v * v)
    vin = np.clip(1.06 - .30 * (u ** 2 * .8 + v ** 2) ** 1.25, 0, 1)[..., None]
    return (u * k * .985 + 1) * L / 2, (v * k * .985 + 1) * A / 2, vin * (1 - .055 * (np.arange(A) % 4 < 2))[:, None, None].astype(np.float32)


def acaba(img, n=0):
    mx, my, vin = _tubo(); img = cv2.remap(img, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR)
    img[:, 2:, 0], img[:, :-2, 2] = img[:, :-2, 0].copy(), img[:, 2:, 2].copy()
    return np.clip(img * vin + np.random.default_rng(n).normal(0, .008, (A, L, 1)).astype(np.float32), 0, 1)


digita = lambda t, ini, cps=22: int(max(0, (t - ini) * cps))
pontos = lambda t: "." * (int(t * 2.2) % 4)
MX, MY = L // 2, 430


def aguarda(t, d):                                   # U01 e a volta em S17
    i = fundo(t); luz(i, MX, MY, t, rampa(t, 0, .5)); s = "AGUARDANDO JOGADOR 2"
    texto(i, s, MX, 790, 100, letras=digita(t, .25)); w = fonte(100).getbbox(s)[2]
    if digita(t, .25) > len(s): texto(i, pontos(t), MX + w // 2 + 12, 790, 100, OURO, "e")
    texto(i, "1 jogador online", MX, 905, 52, CINZA, alfa=rampa(t, 1.0, 1.4)); return i


def convite(t, d, parte=None):                       # U02: inteira, ou em duas partes ("a" digita, "b" não entregue)
    i = fundo(t); tk = 99 if parte == "b" else t; q = {"a": 99, "b": .30}.get(parte, d - 1.15); k = rampa(t, q, q + .2)
    luz(i, 330, 420, t, 1 - .45 * k, .62); a, b = "pai, terminei o nosso jogo.", "joga comigo?"
    texto(i, a, 520, 400, 90, alinha="e", letras=digita(tk, .1, 26)); texto(i, b, 520, 520, 90, OURO, "e", letras=digita(tk, 1.15, 20))
    texto(i, "não entregue", 520, 650, 58, RUIM, "e", alfa=k, halo=.9)
    if k > 0:
        c = np.array(RUIM, np.float32) / 255 * k
        for q in range(-3, 4):
            for s in (1, -1): i[628 + q * 7:635 + q * 7, 440 + s * q * 7:447 + s * q * 7] = c
    return i


def todos(t, d):                                     # U03: o convite muda e a luz vira onda (casa com a cidade em S05)
    i = fundo(t); tr, ok = d * .42, d * .70; sel = t >= tr; texto(i, "CONVIDAR", 560, 330, 60, CINZA, "e")
    for n, (s, y) in enumerate((("pai", 480), ("todo mundo", 620))):
        on = (n == 1) == sel; piscando = t >= ok and n == 1 and int(t * 16) % 2
        texto(i, s, 640, y, 104, (OURO if on else CINZA) if not piscando else CREME, "e", halo=.8 if on else .1)
        if on: texto(i, ">", 560, y, 104, OURO, "e")
    luz(i, 1420, 520, t, 1, .8)
    if t >= ok:
        r = (t - ok) / (d - ok); y, x = np.ogrid[0:A, 0:L]; dist = np.sqrt((x - 1420) ** 2 + (y - 520) ** 2).astype(np.float32)
        for k, g in ((1.0, .9), (.72, .5), (.46, .3)):
            i += (np.exp(-((dist - r * 1750 * k) / (26 + 60 * r)) ** 2) * g * (1 - .45 * r))[..., None] * (np.array(OURO, np.float32) / 255)
    return i


def noventa(t, d):                                   # U04: o jogador mais próximo é o inimigo
    i = fundo(t); xa, xb = 470, 1450; luz(i, xa, 470, t, 1, .8); p = rampa(t, d * .40, d * .52)
    if p < 1: texto(i, "SEM SINAL", MX, 250, 66, RUIM, alfa=(1 - p) * (.55 + .45 * (int(t * 5) % 2)))
    y, x = np.ogrid[0:A, 0:L]; dist = np.sqrt((x - xa) ** 2 + (y - 470) ** 2).astype(np.float32)
    for k in range(3):
        r = ((t * .62 + k / 3) % 1); i += (np.exp(-((dist - r * 1150) / 9) ** 2) * .16 * (1 - r))[..., None] * (np.array(OURO, np.float32) / 255)
    if p > 0:
        luz(i, xb, 470, t + 1.1, p, .8)
        for n in range(24):
            if n / 24 < p * 1.05: xx = int(xa + 80 + (xb - xa - 160) * n / 24); i[466:474, xx:xx + 16] += np.array(OURO, np.float32) / 255 * .55
        texto(i, "JOGADOR MAIS PRÓXIMO", MX, 715, 78, alfa=p); texto(i, "90 METROS", MX, 860, 160, OURO, alfa=rampa(t, d * .50, d * .60), halo=.9)
    return i


def juntos(t, d):                                    # U05: duas luzes viram uma
    i = fundo(t); k = rampa(t, 0, d * .5); s = 330 * (1 - k); g = 1 + 1.5 * np.exp(-((t - d * .5) / .16) ** 2)
    luz(i, MX - s, MY, t, g if k < 1 else 1.5 * g, .85 + .5 * k); luz(i, MX + s, MY, t, g * (1 - .6 * k), .85)
    texto(i, "NINGUÉM VENCE SOZINHO", MX, 800, 116, alfa=rampa(t, .1, .4), halo=.8); return i


def conectado(t, d):                                 # U06: a última tela responde a primeira
    i = fundo(t); c = d * .34; k = rampa(t, c - .35, c + .25); luz(i, MX - 95 * k, MY, t, 1); luz(i, MX + 95 + 900 * (1 - k), MY, t + .8, k)
    if t < c:
        s = "AGUARDANDO JOGADOR 2"; texto(i, s, MX, 790, 100); texto(i, pontos(t), MX + fonte(100).getbbox(s)[2] // 2 + 12, 790, 100, OURO, "e")
    else: texto(i, "JOGADOR 2 CONECTADO", MX, 790, 122, OURO, halo=.8 + 1.4 * np.exp(-(t - c) * 5))
    return i


def fecho(t, d):                                     # U07
    i = fundo(t); luz(i, MX - 62, 300, t, 1, .72); luz(i, MX + 62, 300, t + .8, 1, .72)
    texto(i, "Neste Natal,", MX, 530, 92, alfa=rampa(t, .3, .9)); texto(i, "seja o Jogador 2 de alguém.", MX, 665, 124, OURO, alfa=rampa(t, .9, 1.6), halo=.7)
    texto(i, "um filme do inema.club", MX, 910, 50, CINZA, alfa=rampa(t, 2.2, 2.9), halo=.2); i *= 1 - rampa(t, d - .8, d); return i


TELAS = {"U01": aguarda, "U02": convite, "U03": todos, "U04": noventa, "U05": juntos, "U06": conectado, "U07": fecho}


def tela(nome, t, d, n=0, **k):
    return acaba(TELAS[nome](t, d, **k), n)


# legendas do jogo por cima das cenas: (texto, tamanho, cor)
def sobre(img, nome, t, d):
    """Escreve na cena, em img float 0..1, com sombra para ler em qualquer fundo."""
    def linha(s, y, tam, cor, a, letras=None, x=130, al="e"):
        if a <= 0: return
        som = np.zeros((A, L, 3), np.float32); texto(som, s, x, y, tam, (255, 255, 255), al, a, 0, letras=letras)
        img[:] = img * (1 - .75 * cv2.GaussianBlur(som, (0, 0), 16)); texto(img, s, x, y, tam, cor, al, a, .5, letras=letras)
    sai = 1 - rampa(t, d - .35, d)
    if nome == "S01":
        linha("24 DE DEZEMBRO, 23:50", 845, 76, CREME, sai, digita(t, .2, 26)); linha("EM 10 MINUTOS, A GUERRA COMEÇA", 965, 100, OURO, sai, digita(t, 1.1, 32))
    elif nome == "S15":
        linha("00:00", 845, 76, CREME, rampa(t, d * .35, d * .42) * sai); linha("A GUERRA NÃO COMEÇOU", 965, 100, OURO, rampa(t, d * .48, d * .58) * sai)
    elif nome == "S16":
        k = rampa(t, .1, d * .78) ** 6; n = int(2 + 7_999_999_998 * k)
        linha("JOGADORES ONLINE", 835, 76, CREME, rampa(t, 0, .3) * sai); linha(f"{n:,}".replace(",", "."), 975, 128, OURO, rampa(t, 0, .3) * sai)
    elif nome == "S17":
        linha("AGUARDANDO JOGADOR 2", 975, 72, CREME, rampa(t, .9, 1.3) * sai * (1 if int(t * 1.6) % 2 == 0 or t < 1.9 else .35), None, L - 120, "d")
    return img


if __name__ == "__main__":
    P = Path(sys.argv[2]); P.mkdir(parents=True, exist_ok=True)
    for n, d, ts in (("U01", 3, 2.4), ("U02", 3.2, 2.9), ("U03", 2.6, 2.15), ("U04", 3.5, 2.8), ("U05", 2.2, .7), ("U06", 2.6, 1.6), ("U07", 5, 3.3)):
        cv2.imwrite(str(P / f"{n}.png"), (tela(n, ts, d)[..., ::-1] * 255).astype(np.uint8)); print(n)
