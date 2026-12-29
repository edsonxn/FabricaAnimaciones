# -*- coding: utf-8 -*-
"""DIORAMA desde el mapa PINTADO de Elden Ring (Runa Caída, 4-dic-2026).
`nucleo/atlas3d/preparar.py diorama` está hecho para los mapas a color de WoW (agua = azul, montaña = café rayado): en el
mapa de las Tierras Intermedias no ve el mar (gris con olas de tinta: agua 0 %) y toma los acantilados por montaña.
Aquí, con el MISMO contrato de archivos (<base>_rec.jpg _alt.png _pin.png _agua.png _mont.png + _pol.json y _ver.jpg):
  · MAR = canal b* de Lab bajo (el mar y los lagos son grises-azulados; la tierra es ocre, verde, roja o nieve):
    umbral por Otsu dentro de la caja, cierre y apertura; las nubes del borde (b* medio, sin textura) no cuentan como tierra;
  · CONTORNO de la zona = la TIERRA conectada a la semilla, cortada por `--corte` (polígono u,v que separa regiones unidas por
    tierra, p. ej. Necrolimbo de Caelid: el corte va por la costura de color del propio mapa, se mira en _ver.jpg);
  · RELIEVE = acantilado desde la costa (las Tierras Intermedias salen del mar en paredes) + el sombreado pintado del mapa
    (paso alto de la luminancia: la cresta clara sube, la sombra baja) + `--picos u,v,r,h` (domos donde el mapa dibuja un
    macizo: el Monte Gelmir, el Árbol Áureo…); los lagos y ríos de dentro se hunden;
  · PINTURA = el propio mapa sin letreros ni íconos (inpaint de lo fino y oscuro, y de `--tapar` u0,v0,u1,v1 para los
    pergaminos con el nombre de la región) con un poco más de color (en 3D la luz lo apaga).

  python preparar_er.py <mapa.jpg> u0,v0,u1,v1 <base> --semilla u,v [--corte "u,v u,v …"] [--picos "u,v,r,h u,v,r,h"]
                        [--tapar "u0,v0,u1,v1 …"] [--lado 2048] [--mar 0] [--costa 18]

LECCIÓN (5-dic, er_lugares_pisaste): este _alt.png sale con relieve de ALTA FRECUENCIA (el sombreado pintado y los falsos lagos de
b* bajo en Liurnia) y en el diorama se ve como un BOSQUE DE AGUJAS. Antes de usarlo: cierre morfológico 31-41 px + Gauss σ 12-24
(sobre 2048 px) y reescalar al mismo percentil 99,7; probar con `render.py <toma.json> <dir> --cuadros t` ANTES del render.
"""
import json
import sys

import cv2
import numpy as np


def _lista(s, n):
    out = []
    for t in (s or "").split():
        x = [float(y) for y in t.split(",")]
        if len(x) == n:
            out.append(x)
    return out


