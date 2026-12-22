#!/usr/bin/env python3
"""Monta um filme: cenas dos motores + telas do jogo + música, num passo só.
uso: monta.py <menino|pai|mundo> [--animatico] [--saida arq.mp4] [--trecho ini fim]
Lê roteiro/corte-<filme>.json. --animatico usa os quadros parados (para acertar o ritmo antes de gastar)."""
import json, subprocess, sys
from pathlib import Path
import cv2, numpy as np
import telas
from comum import RAIZ, SAIDA
from som import trilha

L, A, QPS = telas.L, telas.A, telas.QPS
CURVA = np.interp(np.arange(256) / 255, [0, .06, .25, .5, .75, 1], [0, .042, .235, .505, .775, 1]).astype(np.float32)


def grade(q, n):
    """Mesmo acabamento para os três: contraste de cinema, brilho nas luzes, grão fino, vinheta."""
    x = CURVA[q].astype(np.float32); lum = x.mean(2, keepdims=True); x = lum + (x - lum) * 1.06
    p = cv2.resize(np.clip(x - .70, 0, None), (L // 4, A // 4), interpolation=cv2.INTER_AREA); x += cv2.resize(cv2.GaussianBlur(p, (0, 0), 9), (L, A)) * .75
    v = _vinheta(); g = np.random.default_rng(n).normal(0, .010, (A // 2, L // 2)).astype(np.float32)
    return x * v + cv2.resize(g, (L, A))[..., None]


_v = None
def _vinheta():
    global _v
    if _v is None:
        y, x = np.mgrid[-1:1:A * 1j, -1:1:L * 1j]; _v = np.clip(1.03 - .20 * (x * x * .7 + y * y), 0, 1)[..., None].astype(np.float32)
    return _v


def quadros_clipe(arq, de, vel, n):
    """n quadros a partir de `de` segundos, na velocidade pedida; se o clipe acaba, segura o último."""
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{de:.3f}", "-i", str(arq), "-vf", f"setpts=(PTS-STARTPTS)/{vel},{'minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if vel < .97 else 'fps=24'},scale={L}:{A}:force_original_aspect_ratio=increase:flags=lanczos,crop={L}:{A}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE); ult = None
    for _ in range(n):
        b = p.stdout.read(L * A * 3)
        if len(b) == L * A * 3: ult = np.frombuffer(b, np.uint8).reshape(A, L, 3)
        if ult is None: raise SystemExit(f"clipe sem quadro: {arq} em {de}s")
        yield ult
    p.stdout.close(); p.wait()


def quadros_foto(arq, n, dur):
    im = cv2.cvtColor(cv2.resize(cv2.imread(str(arq)), (L, A), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
    for k in range(n):
        z = 1 + .05 * k / max(1, dur * QPS); M = np.float32([[z, 0, (1 - z) * L / 2], [0, z, (1 - z) * A / 2]]); yield cv2.warpAffine(im, M, (L, A))


def fonte(it, motor, anim, extra, n0):
    n = round(it["dur"] * QPS) + extra; i = it["id"]
    if i.startswith("U"):
        for k in range(n): yield telas.tela(i, k / QPS, it["dur"], n0 + k, **({"parte": it["parte"]} if "parte" in it else {}))
        return
    clipe = SAIDA / motor / f"{it.get('clipe', i)}.mp4"
    fr = quadros_foto(SAIDA / "quadros" / f"{i}.png", n, it["dur"]) if anim else quadros_clipe(clipe, it.get("de", 0), it.get("vel", 1), n)
    for k, q in enumerate(fr): yield np.clip(telas.sobre(grade(q, n0 + k), i, k / QPS, it["dur"]), 0, 1)


def monta(filme, saida, anim=False, trecho=None, motor=None):
    C = json.loads((RAIZ / "roteiro" / f"corte-{filme}.json").read_text()); itens = C["itens"]; motor = motor or C["motor"]; saida = Path(saida); saida.parent.mkdir(parents=True, exist_ok=True)
    wav = saida.with_suffix(".wav"); t = 0
    for it in itens: it["ini"] = t; t += it["dur"]
    usa = [i for i in itens if not i["id"].startswith("U") and not (trecho and (i["ini"] + i["dur"] <= trecho[0] or i["ini"] >= trecho[1]))]
    falta = sorted({c for i in usa if not (SAIDA / motor / f"{(c := i.get('clipe', i['id']))}.mp4").exists()})
    if falta and not anim: raise SystemExit(f"faltam clipes em {SAIDA / motor}: {' '.join(falta)}. Gere os clipes ou use --animatico, que monta com os quadros parados.")
    trilha(C, SAIDA / "musica" / C["musica"], t, wav)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L}x{A}", "-r", str(QPS), "-i", "-", "-i", str(wav)]
    if trecho: cmd[-2:] = ["-ss", str(trecho[0]), "-i", str(wav)]
    cmd += ["-c:v", "libx264", "-preset", "veryfast" if anim else "slow", "-crf", "23" if anim else "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", str(saida)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); n0 = 0; cauda = None
    for j, it in enumerate(itens):
        prox = itens[j + 1] if j + 1 < len(itens) else {}; ex = round(prox.get("funde", 0) * QPS); n = round(it["dur"] * QPS); nova = []
        if trecho and (it["ini"] + it["dur"] <= trecho[0] or it["ini"] >= trecho[1]): n0 += n; cauda = None; continue
        for k, q in enumerate(fonte(it, motor, anim, ex, n0)):
            if k >= n: nova.append(q.copy()); continue
            if cauda and k < len(cauda): a = telas.suave((k + 1) / (len(cauda) + 1)); q = cauda[k] * (1 - a) + q * a
            if (e := it.get("entra_preto")) and k < e * QPS: q = q * telas.suave(k / (e * QPS))
            if (s := it.get("sai_preto")) and k > n - s * QPS: q = q * telas.suave((n - k) / (s * QPS))
            if (f := it.get("clarao")) and k > n - f * QPS: a = telas.suave(1 - (n - k) / (f * QPS)); q = q * (1 - a) + np.array([1, .93, .70], np.float32) * a
            p.stdin.write((np.clip(q, 0, 1) * 255 + .5).astype(np.uint8).tobytes())
        cauda = nova; n0 += n
    p.stdin.close(); p.wait(); print(saida, f"{t:.1f}s", "rc", p.returncode)


if __name__ == "__main__":
    a = sys.argv[1:]; m = a[0]; an = "--animatico" in a; s = a[a.index("--saida") + 1] if "--saida" in a else SAIDA / ("montagem" if an else "entrega") / f"{m}{'-animatico' if an else ''}.mp4"
    tr = tuple(map(float, a[a.index("--trecho") + 1:a.index("--trecho") + 3])) if "--trecho" in a else None; monta(m, s, an, tr, a[a.index("--motor") + 1] if "--motor" in a else None)
