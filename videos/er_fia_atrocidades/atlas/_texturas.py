# -*- coding: utf-8 -*-
"""Texturas del juego para los escenarios: alfombra del cuarto de Fia enderezada, armas de la mesa y tablero (sin rembg)."""
import cv2, numpy as np, os
A = os.path.dirname(os.path.abspath(__file__)); C = A + "/fotos/_crudo/"; F = A + "/fotos/"
im = cv2.imread(C + "fia_pagina.png"); k = 1920 / 955
P = np.float32([[112, 269], [355, 166], [626, 276], [470, 548]]) * k          # izq, arriba, derecha, abajo (en la hoja a 955 px)
al = cv2.warpPerspective(im, cv2.getPerspectiveTransform(P, np.float32([[0, 1400], [0, 0], [1000, 0], [1000, 1400]])), (1000, 1400)).astype(np.float32)
l = cv2.GaussianBlur(al.max(2), (0, 0), 90) + 12; al = np.clip(al * (105 / l)[..., None], 0, 255); cv2.imwrite(A + "/_medir/alfombra_cruda.jpg", al.astype(np.uint8))
# solo el cuarto sin muebles encima (esquina de abajo a la izquierda), en espejo a los dos lados = alfombra completa con sus cenefas
q = al[985:1385, 12:512]; q = np.hstack([q, q[:, ::-1]]); q = np.vstack([q[::-1], q]); cv2.imwrite(F + "alfombra.jpg", cv2.resize(q, (1536, 1229), interpolation=cv2.INTER_CUBIC).astype(np.uint8), [1, 92])
w = cv2.imread(C + "mesa_render1.png"); H = w.shape[0]
for i, (a, b) in enumerate([(0, .42), (.44, .62), (.62, 1)]):
    r = w[int(a * H):int(b * H)]; m = (r.max(2) > 14).astype(np.uint8) * 255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, L, S, _ = cv2.connectedComponentsWithStats(m); m = np.where(L == 1 + S[1:, 4].argmax(), 255, 0).astype(np.uint8)
    y, x = np.where(m); q = np.dstack([r, cv2.GaussianBlur(m, (3, 3), 0)])[y.min():y.max() + 1, x.min():x.max() + 1]; cv2.imwrite(F + f"arma{i + 1}.png", cv2.resize(q, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)); print(i, q.shape)