def main():
    a = sys.argv[1:]
    op = {}
    for k in ("semilla", "corte", "picos", "tapar", "lado", "mar", "costa", "tinta"):
        if "--" + k in a:
            i = a.index("--" + k); op[k] = a[i + 1]; del a[i:i + 2]
    ruta, caja, base = a[0], [float(x) for x in a[1].split(",")], a[2]
    u0, v0, u1, v1 = caja
    lado = int(op.get("lado", 2048))
    sem = [float(x) for x in op["semilla"].split(",")]
    corte = _lista(op.get("corte"), 2)
    picos = _lista(op.get("picos"), 4)
    tapar = _lista(op.get("tapar"), 4)
    costa = float(op.get("costa", 18))
    cv2.setUseOptimized(True)
    im = cv2.imread(ruta, cv2.IMREAD_COLOR)
    H, W = im.shape[:2]
    rec = im[int(v0 * H):int(v1 * H), int(u0 * W):int(u1 * W)]
    esc = lado / rec.shape[1]
    rec = cv2.resize(rec, (lado, max(2, int(rec.shape[0] * esc))), interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_CUBIC)
    hh, ww = rec.shape[:2]
    cv2.imwrite(base + "_rec.jpg", rec, [cv2.IMWRITE_JPEG_QUALITY, 95])
    f = lado / 1024
    uv2px = lambda u, v: (int((u - u0) / (u1 - u0) * ww), int((v - v0) / (v1 - v0) * hh))  # noqa: E731
    # --- mar: b* bajo (gris-azulado). Otsu sobre b* suavizado (las olas de tinta no cuentan)
    lab = cv2.cvtColor(rec, cv2.COLOR_BGR2LAB)
    b = cv2.GaussianBlur(lab[..., 2], (0, 0), 3 * f)
    t_otsu, _ = cv2.threshold(b, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    t_mar = t_otsu + float(op.get("mar", 0))
    tierra = (b > t_mar).astype(np.uint8)
    # nubes: claras, poco color y lisas → no son tierra
    L = lab[..., 0].astype(np.float32)
    g = cv2.GaussianBlur(L, (0, 0), 1.0)
    textura = cv2.GaussianBlur(np.abs(cv2.Laplacian(g, cv2.CV_32F)), (0, 0), 4 * f)
    tierra = cv2.morphologyEx(tierra, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9 * f) | 1,) * 2))
    tierra = cv2.morphologyEx(tierra, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(7 * f) | 1,) * 2))
    # --- corte entre regiones unidas por tierra
    zona = tierra.copy()
    if corte:
        m = np.zeros_like(zona)
        cv2.fillPoly(m, [np.array([uv2px(u, v) for u, v in corte], np.int32)], 1)
        zona &= m
    n, labz, st, _ = cv2.connectedComponentsWithStats(zona, 8)
    sx, sy = uv2px(*sem)
    k = labz[min(max(sy, 0), hh - 1), min(max(sx, 0), ww - 1)]
    if k == 0:   # semilla en un lago o en el borde: la componente más cercana
        d = cv2.distanceTransform((labz == 0).astype(np.uint8), cv2.DIST_L2, 5)
        ys, xs = np.nonzero(labz)
        j = np.argmin((ys - sy) ** 2 + (xs - sx) ** 2)
        k = labz[ys[j], xs[j]]
    z = (labz == k).astype(np.uint8)
    # lagos de dentro: huecos de la zona → agua (se hunden), pero la zona los contiene
    llena = np.pad(z * 255, 1)            # marco de 1 px: el relleno empieza FUERA aunque la zona toque la esquina (cajas tierra adentro)
    ff = np.zeros((hh + 4, ww + 4), np.uint8)
    cv2.floodFill(llena, ff, (0, 0), 128)
    zona_llena = (llena[1:-1, 1:-1] != 128).astype(np.uint8)
    agua_in = (zona_llena & (1 - z)).astype(np.uint8)
    # ríos y lagos pintados dentro de la tierra (b* bajo pero sin cerrar el hueco): también agua
    agua_in |= ((b <= t_mar) & (zona_llena == 1)).astype(np.uint8)
    # --- relieve
    dcos = cv2.distanceTransform(zona_llena, cv2.DIST_L2, 5)
    acan = 1 - np.exp(-dcos / (costa * f))                    # pared que sale del mar
    alto_luz = cv2.GaussianBlur(L, (0, 0), 4 * f) - cv2.GaussianBlur(L, (0, 0), 20 * f)   # sombreado pintado
    alto_luz = np.clip(alto_luz / 40.0, -1, 1)
    alt = .55 * acan + .10 * alto_luz * acan
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    U = u0 + (xx + .5) / ww * (u1 - u0); V = v0 + (yy + .5) / hh * (v1 - v0)
    for pu, pv, pr, ph in picos:
        alt += ph * np.exp(-(((U - pu) / pr) ** 2 + ((V - pv) / pr) ** 2))
    rr = np.random.default_rng(11)
    for esc_r, peso in ((70, .07), (24, .04)):
        ruido = cv2.resize(rr.random((max(2, hh // esc_r), max(2, ww // esc_r))).astype(np.float32), (ww, hh),
                           interpolation=cv2.INTER_CUBIC)
        alt += (ruido - .5) * peso * acan
    alt -= cv2.GaussianBlur(agua_in.astype(np.float32), (0, 0), 2.5 * f) * .3
    alt = cv2.GaussianBlur(alt, (0, 0), 1.3 * f) * zona_llena
    alt = np.clip((alt - 0) / (np.percentile(alt[zona_llena > 0], 99.7) + 1e-6), 0, 1) if zona_llena.any() else alt
    cv2.imwrite(base + "_alt.png", (alt * 65535).astype(np.uint16))
    mont = ((alt > .62) & (zona_llena > 0)).astype(np.uint8)
    cv2.imwrite(base + "_mont.png", mont * 255)
    cv2.imwrite(base + "_agua.png", (cv2.GaussianBlur(agua_in.astype(np.float32), (0, 0), 1.2) * 255).astype(np.uint8))
    # --- pintura: el mapa sin letreros ni íconos
    gris = cv2.cvtColor(rec, cv2.COLOR_BGR2GRAY)
    kk = max(5, int(7 * f)) | 1
    neg = cv2.morphologyEx(gris, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk)))
    trazo = (neg > float(op.get('tinta', 62))).astype(np.uint8)
    for tu0, tv0, tu1, tv1 in tapar:
        x0, y0 = uv2px(tu0, tv0); x1, y1 = uv2px(tu1, tv1)
        trazo[max(0, y0):max(0, y1), max(0, x0):max(0, x1)] = 1
    trazo = cv2.dilate(trazo, np.ones((3, 3), np.uint8))
    peq = cv2.resize(rec, (ww // 2, hh // 2), interpolation=cv2.INTER_AREA)
    tz = cv2.resize(trazo * 255, (ww // 2, hh // 2), interpolation=cv2.INTER_NEAREST)
    limpio = cv2.inpaint(peq, tz, 5, cv2.INPAINT_TELEA)
    limpio = cv2.resize(limpio, (ww, hh), interpolation=cv2.INTER_CUBIC)
    pin = cv2.addWeighted(cv2.GaussianBlur(limpio, (0, 0), .8 * f), .5, limpio, .5, 0)
    hsv = cv2.cvtColor(pin, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.18, 0, 255)
    pin = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    cv2.imwrite(base + "_pin.png", pin)
    # --- contorno (u,v del mapa entero)
    cs, _ = cv2.findContours(zona_llena, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = cv2.approxPolyDP(max(cs, key=cv2.contourArea), 2.0 * f, True)[:, 0, :]
    pol = [[round(u0 + float(x) / ww * (u1 - u0), 4), round(v0 + float(y) / hh * (v1 - v0), 4)] for x, y in c]
    json.dump(pol, open(base + "_pol.json", "w"))
    # --- hoja para mirarla (4 × 320 px de ancho)
    ver = rec.copy()
    cv2.polylines(ver, [c.reshape(-1, 1, 2).astype(np.int32)], True, (40, 40, 255), max(2, int(3 * f)))
    if corte:
        cv2.polylines(ver, [np.array([uv2px(u, v) for u, v in corte], np.int32)], True, (255, 200, 0), max(1, int(2 * f)))
    cv2.circle(ver, (sx, sy), int(10 * f), (255, 0, 0), max(2, int(3 * f)))
    t = lambda x: cv2.resize(x if x.ndim == 3 else cv2.cvtColor(x, cv2.COLOR_GRAY2BGR), (320, int(320 * hh / ww)))  # noqa: E731
    hoja = np.hstack([t(ver), t((alt * 255).astype(np.uint8)), t(pin), t((agua_in * 255).astype(np.uint8))])
    cv2.imwrite(base + "_ver.jpg", hoja, [cv2.IMWRITE_JPEG_QUALITY, 88])
    area = zona_llena.mean() * 100
    print(base, f"zona {area:.1f} % de la caja, {len(pol)} vértices, agua dentro {agua_in.mean() * 100:.1f} %, "
          f"montaña {mont.mean() * 100:.1f} %, trazos {trazo.mean() * 100:.1f} %, umbral b* {t_mar:.0f}")


if __name__ == "__main__":
    main()
