#!/usr/bin/env python3
"""Folha de contato: N quadros de cada clipe, uma linha por clipe.  uso: folha.py saida.jpg N clipe1.mp4 clipe2.mp4 ..."""
import subprocess, sys
import cv2, numpy as np
sai, n, L = sys.argv[1], int(sys.argv[2]), 420; linhas = []
for f in sys.argv[3:]:
    c = cv2.VideoCapture(f); t = int(c.get(7)); q = []
    for k in range(n):
        c.set(1, min(t - 1, round(k * (t - 1) / (n - 1)))); ok, im = c.read(); im = im if ok else np.zeros((1080, 1920, 3), np.uint8); q.append(cv2.resize(im, (L, L * 9 // 16), interpolation=cv2.INTER_AREA))
    r = np.hstack(q); cv2.putText(r, f.split("/")[-1][:-4], (8, 22), 0, .6, (0, 255, 255), 2); linhas.append(r)
cv2.imwrite(sai, np.vstack(linhas), [1, 84]); print(sai, len(linhas))
