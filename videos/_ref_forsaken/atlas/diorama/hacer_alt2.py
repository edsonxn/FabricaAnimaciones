# -*- coding: utf-8 -*-
"""Relieve 2 del diorama de Tirisfal (13-dic-2026), calcado de P4-P5 de IA6dEQpchy8:
  - solo Tirisfal sube (borde difuminado): fuera de la zona el mapa sigue plano, el lago con sus letras («Isla de Fenris»);
  - lo verde es una MESETA baja y pareja; la orilla del lago es un acantilado; los montes pintados suben suaves y redondos;
  - la ciudad va donde estaba el letrero «ENTRAÑAS» (en la referencia la ciudad aparece encima del letrero, al filo del
    acantilado), en un rellano plano.
Además deja mapas/norte_8k_sin.jpg = el mapa sin el letrero ni el punto rojo, para la textura del diorama.

  python videos/_ref_forsaken/atlas/diorama/hacer_alt2.py
"""
import json
import os

import cv2
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(AQ)
CAJA = [.16, .10, .70, .62]
DW, DH = 2048, 1443
CIUDAD = (.422, .424)                      # centro del letrero = donde va la ciudad
LETRERO = (.379, .413, .466, .441)         # u0, v0, u1, v1 del letrero «ENTRAÑAS»
PUNTO = (.4237, .3768, .003)              # el punto rojo pintado sobre las ruinas
CIU_PLANTA = (6.3, 8.6)                    # planta de lordaeron_ligera sin sótano con ancho 8,6 (u del mapa)


def a_px(u, v):
    return (u - CAJA[0]) / (CAJA[2] - CAJA[0]) * DW, (v - CAJA[1]) / (CAJA[3] - CAJA[1]) * DH


def sin_letrero():
    src = os.path.join(R, "mapas", "norte_8k.jpg")
    im = cv2.imread(src); H, W = im.shape[:2]
    m = np.zeros((H, W), np.uint8)
    cv2.rectangle(m, (int(LETRERO[0] * W), int(LETRERO[1] * H)), (int(LETRERO[2] * W), int(LETRERO[3] * H)), 255, -1)
    cv2.circle(m, (int(PUNTO[0] * W), int(PUNTO[1] * H)), int(PUNTO[2] * W), 255, -1)
    # el letrero se tapa con la tierra que tiene justo ENCIMA, reflejada (misma textura de papel, sin manchón liso)
    out = im.copy()
    lx0, ly0, lx1, ly1 = int(LETRERO[0] * W), int(LETRERO[1] * H), int(LETRERO[2] * W), int(LETRERO[3] * H)
    hh = ly1 - ly0
    parche = im[ly0 - hh:ly0, lx0:lx1][::-1]
    al = np.zeros((H, W), np.float32)
    cv2.rectangle(al, (lx0 + 10, ly0 + 6), (lx1 - 10, ly1 - 6), 1, -1)
    al = cv2.GaussianBlur(al, (0, 0), 9)[ly0:ly1, lx0:lx1, None]
    out[ly0:ly1, lx0:lx1] = (im[ly0:ly1, lx0:lx1] * (1 - al) + parche * al).astype(np.uint8)
    # el punto rojo: inpaint chico
    pm = np.zeros((H, W), np.uint8)
    cv2.circle(pm, (int(PUNTO[0] * W), int(PUNTO[1] * H)), int(PUNTO[2] * W), 255, -1)
    out = cv2.inpaint(out, pm, 7, cv2.INPAINT_TELEA)
    cv2.imwrite(os.path.join(R, "mapas", "norte_8k_sin.jpg"), out, [cv2.IMWRITE_JPEG_QUALITY, 94])
    return out


