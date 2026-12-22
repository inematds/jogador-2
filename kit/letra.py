#!/usr/bin/env python3
"""Tempo de cada verso cantado (Whisper com palavras).  uso: letra.py words.json ..."""
import json, sys
for f in sys.argv[1:]:
    W = json.load(open(f)); W = W if isinstance(W, list) else W.get("words", W); o = []; ant = None
    for w in W:
        a, b, p = w.get("start"), w.get("end"), (w.get("word") or w.get("text") or "").strip()
        o.append((f"\n{a:6.2f} " if ant is None or a - ant > .55 or p[:1].isupper() else " ") + p); ant = b
    print("==", f.split("/")[-2], "".join(o))
