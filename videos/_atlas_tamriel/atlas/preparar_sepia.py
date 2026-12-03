# -*- coding: utf-8 -*-
"""DIORAMA desde un mapa de TINTA SEPIA (el de papel de Skyrim), 2-dic-2026.
`nucleo/atlas3d/preparar.py diorama` está hecho para los mapas a COLOR de WoW (montaña = café saturado, valle = verde,
agua = azul): en el papel sepia de Skyrim marcó 80 % de montaña y el inpaint se comió el 99 % (todo es «trazo»). Aquí:
  · tinta = BLACKHAT del gris del original de 2048 (líneas finas oscuras sobre el papel); la trama de lino del ×4 no cuenta;
  · montaña = DENSIDAD de tinta (los cerros van rayados) → cierre + apertura (los ríos y caminos, líneas sueltas, se van);
  · relieve = distancia dentro de la montaña + domo del macizo en la CUMBRE de UESP + crestas del rayado;
  · agua = manchas grandes más oscuras que el papel (lagos rellenos de gris);
  · pintura = el papel sin tinta (inpaint SOLO de los trazos) y, adaptado al estilo del canal (pergamino nórdico):
    valles en verde pino apagado (ahí brotan las coníferas), laderas sepia y NIEVE hueso en lo alto.
Deja los mismos archivos que preparar.py: <base>_rec.jpg _alt.png _pin.png _agua.png _mont.png, más <base>_pol.json
(contorno de la zona que sube, en u,v del mapa entero) y <base>_ver.jpg (hoja para mirarla).

  python preparar_sepia.py <original_2048.jpg> <mapa_grande.jpg> u0,v0,u1,v1 <base> --cumbre u,v --macizo su,sv [--lado 2048]
"""
import json
import sys

import cv2
import numpy as np