def main():
    full = sin_letrero()
    H, W = full.shape[:2]
    crop = cv2.resize(full[int(CAJA[1] * H):int(CAJA[3] * H), int(CAJA[0] * W):int(CAJA[2] * W)], (DW, DH),
                      interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV).astype(np.int32)
    b, g, r = [crop[..., i].astype(np.int32) for i in range(3)]
    # agua = gris azulado poco saturado (mar, lago); tierra = cálido/verde saturado
    agua = (((hsv[..., 1] < 70) & (b + 12 >= r)) | ((hsv[..., 0] >= 85) & (hsv[..., 0] <= 125) & (hsv[..., 1] > 25))).astype(np.uint8)
    agua = cv2.morphologyEx(agua, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    agua = cv2.morphologyEx(agua, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(agua)
    keep = np.zeros_like(agua)
    for i in range(1, n):
        if st[i, 4] > 6000: keep[lab == i] = 1          # solo mares y lagos grandes (no caminos ni manchas)
    agua = keep
    # el letrero (ya borrado) cuenta como tierra: la ciudad se apoya ahí
    lx0, ly0 = a_px(LETRERO[0], LETRERO[1]); lx1, ly1 = a_px(LETRERO[2], LETRERO[3])
    agua[int(ly0):int(ly1), int(lx0):int(lx1)] = 0
    tierra = 1 - agua
    # montes = el relieve viejo (crestas pintadas) sin el disco de la meseta, redondeado
    viejo = cv2.imread(os.path.join(AQ, "lord_alt.png"), 0).astype(np.float32) / 255
    cx, cy = a_px(*CIUDAD)
    yy, xx = np.mgrid[0:DH, 0:DW]
    disco_viejo = ((xx - 1062) ** 2 + (yy - 771) ** 2) < 170 ** 2
    viejo[disco_viejo] = 0
    mont = cv2.GaussianBlur(viejo, (0, 0), 7)
    # 13-dic (3.ª ronda): la ciudad va SOBRE la meseta y su frente cae en ACANTILADO directo al lago (ref. 5,2-9,5 s).
    # Planta de la ciudad sin sótano (ancho CIU_ANCHO = su lado mayor, N-S): 5,4 x 7,4 u. Se busca la orilla del lago al sur
    # del letrero y la ciudad se corre al norte hasta que su frente quede justo en la orilla.
    pxu, pxv = DW / ((CAJA[2] - CAJA[0]) * 100), DH / ((CAJA[3] - CAJA[1]) * 66.7)
    mx, my = CIU_PLANTA[0] / 2 * pxu, CIU_PLANTA[1] / 2 * pxv
    col = agua[:, int(cx - mx * .5):int(cx + mx * .5)].mean(1)
    fila = int(cy - 200)
    while fila < DH - 1 and col[fila] < .5:
        fila += 1
    cy = fila - my - 6
    rell = (((np.abs(xx - cx) / (mx + 18)) ** 3 + (np.abs(yy - cy) / (my + 16)) ** 3) < 1).astype(np.float32)
    rell = cv2.GaussianBlur(rell, (0, 0), 12)
    frente = (yy > cy + my - 4) & (np.abs(xx - cx) < mx + 30)          # del frente de la ciudad al sur: agua → pared
    mont = mont * (1 - rell)
    uc, vc = CAJA[0] + cx / DW * (CAJA[2] - CAJA[0]), CAJA[1] + cy / DH * (CAJA[3] - CAJA[1])
    json.dump(dict(ciu=[round(uc, 4), round(vc, 4)], orilla_v=round(CAJA[1] + fila / DH * (CAJA[3] - CAJA[1]), 4),
                   _nota="la escribe hacer_alt2.py; la lee tomas.py"), open(os.path.join(AQ, "ciudad.json"), "w"))
    print("ciudad", uc, vc)
    # solo Tirisfal (y sus montes de borde) sube
    pol = json.load(open(os.path.join(R, "mapas", "norte_8k.json"), encoding="utf-8"))["poligonos"]["tirisfal"]
    zm = np.zeros((DH, DW), np.uint8)
    cv2.fillPoly(zm, [np.array([a_px(u, v) for u, v in pol], np.int32)], 1)
    zm = cv2.dilate(zm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (181, 181)))   # el borde cae en el agua: la orilla queda en acantilado
    zona = cv2.GaussianBlur(zm.astype(np.float32), (0, 0), 30)
    tierra_s = cv2.GaussianBlur(tierra.astype(np.float32), (0, 0), 1.4)            # acantilado: casi vertical
    h = zona * (tierra_s * .30 + mont * tierra * .55)
    meseta = rell * .32
    h = np.maximum(h * (1 - rell), meseta)
    h[frente & (agua > 0)] = 0                                                       # el lago, sin rampa: pared vertical
    cv2.imwrite(os.path.join(AQ, "lord_alt2.png"), np.clip(h * 255, 0, 255).astype(np.uint8))
    hoja = np.hstack([cv2.resize(crop, (768, 541)), cv2.cvtColor(cv2.resize((h * 255).astype(np.uint8), (768, 541)), cv2.COLOR_GRAY2BGR)])
    cv2.circle(hoja, (int(cx * 768 / DW) + 768, int(cy * 541 / DH)), 6, (0, 0, 255), 2)
    cv2.imwrite(os.path.join(AQ, "_alt2_hoja.jpg"), hoja)
    print("ok", h.max())


if __name__ == "__main__":
    main()
