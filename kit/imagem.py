#!/usr/bin/env python3
"""Imagem pelo Codex image_gen (assinatura), sem dar escrita ao Codex.
uso: imagem.py <saida.png> <prompt.txt> [ref.png ...]   |   imagem.py lote <lista.json> [paralelo]
lista.json = [{"saida": "...", "prompt": "...", "refs": ["..."]}]; o que já existe é pulado."""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CASA = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
PEDIDO = ("Generate exactly ONE image with your built-in image generation tool, landscape 16:9 (the widest size available), "
          "high quality. Attached images, if any, are the visual reference: keep the same characters, clothes, faces and "
          "rendering style. Do not run shell commands, do not edit files, do not generate a second image. "
          "No text, letters, numbers, logos, flags or watermark anywhere in the picture.\n\nIMAGE:\n")


COM_TEXTO = PEDIDO.replace("No text, letters, numbers, logos, flags or watermark anywhere in the picture.",
                           "Write ONLY the exact text given below, in Brazilian Portuguese, letter by letter with its accents, and nothing else: no other words, logos, flags or watermark.")


def gera(saida, prompt, refs=(), teto=600, texto=False):
    saida = Path(saida); saida.parent.mkdir(parents=True, exist_ok=True)
    if saida.exists():
        return saida, "ja existe"
    cmd = ["codex", "exec", "--json", "-s", "read-only", "--skip-git-repo-check"]
    for r in refs:
        cmd += ["-i", str(r)]
    t0 = time.time()
    try:
        r = subprocess.run(cmd + ["-"], input=(COM_TEXTO if texto else PEDIDO) + prompt, capture_output=True, text=True, timeout=teto, cwd=saida.parent)
    except subprocess.TimeoutExpired:
        return saida, "FALHOU tempo"
    fio = next((json.loads(l).get("thread_id") for l in r.stdout.splitlines() if '"thread_id"' in l), None)
    achadas = sorted((CASA / "generated_images" / str(fio)).glob("*.png"), key=lambda p: p.stat().st_mtime) if fio else []
    if not achadas:
        return saida, "FALHOU " + (r.stdout[-300:] + r.stderr[-200:]).replace("\n", " ")
    saida.write_bytes(achadas[-1].read_bytes())
    return saida, f"ok {time.time() - t0:.0f}s"


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["lote"]:
        L = json.loads(Path(a[1]).read_text())
        with ThreadPoolExecutor(int(a[2]) if len(a) > 2 else 4) as ex:
            for s, st in ex.map(lambda x: gera(x["saida"], x["prompt"], x.get("refs", []), texto=x.get("texto", False)), L):
                print(s.name, st, flush=True)
    elif len(a) >= 2:
        print(*gera(a[0], Path(a[1]).read_text(), a[2:]))
    else:
        raise SystemExit(__doc__)
