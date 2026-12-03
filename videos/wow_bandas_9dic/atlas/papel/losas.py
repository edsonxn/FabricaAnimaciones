# -*- coding: utf-8 -*-
"""Textura de las LOSAS = el MAPA DE LA TECLA M de cada zona (regla U14 del usuario, 3-dic-2026: «para tomas así de alejadas
es mejor usar el mapa de la zona, el mapa 2D… el que ve cuando aprieta la tecla M»).

  python atlas/papel/losas.py                → papel/<rect>_losas.jpg + papel/rects_zona_m.json + papel/zonas_m.json
  python atlas/papel/losas.py --hojas        → además previews/atlas_rev/losas_<rect>.jpg y losas_<rect>_zonas*.jpg (MIRARLAS)

<rect>_losas.jpg tiene el MISMO tamaño y encuadre (u, v) que mapas/<rect>.jpg, así ZONA() de tomas.py lo usa con el mismo
polígono (zonas.json → u, v con POLZ):
- REGISTRO: cada mapa M (zamimg classicplus/maps/eses/original/<área>.jpg, 1024x683 = el marco 1002x668 del juego) cubre en
  el lienzo de Wowhead EXACTAMENTE el rect de su zona (places kind=zone de nether.wowhead.com/forever/data/world-map: el mismo
  rect con el que el juego y Wowhead pasan «x, y de la zona» al lienzo). Comprobado contra las costas de las teselas 3D y con
  pines (rects_zona_m.json → «registro»).
- DENTRO del contorno de cada zona (+3 px, borde suavizado 3 px) va SU mapa M, sin teñir y con sus letras; donde el contorno
  (sacado de la pintura del continente) se sale de su mapa o cae en el marco quemado / las esquinas doradas: el mapa M EN
  ESPAÑOL de la zona vecina cuando el contorno se mete en lo pintado de esa zona (Alterac bajo «peste_oeste», Loch Modan bajo
  Humedales); si no, la pintura del continente (al sur de Hyjal, el mapa de Vallefresno solo tiene pergamino vacío y medio
  rótulo «Frondavil»; al este de Crestagrana, Riverglades solo existe con rótulos en inglés). Fundido 2 % en cada costura;
  entre dos contornos que se pisan, fundido por profundidad.
- zonas_m.json (mismo formato que zonas.json, OPCIONAL para tomas.py): cada contorno recortado a lo que cubre su propio mapa
  M (sin marco ni esquinas) cuando se salía ≥ 10 % (Hyjal, Crestagrana, Humedales, Inhóspitas), salvo que el recorte deje
  fuera un pin de _pins.json (Durotar: Orgrimmar queda al norte de su mapa); «peste_oeste» = el contorno k8_peste de tomas.py
  (el de zonas.json es Alterac). Los demás, idénticos a zonas.json.
- FUERA de las zonas: la pintura del continente (<rect>_base.jpg), para que el canto de la losa no enseñe basura.
- Nitidez: si existe mapas/<zona>_4k.jpg (Real-ESRGAN ×4, nucleo/atlas3d/reescalar.py por el turno de GPU), se usa ese.
"""
import ast
import json
import os
import re
import sys

import cv2
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(os.path.dirname(AQ))
MAP = os.path.join(V, "mapas")
RECTS = json.load(open(os.path.join(MAP, "_rects.json"), encoding="utf-8"))
ZONAS = json.load(open(os.path.join(AQ, "zonas.json"), encoding="utf-8"))
PINS = {k: v for k, v in json.load(open(os.path.join(V, "_pins.json"), encoding="utf-8")).items() if not k.startswith("_")}
PINS.update({"vigias": [20287, 10028], "thaurissan": [39460, 21528], "chronalis": [20873, 24258], "somnus": [41161, 24526],
             "axtroz": [41005, 18197]})          # los mismos que añade tomas.py

