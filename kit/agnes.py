#!/usr/bin/env python3
"""Clipes no Agnes (agnes-video-2.5-flash, US$ 0). uso: agnes.py envia|colhe|tudo [S01 S02 ...]
Quadro inicial em base64, modo keyframe; a proporção sai da imagem. Reveza as chaves e respeita 6 pedidos/min por chave."""
import base64, io, json, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
from comum import SAIDA, baixar, chave, cru, http, roteiro

API = "https://apihub.agnes-ai.com/v1/videos"; PASTA = SAIDA / "agnes"
LIVRE = {}                                       # chave -> quando pode pedir de novo
CHAVES = ["AGNES_API_KEY", "AGNES_API_KEY_2", "AGNES_API_KEY_3", "AGNES_API_KEY_4"]


def tem(nome):
    try: return bool(chave(nome))
    except SystemExit: return False


CHAVES = [k for k in CHAVES if tem(k)] or CHAVES[:1]     # só as preenchidas: uma chave basta


def quadro(sid):
    im = Image.open(SAIDA / "quadros" / f"{sid}.png").convert("RGB").resize((1280, 720), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=95); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def envia(c, n):
    sid = c["id"]; reg = PASTA / f"{sid}.task"
    if (PASTA / f"{sid}.mp4").exists() or reg.exists():
        return sid, "ja enviado"
    seg = str(max(4, min(12, c["gera_s"])))
    corpo = {"model": "agnes-video-2.5-flash", "prompt": c["movimento"], "mode": "keyframe", "first_frame": quadro(sid), "seconds": seg}
    for t in range(400):
        agora = time.time(); livres = [k for k in CHAVES if LIVRE.get(k, 0) <= agora] or [min(CHAVES, key=lambda x: LIVRE.get(x, 0))]
        k = livres[(n + t) % len(livres)] if CHAVES[0] not in livres else CHAVES[0]      # a chave principal primeiro
        time.sleep(max(0, LIVRE.get(k, 0) - time.time()))
        st, r = http(API, corpo, {"Authorization": "Bearer " + chave(k)}, timeout=120)
        tid = r.get("task_id") or r.get("id") or (r.get("data") or {}).get("task_id")
        if st == 200 and tid:
            cru(PASTA, f"{sid}-envio", {**r, "_chave": k, "_seg": seg}); reg.write_text(json.dumps({"task": tid, "chave": k, "t": time.time(), "tentativas": t + 1})); return sid, f"enviado {seg}s {k} tentativa {t+1}"
        if st == 400:
            cru(PASTA, f"{sid}-recusa", r); return sid, "RECUSADO " + str(r)[:300]
        m = re.search(r"Try again after (\d\d):(\d\d):(\d\d)", str(r))                 # cota do dia: 1 pedido a cada 5 min (hora UTC)
        g = time.gmtime(); falta = ((int(m[1]) - g.tm_hour) * 3600 + (int(m[2]) - g.tm_min) * 60 + int(m[3]) - g.tm_sec) % 86400 if m else 0
        LIVRE[k] = time.time() + (min(falta + 3, 1800) if m else 25)
    return sid, "FALHOU fila cheia"


def colhe(sid):
    reg = PASTA / f"{sid}.task"; alvo = PASTA / f"{sid}.mp4"
    if alvo.exists() or not reg.exists():
        return sid, "pronto" if alvo.exists() else "sem envio"
    d = json.loads(reg.read_text()); st, r = http(f"{API}/{d['task']}", cab={"Authorization": "Bearer " + chave(d["chave"])}, tentativas=3)
    e = str(r.get("status") or (r.get("data") or {}).get("status") or "")
    if e in ("completed", "succeeded", "success"):
        cru(PASTA, f"{sid}-fim", r); u = acha_url(r)
        baixar(u, alvo); return sid, f"baixado em {(time.time()-d['t'])/60:.1f} min"
    if e in ("failed", "error", "cancelled"):
        cru(PASTA, f"{sid}-falha", r); reg.rename(PASTA / f"{sid}.task.falhou-{int(time.time())}"); return sid, "FALHOU " + str(r)[:300]
    return sid, f"{e or st} {r.get('progress', '')}"


def acha_url(o):
    if isinstance(o, str):
        return o if o.startswith("http") and ".mp4" in o else None
    for v in (o.values() if isinstance(o, dict) else o if isinstance(o, list) else []):
        if u := acha_url(v): return u


if __name__ == "__main__":
    PASTA.mkdir(parents=True, exist_ok=True); a = [x for x in sys.argv[1:] if x != "--fila"] or ["tudo"]
    D = {c["id"]: c for c in roteiro("cenas.json")}; C = [D[i] for i in (a[1:] or D)]; t0 = time.time()
    if a[0] in ("envia", "tudo"):
        with ThreadPoolExecutor(1 if "--fila" in sys.argv else 4) as ex:
            for r in ex.map(lambda x: envia(x[1], x[0]), enumerate(C)): print(*r, flush=True)
    while a[0] in ("colhe", "tudo"):
        R = [colhe(c["id"]) for c in C]; falta = [r for r in R if not (r[1].startswith(("pronto", "baixado", "sem envio", "FALHOU")))]
        for r in R:
            if r[1].startswith(("baixado", "FALHOU")): print(*r, flush=True)
        if a[0] == "colhe" or not falta or time.time() - t0 > 5400: print(f"{len(C)-len(falta)}/{len(C)}", falta[:4], flush=True); break
        time.sleep(30)
