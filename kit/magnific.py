#!/usr/bin/env python3
"""Clipes no Magnific pelo MCP, sem script de API: cada passo é um `claude -p` que só pode usar o MCP do Magnific.
uso: magnific.py sobe [S01 ...] | gera <plano.json> [paralelo] [--de-novo] | baixa | saldo
plano.json = [{"id":"S19","slug":"bytedance-seedance-pro-2.6","res":"1080p","seg":5,"nome":"S19"}]
Regra: UMA geração paga por chamada, resposta crua gravada antes de ler; o que já tem id não é gerado de novo.
Cena que falhou é avisada e só volta a ser pedida com --de-novo."""
import fcntl, io, json, os, re, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
from comum import RAIZ, SAIDA, baixar, roteiro

P = SAIDA / "magnific"; CRU = P / "cru"; IDS = P / "ids.json"
MCP = json.dumps({"mcpServers": {"magnific": {"type": "http", "url": "https://mcp.magnific.com"}}})


def le(f): return json.loads(f.read_text()) if f.exists() else {}
def poe(f, k, v):
    with open(str(f) + ".trava", "w") as tr:                        # várias gerações em paralelo gravam no mesmo arquivo
        fcntl.flock(tr, fcntl.LOCK_EX); d = le(f); d[k] = v; f.write_text(json.dumps(d, indent=1, ensure_ascii=False))


def pede(nome, texto, modelo="haiku", teto=170):
    """Devolve os resultados das ferramentas, na ordem: [(ferramenta, entrada, texto)]."""
    CRU.mkdir(parents=True, exist_ok=True); arq = CRU / f"{nome}-{time.strftime('%H%M%S')}-{os.getpid()}.jsonl"
    amb = dict(os.environ)
    if os.environ.get("JOGADOR2_CLAUDE_PADRAO"): amb.pop("CLAUDE_CONFIG_DIR", None); amb["LONGRUN_AVISOS"] = "0"      # quem tem o MCP em outra conta
    with open(arq, "w") as f:
        try:
            subprocess.run(["claude", "-p", texto, "--model", modelo, "--output-format", "stream-json", "--verbose", "--allowedTools",
                            "mcp__magnific,ToolSearch", "--strict-mcp-config", "--mcp-config", MCP], stdout=f, stderr=subprocess.DEVNULL, env=amb,
                           timeout=teto, cwd=RAIZ)
        except subprocess.TimeoutExpired: pass
    usos, saida = {}, []
    for l in arq.read_text().splitlines():
        try: c = (json.loads(l).get("message") or {}).get("content")
        except ValueError: continue
        for x in c if isinstance(c, list) else []:
            if x.get("type") == "tool_use": usos[x["id"]] = (x["name"], x["input"])
            elif x.get("type") == "tool_result":
                t = x.get("content"); t = t if isinstance(t, str) else "".join(y.get("text", "") for y in t if isinstance(y, dict))
                saida.append((*usos.get(x["tool_use_id"], ("?", {})), t))
    return [s for s in saida if s[0].startswith("mcp__magnific")]


def sobe(ids):
    falta = [i for i in ids if i not in le(IDS)]
    if not falta: return print("nada a subir")
    R = pede("pede-envio", f"Load and call mcp__magnific__creations_request_upload exactly once with mimeType=image/png and count={len(falta)}. Then answer only: ok")
    ups = json.loads(R[-1][2]).get("uploads", [])
    if len(ups) < len(falta): return print("ERRO envio:", R[-1][2][:700])
    def put(k):
        im = Image.open(SAIDA / "quadros" / f"{falta[k]}.png").convert("RGB").resize((1920, 1080), Image.LANCZOS); b = io.BytesIO(); im.save(b, "PNG")
        return urllib.request.urlopen(urllib.request.Request(ups[k]["proxyUploadUrl"], data=b.getvalue(), method="PUT", headers={"Content-Type": "image/png"}), timeout=120).status
    with ThreadPoolExecutor(5) as ex: print("PUT", list(ex.map(put, range(len(falta)))))
    fecha([(falta[k], ups[k]["path"]) for k in range(len(falta))])


