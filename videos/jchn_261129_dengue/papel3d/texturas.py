# -*- coding: utf-8 -*-
"""Texturas del mundo de papel (29-nov-2026). Tres capas de mapa, cada una con DOS CARAS:
  *_lapiz.png  = mapa a lápiz sobre papel crema (curvas de nivel reales, sombreado a rayitas, ríos, caminos, letreros)
  *_color.png  = la misma tierra en papel de color (verde de huerta, ocre de cerro, río turquesa, calles, manzanas)
Capas: estado (Zacatecas entero), canon (cañón de Juchipila), pueblo (Juchipila).
También escribe mapa.json: lugares, casas (en las manzanas reales), cerros de papel, árboles y la máscara del estado.
Mundo en km: origen = Juchipila, x al este, z al sur.
uso: python papel3d/texturas.py [capa ...]
"""
import json
import math
import os
import random
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQ = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQ, "datos")
T = os.path.join(AQ, "tex")
os.makedirs(T, exist_ok=True)
LAT0, LON0 = 21.4088, -103.1163
KX, KZ = 111.32 * math.cos(math.radians(LAT0)), 110.57
FONT_LAPIZ = "C:/Windows/Fonts/segoepr.ttf"
FONT_LAPIZ_B = "C:/Windows/Fonts/segoeprb.ttf"

CAPAS = {   # bbox (s, o, n, e), px por km, dem, curvas cada (m), curvas maestras cada (m)
    "estado": dict(bbox=(20.95, -104.50, 25.20, -100.65), ppk=7.5, dem="dem_estado", c=200, cm=1000),
    "canon": dict(bbox=(21.20, -103.36, 21.75, -102.88), ppk=40, dem="dem_canon", c=50, cm=250),
    "pueblo": dict(bbox=(21.385, -103.135, 21.430, -103.095), ppk=400, dem="dem_canon", c=10, cm=50),
}


def xz(lat, lon):
    return (lon - LON0) * KX, -(lat - LAT0) * KZ


def latlon(x, z):
    return LAT0 - z / KZ, LON0 + x / KX


def osm(nombre):
    return json.load(open(os.path.join(D, nombre), encoding="utf-8"))["elements"]


