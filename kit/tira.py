#!/usr/bin/env python3
"""Tira de conferência: quadros nos instantes pedidos.  uso: tira.py video.mp4 saida.jpg colunas largura t1 t2 ..."""
import sys
import cv2, numpy as np
v, s, col, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); c = cv2.VideoCapture(v); o = []; h = int(w * c.get(4) / c.get(3))
for t in map(float, sys.argv[5:]):
    c.set(0, t * 1000); ok, im = c.read(); im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA) if ok else np.zeros((h, w, 3), np.uint8); cv2.putText(im, f"{t:g}", (4, 14), 0, .42, (0, 255, 255), 1); o.append(im)
o += [np.zeros((h, w, 3), np.uint8)] * (-len(o) % col); cv2.imwrite(s, np.vstack([np.hstack(o[k:k + col]) for k in range(0, len(o), col)]), [1, 86])