def main():
    a = sys.argv[1:]
    op = {}
    for k in ("cumbre", "macizo", "lado", "umbral", "cajam"):
        if "--" + k in a:
            i = a.index("--" + k); op[k] = a[i + 1]; del a[i:i + 2]
    orig, grande, caja, base = a[0], a[1], [float(x) for x in a[2].split(",")], a[3]
    cu = [float(x) for x in op.get("cumbre", ".5,.5").split(",")]
    ms = [float(x) for x in op.get("macizo", ".05,.04").split(",")]
    lado = int(op.get("lado", 2048))
    umbral = float(op.get("umbral", .30))
    u0, v0, u1, v1 = caja
    # --- recorte del mapa grande (la textura) y del original (la tinta)
    G = cv2.imread(grande); gh, gw = G.shape[:2]
    rec = G[int(v0 * gh):int(v1 * gh), int(u0 * gw):int(u1 * gw)]
    rec = cv2.resize(rec, (lado, int(rec.shape[0] * lado / rec.shape[1])), interpolation=cv2.INTER_AREA)
    hh, ww = rec.shape[:2]
    cv2.imwrite(base + "_rec.jpg", rec, [cv2.IMWRITE_JPEG_QUALITY, 95])
    O = cv2.imread(orig); oh, ow = O.shape[:2]
    ro = O[int(v0 * oh):int(v1 * oh), int(u0 * ow):int(u1 * ow)]
    go = cv2.cvtColor(ro, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gs = cv2.GaussianBlur(go, (0, 0), 1.3)                                # sin la trama del lino
    tinta = cv2.morphologyEx(gs, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    tinta = np.clip((tinta - 18) / 40, 0, 1)
    # --- agua: manchas grandes más oscuras que el papel (lagos), sin las líneas
    fondo = cv2.morphologyEx(go, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    fondo = cv2.GaussianBlur(fondo, (0, 0), 25)
    osc = cv2.GaussianBlur(fondo - go, (0, 0), 3)
    hsv = cv2.cvtColor(ro, cv2.COLOR_BGR2HSV).astype(np.float32)
    ag = ((osc > 18) & (hsv[..., 1] < 70)).astype(np.uint8)
    ag = cv2.morphologyEx(ag, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    ag = cv2.morphologyEx(ag, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(ag, 8)
    agua = np.zeros_like(ag)
    for i in range(1, n):
        x, y, w_, h_, ar = st[i]
        if ar > 900 and ar / (w_ * h_ + 1) > .25:                         # lagos: grandes y rellenos (no ríos ni letras)
            agua[lab == i] = 1
    agua = cv2.morphologyEx(agua, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    # --- montaña: el MACIZO dibujado (tinta cerrada dentro de su caja); los ríos negros y las letras de fuera no cuentan
    cm = [float(x) for x in op.get("cajam", "%f,%f,%f,%f" % (u0, v0, u1, v1)).split(",")]
    tin = (tinta > .25).astype(np.uint8)
    m = cv2.morphologyEx(tin, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    caja_m = np.zeros_like(m)
    caja_m[int((cm[1] - v0) / (v1 - v0) * m.shape[0]):int((cm[3] - v0) / (v1 - v0) * m.shape[0]),
           int((cm[0] - u0) / (u1 - u0) * m.shape[1]):int((cm[2] - u0) / (u1 - u0) * m.shape[1])] = 1
    m = cv2.morphologyEx(m & caja_m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    mont = (lab == (1 + np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8) if n > 1 else m
    hueco = mont.copy() * 255; ff = np.zeros((hueco.shape[0] + 2, hueco.shape[1] + 2), np.uint8)
    cv2.floodFill(hueco, ff, (0, 0), 128)                                 # lo que no alcanza el borde = hueco del dibujo
    mont = ((hueco != 128)).astype(np.uint8)
    # --- relieve
    yy, xx = np.mgrid[0:ro.shape[0], 0:ro.shape[1]].astype(np.float32)
    U = u0 + (xx + .5) / ro.shape[1] * (u1 - u0); V = v0 + (yy + .5) / ro.shape[0] * (v1 - v0)
    domo = np.exp(-(((U - cu[0]) / ms[0]) ** 2 + ((V - cu[1]) / ms[1]) ** 2) * 1.0)          # el macizo de la Garganta
    pico = np.exp(-(((U - cu[0]) / (ms[0] * .28)) ** 2 + ((V - cu[1]) / (ms[1] * .28)) ** 2))   # su cumbre
    msu = cv2.GaussianBlur(mont.astype(np.float32), (0, 0), 7)
    d = cv2.distanceTransform(mont, cv2.DIST_L2, 5)
    alt = msu * (.25 + .75 * domo) * (1 - np.exp(-d / 10) * .35) + pico * .45 * msu
    cresta = cv2.GaussianBlur(tinta, (0, 0), 1.0) - cv2.GaussianBlur(tinta, (0, 0), 3.5)
    alt += np.clip(cresta, 0, .5) * .22 * msu
    rr = np.random.default_rng(5)
    for esc_r, peso in ((40, .08), (14, .05)):
        ruido = cv2.resize(rr.random((max(2, ro.shape[0] // esc_r), max(2, ro.shape[1] // esc_r))).astype(np.float32),
                           (ro.shape[1], ro.shape[0]), interpolation=cv2.INTER_CUBIC)
        alt += (ruido - .5) * peso * (.15 + msu)
    alt = cv2.GaussianBlur(alt, (0, 0), 1.5)
    alt = np.clip((alt - np.percentile(alt, 1)) / (alt.max() - np.percentile(alt, 1) + 1e-6), 0, 1)
    up = lambda x, interp=cv2.INTER_CUBIC: cv2.resize(x, (ww, hh), interpolation=interp)  # noqa: E731
    altG, montG, aguaG, tintaG = up(alt), up(mont.astype(np.float32)), up(agua.astype(np.float32)), up(tinta)
    cv2.imwrite(base + "_alt.png", (np.clip(altG, 0, 1) * 65535).astype(np.uint16))
    cv2.imwrite(base + "_mont.png", (montG > .5).astype(np.uint8) * 255)
    cv2.imwrite(base + "_agua.png", (cv2.GaussianBlur(aguaG, (0, 0), 1.5) * 255).astype(np.uint8))
    # --- pintura: el papel sin tinta + paleta nórdica
    trazo = (tintaG > .25).astype(np.uint8)
    trazo = cv2.dilate(trazo, np.ones((5, 5), np.uint8))
    peq = cv2.resize(rec, (ww // 2, hh // 2), interpolation=cv2.INTER_AREA)
    limpio = cv2.inpaint(peq, cv2.resize(trazo * 255, (ww // 2, hh // 2), interpolation=cv2.INTER_NEAREST), 6, cv2.INPAINT_TELEA)
    limpio = cv2.resize(cv2.GaussianBlur(limpio, (0, 0), 4), (ww, hh), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    papel = limpio / 255
    pino = np.array([70, 96, 78], np.float32) / 255          # BGR: verde pino apagado (sat ≈ .27: ahí brotan las coníferas)
    nieve = np.array([226, 236, 240], np.float32) / 255      # BGR: blanco hueso frío
    roca = np.array([92, 112, 128], np.float32) / 255
    valle = np.clip(1 - cv2.GaussianBlur(montG, (0, 0), 18) * 1.6 - cv2.GaussianBlur(up(domo), (0, 0), 6) * 1.4, 0, 1)
    kn = np.clip((altG - .52) / .22, 0, 1)                   # nieve en lo alto
    pin = papel * (1 - .62 * valle[..., None]) + pino * (.62 * valle[..., None])
    pin = pin * (1 - .35 * montG[..., None]) + roca * (.35 * montG[..., None])
    pin = pin * (1 - kn[..., None]) + nieve * kn[..., None]
    pin = pin * (1 - aguaG[..., None]) + papel * .55 * aguaG[..., None]
    cv2.imwrite(base + "_pin.png", np.clip(pin * 255, 0, 255).astype(np.uint8))
    # --- contorno de la zona que sube: el macizo y sus faldas (montaña dilatada + domo), suavizado
    z = (cv2.GaussianBlur(mont.astype(np.float32), (0, 0), 9) > .08).astype(np.uint8)
    z = cv2.morphologyEx(z, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
    n, lab = cv2.connectedComponents(z)
    sx, sy = int((cu[0] - u0) / (u1 - u0) * ro.shape[1]), int((cu[1] - v0) / (v1 - v0) * ro.shape[0])
    z = (lab == lab[sy, sx]).astype(np.uint8)
    cs, _ = cv2.findContours(z, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = cv2.approxPolyDP(max(cs, key=cv2.contourArea), 2.5, True)[:, 0, :]
    pol = [[round(u0 + float(x) / ro.shape[1] * (u1 - u0), 4), round(v0 + float(y) / ro.shape[0] * (v1 - v0), 4)] for x, y in c]
    json.dump(pol, open(base + "_pol.json", "w"))
    # --- hoja para mirarla
    ver = rec.copy()
    cv2.polylines(ver, [np.array([[(u - u0) / (u1 - u0) * ww, (v - v0) / (v1 - v0) * hh] for u, v in pol], np.int32)], True, (0, 0, 255), 4)
    cv2.circle(ver, (int((cu[0] - u0) / (u1 - u0) * ww), int((cu[1] - v0) / (v1 - v0) * hh)), 14, (255, 0, 0), 5)
    t = lambda x: cv2.resize(x if x.ndim == 3 else cv2.cvtColor(x, cv2.COLOR_GRAY2BGR), (640, int(640 * hh / ww)))  # noqa: E731
    hoja = np.vstack([np.hstack([t(ver), t((montG * 255).astype(np.uint8))]),
                      np.hstack([t((altG * 255).astype(np.uint8)), t(np.clip(pin * 255, 0, 255).astype(np.uint8))])])
    cv2.imwrite(base + "_ver.jpg", hoja)
    print(base, f"montaña {mont.mean() * 100:.1f} %, agua {agua.mean() * 100:.1f} %, trazos {trazo.mean() * 100:.1f} %, contorno {len(pol)} vértices")


if __name__ == "__main__":
    main()