class Capa:
    def __init__(self, nombre):
        self.n = nombre
        c = CAPAS[nombre]
        s, o, n, e = c["bbox"]
        self.x0, self.z0 = xz(n, o)
        self.x1, self.z1 = xz(s, e)
        self.ppk = c["ppk"]
        self.W = int(round((self.x1 - self.x0) * self.ppk))
        self.H = int(round((self.z1 - self.z0) * self.ppk))
        self.c = c
        self.dem = self._dem()

    def px(self, lat, lon):
        x, z = xz(lat, lon)
        return (x - self.x0) * self.ppk, (z - self.z0) * self.ppk

    def _dem(self):
        meta = json.load(open(os.path.join(D, self.c["dem"] + "_meta.json")))
        dem = np.load(os.path.join(D, self.c["dem"] + ".npy"))
        jj, ii = np.meshgrid(np.arange(self.W), np.arange(self.H))
        x = self.x0 + (jj + .5) / self.ppk
        z = self.z0 + (ii + .5) / self.ppk
        lat, lon = latlon(x, z)
        k = 2 ** meta["z"]
        tx = (lon + 180) / 360 * k
        ty = (1 - np.log(np.tan(np.radians(lat)) + 1 / np.cos(np.radians(lat))) / np.pi) / 2 * k
        mx = ((tx - meta["tx0"]) * 256 - .5).astype(np.float32)
        my = ((ty - meta["ty0"]) * 256 - .5).astype(np.float32)
        out = cv2.remap(dem.astype(np.float32), mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        sig = max(1.0, self.ppk / 40 * 1.2) if self.n == "pueblo" else 0.8
        return cv2.GaussianBlur(out, (0, 0), sig)

    def lineas(self, coords):
        return np.array([self.px(p["lat"], p["lon"]) for p in coords], np.float32)


# ------------------------------------------------------------------ papel y lápiz
rnd = np.random.default_rng(7)


def ruido(h, w, escala, sem=0):
    g = np.random.default_rng(sem).random((max(2, h // escala + 2), max(2, w // escala + 2))).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)


def papel(h, w, base, sem=1):
    """papel con grano y fibras: base RGB 0..1"""
    g = .55 * ruido(h, w, 3, sem) + .3 * ruido(h, w, 17, sem + 1) + .15 * ruido(h, w, 90, sem + 2)
    fib = np.zeros((h, w), np.float32)
    rr = np.random.default_rng(sem + 3)
    for _ in range(int(h * w / 9000)):
        x, y = rr.integers(0, w), rr.integers(0, h)
        a = rr.random() * math.pi
        L = rr.integers(6, 26)
        cv2.line(fib, (int(x), int(y)), (int(x + L * math.cos(a)), int(y + L * math.sin(a))), 1.0, 1, cv2.LINE_AA)
    k = (g - .5) * .09 - fib * .035
    return np.clip(np.array(base, np.float32)[None, None, :] * (1 + k[..., None]), 0, 1)


class Lapiz:
    """capa de tinta (0..1) que al final oscurece el papel; trazo con grano"""
    def __init__(self, h, w):
        self.h, self.w = h, w
        self.t = np.zeros((h, w), np.float32)

    def linea(self, pts, grosor=1, fuerza=.75, temblor=0.0, cerrada=False):
        if len(pts) < 2:
            return
        p = np.array(pts, np.float32)
        if temblor:
            p = p + rnd.normal(0, temblor, p.shape).astype(np.float32)
        capa = np.zeros_like(self.t)
        cv2.polylines(capa, [np.round(p * 4).astype(np.int32)], cerrada, fuerza, max(1, int(round(grosor))), cv2.LINE_AA, 2)
        np.maximum(self.t, capa, out=self.t)

    def discontinua(self, pts, paso=10, hueco=6, **kw):
        p = np.array(pts, np.float32)
        seg = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        if seg[-1] < 1:
            return
        s = 0.0
        while s < seg[-1]:
            a, b = s, min(s + paso, seg[-1])
            xs = np.interp(np.linspace(a, b, 4), seg, p[:, 0])
            ys = np.interp(np.linspace(a, b, 4), seg, p[:, 1])
            self.linea(np.c_[xs, ys], **kw)
            s += paso + hueco

    def aplicar(self, papel_rgb, color=(.22, .22, .25)):
        grano = .65 + .35 * ruido(self.h, self.w, 2, 11)
        a = np.clip(self.t * grano, 0, 1)[..., None]
        return papel_rgb * (1 - a) + np.array(color, np.float32) * a


def rayado(h, w, paso=7, ang=35, sem=0):
    jj, ii = np.meshgrid(np.arange(w), np.arange(h))
    a = math.radians(ang)
    d = (jj * math.cos(a) + ii * math.sin(a)) / paso
    d = d + ruido(h, w, 40, sem) * .6
    return np.clip(1 - np.abs((d % 1) - .5) * 5, 0, 1).astype(np.float32)


def sombreado(dem, ppk):
    gy, gx = np.gradient(dem, 1000 / ppk)
    pend = np.hypot(gx, gy)
    luz = (-gx * -.6 + -gy * -.8)     # luz del noroeste
    return pend, np.clip(-luz / (pend + 1e-6) * np.clip(pend * 4, 0, 1), 0, 1)


def curvas(dem, paso):
    lv = np.arange(math.ceil(dem.min() / paso) * paso, dem.max(), paso)
    out = []
    for v in lv:
        m = (dem > v).astype(np.uint8)
        cs, _ = cv2.findContours(m, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        for c in cs:
            if len(c) > 12:
                out.append((v, c[:, 0, :].astype(np.float32)))
    return out


def texto(img, xy, txt, tam, color, fuente=FONT_LAPIZ, ang=0, ancla="mm", espaciado=0):
    f = ImageFont.truetype(fuente, int(tam))
    if espaciado:
        txt = (" " * espaciado).join(txt)
    if not ang:
        ImageDraw.Draw(img).text(xy, txt, font=f, fill=color, anchor=ancla)
        return
    l, t, r, b = f.getbbox(txt)
    cap = Image.new("RGBA", (r - l + 20, b - t + 20), (0, 0, 0, 0))
    ImageDraw.Draw(cap).text((10 - l, 10 - t), txt, font=f, fill=color)
    cap = cap.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(cap, (int(xy[0] - cap.width / 2), int(xy[1] - cap.height / 2)))


# ------------------------------------------------------------------ datos OSM comunes
def caminos_y_rios(capa, fuente):
    rios, caminos = [], []
    for e in osm(fuente):
        if e["type"] != "way" or "geometry" not in e:
            continue
        tg = e.get("tags", {})
        if "waterway" in tg:
            rios.append((tg["waterway"], tg.get("name", ""), capa.lineas(e["geometry"])))
        elif "highway" in tg:
            caminos.append((tg["highway"], capa.lineas(e["geometry"])))
    return rios, caminos


def limites_estado(capa):
    """anillos exteriores del estado y de los municipios (en px)"""
    estado, munis = [], []
    for e in osm("osm_estado.json"):
        if e["type"] != "relation":
            continue
        anillos = [capa.lineas(m["geometry"]) for m in e.get("members", []) if m.get("role") == "outer" and "geometry" in m]
        (estado if e["tags"].get("admin_level") == "4" else munis).append((e["tags"].get("name", ""), anillos))
    return estado, munis


def unir_anillos(segs, tol=2.0):
    """une los tramos de un límite en anillos cerrados"""
    segs = [s.copy() for s in segs if len(s) > 1]
    out = []
    while segs:
        cur = segs.pop(0)
        cambio = True
        while cambio:
            cambio = False
            for i, s in enumerate(segs):
                if np.hypot(*(cur[-1] - s[0])) < tol:
                    cur = np.vstack([cur, s[1:]]); segs.pop(i); cambio = True; break
                if np.hypot(*(cur[-1] - s[-1])) < tol:
                    cur = np.vstack([cur, s[::-1][1:]]); segs.pop(i); cambio = True; break
                if np.hypot(*(cur[0] - s[-1])) < tol:
                    cur = np.vstack([s[:-1], cur]); segs.pop(i); cambio = True; break
                if np.hypot(*(cur[0] - s[0])) < tol:
                    cur = np.vstack([s[::-1][:-1], cur]); segs.pop(i); cambio = True; break
        out.append(cur)
    return out


# ------------------------------------------------------------------ colores
def color_tierra(dem, norte, lado_canon=False):
    """papel de color según altura (y más seco al norte)"""
    verde = np.array([.50, .70, .29]); oliva = np.array([.62, .68, .33]); ocre = np.array([.85, .70, .40])
    pino = np.array([.33, .50, .27]); arena = np.array([.90, .78, .52])
    h = dem
    c = np.zeros(dem.shape + (3,), np.float32)
    t1 = np.clip((h - 1250) / 400, 0, 1)[..., None]
    t2 = np.clip((h - 1900) / 350, 0, 1)[..., None]
    t3 = np.clip((h - 2350) / 300, 0, 1)[..., None]
    c[:] = verde
    c = c * (1 - t1) + oliva * t1
    c = c * (1 - t2) + ocre * t2
    c = c * (1 - t3) + pino * t3
    if norte is not None:   # el norte del estado es semidesierto
        s = np.clip(norte, 0, 1)[..., None]
        c = c * (1 - s * .7) + arena * s * .7
    return c.astype(np.float32)


def florecitas(img, mascara, dens, sem, colores, tam):
    """estampado de bordado: florecitas y puntadas sobre el papel de color"""
    h, w = mascara.shape
    rr = np.random.default_rng(sem)
    d = ImageDraw.Draw(img)
    n = int(h * w * dens)
    xs, ys = rr.integers(0, w, n), rr.integers(0, h, n)
    for x, y in zip(xs, ys):
        if mascara[y, x] < .5:
            continue
        col = colores[rr.integers(0, len(colores))]
        r = tam * (.7 + rr.random() * .6)
        tipo = rr.integers(0, 3)
        if tipo == 0:
            for k in range(5):
                a = k * 2 * math.pi / 5 + rr.random()
                d.ellipse([x + math.cos(a) * r - r * .45, y + math.sin(a) * r - r * .45, x + math.cos(a) * r + r * .45,
                           y + math.sin(a) * r + r * .45], fill=col)
            d.ellipse([x - r * .4, y - r * .4, x + r * .4, y + r * .4], fill=(250, 226, 120, 255))
        elif tipo == 1:
            d.line([x - r, y + r * .5, x, y - r * .5, x + r, y + r * .5], fill=col, width=max(1, int(r * .35)))
        else:
            d.ellipse([x - r * .35, y - r * .35, x + r * .35, y + r * .35], fill=col)


def a_img(rgb):
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


def guardar(img, nombre, calidad=None):
    ruta = os.path.join(T, nombre)
    im = img.convert("RGB")
    if nombre.endswith(".jpg"):
        im.save(ruta, quality=calidad or 92)
    else:
        im.save(ruta)
    print(" ", nombre, im.size)


# ------------------------------------------------------------------ capa ESTADO
def capa_estado(M):
    C = Capa("estado")
    h, w = C.H, C.W
    dem = C.dem
    estado, munis = limites_estado(C)
    anillos_edo = unir_anillos([a for _, an in estado for a in an], tol=3)
    mascara = np.zeros((h, w), np.uint8)
    for a in anillos_edo:
        if len(a) > 20:
            cv2.fillPoly(mascara, [np.round(a).astype(np.int32)], 1)
    rios, caminos = caminos_y_rios(C, "osm_estado.json")

    # --- lápiz
    base = papel(h, w, (.94, .91, .84), 21)
    L = Lapiz(h, w)
    pend, somb = sombreado(dem, C.ppk)
    L.t = np.maximum(L.t, rayado(h, w, 6, 35, 3) * np.clip(somb * 1.4, 0, 1) * .38)
    for v, c in curvas(dem, C.c["c"]):
        L.linea(c, 1, .42 if v % C.c["cm"] else .7)
    for tipo, nom, p in rios:
        L.linea(p, 2, .7)
    for tipo, p in caminos:
        L.linea(p, 1, .55)
        L.linea(p + 2.2, 1, .4)
    for nom, an in munis:
        for a in an:
            L.discontinua(a, 9, 5, grosor=1, fuerza=.5)
    for a in anillos_edo:
        L.linea(a, 3, .95, cerrada=True)
    # cuadrícula de mapa viejo
    for k in range(0, w, 150):
        L.linea([(k, 0), (k, h)], 1, .12)
    for k in range(0, h, 150):
        L.linea([(0, k), (w, k)], 1, .12)
    lap = a_img(L.aplicar(base))
    tinta = (60, 58, 66, 235)
    for nom, (lat, lon), tam, ang in [("Z A C A T E C A S", (23.55, -102.85), 120, 0), ("DURANGO", (23.9, -104.25), 70, 72),
                                      ("JALISCO", (21.35, -103.95), 70, 0), ("NAYARIT", (22.25, -104.33), 56, 80),
                                      ("AGUASCALIENTES", (21.95, -102.35), 46, 0), ("SAN LUIS POTOSÍ", (22.9, -100.85), 60, 88),
                                      ("COAHUILA", (25.02, -102.4), 64, 0)]:
        texto(lap, C.px(lat, lon), nom, tam, tinta, FONT_LAPIZ_B if nom.startswith("Z") else FONT_LAPIZ, ang)
    for nom, (lat, lon), tam in [("Juchipila", (21.4088, -103.1163), 34), ("Fresnillo", (23.1747, -102.8697), 38),
                                 ("Zacatecas", (22.7709, -102.5832), 38), ("Jalpa", (21.6326, -102.9778), 30),
                                 ("Tlaltenango", (21.7813, -103.3026), 30), ("Guadalupe", (22.7470, -102.5180), 30),
                                 ("Apozol", (21.4699, -103.0899), 26), ("Sombrerete", (23.6333, -103.6397), 32),
                                 ("Río Grande", (23.8256, -103.0335), 30), ("Pinos", (22.2958, -101.5753), 30),
                                 ("Nochistlán", (21.3633, -102.8478), 28), ("Valparaíso", (22.7706, -103.5697), 30)]:
        x, y = C.px(lat, lon)
        ImageDraw.Draw(lap).ellipse([x - 5, y - 5, x + 5, y + 5], outline=tinta, width=2)
        texto(lap, (x + 10, y - 4), nom, tam, tinta, ancla="lm")
    guardar(lap, "estado_lapiz.jpg")

    # --- color
    norte = np.clip((np.arange(h)[:, None] * np.ones((1, w)) / h - .05) * -1 + .55, 0, 1) * 0 + \
        np.clip((1 - np.arange(h)[:, None] / h) * 1.2 - .35, 0, 1) * np.ones((1, w))
    col = color_tierra(dem, norte)
    col = col * (1 - .25 * np.clip(somb, 0, 1)[..., None]) * papel(h, w, (1, 1, 1), 31)
    img = a_img(col)
    florecitas(img, mascara.astype(np.float32), .00035, 4,
               [(240, 205, 90, 255), (200, 90, 70, 255), (250, 245, 230, 255), (95, 140, 60, 255)], 2.6)
    d = ImageDraw.Draw(img)
    for tipo, nom, p in rios:
        d.line([tuple(q) for q in p], fill=(46, 140, 140, 255), width=5)
        d.line([tuple(q) for q in p], fill=(120, 200, 196, 255), width=2)
    for tipo, p in caminos:
        d.line([tuple(q) for q in p], fill=(244, 232, 205, 255), width=4)
    for nom, an in munis:
        for a in an:
            pts = [tuple(q) for q in a]
            for i in range(0, len(pts) - 1, 2):
                d.line([pts[i], pts[i + 1]], fill=(255, 250, 235, 200), width=2)
    for a in anillos_edo:
        d.line([tuple(q) for q in a] + [tuple(a[0])], fill=(255, 252, 240, 255), width=6)
    col_rgb = np.asarray(img.convert("RGB")).astype(np.float32) / 255
    # fuera del estado el color es el mismo lápiz (esas piezas no se voltean)
    lap_rgb = np.asarray(lap.convert("RGB")).astype(np.float32) / 255
    m3 = cv2.GaussianBlur(mascara.astype(np.float32), (0, 0), 1.5)[..., None]
    fin = col_rgb * m3 + lap_rgb * (1 - m3)
    guardar(a_img(fin), "estado_color.jpg")
    mm = cv2.resize(mascara * 255, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    Image.fromarray(mm).save(os.path.join(T, "estado_mascara.png"))
    M["capas"]["estado"] = dict(x0=C.x0, z0=C.z0, x1=C.x1, z1=C.z1)


# ------------------------------------------------------------------ capa CAÑÓN
def capa_canon(M):
    C = Capa("canon")
    h, w = C.H, C.W
    dem = C.dem
    rios, caminos = caminos_y_rios(C, "osm_canon.json")
    pend, somb = sombreado(dem, C.ppk)
    base = papel(h, w, (.94, .91, .84), 41)
    L = Lapiz(h, w)
    L.t = np.maximum(L.t, rayado(h, w, 7, 35, 5) * np.clip(somb * 1.5, 0, 1) * .42)
    for v, c in curvas(dem, C.c["c"]):
        L.linea(c, 1, .38 if v % C.c["cm"] else .66)
    for tipo, nom, p in rios:
        if tipo == "river":
            L.linea(p, 2, .75); L.linea(p + 3, 1, .5)
        else:
            L.linea(p, 1, .45)
    for tipo, p in caminos:
        if tipo in ("primary", "secondary", "tertiary", "trunk"):
            L.linea(p, 1, .6); L.linea(p + 3, 1, .45)
        else:
            L.linea(p, 1, .35)
    lap = a_img(L.aplicar(base))
    tinta = (60, 58, 66, 235)
    ocupado = []
    lugares = [e for e in osm("osm_canon.json") if e["type"] == "node" and e.get("tags", {}).get("place") in ("town", "village")]
    lugares.sort(key=lambda e: e["tags"]["place"] != "town")
    for e in lugares:
        nom = e["tags"].get("name", "").split(" (")[0]
        x, y = C.px(e["lat"], e["lon"])
        grande = e["tags"]["place"] == "town"
        tam = 34 if grande else 19
        caja = (x - 6, y - tam * .7, x + 12 + len(nom) * tam * .55, y + tam * .7)
        if any(not (caja[2] < o[0] or caja[0] > o[2] or caja[3] < o[1] or caja[1] > o[3]) for o in ocupado):
            continue
        ocupado.append(caja)
        ImageDraw.Draw(lap).ellipse([x - 4, y - 4, x + 4, y + 4], outline=tinta, width=2)
        texto(lap, (x + 9, y - 3), nom, tam, tinta, FONT_LAPIZ_B if grande else FONT_LAPIZ, ancla="lm")
    texto(lap, C.px(21.36, -103.27), "Sierra de Morones", 40, tinta, ang=70)
    texto(lap, C.px(21.50, -102.93), "Sierra de Nochistlán", 34, tinta, ang=75)
    texto(lap, C.px(21.33, -103.135), "Río Juchipila", 26, tinta, ang=80)
    guardar(lap, "canon_lapiz.jpg")

    col = color_tierra(dem, None)
    col = col * (1 - .3 * np.clip(somb, 0, 1)[..., None]) * papel(h, w, (1, 1, 1), 51)
    img = a_img(col)
    valle = (dem < 1450).astype(np.float32)
    florecitas(img, valle, .0012, 8, [(240, 205, 90, 255), (205, 85, 70, 255), (250, 245, 230, 255), (230, 140, 160, 255)], 3.2)
    florecitas(img, 1 - valle, .0006, 9, [(120, 95, 55, 255), (90, 120, 60, 255), (240, 225, 190, 255)], 3.0)
    d = ImageDraw.Draw(img)
    for tipo, nom, p in rios:
        if tipo == "river":
            d.line([tuple(q) for q in p], fill=(40, 130, 132, 255), width=10)
            d.line([tuple(q) for q in p], fill=(110, 196, 190, 255), width=4)
        else:
            d.line([tuple(q) for q in p], fill=(70, 150, 150, 220), width=2)
    for tipo, p in caminos:
        if tipo in ("primary", "secondary", "tertiary", "trunk"):
            d.line([tuple(q) for q in p], fill=(246, 236, 210, 255), width=5)
    guardar(img, "canon_color.jpg")
    M["capas"]["canon"] = dict(x0=C.x0, z0=C.z0, x1=C.x1, z1=C.z1)

    # cerros de papel, árboles y pitayas del cañón (en km)
    rr = random.Random(5)
    cerros, arboles, pitayas = [], [], []
    def libre(lst, x, z, dmin):
        return all((x - a["x"]) ** 2 + (z - a["z"]) ** 2 > dmin ** 2 for a in lst)
    for _ in range(9000):
        i, j = rr.randrange(h), rr.randrange(w)
        x, z = C.x0 + (j + .5) / C.ppk, C.z0 + (i + .5) / C.ppk
        if abs(x) < 1.6 and abs(z) < 1.8:     # el pueblo tiene su propia capa
            continue
        hh = float(dem[i, j])
        if hh > 1650 and libre(cerros, x, z, 2.6):
            cerros.append(dict(x=round(x, 3), z=round(z, 3), h=round(hh, 0), s=round(1.2 + (hh - 1650) / 600, 2),
                               r=round(rr.uniform(-.45, .45), 2), k=rr.randrange(4)))
        elif hh < 1380 and libre(arboles, x, z, .55):
            arboles.append(dict(x=round(x, 3), z=round(z, 3), s=round(rr.uniform(.6, 1.0), 2), k=rr.randrange(3)))
        elif 1380 <= hh < 1650 and libre(pitayas, x, z, .9):
            pitayas.append(dict(x=round(x, 3), z=round(z, 3), s=round(rr.uniform(.6, 1.0), 2)))
    M["cerros"], M["arboles"], M["pitayas"] = cerros, arboles, pitayas
    print("  cerros", len(cerros), "árboles", len(arboles), "pitayas", len(pitayas))


# ------------------------------------------------------------------ capa PUEBLO
def capa_pueblo(M):
    C = Capa("pueblo")
    h, w = C.H, C.W
    dem = C.dem
    rios, caminos = caminos_y_rios(C, "osm_canon.json")
    calles = np.zeros((h, w), np.uint8)
    anchos = {"primary": 22, "secondary": 18, "tertiary": 16, "residential": 11, "living_street": 9, "unclassified": 11,
              "service": 7, "footway": 4, "track": 6, "primary_link": 14}
    for tipo, p in caminos:
        cv2.polylines(calles, [np.round(p).astype(np.int32)], False, 255, anchos.get(tipo, 8), cv2.LINE_AA)
    rio = np.zeros((h, w), np.uint8)
    for tipo, nom, p in rios:
        cv2.polylines(rio, [np.round(p).astype(np.int32)], False, 255, 46 if tipo == "river" else 12, cv2.LINE_AA)
    dist = cv2.distanceTransform((calles < 128).astype(np.uint8), cv2.DIST_L2, 5)
    urbano = cv2.GaussianBlur(((dist < 42) & (rio < 128)).astype(np.float32), (0, 0), 6) > .5
    pend, somb = sombreado(dem, C.ppk)

    base = papel(h, w, (.94, .91, .84), 61)
    L = Lapiz(h, w)
    L.t = np.maximum(L.t, rayado(h, w, 8, 35, 7) * np.clip(somb * 1.6, 0, 1) * .4 * (1 - urbano))
    for v, c in curvas(dem, C.c["c"]):
        L.linea(c, 1, .30 if v % C.c["cm"] else .5)
    borde = cv2.Canny(calles, 50, 150)
    L.t = np.maximum(L.t, (borde > 0).astype(np.float32) * .72)
    for tipo, nom, p in rios:
        L.linea(p, 2, .7, temblor=.6); L.linea(p + 14, 1, .45, temblor=.6)
    # manzanas a lápiz: rayitas dentro de lo urbano
    L.t = np.maximum(L.t, rayado(h, w, 9, -40, 8) * (urbano & (calles < 128)).astype(np.float32) * .25)
    lap = a_img(L.aplicar(base))
    guardar(lap, "pueblo_lapiz.jpg")

    col = color_tierra(dem, None)
    col = col * (1 - .25 * np.clip(somb, 0, 1)[..., None]) * papel(h, w, (1, 1, 1), 71)
    teja = np.array([.80, .47, .36]); piso = np.array([.93, .86, .74])
    u3 = cv2.GaussianBlur(urbano.astype(np.float32), (0, 0), 2)[..., None]
    filas = .5 + .5 * np.sin(np.arange(h)[:, None] * 2 * np.pi / 7.0 + ruido(h, w, 30, 4) * 6)   # tejas en hileras
    manz = teja * (.86 + .14 * filas[..., None]) * (1 - .1 * ruido(h, w, 25, 5)[..., None])
    patios = (ruido(h, w, 22, 6) > .62)[..., None]
    manz = np.where(patios, piso * (1 - .06 * ruido(h, w, 5, 7)[..., None]), manz)
    col = col * (1 - u3) + manz * u3
    c3 = cv2.GaussianBlur((calles > 128).astype(np.float32), (0, 0), 1.2)[..., None]
    col = col * (1 - c3) + np.array([.95, .90, .80]) * (1 - .06 * ruido(h, w, 3, 8)[..., None]) * c3
    r3 = cv2.GaussianBlur((rio > 128).astype(np.float32), (0, 0), 2)[..., None]
    col = col * (1 - r3) + np.array([.18, .55, .55]) * r3
    img = a_img(col)
    florecitas(img, (~urbano & (rio < 128)).astype(np.float32), .0009, 12,
               [(240, 205, 90, 255), (205, 85, 70, 255), (250, 245, 230, 255), (230, 140, 160, 255)], 5)
    guardar(img, "pueblo_color.jpg")
    M["capas"]["pueblo"] = dict(x0=C.x0, z0=C.z0, x1=C.x1, z1=C.z1)

    # casas: en las manzanas, viendo a la calle más cercana
    gy, gx = np.gradient(cv2.GaussianBlur(dist, (0, 0), 2))
    rr = random.Random(9)
    casas = []
    cx_pl, cz_pl = 0.0, 0.0   # la plaza = el punto de Juchipila de OSM (origen)
    for _ in range(60000):
        i, j = rr.randrange(h), rr.randrange(w)
        if not (13 < dist[i, j] < 24) or rio[i, j] > 0 or not urbano[i, j]:
            continue
        x, z = C.x0 + (j + .5) / C.ppk, C.z0 + (i + .5) / C.ppk
        if any((x - c["x"]) ** 2 + (z - c["z"]) ** 2 < .026 ** 2 for c in casas):
            continue
        ang = math.atan2(-gx[i, j], -gy[i, j])      # hacia la calle (en el plano x,z de la imagen)
        dcen = math.hypot(x - cx_pl, z - cz_pl)
        casas.append(dict(x=round(x, 4), z=round(z, 4), a=round(ang, 3), d=round(dcen, 3), k=rr.randrange(8),
                          p=1 if rr.random() < .18 else 0))
        if len(casas) > 520:
            break
    M["casas"] = casas
    print("  casas", len(casas))


# ------------------------------------------------------------------
if __name__ == "__main__":
    ruta = os.path.join(AQ, "mapa.json")
    M = json.load(open(ruta, encoding="utf-8")) if os.path.exists(ruta) else {"capas": {}}
    pedidas = sys.argv[1:] or ["estado", "canon", "pueblo"]
    for n in pedidas:
        print(n)
        {"estado": capa_estado, "canon": capa_canon, "pueblo": capa_pueblo}[n](M)
    M["lugares"] = {k: dict(zip(("x", "z"), map(lambda v: round(v, 3), xz(*ll)))) for k, ll in {
        "Juchipila": (21.4088, -103.1163), "Apozol": (21.4699, -103.0899), "Fresnillo": (23.1747, -102.8697),
        "Zacatecas": (22.7709, -102.5832), "Guadalupe": (22.7470, -102.5180), "Tlaltenango": (21.7813, -103.3026),
        "Jalpa": (21.6326, -102.9778), "Moyahua": (21.2656, -103.1657)}.items()}
    json.dump(M, open(ruta, "w", encoding="utf-8"), ensure_ascii=False)
    print("mapa.json listo")
