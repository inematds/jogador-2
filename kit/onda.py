#!/usr/bin/env python3
"""Curva de volume de cada faixa, em janelas de 2 s, para escolher a versão e os pontos de corte.  uso: onda.py arq.mp3 ..."""
import subprocess, sys
import numpy as np
for f in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float) / 32768; n = 16000
    r = [20 * np.log10(np.sqrt((x[i:i + n] ** 2).mean()) + 1e-6) for i in range(0, len(x) - n // 2, n)]
    barra = "".join(" .:-=+*#%@"[int(np.clip((v + 45) / 38 * 9, 0, 9))] for v in r)
    print(f"{f.split('/')[-1]:24s} {len(x)/8000:5.1f}s |{barra}|  (1 letra = 2 s)")
