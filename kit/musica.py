#!/usr/bin/env python3
"""Músicas no Suno pela Kie.  uso: musica.py saldo | envia <id> | colhe <id>   (id = kling, agnes, magnific)
Cada envio gasta crédito e devolve variações da mesma música; a resposta crua fica em musica/<id>/cru antes de tudo."""
import json, sys, time
from comum import SAIDA, baixar, chave, cru, http, roteiro

API = "https://api.kie.ai/api/v1"
cab = lambda: {"Authorization": "Bearer " + chave("KIE_API_KEY")}


def saldo():
    return http(f"{API}/chat/credit", cab=cab(), tentativas=3)[1].get("data")


def envia(mid):
    d = roteiro("musicas.json"); m = next(x for x in d["musicas"] if x["id"] == mid)
    corpo = {"model": "ai-music-api/generate", "callBackUrl": "https://example.com/kie-callback", "input": {
        "custom_mode": True, "instrumental": False, "model": d["modelo"], "title": m["titulo"], "style": m["estilo"],
        "lyrics": m["letra"], "negative_tags": m["negativo"], "vocal_gender": m["voz"], "duration": d["duracao_s"],
        "style_weight": 0.75, "weirdness_constraint": 0.35}}
    st, r = http(f"{API}/jobs/createTask", corpo, cab(), timeout=90)
    f = cru(SAIDA / "musica" / mid, "envio", {"status": st, "pedido": corpo, "resposta": r})
    tid = (r.get("data") or {}).get("taskId")
    print(mid, st, "task", tid, "" if tid else str(r)[:300], f.name)
    if tid:
        (SAIDA / "musica" / mid / "tasks.txt").open("a").write(tid + "\n")
    return tid


def colhe(mid, teto=900):
    pasta = SAIDA / "musica" / mid; ids = (pasta / "tasks.txt").read_text().split(); t0 = time.time(); falta = set(ids)
    while falta and time.time() - t0 < teto:
        for tid in sorted(falta):
            _, r = http(f"{API}/jobs/recordInfo?taskId={tid}", cab=cab(), tentativas=3)
            d = r.get("data") or {}; est = str(d.get("state") or d.get("status") or "")
            if est.lower() in ("success", "fail", "failed"):
                cru(pasta, "resultado", r); falta.discard(tid)
                res = d.get("resultJson"); res = json.loads(res) if isinstance(res, str) and res else (res or {})
                faixas = [x for x in achar(res) if str(x.get("audio_url") or x.get("audioUrl") or "").startswith("http")]
                urls = [(x.get("audio_url") or x.get("audioUrl"), x.get("duration")) for x in faixas] or [(u, None) for u in (res.get("resultUrls") or [])]
                for i, (u, dur) in enumerate(urls, 1):
                    print(mid, est, baixar(u, pasta / f"{mid}-{tid[-5:]}-{i}.mp3").name, dur)
                if not urls:
                    print(mid, est, "SEM FAIXA", str(d.get("failMsg") or r)[:300])
        if falta:
            time.sleep(12)
    print(mid, "fim", "pendentes:", sorted(falta))


def achar(o):
    if isinstance(o, dict):
        if "audio_url" in o or "audioUrl" in o:
            yield o
        for v in o.values():
            yield from achar(v)
    elif isinstance(o, list):
        for v in o:
            yield from achar(v)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["saldo"]: print(saldo())
    elif len(a) == 2 and a[0] == "envia": envia(a[1])
    elif len(a) == 2 and a[0] == "colhe": colhe(a[1])
    else: raise SystemExit(__doc__)