# mapa M de cada zona: (área de Wowhead, archivo en mapas/, rect de la zona en el lienzo = places kind=zone, leído el 3-dic)
MM = {
    "hyjal": (616, "hyjal.jpg", [[17270, 10332], [20604, 12554]]),          # warcraft.wiki.gg (el 616 de zamimg es un borrador)
    "cuna_invierno": (618, "cuna_invierno.jpg", [[16688, 8192], [23504, 12736]]),
    "azshara": (16, "azshara.jpg", [[19530, 11256], [24398, 14502]]),
    "durotar": (14, "durotar.jpg", [[18268, 14648], [23344, 18032]]),
    "desolace": (405, "desolace.jpg", [[12320, 15950], [16636, 18828]]),
    "marjal": (15, "marjal.jpg", [[17320, 18336], [22360, 21696]]),
    "tanaris": (440, "tanaris.jpg", [[16594, 22024], [23218, 26440]]),
    "elwynn": (12, "elwynn.jpg", [[35902, 21958], [39234, 24180]]),
    "crestagrana": (44, "crestagrana.jpg", [[38990, 22568], [41074, 23958]]),
    "estepas": (46, "estepas.jpg", [[37632, 21086], [40444, 22960]]),
    "peste_oeste": (28, "peste_oeste.jpg", [[36976, 11104], [41104, 13856]]),
    "pantano_penas": (8, "pantano_penas.jpg", [[39510, 23572], [41712, 25040]]),
    "humedales": (11, "humedales.jpg", [[37750, 16398], [41720, 19044]]),
    "inhospitas": (3, "inhospitas.jpg", [[39372, 19990], [41760, 21582]]),
    "garganta": (51, "garganta_fuego.jpg", [[37686, 20192], [39828, 21620]]),
    # vecinas: solo rellenan donde un contorno se sale del mapa de su propia zona
    "alterac": (36, "alterac.jpg", [[36624, 12896], [39312, 14688]]),
    "loch_modan": (38, "loch_modan.jpg", [[39290, 18644], [41938, 20410]]),
}
PROPIO = {"k8_peste": "peste_oeste"}          # contorno → mapa M (los demás se llaman igual)
# donde el contorno se mete en lo PINTADO de otra zona, ese mapa M rellena lo que el suyo no cubre (si no, la pintura del
# continente: los márgenes de los mapas vecinos son pergamino vacío o rótulos cortados y se ven como bandas)
VECINAS = {"peste_oeste": ("alterac",), "humedales": ("loch_modan",)}
SALIDAS = ("norte_kalimdor", "reinos_sur", "mundo_ruta")
OUT = sys.argv[sys.argv.index("--salida") + 1] if "--salida" in sys.argv else AQ          # --salida <dir>: prueba sin pisar nada
MARCO = .022          # borde quemado y oscurecido del mapa M (fracción del ancho; medido: 16-24 px de 1024) que no se usa
MARCO_Z = {"hyjal": .032}          # el de warcraft.wiki.gg oscurece ~32 px
FUNDE = .02           # fundido tras el marco (fracción del ancho)
ESQ = .095            # radio de las esquinas doradas (fracción del ancho)
EXT, SUAVE = 3.0, 3.0  # px de salida: el mapa M llega EXT px más allá del contorno y se funde en SUAVE px


def contornos():
    """zonas.json + el contorno k8_peste que tomas.py traza a mano (u, v de mundo_ruta; se lee de su texto, sin ejecutarlo)."""
    out = {z: np.array(d["lienzo"], np.float64) for z, d in ZONAS.items()}
    t = open(os.path.join(os.path.dirname(AQ), "tomas.py"), encoding="utf-8").read()
    m = re.search(r"^PESTE = (\[.*?\]\])\s*$", t, re.M | re.S)
    if m:
        (x0, y0), (x1, y1) = RECTS["mundo_ruta"]["rect"]
        out["k8_peste"] = np.array([[x0 + u * (x1 - x0), y0 + v * (y1 - y0)] for u, v in ast.literal_eval(m.group(1))])
    return out