def fecha(pares):
    arg = {"uploads": [{"path": c, "fileName": f"jogador2-{i}.png"} for i, c in pares], "visible": False}
    R = pede("fecha-envio", "Load and call mcp__magnific__creations_finalize_upload exactly once with these exact arguments: " + json.dumps(arg) + " Then answer only: ok")
    ids = re.findall(r'"identifier":\s*"([\w-]+)"', R[-1][2])
    t = pede("ve-envio", "Load and call mcp__magnific__creations_get exactly once with " + json.dumps({"creationIdentifiers": ids}) + " Then answer only: ok")[-1][2]
    for i, nome in re.findall(r'identifier: ([\w-]+)\s+name: jogador2-(S\d\d)', t): poe(IDS, nome, i)   # casa pelo nome, nunca pela ordem
    print("ids:", len(le(IDS)), "" if ids else R[-1][2][:900])


def gera(x, de_novo=False):
    nome = x.get("nome", x["id"]); reg = P / "geracoes.json"; antes = le(reg).get(nome)
    if (P / f"{nome}.mp4").exists(): return nome, "ja gerado"
    if antes and not antes.get("falhou"): return nome, "ja enviado: rode magnific.py baixa"
    if antes and not de_novo: return nome, "FALHOU antes e nao foi pedido de novo: " + " ".join(antes["falhou"].split())[:160] + " | para tentar outra vez, acrescente --de-novo"
    c = next(c for c in roteiro("cenas.json") if c["id"] == x["id"])
    arg = {"slug": x["slug"], "prompt": x.get("prompt") or c["movimento"], "duration": x["seg"], "resolution": x["res"], "aspectRatio": "16:9", "withSoundEffects": False,
           "keyframes": {"start": {"type": "image", "url": le(IDS)[x["id"]]}}}
    R = pede(f"gera-{nome}", "Load with ToolSearch and then call mcp__magnific__video_generate EXACTLY ONCE with exactly these arguments, unchanged:\n" + json.dumps(arg)
             + "\nIt spends credits: never call it a second time, never retry, even on error. After the single call, answer only: ok")
    t = " ".join(r[2] for r in R if r[0].endswith("video_generate")); m = re.search(r'(?:creationIdentifier|identifier|creationId|"id")"?\s*[:=]\s*"?([\w-]{6,})', t)
    if not m: return nome, "SEM ID: " + t[:400]
    poe(reg, nome, {**x, "criacao": m[1], "t": time.time()})
    return nome, "enviado " + m[1]


def baixa(teto=2400):
    t0 = time.time()
    while True:
        falta = {n: g["criacao"] for n, g in le(P / "geracoes.json").items() if not (P / f"{n}.mp4").exists() and not g.get("falhou")}
        if not falta or time.time() - t0 > teto: return print("pendentes:", list(falta), "| falharam:", [n for n, g in le(P / "geracoes.json").items() if g.get("falhou") and not (P / f"{n}.mp4").exists()])
        R = pede("estado", "Load and call mcp__magnific__creations_get exactly once with " + json.dumps({"creationIdentifiers": list(falta.values())[:50]}) + " Then answer only: ok")
        t = "".join(r[2] for r in R)
        for n, i in falta.items():
            k = t.find(i); trecho = t[k:k + 6000] if k >= 0 else ""; prox = min([p for j in falta.values() if j != i and (p := trecho.find(j)) > 0] or [len(trecho)])
            u = re.search(r'https://[^\s",]+\.mp4[^\s",]*', trecho[:prox])
            if u:
                baixar(u[0], P / f"{n}.mp4"); print(n, "baixado", flush=True)
            elif re.search(r"fail|error|rejected|moderat", trecho[:prox], re.I):
                print(n, "FALHOU?", trecho[:300].replace("\n", " "), flush=True); d = le(P / "geracoes.json"); d[n]["falhou"] = trecho[:500]; (P / "geracoes.json").write_text(json.dumps(d, indent=1))
        time.sleep(20)


if __name__ == "__main__":
    a = [v for v in sys.argv[1:] if v != "--de-novo"]
    if a[0] == "sobe": sobe(a[1:] or [c["id"] for c in roteiro("cenas.json")])
    elif a[0] == "gera":
        with ThreadPoolExecutor(int(a[2]) if len(a) > 2 else 4) as ex:
            for r in ex.map(lambda x: gera(x, "--de-novo" in sys.argv), json.loads(Path(a[1]).read_text())): print(*r, flush=True)
    elif a[0] == "baixa": baixa()
    elif a[0] == "saldo":
        m = re.search(r'available"?\s*[:=]\s*(\d+)', "".join(r[2] for r in pede("saldo", "Load and call mcp__magnific__account_balance once. Answer only: ok"))); print(m and m[1])