def fuente_mapa(z):
    hd = os.path.join(MAP, MM[z][1].replace(".jpg", "_4k.jpg"))
    return hd if os.path.exists(hd) else os.path.join(MAP, MM[z][1])


def validez(h, w, marco=MARCO):
    """distancia (px del mapa) al marco quemado y a las esquinas doradas; ≤ 0 = no usar."""
    m = np.zeros((h, w), np.uint8)
    b = int(round(marco * w))
    m[b:h - b, b:w - b] = 1
    r = int(round(ESQ * w))
    for cx, cy in ((0, 0), (w, 0), (0, h), (w, h)):
        cv2.circle(m, (cx, cy), r, 0, -1)
    return cv2.distanceTransform(m, cv2.DIST_L2, 5)


def lienzo_a_px(pts, rect, W, H):
    (x0, y0), (x1, y1) = rect
    p = np.asarray(pts, np.float64)
    return np.stack([(p[:, 0] - x0) / (x1 - x0) * W, (p[:, 1] - y0) / (y1 - y0) * H], 1)


def colocar(z, R, W, H):
    """mapa M de la zona z puesto en los px de salida del rect R, solo en su caja: (caja, imagen uint8, peso de validez 0-1,
    centralidad en unidades del lienzo)."""
    (X0, Y0), (X1, Y1) = RECTS[R]["rect"]
    (x0, y0), (x1, y1) = MM[z][2]
    src = cv2.imread(fuente_mapa(z))
    hs, ws = src.shape[:2]
    # tamaño del rect de la zona en px de salida → se reescala primero (INTER_AREA si achica) y luego se traslada subpíxel
    sw, sh = (x1 - x0) / (X1 - X0) * W, (y1 - y0) / (Y1 - Y0) * H
    tw, th = max(2, int(round(sw))), max(2, int(round(sh)))
    img = cv2.resize(src, (tw, th), interpolation=cv2.INTER_AREA if tw < ws else cv2.INTER_CUBIC)
    d = cv2.resize(validez(hs, ws, MARCO_Z.get(z, MARCO)), (tw, th), interpolation=cv2.INTER_LINEAR) * (ws / tw)       # en px del mapa original
    tx, ty = (x0 - X0) / (X1 - X0) * W, (y0 - Y0) / (Y1 - Y0) * H
    bx0, by0, bx1, by1 = caja((tx, ty), (tx + sw, ty + sh), W, H)
    A = np.float32([[sw / tw, 0, tx - bx0], [0, sh / th, ty - by0]])
    tam = (bx1 - bx0, by1 - by0)
    img = cv2.warpAffine(img, A, tam, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    d = cv2.warpAffine(d.astype(np.float32), A, tam, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=-1)
    v = np.clip(d / (FUNDE * ws), 0, 1).astype(np.float32)
    cen = (d * (x1 - x0) / ws).astype(np.float32)          # centralidad en unidades del lienzo (para elegir entre vecinas)
    return (bx0, by0, bx1, by1), img, v, cen


def caja(a, b, W, H):
    (u0, v0), (u1, v1) = a, b
    a0, b0 = min(W, max(0, int(u0))), min(H, max(0, int(v0)))
    return a0, b0, max(a0, min(W, int(np.ceil(u1)) + 1)), max(b0, min(H, int(np.ceil(v1)) + 1))


def armar(R, pols):
    ref = cv2.imread(os.path.join(MAP, f"{R}.jpg"))
    H, W = ref.shape[:2]
    base = cv2.resize(cv2.imread(os.path.join(AQ, f"{R}_base.jpg")), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    (X0, Y0), (X1, Y1) = RECTS[R]["rect"]
    # contornos que tocan el rect
    zs = {}
    for z, p in pols.items():
        q = lienzo_a_px(p, RECTS[R]["rect"], W, H)
        if q[:, 0].max() < 0 or q[:, 0].min() > W or q[:, 1].max() < 0 or q[:, 1].min() > H:
            continue
        zs[z] = q
    # mapas M que tocan el rect
    puestos = {}
    for z, (_, f, ((x0, y0), (x1, y1))) in MM.items():
        if x1 < X0 or x0 > X1 or y1 < Y0 or y0 > Y1 or not os.path.exists(os.path.join(MAP, f)):
            continue
        puestos[z] = colocar(z, R, W, H)
    # cada contorno: profundidad con signo (px) → alfa (EXT más allá, SUAVE de fundido) y peso entre contornos que se pisan
    acum = np.zeros((H, W, 3), np.float32); peso = np.zeros((H, W), np.float32); alfa = np.zeros((H, W), np.float32)
    usado = {}
    S = 4          # contorno rellenado con 2 bits de subpíxel
    for z, q in zs.items():
        m = np.zeros((H, W), np.uint8)
        cv2.fillPoly(m, [np.round(q * S).astype(np.int32)], 1, lineType=cv2.LINE_8, shift=2)
        if not m.any():
            continue
        dentro = cv2.distanceTransform(m, cv2.DIST_L2, 5)
        fuera = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5)
        sd = np.where(m > 0, dentro, -fuera)
        a = np.clip((sd + EXT + SUAVE) / SUAVE, 0, 1)
        w = a * np.clip(sd + EXT + SUAVE, 1e-3, None)
        zm = PROPIO.get(z, z)
        # pintura del continente ← vecina pintada (si la hay) ← su propio mapa M
        cont = base.copy()
        dentro_v = 0.0
        for k in VECINAS.get(z, ()) + ((zm,) if zm in puestos else ()):
            if k not in puestos:
                continue
            (a0, b0, a1, b1), img, v, _ = puestos[k]
            vv = v[..., None]
            cont[b0:b1, a0:a1] = img.astype(np.float32) * vv + cont[b0:b1, a0:a1] * (1 - vv)
            if k == zm:
                vfull = np.zeros((H, W), np.float32); vfull[b0:b1, a0:a1] = v
                dentro_v = float((vfull[m > 0] > .5).mean())
        acum += cont * w[..., None]; peso += w; alfa = np.maximum(alfa, a)
        usado[z] = dict(mapa=zm if zm in puestos else None, px=int(m.sum()), en_su_mapa=round(dentro_v, 3))
    tex = acum / np.maximum(peso, 1e-6)[..., None]
    out = base * (1 - alfa[..., None]) + tex * alfa[..., None]
    cv2.imwrite(os.path.join(OUT, f"{R}_losas.jpg"), out.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(f"{R}_losas.jpg {W}x{H}: " + ", ".join(f"{z} ({d['en_su_mapa'] * 100:.0f} % en su mapa M)" for z, d in usado.items()))
    return usado, zs, (W, H)


# ------------------------------------------------------------------------------ contornos recortados a su mapa M (opcional)
RECORTE = FUNDE + .005          # + el marco de cada mapa (fracción del ancho): ahí dentro el mapa M propio pesa 1


def zonas_m(pols):
    from shapely.geometry import Point, Polygon, box
    from shapely.ops import unary_union
    out, notas = {}, {}
    for z, d in ZONAS.items():
        out[z] = dict(d)
    if "k8_peste" in pols:
        out["peste_oeste"] = dict(ZONAS["peste_oeste"], lienzo=[[round(float(x), 1), round(float(y), 1)] for x, y in pols["k8_peste"]])
        notas["peste_oeste"] = "contorno k8_peste de tomas.py (el de zonas.json rellenaba Alterac)"
    for z in list(out):
        if z not in MM:
            continue
        (x0, y0), (x1, y1) = MM[z][2]
        Wl = x1 - x0
        i, r = (RECORTE + MARCO_Z.get(z, MARCO)) * Wl, (ESQ + RECORTE) * Wl
        pol = Polygon(out[z]["lienzo"]).buffer(0)
        dentro = [k for k, (x, y, *_) in PINS.items() if pol.contains(Point(x, y))]
        G = 1e6
        lados = {"oeste": box(x0 + i, -G, G, G), "este": box(-G, -G, x1 - i, G), "norte": box(-G, y0 + i, G, G),
                 "sur": box(-G, -G, G, y1 - i)}
        rec, cortados, salvados = pol, [], []
        for lado, sp in lados.items():          # cada lado se recorta solo si no deja fuera ningún pin
            q = rec.intersection(sp)
            perdidos = [k for k in dentro if not q.contains(Point(*PINS[k][:2]))]
            if perdidos:
                salvados.append(f"{lado} ({', '.join(perdidos)})")
                continue
            if q.area < rec.area * .999:
                rec = q; cortados.append(lado)
        for cx, cy, l1, l2 in ((x0, y0, "oeste", "norte"), (x1, y0, "este", "norte"), (x0, y1, "oeste", "sur"), (x1, y1, "este", "sur")):
            if l1 not in [s.split()[0] for s in salvados] and l2 not in [s.split()[0] for s in salvados]:
                q = rec.difference(Point(cx, cy).buffer(r, 32))
                if all(q.contains(Point(*PINS[k][:2])) for k in dentro):
                    rec = q
        if rec.geom_type != "Polygon":
            rec = max(getattr(rec, "geoms", [rec]), key=lambda g: g.area)
        perdida = 1 - rec.area / pol.area
        if perdida < .10:          # fugas chicas (≤ 6 %): se quedan; ahí caen puntos de borde (el rastreador de K5 en Estepas)
            if salvados:
                notas[z] = f"sin recortar (fuga chica); el lado {', '.join(salvados)} dejaría fuera pines"
            continue
        rec = rec.simplify(Wl * .002)
        out[z] = dict(out[z], lienzo=[[round(x, 1), round(y, 1)] for x, y in list(rec.exterior.coords)[:-1]],
                      recortado=round(perdida, 3))
        notas[z] = (f"recortado a su mapa M ({', '.join(cortados)}): fuera quedaba el {perdida * 100:.0f} % del contorno"
                    + (f"; NO se recorta {', '.join(salvados)}" if salvados else ""))
    out["_nota"] = ("zonas.json con cada contorno recortado a lo que cubre su mapa M (atlas/papel/losas.py, 3-dic): así la losa "
                    "no enseña nada fuera de su mapa de la tecla M. " + " · ".join(f"{k}: {v}" for k, v in notas.items()))
    json.dump(out, open(os.path.join(OUT, "zonas_m.json"), "w", encoding="utf-8"), indent=0, ensure_ascii=False)
    for k, v in notas.items():
        print(f"  zonas_m {k}: {v}")
    return out


# ------------------------------------------------------------------------------ comprobación con pines
# TT = coordenada del PNJ en su tooltip de Wowhead Forever (% de la zona = % del mapa M; mapas/_puntos.json), independiente del
# pin del mapa mundial (lienzo): el pin pasado por el rect de la zona debe caer en la misma coordenada del mapa M.
PARES = [("estepas", "helendis", 85.6, 69.0), ("estepas", "maxwell", 84.6, 68.8), ("crestagrana", "solomon", 30.0, 44.2),
         ("inhospitas", "dientegore", 5.8, 47.6), ("peste_oeste", "myranda", 50.8, 77.8), ("marjal", "brasaliza", 56.8, 87.4),
         ("hyjal", "bluebell", 55.0, 82.8), ("hyjal", "fayran", 68.6, 44.0)]
# pin del mapa mundial ↔ dibujo del propio mapa M (medido a ojo sobre recortes del mapa M, % del ancho de la zona, 3-dic)
DIBUJO = [("crestagrana", "villa_lago", "rótulo y casas de VILLA DEL LAGO", .7), ("marjal", "theramore", "ISLA THERAMORE", .5),
          ("cuna_invierno", "vista_eterna", "pueblo de VISTA ETERNA", 1.4), ("tanaris", "chronalis", "CAVERNAS DEL TIEMPO", .5),
          ("humedales", "axtroz", "GRIM BATOL", .5), ("inhospitas", "kargath", "KARGATH", 2.0),
          ("marjal", "guarida_onyxia", "CIÉNAGA DE LOS DRAGONES", .5),
          ("hyjal", "cumbre_eternidad", "rótulo SUMMIT OF ETERNITY (el pin es el del rótulo de subzona)", 2.5)]
# desplazamiento del mapa M contra las costas/lagos de las teselas 3D de Wowhead (correlación de máscaras de agua, ±5 %,
# escala 1; % del ancho/alto de la zona; scratchpad del 3-dic). Las zonas sin costa no dan medida fiable.
COSTAS = {"azshara": (-0.33, 0.00), "marjal": (0.00, -0.25), "desolace": (0.83, -1.25), "humedales": (0.33, -0.25),
          "peste_oeste": (-0.17, 0.75), "cuna_invierno": (0.33, -0.25), "tanaris": (0.83, -2.25)}


def registro():
    out = {}
    errs = {}
    for z, pin, tx, ty in PARES:
        (x0, y0), (x1, y1) = MM[z][2]
        x, y = PINS[pin][:2]
        u, v = (x - x0) / (x1 - x0) * 100, (y - y0) / (y1 - y0) * 100
        errs.setdefault(z, []).append(dict(pin=pin, tooltip=[tx, ty], pin_en_mapa=[round(u, 2), round(v, 2)],
                                           error_pct_ancho=round(float(np.hypot(u - tx, (v - ty) * (y1 - y0) / (x1 - x0))), 2)))
    for z in MM:
        out[z] = dict(area=MM[z][0], mapa=f"mapas/{MM[z][1]}", mapa_hd=os.path.relpath(fuente_mapa(z), V).replace("\\", "/"),
                      rect=MM[z][2], fuente="places kind=zone de nether.wowhead.com/forever/data/world-map (3-dic)")
        if z in errs:
            out[z]["pines_tooltip"] = errs[z]
        if z in COSTAS:
            out[z]["costa_desplazamiento_pct"] = COSTAS[z]
        dib = [dict(pin=p, dibujo=t, error_aprox_pct=e) for zz, p, t, e in DIBUJO if zz == z]
        if dib:
            out[z]["pines_sobre_dibujo"] = dib
    return out


# ------------------------------------------------------------------------------ hojas de revisión (≤ 640 px)
def hojas(R, zs, usado, zm_json=None):
    rev = os.path.join(V, "previews", "atlas_rev") if OUT == AQ else OUT
    os.makedirs(rev, exist_ok=True)
    L = cv2.imread(os.path.join(OUT, f"{R}_losas.jpg"))
    H, W = L.shape[:2]
    a = L.copy()
    lw = max(2, W // 700)
    for z, q in zs.items():
        cv2.polylines(a, [np.round(q).astype(np.int32)], True, (255, 0, 255), lw)
        if zm_json and zm_json.get(z, {}).get("recortado"):
            qq = lienzo_a_px(zm_json[z]["lienzo"], RECTS[R]["rect"], W, H)
            cv2.polylines(a, [np.round(qq).astype(np.int32)], True, (255, 255, 0), lw)
        c = q.mean(0)
        cv2.putText(a, z, (int(c[0]) - 40, int(c[1])), cv2.FONT_HERSHEY_SIMPLEX, W / 1400, (255, 255, 255), lw + 1)
    for k, (x, y, *_) in PINS.items():
        p = lienzo_a_px([[x, y]], RECTS[R]["rect"], W, H)[0]
        if 0 <= p[0] < W and 0 <= p[1] < H:
            cv2.circle(a, (int(p[0]), int(p[1])), max(4, W // 300), (0, 255, 255), lw)
    cv2.imwrite(os.path.join(rev, f"losas_{R}.jpg"), cv2.resize(a, (640, round(640 * H / W)), interpolation=cv2.INTER_AREA),
                [cv2.IMWRITE_JPEG_QUALITY, 90])
    # por zona: recorte de la losa (con su contorno) | mapa M original en el mismo encuadre
    filas = []
    for z, q in zs.items():
        zm = PROPIO.get(z, z)
        if zm not in MM or usado[z]["mapa"] is None:
            continue
        (x0, y0), (x1, y1) = q.min(0), q.max(0)
        mx, my = (x1 - x0) * .08 + 4, (y1 - y0) * .08 + 4
        bx0, by0, bx1, by1 = caja((x0 - mx, y0 - my), (x1 + mx, y1 + my), W, H)
        if bx1 - bx0 < 8 or by1 - by0 < 8:
            continue
        izq = L[by0:by1, bx0:bx1].copy()
        cv2.polylines(izq, [np.round(q - [bx0, by0]).astype(np.int32)], True, (255, 0, 255), max(1, (bx1 - bx0) // 300))
        if zm_json and zm_json.get(z, {}).get("recortado"):
            qq = lienzo_a_px(zm_json[z]["lienzo"], RECTS[R]["rect"], W, H)
            cv2.polylines(izq, [np.round(qq - [bx0, by0]).astype(np.int32)], True, (255, 255, 0), max(1, (bx1 - bx0) // 300))
        # el mapa M original en el mismo encuadre (rect de su zona), sin nada más
        (a0, b0, a1, b1), img, v, _ = colocar(zm, R, W, H)
        lien = np.zeros((H, W, 3), np.uint8); vf = np.full((H, W), -1, np.float32)
        lien[b0:b1, a0:a1] = img; vf[b0:b1, a0:a1] = v
        der = lien[by0:by1, bx0:bx1].copy()
        der[vf[by0:by1, bx0:bx1] <= 0] //= 3          # fuera de su mapa M (o en su marco): oscurecido
        e = min(316 / (bx1 - bx0), 210 / (by1 - by0))          # cada panel cabe en 316 x 210, sin deformar
        w2, h2 = max(8, round((bx1 - bx0) * e)), max(8, round((by1 - by0) * e))
        fila = np.zeros((max(h2, 24), 640, 3), np.uint8)
        fila[:h2, :w2] = cv2.resize(izq, (w2, h2), interpolation=cv2.INTER_AREA)
        fila[:h2, 324:324 + w2] = cv2.resize(der, (w2, h2), interpolation=cv2.INTER_AREA)
        cv2.putText(fila, f"{z} ({usado[z]['en_su_mapa'] * 100:.0f}% en su mapa M)", (6, 18), cv2.FONT_HERSHEY_SIMPLEX, .5,
                    (255, 255, 255), 2)
        filas.append(fila)
    k, n, pila = 0, 0, []
    for f in filas + [None]:
        if f is not None and sum(p.shape[0] for p in pila) + f.shape[0] <= 640:
            pila.append(f); continue
        if pila:
            cv2.imwrite(os.path.join(rev, f"losas_{R}_zonas{n}.jpg"), np.vstack(pila), [cv2.IMWRITE_JPEG_QUALITY, 90]); n += 1
        pila = [f] if f is not None else []


if __name__ == "__main__":
    pols = contornos()
    zm_json = zonas_m(pols)
    info = {"_nota": ("rect de cada mapa M de zona en el LIENZO del mapa mundial de Wowhead Forever (el mapa M de 1024x683 cubre "
                      "el rect entero: lienzo X = x0 + u·(x1 − x0)); pines_tooltip = coordenada del tooltip del PNJ contra su pin "
                      "pasado por el rect (error en % del ancho de la zona); costa_desplazamiento_pct = du, dv del mapa M contra "
                      "las costas de las teselas 3D. Lo usa atlas/papel/losas.py → <rect>_losas.jpg."),
            "zonas": registro(), "losas": {}}
    for R in SALIDAS:
        usado, zs, tam = armar(R, pols)
        info["losas"][R] = dict(archivo=f"atlas/papel/{R}_losas.jpg", tam=list(tam), zonas=usado)
        if "--hojas" in sys.argv:
            hojas(R, zs, usado, zm_json)
    json.dump(info, open(os.path.join(OUT, "rects_zona_m.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("rects_zona_m.json")
