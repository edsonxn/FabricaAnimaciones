# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D v2 de «ORO al 60 en WoW Forever: 15 FARMEOS para tu ÉPICA» (8-dic-2026, rehechas desde cero).
La v1 (Sonnet, animaciones recicladas, 3D sin sombras) vive en atlas/_v1/: de ella solo se copian estos AYUDANTES; ninguna forma.
Escritas en SEGUNDOS GLOBALES anclados a las PALABRAS de la voz; `toma()` las pasa a tiempo local.
Mientras la voz v2 no tenga `tiempo`, se usa una timeline ESTIMADA desde guion.py (atlas/_timeline_est.json); al salir la real,
volver a correr este archivo y renderizar de nuevo (todo va anclado a palabras, no a segundos a mano).
  python atlas/tomas.py                → atlas/tomas/*.json + atlas/tomas/_lista.json
  python nucleo/atlas3d/render.py videos/wow_oro_60/atlas/tomas/at_p15.json videos/wow_oro_60/atlas/render/_3d/at_p15.mp4
Coordenadas: atlas/puntos_wowhead.json (Wowhead Classic, g_mapperData; x,y 0-100 del mapa M de cada zona).
"""
import json
import math
import os
import re
import unicodedata

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/wow_oro_60"
WX = "/videos/_kit_atlas3d/wx"
CANDELABRO = WX + "/utileria/generalcandelabra01.glb"
W_, H_ = 1920, 1080

IDS_V2 = ["gancho", "regla", "p15", "p14", "p13", "overgear", "p12", "p11", "p10", "p9", "p8", "p7", "p6", "p5", "p4", "p3",
          "p2", "p1", "nopaga", "extras", "cuentas", "cierre"]


def _timeline_est():
    """timeline ESTIMADA desde guion.py (~150 ppm) mientras no exista la de la voz v2; mismo formato que timeline.json."""
    import ast
    src = open(os.path.join(V, "guion.py"), encoding="utf-8").read()
    arbol = ast.parse(src)
    esc = next(ast.literal_eval(n.value) for n in arbol.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "ESCENAS")
    t, out = 0.0, []
    for e in esc:
        t += e.get("pre", 0.0)
        e0, frs = t, []
        for i, tx in enumerate(e["frases"]):
            limpio = re.sub(r"\[[^\]]*\]", "", tx).strip()
            pal = limpio.split()
            dur = len(pal) / 2.59
            cs = sum(len(p) + 1 for p in pal)
            ws, s = [], t
            for p in pal:
                d = dur * (len(p) + 1) / cs
                ws.append(dict(w=p, s=round(s, 3), e=round(s + d, 3)))
                s += d
            frs.append(dict(key=f"{e['id']}_{i}", texto=limpio, t0=round(t, 3), t1=round(t + dur, 3), words=ws))
            t += dur + .45
        t += e.get("post", .3)
        out.append(dict(id=e["id"], t0=round(e0, 3), t1=round(t, 3), frases=frs))
    return dict(total=round(t, 3), escenas=out, estimada=True)


TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
if not set(IDS_V2) <= {e["id"] for e in TL["escenas"]}:
    TL = _timeline_est()
    json.dump(TL, open(os.path.join(AQUI, "_timeline_est.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"· timeline ESTIMADA (voz v2 aún sin `tiempo`): {TL['total']:.1f} s")
FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
ESC = {e["id"]: (e["inicio"] if "inicio" in e else e["t0"], e["fin"] if "fin" in e else e["t1"]) for e in TL["escenas"]}   # 8-dic: bordes de toma = bordes de escena (no a mano)
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
RZM = json.load(open(os.path.join(AQUI, "papel", "rects_zona_m.json"), encoding="utf-8"))


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def _frases_reescritas():
    """frase cambiada en guion.py cuya voz aún no pasó por `tiempo` → palabras ESTIMADAS (2,59 pal/s) desde su t0, y las
    frases siguientes de la misma escena se corren lo que crezca (se arregla solo al llegar la timeline nueva)."""
    if TL.get("estimada"):
        return []
    est = {f["key"]: f["texto"] for e in _timeline_est()["escenas"] for f in e["frases"]}
    hechas = []
    for e in TL["escenas"]:
        delta = 0.0
        for f in e["frases"]:
            if delta:
                f["t0"], f["t1"] = round(f["t0"] + delta, 3), round(f["t1"] + delta, 3)
                f["words"] = [dict(w, s=round(w["s"] + delta, 3), e=round(w["e"] + delta, 3)) for w in f["words"]]
            g = est.get(f["key"])
            if g and _n(g) != _n(f["texto"]):
                pal = g.split()
                dur = len(pal) / 2.59
                cs = sum(len(p) + 1 for p in pal)
                ws, t = [], f["t0"]
                for p in pal:
                    d = dur * (len(p) + 1) / cs
                    ws.append(dict(w=p, s=round(t, 3), e=round(t + d, 3)))
                    t += d
                delta += f["t0"] + dur - f["t1"]
                f.update(texto=g, t1=round(f["t0"] + dur, 3), words=ws)
                hechas.append(f["key"])
        for k in ("t1", "fin"):
            if k in e and delta:
                e[k] = round(e[k] + delta, 3)
    return hechas


_REESC = _frases_reescritas()
if _REESC:
    print("· frases reescritas sin voz nueva (tiempos ESTIMADOS):", ", ".join(_REESC))
    FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}
    ESC = {e["id"]: (e["inicio"] if "inicio" in e else e["t0"], e["fin"] if "fin" in e else e["t1"]) for e in TL["escenas"]}


def F(k):
    return FR[k]["t0"]


def E(k):
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


ZONAS_LZ = json.load(open(os.path.join(AQUI, "papel", "zonas.json"), encoding="utf-8"))
if os.path.exists(os.path.join(AQUI, "papel", "zonas_m.json")):          # U14: contorno recortado a su mapa M
    ZONAS_LZ.update(json.load(open(os.path.join(AQUI, "papel", "zonas_m.json"), encoding="utf-8")))


def PAPEL(nombre, **kw):
    """fondo = MAPA M DEL CONTINENTE tal cual, plano, con la orla de verdad (orla MEDIDA de la textura, chequeo 12)."""
    fo, fb = (os.path.join(AQUI, "papel", f"{nombre}_{s}.jpg") for s in ("base_orla", "base"))
    c = dict(tipo="mapa", textura=f"{R}/atlas/papel/{nombre}_base_orla.jpg", orlaReal=True, segs=64, relieve=0,
             falda="#0d0b08", gris=.28)
    c["orla"] = round((Image.open(fo).size[0] / Image.open(fb).size[0] - 1) / 2, 4)
    c.update(kw)
    return c


def POLZ(mapa, zona):
    (x0, y0), (x1, y1) = RECTS[mapa]["rect"]
    return [[round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)] for x, y in ZONAS_LZ[zona]["lienzo"]]


def _dentro(pol, u, v):
    d = False
    for i in range(len(pol)):
        (ua, va), (ub, vb) = pol[i], pol[i - 1]
        if (va > v) != (vb > v) and u < (ub - ua) * (v - va) / (vb - va) + ua:
            d = not d
    return d


def adentro(pol, p, paso=.15):
    """si el punto cae fuera del contorno, lo acerca al centro hasta que cae dentro (y avisa)."""
    cu, cv = sum(a for a, _ in pol) / len(pol), sum(b for _, b in pol) / len(pol)
    q = list(p)
    for i in range(10):
        if _dentro(pol, *q):
            if i:
                print(f"  ajuste: {p} → {[round(q[0], 4), round(q[1], 4)]} (dentro de la losa)")
            return [round(q[0], 4), round(q[1], 4)]
        q = [q[0] + (cu - q[0]) * paso, q[1] + (cv - q[1]) * paso]
    return q


def _recorta01(pol):
    """recorta el contorno al cuadro [0,1]² de su textura (Sutherland-Hodgman)."""
    for eje, lim, dentro_ in ((0, 0., lambda a, l: a >= l), (0, 1., lambda a, l: a <= l),
                              (1, 0., lambda a, l: a >= l), (1, 1., lambda a, l: a <= l)):
        out = []
        for i in range(len(pol)):
            a, c = pol[i - 1], pol[i]
            ia, ic = dentro_(a[eje], lim), dentro_(c[eje], lim)
            if ia != ic:
                k = (lim - a[eje]) / (c[eje] - a[eje])
                out.append([round(a[0] + (c[0] - a[0]) * k, 4), round(a[1] + (c[1] - a[1]) * k, 4)])
            if ic:
                out.append(c)
        pol = out
    return pol


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=t0, dur=dur, **kw)


def ZONA(mapa, zona, tramos, elev=1.6, grosor=1.0, puntos=()):
    """losa de la zona con el MAPA M de la zona (papel/<mapa>_losas.jpg): sube en cada (t_sube, t_baja)."""
    pol = _recorta01(POLZ(mapa, zona))
    for p in puntos:
        if not _dentro(pol, *p):
            print(f"  AVISO: {p} no cae dentro de la losa {zona} ({mapa})")
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, textura=f"{R}/atlas/papel/{mapa}_losas.jpg", tinteK=.03, grosor=grosor,
             elev=E_, sale=S_, op=O_)
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .9, poligono=pol, n=60, trozos=20, tam=2.0 * grosor, vel=1.8 * grosor, sube=1.5 * grosor,
                         semilla=int(a * 7) % 97))
    return out, pol


LISTA = {}



GIRO_MAX = 35.0     # 8-dic (U20/§R59): el mapa SIEMPRE en su orientación original; girar un poco sí, voltearlo nunca


def _norte_arriba(camara):
    """Desenvuelve el giro de la cámara y, si se sale de ±GIRO_MAX (órbitas de 180-360°), lo comprime a ese arco
    conservando la dirección y el ritmo del movimiento: el mapa nunca queda de lado ni de cabeza."""
    ks = [q for q in camara if "giro" in q]
    if not ks:
        return camara
    gs, prev = [], None
    for q in ks:
        g = ((q["giro"] + 180) % 360) - 180
        if prev is not None:
            while g - prev > 180:
                g -= 360
            while g - prev < -180:
                g += 360
        gs.append(g); prev = g
    m = sum(gs) / len(gs)
    k = round(m / 360) * 360
    gs = [g - k for g in gs]
    lo, hi = min(gs), max(gs)
    if max(abs(lo), abs(hi)) > GIRO_MAX:
        c, span = (lo + hi) / 2, hi - lo
        f = min(1.0, 2 * GIRO_MAX / span) if span > 0 else 1.0
        gs = [(g - c) * f for g in gs]
    out = []
    it = iter(gs)
    for q in camara:
        if "giro" in q:
            q = dict(q, giro=round(next(it), 1))
        out.append(q)
    return out

def toma(nombre, g0, g1, capas, camara, **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c = dict(c)
        for k in ("t0", "t1", "t", "abre"):
            if isinstance(c.get(k), (int, float)):
                c[k] = round(c[k] - g0, 3)
        for k in ("relieve", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "zoom", "oscuro",
                  "pinturaK", "brilloK", "focoK", "sat", "quema", "papel", "vineta", "faroles_k"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("camina"):
            c["camina"] = [[round(a - g0, 3), u, v] for a, u, v in c["camina"]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        if c.get("golpes"):
            c["golpes"] = [round(x - g0, 3) for x in c["golpes"]]
        if isinstance(c.get("int"), list) and c["int"] and isinstance(c["int"][0], list):
            c["int"] = [[round(a - g0, 3), b] for a, b in c["int"]]
        if c.get("anims"):
            c["anims"] = [[round(x[0] - g0, 3), *x[1:]] for x in c["anims"]]
        return c
    for k in ("noche", "desenfoque"):
        if isinstance(EX.get(k), list) and EX[k] and isinstance(EX[k][0], list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("dofSano", True)
    camara = _norte_arriba(camara)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]


def flecha(de, a, t0, color, dur=1.3, ancho=1.2, arco=3.0, curva=0.0, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=t0, dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def icono_grande(nombre, lado=256):
    """ícono del juego (nucleo/datos/iconos_wow, bajado de zamimg por mg_wow.icono) ampliado para una lámina 3D."""
    dst = os.path.join(AQUI, "papel", f"ico_{nombre}.jpg")
    if not os.path.exists(dst):
        src = os.path.join(os.path.dirname(os.path.dirname(V)), "nucleo", "datos", "iconos_wow", nombre + ".jpg")
        Image.open(src).convert("RGB").resize((lado, lado), Image.LANCZOS).save(dst, quality=95)
    return f"{R}/atlas/papel/ico_{nombre}.jpg"

D_S = 100 * 2304 / 4096


def xyz(p, y):
    return [round((p[0] - .5) * 100, 2), y, round((p[1] - .5) * D_S, 2)]


def off(p, du, dv):
    """p desplazado du, dv UNIDADES del kit (x, z)."""
    return [round(p[0] + du / 100, 4), round(p[1] + dv / D_S, 4)]


def LET(t0, t1, p, texto, estilo, sub=None, dy=3.0, px=30, **kw):
    c = dict(tipo="letrero", u=p[0], v=p[1], dy=dy, texto=texto, t0=t0, t1=t1, px=px, estilo=estilo, **kw)
    if sub:
        c["sub"] = sub
    return c


def PM(papel, zona, fu, fv):
    """fracción (0-1) del archivo del mapa M de `zona` → u,v del papel `papel`."""
    (zx0, zy0), (zx1, zy1) = RZM["zonas"][zona]["rect"]
    (px0, py0), (px1, py1) = RECTS[papel]["rect"]
    x, y = zx0 + fu * (zx1 - zx0), zy0 + fv * (zy1 - zy0)
    return [round((x - px0) / (px1 - px0), 4), round((y - py0) / (py1 - py0), 4)]


WH = json.load(open(os.path.join(AQUI, "puntos_wowhead.json"), encoding="utf-8"))
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.dirname(V)))
from nucleo.atlas3d.biblioteca import modelos, poblado   # noqa: E402

SOL = [-70, 34, -45]
EV2D = {}
T2D = {}          # toma → [[t global, "qué pone la capa 2D"]] → tomas/_eventos2d.json


# ============================================================================================================================
# at_p15 · N.º 15 SABLES DE HIELO (Cuna del Invierno) — TOMA DE PRUEBA (§R54: su visto bueno antes de las demás)
# Papel cuna_norte (pergamino M de Kalimdor norte, plano, con letras) + losa = mapa M de Cuna del Invierno, glow VERDE
# (recolección: pieles). Coordenadas: Wowhead Classic (puntos_wowhead.json): Vista Eterna 61.3,37.4 · sables 233 puntos
# (envolvente) al NO, en la Roca Sable de Hielo · gigantes Machacahielo 62,69 (al sur; se anuncian en la frase 4).
# ============================================================================================================================
CN = "cuna_norte"
GRUNT_P = WX + "/npc_ok/grunt_pelea.glb"
TIGRE = WX + "/creature/tiger/tigerskinwhite.glb"                       # Sable de Hielo: displayId 9953 → tiger.m2 + tigerskinwhite
GIGANTE = WX + "/creature/mountaingiant/mountaingiant_tundragiant.glb"  # Gigante Machacahielo: displayId 6209 → mountaingiant + tundragiant
EVERLOOK = WX + "/world/wmo/kalimdor/collidabledoodads/winterspring/everlookwall/everlookwall.glb"   # muro real de Vista Eterna
ROCA_SAB = WX + "/world/kalimdor/winterspring/passivedoodads/frostsaberrock/winterspringfrostsaberrock.glb"


def ZC(x, y):
    """coordenada Wowhead (0-100) de Cuna del Invierno → u,v del papel cuna_norte."""
    return PM(CN, "cuna_invierno", x / 100, y / 100)


P15_0, P15_1 = ESC["p15"]
VISTA = ZC(61.3, 37.4)
SAB, ACE, CAZ, VIG = ZC(53.4, 16.4), ZC(52.4, 15.0), ZC(50.9, 12.2), ZC(50.2, 9.6)
GIG = ZC(62.0, 69.0)
HULL_SAB = [ZC(x, y) for x, y in WH["_hulls"]["cuna_sables_7431_7434"]]
ROCA = None   # se pone tras SAB (la Roca Sable de Hielo, detrás de la guarida)
PILA_ = off(SAB, 5.2, 1.2)    # al E de la guarida: fuera de los rótulos ALDEA ESTRELLA FUGAZ y ROCA SABLE DE HIELO (U2)
f = lambda i: f"p15_{i}"
tNum, tSab, tCuna = F(f(0)), W(f(0), "Sables"), W(f(0), "Cuna")
tNorte, tVista, tNiv, tTrab = W(f(0), "norte"), W(f(0), "Vista"), W(f(0), "nivel"), W(f(0), "Trabajo")
tDet, tCuero, tDoce, tTreinta = F(f(1)), W(f(1), "Cuero"), W(f(1), "doce"), W(f(1), "treinta")
tCuatro, tRecetas = W(f(1), "cuatro"), W(f(1), "recetas")
tCae, tSalva, tPell, tCinco = W(f(2), "cae"), W(f(2), "salva"), W(f(2), "Pellejo"), W(f(2), "cinco")
tEko, tQui = W(f(2), "E'ko"), W(f(2), "quince")
tGuias, tVeint, tPrud, tVc = W(f(3), "guias"), W(f(3), "veintisiete"), W(f(3), "prudente"), W(f(3), "veinticinco")
tUlt, tPuerta, tVolv, tGrande = W(f(4), "ultimo"), W(f(4), "puerta"), W(f(4), "volveremos"), W(f(4), "grande")

c15 = [PAPEL(CN, gris=.22)]
losa15, POL15 = ZONA(CN, "cuna_invierno", [(tSab - .35, None)], puntos=[VISTA, SAB, GIG])
losa15[0].update(brillo="#7be36b", brilloAncho=2.4, brilloK=[[tSab, 1], [tVc - .2, 1], [tVc + .8, .45]],
                 tinte="#9fe8ff", tinteK=[[tSab, 0], [tCuna, .10]])
c15 += losa15
# bioma del juego (U16, biblioteca): pocos árboles ERGUIDOS y chicos + rocas, fuera de las letras del mapa M (U2) y de los claros
def puntos_bioma(pol, n, semilla, evitar, alto=(1.1, 1.6)):
    import random
    r, out, intentos = random.Random(semilla), [], 0
    us, vs = [p[0] for p in pol], [p[1] for p in pol]
    while len(out) < n and intentos < 20000:
        intentos += 1
        u, v = r.uniform(min(us), max(us)), r.uniform(min(vs), max(vs))
        if not _dentro(pol, u, v) or any(_dentro(e, u, v) for e in evitar):
            continue
        out.append([round(u, 4), round(v, 4), round(r.uniform(*alto), 2), round(r.uniform(0, 360), 1)])
    return out


def caja_wh(x0, y0, x1, y1):
    return [ZC(x0, y0), ZC(x1, y0), ZC(x1, y1), ZC(x0, y1)]


LETRAS_CUNA = [caja_wh(45, 6, 58, 15), caja_wh(39, 23, 53, 31), caja_wh(55, 32, 68, 40), caja_wh(48, 79, 66, 89)]   # rótulos del mapa M
CLARO_SAB = [off(SAB, dx, dz) for dx, dz in ((-6, -7), (5, -6), (6, 3), (-2, 7), (-7, 2))]
CLARO_VIS = [off(VISTA, dx, dz) for dx, dz in ((-4, -3), (4, -3), (4, 3), (-4, 3))]
CLARO_PILA = [off(PILA_, dx, dz) for dx, dz in ((-3, -3), (3, -3), (3, 3), (-3, 3))]
EVITA15 = LETRAS_CUNA + [CLARO_SAB, CLARO_VIS, CLARO_PILA, HULL_SAB]
ARB_CUNA = modelos("winterspring", "arbol", excluir="fallen|root|branch")
ROC_CUNA = modelos("winterspring", "roca", excluir="frostsaber")
c15.append(dict(tipo="arboles", puntos=puntos_bioma(POL15, 46, 151, EVITA15), modelos=ARB_CUNA, semilla=15,
                crecer=[tSab - .1, tSab + 1.6], op=[[tSab - .2, 0], [tSab + .1, 1]]))
c15.append(dict(tipo="arboles", puntos=puntos_bioma(POL15, 12, 152, EVITA15, alto=(.25, .42)), modelos=ROC_CUNA, medida="mayor",
                semilla=16, crecer=[tSab + .1, tSab + 1.4], op=[[tSab, 0], [tSab + .3, 1]]))
c15.append(dict(tipo="nieve", poligono=POL15, n=520, alto=9, vel=1.6, deriva=.6, t0=tSab, t1=P15_1 + 1, opMax=.75, semilla=15))
# «Cuna del Invierno» → letrero de pizarra con runas (la zona) · «Vista Eterna» → cartel de madera clavado
c15.append(LET(tCuna - .1, tNiv - .2, ZC(55, 44), "CUNA DEL INVIERNO", "runa", dy=4.2, px=34))
c15.append(LET(tVista - .25, tNiv + .4, off(VISTA, 0, 0), "VISTA ETERNA", "cartel", sub="pueblo goblin", dy=2.6, px=26, apunta="izq"))
# «al norte de Vista Eterna» → zarpas de sable en la nieve que suben de Vista Eterna a la guarida
RZ = [off(VISTA, -1.5, -1.5), off(VISTA, -3.5, -5), ZC(57.5, 27), ZC(55.6, 21.5), off(SAB, 1.2, 1.5)]
c15.append(dict(tipo="zarpas", ruta=RZ, t0=tVista + .25, dur=2.4, paso=1.0, tam=.75, color="#3b4b5c", opMax=.8,
                op=[[tVista, 1], [tTrab, 1], [tTrab + .8, 0]],
                estrella="«al norte» → zarpas de sable en la nieve que suben de Vista Eterna a la guarida → principio 2"))
# «de nivel cincuenta y cinco a sesenta» → la guarida se tiñe (233 puntos reales de aparición) + la Roca Sable de Hielo + 3 sables
c15.append(dict(tipo="region", poligono=HULL_SAB, color="#5fd36a", opMax=.24, borde="#d6ffd0",
                op=[[tNiv - .3, 0], [tNiv + .4, 1], [tVc - .1, 1], [tVc + .7, 0]]))
c15.append(dict(tipo="region", poligono=HULL_SAB, color="#8a8f5c", opMax=.30, borde="#b9b48a",
                op=[[tVc - .1, 0], [tVc + .7, 1], [tUlt, 1], [tUlt + .8, 0]]))
ROCA = off(SAB, -2.8, -4.2)
c15.append(dict(tipo="modelo", gltf=ROCA_SAB, u=ROCA[0], v=ROCA[1], alto=3.6, giro=-40, t0=tNiv - .5, entra="crece", durEntra=1.0,
                op=[[tNiv - .5, 1], [tPell + .2, 1], [tPell + .9, 0]]))


def patrulla(centro, r, t0, t1, fase, n=7):
    """ruta de patrulla de un sable: elipse irregular alrededor de su punto real (Wowhead)."""
    pts = []
    for j in range(n + 1):
        a = fase + j * 2 * math.pi / n
        rr = r * (1 + .25 * math.sin(3 * a + fase))
        pts.append([round(t0 + j * (t1 - t0) / n, 3), *off(centro, rr * math.cos(a), .8 * rr * math.sin(a))])
    return pts


tMuere = tTrab + 1.9          # el sable de SAB cae a manos del jugador
# 9-dic (pedido: «no se están viendo de frente»): las patrullas cruzaban ENTRE el sable y el orco (pasaban a 0,7 de la
# pelea) y el orco parecía pegarle a la cola de otro sable → ahora rondan el O/SO de la guarida, dentro de su zona real
# (HULL_SAB), a ≥ 3,3 de la pelea (el cuerpo de un sable mide ~3); la pelea queda limpia, cara a cara
for k, (p, fase) in enumerate(((off(SAB, -3.6, -2.6), .4), (off(SAB, -3.4, 1.9), 2.1))):
    t0 = tNiv + .15 * k
    c15.append(dict(tipo="modelo", gltf=TIGRE, u=p[0], v=p[1], alto=1.25, t0=t0, t1=tPell + .9, entra="escala",
                    camina=patrulla(p, .6 - .1 * k, t0 + .4, tPell + .9, fase), anims=[[t0, "Walk", .75]],
                    op=[[t0, 1], [tPell + .2, 1], [tPell + .9, 0]], ancla=f"sable{k}"))
# el sable que pelea: acecha, se agazapa (DruidCatCower), salta (DruidCatPounce), zarpazos y cae
c15.append(dict(tipo="modelo", gltf=TIGRE, u=SAB[0], v=SAB[1], alto=1.35, t0=tNiv + .3, t1=tPell + .9, entra="escala",
                # 9-dic (pedido: «no se están viendo de frente»): el rumbo del modelo = el de su último tramo. El sable se
                # agazapa al O de la guarida y salta HACIA el orco (rumbo +1,1/+0,7, el mismo vector de SAB a PJ1); el orco,
                # quieto, avanza 0,02 hacia el sable en cada tramo (un tramo de largo 0 lo dejaba mirando a un rumbo fijo)
                camina=[[tNiv + .5, *off(SAB, 1.6, -1.2)], [tTrab - .9, *off(SAB, -.55, -.35)], [tTrab - .2, *off(SAB, -.5, -.32)],
                        [tTrab + .1, *SAB]],
                anims=[[tNiv + .3, "Walk", .8], [tTrab - .9, "DruidCatCower", 1, False], [tTrab - .2, "DruidCatPounce", 1.1, False],
                       [tTrab + .5, "AttackUnarmed", 1.1], [tMuere, "Death", 1, False]],
                op=[[tNiv + .3, 1], [tPell + .2, 1], [tPell + .9, 0]], ancla="presa"))
# «Trabajo de desollador» → el jugador llega corriendo, pelea, y DESUELLA (KneelStart → Loop → End, sin bucles feos)
PJ0, PJ1 = off(SAB, 4.5, 3.2), off(SAB, 1.9, 1.2)   # 9-dic: a 2,25 del sable (a 1,3 la cabeza del sable se metía en el orco)
c15.append(dict(tipo="modelo", gltf=GRUNT_P, u=PJ0[0], v=PJ0[1], alto=1.5, t0=tTrab - 1.4, t1=tPell + .9, entra="escala",
                op=[[tTrab - 1.4, 1], [tPell + .2, 1], [tPell + .9, 0]],
                camina=[[tTrab - 1.2, *PJ0], [tTrab + .1, *PJ1], [tDet + 2.6, PJ1[0] - .011 / 100, PJ1[1] - .007 / D_S], [tCae + .6, PJ1[0] - .022 / 100, PJ1[1] - .014 / D_S],
                        [tPell + .9, *off(PILA_, 1.2, -.4)]],
                anims=[[tTrab - 1.4, "Run", 1.1], [tTrab + .1, "Attack1H", 1.15], [tMuere + .1, "Ready1H"],
                       [tMuere + .5, "KneelStart", 1.3, False], [tMuere + 1.35, "KneelLoop"], [tCuero - .1, "Loot"],
                       [tRecetas + .2, "KneelEnd", 1.4, False], [tRecetas + 1.2, "Stand"],
                       [tCae + .6, "Walk", .9]],
                ancla="jugador"))   # 9-dic: sin `golpes` (el destello pintaba al orco de blanco entero); el golpe = número + SFX
# pila de cartas (pedido 8, ESCALON_LAMINA): las tres pieles/objetos CAEN uno encima del otro junto a la guarida
PILA = PILA_
# los tres objetos (nombres e íconos de Wowhead es-MX; desuello del 7431: Cuero Sable de Hielo 35,1 %, Pellejo basto 4,8 %;
# botín: E'ko Sable de Hielo 6,2 %). RARO = lo que «cae de vez en cuando» (8-dic: el «Cuero encantado» 12810 NO lo sueltan
# los sables, solo se fabrica → fuera; la sesión principal rehízo p15_1/p15_2)
# 8-dic (sesión principal, Umbral Market US hoy): Cuero 0,12 g Horda / 0,32 g Alianza; Pellejo basto 0,05 g; E'ko 0,10-0,16 g
COMUN = dict(icono="inv_misc_pelt_06", nombre="Cuero Sable de Hielo", horda=12, alianza=32)
RARO = dict(icono="inv_misc_pelt_bear_ruin_02", nombre="Pellejo basto", precio="5 pl")
EKO = dict(icono="inv_stone_01", nombre="E'ko Sable de Hielo", precio="15 pl")
RECETAS = [["inv_boots_05", "Botas Sable de Hielo"], ["inv_pants_01", "Leotardos Sable de Hielo"],
           ["inv_gauntlets_16", "Guantes Sable de Hielo"], ["inv_chest_chain_10", "Túnica Sable de Hielo"]]   # Wowhead: reagent-for 15422
for img, t, g in ((COMUN["icono"], tDoce - .5, -8), (RARO["icono"], tPell - .1, 7), (EKO["icono"], tEko - .05, -3)):
    c15.append(dict(tipo="lamina", imagen=icono_grande(img), u=round(PILA[0] + .004 * (g % 3), 4), v=PILA[1], ancho=2.3, t0=t, dur=.8,
                    alto=7, giro=g, borde="#c9a24a", op=[[t, 1], [tUlt + .4, 1], [tUlt + 1.1, 0]], ancla="pila" if g == -8 else None))
c15[-3].pop("ancla") if c15[-3].get("ancla") is None else None
for c in c15:
    if c.get("ancla", 1) is None:
        c.pop("ancla")
# «el Pellejo basto, a cinco de plata» → el tooltip DEL JUEGO flota sobre la pila (interfaz 3D anclada)
c15.append(dict(tipo="tooltip", u=PILA[0], v=PILA[1], dy=1.5, alto=1.6, titulo=RARO["nombre"],
                lineas=[["Material comercial", "#ffd100"], ["Precio: " + RARO["precio"], "#ffffff"]], tacha=-1,
                t0=tPell + .35, t1=tEko - .25))
# «con algo mucho más grande» → ★ la silueta de un Gigante Machacahielo se alza al sur de Vista Eterna (anuncia el n.º 4)
c15.append(dict(tipo="niebla", poligono=[off(GIG, dx, dz) for dx, dz in ((-3.5, -2.5), (3, -2.5), (3.5, 2.5), (-3.5, 3))], n=26, color="#d6e6f3",
                tam=4.5, alto=1.2, deriva=[.002, .0006], semilla=15, op=[[tVolv - .3, 0], [tVolv + .6, .45], [tGrande + .4, .22]]))
c15.append(dict(tipo="modelo", gltf=GIGANTE, u=GIG[0], v=GIG[1], alto=6.0, giro=-112, t0=tVolv + .2, t1=P15_1 + 1, entra="sube",
                durEntra=1.4, anims=[[tVolv + .2, "BattleRoar", .9, False], [tGrande + .2, "DragonStomp", .9, False],
                                                       [tGrande + 2.0, "Stand"]], ancla="gigante",
                estrella="«mucho más grande» → un Gigante Machacahielo del juego se alza entre la bruma al sur de Vista Eterna → principio 5"))
# «te deja en la puerta de Vista Eterna» → el muro real de Vista Eterna crece del mapa
VISTA_W = ZC(61.4, 39.2)      # el muro, bajo el rótulo VISTA ETERNA (no lo tapa, U2)
c15.append(dict(tipo="modelo", gltf=EVERLOOK, u=VISTA_W[0], v=VISTA_W[1], ancho=4.0, giro=0, t0=tUlt + .3, entra="crece", durEntra=1.1,
                hunde=.05))
# «la puerta de Vista Eterna» → se encienden los faroles del muro uno a uno, hasta la puerta
c15.append(dict(tipo="luces", ruta=[off(VISTA, -2.6, -1.4), off(VISTA, -2.4, 1.2), off(VISTA, -.6, 1.9), off(VISTA, 1.4, 1.7)],
                paso=1.1, tam=.9, t0=tPuerta - .1, dur=1.6))
# el pisotón del gigante (DragonStomp) → onda de escarcha en el suelo
c15.append(dict(tipo="nova", u=GIG[0], v=GIG[1], radio=3.4, t0=tGrande + .85, t1=tGrande + 2.9, cada=1.0, color="#bfe8ff", intensidad=30))

cam15 = [dict(t=P15_0, u=.52, v=.47, dist=82, incl=60, giro=-10),
         # 9-dic: `y` = altura de lo que se mira. La losa de Cuna sube 1,6: sin `y` la cámara mira al suelo (y=0) y todo lo
         # que vive encima (pelea, pila, gigante) sale corrido arriba / fuera de cuadro (pedido 7)
         dict(t=tSab + .7, u=.50, v=.42, y=1.6, dist=60, incl=55, giro=-4),          # LLEGA a la zona al nombrarla (U encuadre)
         dict(t=tVista - .1, u=VISTA[0], v=VISTA[1], y=1.6, dist=36, incl=50, giro=8),
         dict(t=tNiv + .9, u=SAB[0] - .01, v=SAB[1] + .01, y=1.7, dist=24, incl=47, giro=16),
         dict(t=tTrab + .8, u=SAB[0] + .002, v=SAB[1] - .002, y=2.7, dist=15, incl=46, giro=24),   # 9-dic: pelea al CENTRO (placa, daño y lupa caben)
         dict(t=tMuere + 1.2, u=SAB[0] + .002, v=SAB[1] - .002, y=2.6, dist=12, incl=50, giro=20),
         dict(t=tDoce, u=(SAB[0] + PILA_[0]) / 2, v=SAB[1] + .002, y=2.0, dist=17, incl=48, giro=12),
         dict(t=tPell + .4, u=PILA[0], v=PILA[1], y=1.7, dist=15, incl=60, giro=4),
         dict(t=tGuias + .6, u=(SAB[0] + VISTA[0]) / 2, v=(SAB[1] + VISTA[1]) / 2, y=1.6, dist=31, incl=54, giro=-6),
         dict(t=tPuerta + .2, u=VISTA[0], v=VISTA[1] + .01, y=1.8, dist=19, incl=41, giro=-16),
         dict(t=tVolv + .4, u=(VISTA[0] + GIG[0]) / 2, v=(VISTA[1] + GIG[1]) / 2, y=1.8, dist=36, incl=44, giro=-22),
         dict(t=tGrande + .6, u=GIG[0], v=GIG[1], y=4.0, dist=23, incl=38, giro=-26),
         dict(t=P15_1, u=GIG[0], v=GIG[1], y=3.6, dist=30, incl=45, giro=-20)]
toma("at_p15", P15_0, P15_1, c15, cam15, sol=SOL, ambientacion=dict(tinte=[.97, 1.0, 1.07], bruma=.28, brumaColor="#a9bccd"), desenfoque=[[P15_0, 9], [tTrab, 6], [tGuias, 8]], focoRango=.18,
     estrella=["«al norte» → zarpas de sable en la nieve que suben de Vista Eterna a la guarida → principio 2",
               "«mucho más grande» → un Gigante Machacahielo del juego se alza entre la bruma al sur de Vista Eterna → principio 5"],
     anclas=dict(vista=[*VISTA, 1.5], guarida=[*SAB, 1.4], pila=[*PILA, .6], zona=[*ZC(55, 44), 1.0]))
tCuero3 = W(f(3), "cuero")
EV2D["at_p15"] = [[tNum, "tarjeta N.º 15 + barra de capítulos"], [tNiv + .4, "placa Sable de Hielo 55-60"], [tTrab + .2, "chip DESUELLO"],
                  [tTrab + .6, "números de daño"], [tMuere, "placa a 0 + «muere»"], [tDet + .2, "lupa: el detalle"], [tCuero - .1, "ventana de botín"], [tCae - .1, "destello de botín raro"],
                  [tDoce - .1, "botín vuela + contador 12 pl Horda"], [tTreinta, "32 pl Alianza"], [tCuatro - .1, "abanico de 4 recetas"],
                  [tSalva, "el hueco «?» se apaga"], [tPell - .75, "se destapa el Pellejo basto"],
                  [tQui, "etiqueta 15 pl"], [tVeint, "medidor 27-40 g/h"], [tCuero3, "fila de subasta: precio de hoy"],
                  [tVc, "sello ≤ 25 g/h"], [P15_1 - 1.2, "barra de capítulos → 14"]]
# tiempos LOCALES para atlas/montaje2d.py (la capa 2D se ancla a las mismas palabras que el 3D)
T2D["at_p15"] = dict({k: round(v - P15_0, 3) for k, v in dict(
    tNum=tNum, tSab=tSab, tCuna=tCuna, tNorte=tNorte, tVista=tVista, tNiv=tNiv, tTrab=tTrab, tMuere=tMuere, tDet=tDet, tCuero=tCuero,
    tDoce=tDoce, tTreinta=tTreinta, tCuatro=tCuatro, tRecetas=tRecetas, tCae=tCae, tSalva=tSalva, tPell=tPell, tCinco=tCinco, tEko=tEko, tQui=tQui, tGuias=tGuias, tVeint=tVeint, tPrud=tPrud,
    tVc=tVc, tCuero3=tCuero3, tUlt=tUlt, tPuerta=tPuerta, tVolv=tVolv, tGrande=tGrande, fin=P15_1).items()},
    golpes_presa=[round(x - P15_0, 3) for x in (tTrab + .7, tTrab + 1.3, tMuere - .1)], golpe_jugador=round(tTrab + 1.05 - P15_0, 3),
    comun=COMUN, raro=RARO, eko=EKO, recetas=RECETAS, numero=15)


# ============================================================================================================================
# at_gancho · EL GANCHO (0-45 s) — LA MEJOR TOMA DEL VIDEO (pedido 2 · §R61: gancho = la mejor animación)
# DOS PAPELES cosidos por un fundido a MISMO encuadre (montaje2d.py junta los dos renders):
#   A  at_gancho    (0 → 23,4)  devastadas_sur: sureste de los Reinos del Este + losa = mapa M de las Tierras Devastadas
#                               (armar_devastadas.py) + diorama en relieve (preparar.py diorama → papel/devastadas_dio_*)
#   B  at_gancho_b  (22,6 → 45) mundo_ruta: el mundo entero para comparar cifras y clavar los 15 farmeos
# Coordenadas: nether.wowhead.com/forever/data/world-map (9-dic: zonas/subzonas en el lienzo; Krol'dok Stronghold
# 41360,21488) + g_mapperData del Destripador negro (NPC 5982, Wowhead Classic: núcleo de 54-60 × 35-45 de la zona).
# Las cifras 1 200 / 1 000 / 200 las pone la FACTURA de efectos.py (sesión principal, a la izquierda, 0-10,8 s): aquí, nada
# de esos números; la pelea y el jinete van a la derecha del cuadro.
# ============================================================================================================================
DS, MR = "devastadas_sur", "mundo_ruta"
LOBO = WX + "/npc_ok/lobo_marron_veloz.glb"           # display 14573 (Cuerno del lobo marrón veloz, objeto 18796; hechizo 23250)
#                                                       → creature/direwolf/pvpridingdirewolf.m2 [123410] + tier2ridingdirewolfskinbrown
JINETE = WX + "/npc_ok/grunt_jinete.glb"              # npc/grunt.glb con su animación Mount (ID 91), adelgazar.py (9-dic)
BUITRE = WX + "/npc_ok/buitre_destripador_negro.glb"  # Destripador negro: NPC 5982, display 10824 → carrionbird.m2 [123137]
PORTAL = WX + "/world/generic/passivedoodads/darkportals/darkportal01.glb"   # [199642], hito de la zona (no lo nombra la voz)
ESC_PJ = 1.5 / 2.97      # escala del grunt de at_p15 (alto 1,5 sobre 2,97 de caja): lobo y jinete con la MISMA → proporción real
ESC_SUENO = 1.25         # el lobo FANTASMA del sueño va más grande que los minis (se lee desde lejos, es una visión)


def LZ(papel, x, y):
    """px del lienzo de Wowhead → u,v del papel."""
    (x0, y0), (x1, y1) = RECTS[papel]["rect"]
    return [round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4)]


def PD(fx, fy):
    """fracción del mapa M de las Tierras Devastadas (= coordenada Wowhead / 100) → u,v de devastadas_sur."""
    return PM(DS, "devastadas", fx, fy)


def DS2MR(p):
    """u,v de devastadas_sur → u,v de mundo_ruta (el mismo punto del lienzo)."""
    (a0, b0), (a1, b1) = RECTS[DS]["rect"]
    return LZ(MR, a0 + p[0] * (a1 - a0), b0 + p[1] * (b1 - b0))


g = lambda i: f"gancho_{i}"
tMil, tCorr, tEpi = F(g(0)), W(g(0), "correr"), W(g(0), "epica")
tMil2, tEqui, tDosc, tMont = W(g(0), "mil", 1), W(g(0), "equitacion"), W(g(0), "doscientos", 1), W(g(0), "montura")
tGuia, tNum1, tMoll, tDest = W(g(1), "guia"), W(g(1), "numero"), W(g(1), "Mollejas"), W(g(1), "Destripadores")
tTie, tCua, tHora = W(g(1), "Tierras"), W(g(1), "cuarenta"), W(g(1), "hora")
tHoy, tFloj, tRonda, tCifra = W(g(2), "Hoy"), W(g(2), "flojo"), W(g(2), "ronda"), W(g(2), "cifra")
tUno, tMejor, tPasa, tMasD, tDoble = W(g(2), "uno"), W(g(2), "mejor"), W(g(2), "pasa"), W(g(2), "mas", 1), W(g(2), "doble")
tQuin, tSes, tMenos, tMasQ = W(g(3), "quince"), W(g(3), "sesenta"), W(g(3), "menos"), W(g(3), "mas")
tCada, tZona, tClase, tProf, tCifra3 = W(g(3), "cada"), W(g(3), "zona"), W(g(3), "clase"), W(g(3), "profesion"), W(g(3), "cifra")
GA0, GB1 = ESC["gancho"][0], 45.0          # 0-45 (_plan_ventanas.json); de 45 a 65 sigue la sesión principal
XF0, XF1 = tHoy + .45, tHoy + 1.05         # fundido A → B (mismo encuadre, la cámara sigue alejándose)
FUERA = [[tHora + .45, 1], [tHora + .95, 0]]   # todo lo de la zona se va antes del fundido: el mapa queda limpio
# (9-dic: en los MODELOS va como `zoom` —se encogen—: el `op` de capaModelo no los apaga porque atlas.js pasa
#  transparent=true sin material.needsUpdate y three.js conserva el shader OPACO; en arboles y fantasmas sí funciona)
T_FUERA = tHora + 1.0                          # y a esa hora deja de existir (corte duro, con la cámara ya lejos)
GA1, GB0 = XF1, XF0

# ---------------------------------------------------------------------------------------------------------------- A
cA = [PAPEL(DS, gris=.22)]
F_ = PD(.555, .355)                         # la pelea: núcleo de los Destripadores negros (Wowhead 54-58 × 35-37)
PORT = PD(.645, .470)                       # el Portal Oscuro, al NE de su rótulo «EL PORTAL OSCURO» (no lo tapa, U2)
losaD, POL_D = ZONA(DS, "devastadas", [(tTie - .2, tHora + .35)], puntos=[F_, PORT])
losaD[0].update(brillo="#ffc65a", brilloAncho=2.4, brilloK=[[tTie, 1], [tHora, 1], [tHora + .8, .4]],
                tinte="#ff9a5a", tinteK=[[tTie, 0], [tTie + 1.2, .08]])
cA += losaD
# --- «correr a velocidad épica» ★ el lobo marrón veloz con su jinete, FANTASMA DORADO (el sueño que cuesta 1 200), galopa
# por el camino del Pantano de las Penas hasta la entrada de las Tierras Devastadas y se deshace en polvo de oro
# ruta: entra por el O del Pantano de las Penas (borde con el Paso de la Muerte), lo cruza y baja por el camino del mapa M
# (entrada N de las Tierras Devastadas → primer tramo dentro). 18,6 unidades en 7,6 s: con el lobo de 4,5 de largo, el galope
# a .45 de velocidad casi no patina (medido en cuadros)
S0, S1 = [.400, .140], [.470, .200]                          # Pantano de las Penas sobre la pintura del continente
S2, S3 = PD(.527, .117), PD(.523, .245)                       # el camino del mapa M: entrada N y primer tramo dentro
tS0, tS3 = tCorr + .05, tMont + .85
U_ = lambda p: (p[0] * 100, p[1] * D_S)    # noqa: E731  (u,v → unidades: el largo real del tramo)
L01, L12, L23 = (math.dist(U_(S0), U_(S1)), math.dist(U_(S1), U_(S2)), math.dist(U_(S2), U_(S3)))
tS1 = tS0 + (tS3 - tS0) * L01 / (L01 + L12 + L23)
tS2 = tS0 + (tS3 - tS0) * (L01 + L12) / (L01 + L12 + L23)
RUTA_S = [[tS0, *S0], [tS1, *S1], [tS2, *S2], [tS3, *S3]]
OP_S = [[tS0 - .05, 0], [tS0 + .25, 1], [tS3 - .1, 1], [tS3 + .45, 0]]


def atras(ruta, d):
    """la misma ruta corrida `d` unidades hacia atrás del rumbo de cada tramo (la silla va detrás del centro del lobo)."""
    out = []
    for i, (t, u, v) in enumerate(ruta):
        j = min(i, len(ruta) - 2)
        dx, dz = (ruta[j + 1][1] - ruta[j][1]) * 100, (ruta[j + 1][2] - ruta[j][2]) * D_S
        L = math.hypot(dx, dz) or 1
        out.append([t, round(u - d * dx / L / 100, 5), round(v - d * dz / L / D_S, 5)])
    return out


SILLA_Y, SILLA_X = 1.45, .40     # medidos en la malla del lobo (lomo entre x -.6 y -.2, a 1,45-1,6 de alto)
cA.append(dict(tipo="modelo", gltf=LOBO, u=S0[0], v=S0[1], escala=ESC_SUENO, t0=tS0, t1=tS3 + .5, entra="escala",
               camina=RUTA_S, anims=[[tS0, "Sprint", .45]], fantasma="#ffd36a", op=OP_S, ancla="lobo",
               estrella="«correr a velocidad épica» → el lobo marrón veloz con su jinete, fantasma dorado, galopa hasta las Tierras Devastadas y se deshace en oro → principio 1"))
cA.append(dict(tipo="modelo", gltf=JINETE, u=S0[0], v=S0[1], escala=ESC_SUENO, t0=tS0, t1=tS3 + .5, entra="escala",
               camina=atras(RUTA_S, SILLA_X * ESC_SUENO), anims=[[tS0, "Mount", 1]], dy=round(SILLA_Y * ESC_SUENO, 3),
               fantasma="#ffe7a0", op=OP_S, ancla="jinete", mancha=False))
# «equitación oficial … la montura»: el camino que le falta se marca en oro por delante del galope (gramática: ruta)
cA.append(dict(tipo="ruta", ruta=[S2, S3, off(F_, -.6, -1.4)], t0=tEqui - .3, dur=1.6,   # por DELANTE del galope
               color="#f2c862", borde="#5a3d10", ancho=.2, guion=.75, hueco=.5, dy=.1, puntaColor="rgba(255,236,170,1)", puntaColor2="rgba(242,200,98,0)",
               op=[[tEqui - .3, 1], [tS3 + .2, 1], [tS3 + .8, 0]]))
for k in range(13):                                            # estela de polvo dorado detrás del galope
    tk = tS0 + .25 + k * (tS3 - tS0 - .4) / 12
    i = max(j for j in range(3) if RUTA_S[j][0] <= tk)
    s = (tk - RUTA_S[i][0]) / (RUTA_S[i + 1][0] - RUTA_S[i][0])
    cA.append(polvo(tk, .9, u=round(RUTA_S[i][1] + (RUTA_S[i + 1][1] - RUTA_S[i][1]) * s, 4),
                    v=round(RUTA_S[i][2] + (RUTA_S[i + 1][2] - RUTA_S[i][2]) * s, 4), radio=.004, n=10, tam=1.1, vel=.6,
                    sube=.5, vida=1.1, color="#f2c862", op=.7, semilla=40 + k))
cA.append(polvo(tS3 + .05, 1.3, u=S3[0], v=S3[1], radio=.012, n=90, tam=2.0, vel=1.6, sube=2.2, vida=1.8, color="#ffd36a",
                op=.9, semilla=61))
# --- «Destripadores negros»: tres buitres del juego bajan del cielo; uno se posa y pelea (los otros dos rondan arriba)
B1 = off(F_, -.85, 0)
cA.append(dict(tipo="modelo", gltf=BUITRE, u=B1[0], v=B1[1], escala=.55, t0=tDest - .45, t1=T_FUERA, entra="escala",
               camina=[[tDest - .4, *off(F_, -7, -3.2)], [tDest + 1.0, *off(F_, -2.6, -.9)], [tTie - .45, *off(F_, -1.6, 0)],
                       [tTie - .1, *B1]],
               dy=[[tDest - .4, 6.5], [tDest + 1.0, 2.4], [tTie - .45, .25], [tTie - .2, 0]],
               anims=[[tDest - .45, "Fly", 1.0], [tTie - .3, "ReadyUnarmed"], [tTie + .25, "AttackUnarmed", 1.05],
                      [tCua - .75, "CombatWound", 1, False], [tCua - .05, "Death", 1, False]],
               zoom=FUERA, ancla="presa"))
for k, (r, fase, alt) in enumerate(((3.6, .3, 3.4), (4.4, 2.6, 4.2))):
    cen = off(F_, -.6, -1.2)
    cA.append(dict(tipo="modelo", gltf=BUITRE, u=cen[0], v=cen[1], escala=.48, t0=tDest - .2 + .25 * k, t1=T_FUERA,
                   entra="escala", camina=patrulla(cen, r, tDest - .2 + .25 * k, T_FUERA, fase, n=9),
                   dy=[[tDest - .2, alt + 3], [tDest + 1.2, alt]], vuela=[.25, 2.3 + .4 * k], fase=k,
                   anims=[[tDest - .2, "Fly", .9 + .1 * k]], zoom=FUERA, ancla=f"buitre{k}"))
# --- el jugador (el MISMO orco de at_p15) llega corriendo, pelea, y saquea la molleja (KneelStart → Loop → End)
PJ0, PJ1, PJ2 = off(F_, 6.2, -2.4), off(F_, .95, 0), off(F_, .2, 0)
cA.append(dict(tipo="modelo", gltf=GRUNT_P, u=PJ0[0], v=PJ0[1], alto=1.5, t0=tDest + .1, t1=T_FUERA, entra="escala",
               vuelve="el mismo jugador orco de at_p15 (protagonista de todo el video)",
               camina=[[tDest + .25, *PJ0], [tTie - .3, *PJ1], [tCua + .25, PJ1[0] - .012 / 100, PJ1[1]],
                       [tCua + .8, *PJ2], [tHora + 1.0, PJ2[0] - .01 / 100, PJ2[1]]],
               anims=[[tDest + .1, "Run", 1.15], [tTie - .3, "Attack1H", 1.15], [tCua + .1, "Ready1H"], [tCua + .25, "Walk", 1.2],
                      [tCua + .8, "KneelStart", 1.3, False], [tCua + 1.65, "KneelLoop"], [tHora + .25, "Loot"],
                      [tHora + .75, "KneelEnd", 1.4, False]],
               zoom=FUERA, ancla="jugador"))
# --- «Tierras Devastadas»: la losa sube y se puebla con el bioma DEL JUEGO (theblastedlands) + el Portal Oscuro
LETRAS_DEV = [[PD(x0, y0), PD(x1, y0), PD(x1, y1), PD(x0, y1)] for x0, y0, x1, y1 in
              ((.37, .08, .51, .19), (.58, .09, .70, .24), (.535, .50, .635, .615), (.32, .58, .45, .645))]
CLARO_F = [off(F_, dx, dz) for dx, dz in ((-4.5, -3.2), (4.8, -3.0), (5.2, 2.6), (-4.2, 3.0))]
CLARO_P = [off(PORT, dx, dz) for dx, dz in ((-3, -2.6), (3, -2.6), (3, 1.4), (-3, 1.4))]
EVITA_D = LETRAS_DEV + [CLARO_F, CLARO_P]
crece = [tTie + .05, tTie + 1.7]
cA.append(dict(tipo="arboles", puntos=puntos_bioma(POL_D, 30, 41, EVITA_D, alto=(1.2, 1.9)), semilla=41, crecer=crece,
               modelos=modelos("theblastedlands", "arbol", excluir="spine"), op=[[tTie - .1, 0], [tTie + .15, 1], *FUERA]))
cA.append(dict(tipo="arboles", puntos=puntos_bioma(POL_D, 10, 42, EVITA_D, alto=(.35, .6)), semilla=42, medida="mayor",
               crecer=[tTie + .2, tTie + 1.6], modelos=modelos("theblastedlands", "roca", excluir="portal"),
               op=[[tTie, 0], [tTie + .3, 1], *FUERA]))
cA.append(dict(tipo="arboles", puntos=puntos_bioma(POL_D, 12, 43, EVITA_D, alto=(.25, .5)), semilla=43, medida="mayor",
               crecer=[tTie + .35, tTie + 1.8], modelos=modelos("theblastedlands", "utileria", incluir="bone|skull|cow|tusk|root"),
               op=[[tTie + .1, 0], [tTie + .4, 1], *FUERA]))
cA.append(dict(tipo="arboles", puntos=[[*off(PORT, dx, dz), a, gg] for dx, dz, a, gg in
                                     ((-2.4, .6, .9, 20), (2.5, .4, .8, -30), (-1.6, -1.9, .6, 70), (2.0, -1.7, .7, 140))],
               semilla=44, medida="mayor", crecer=[tTie + .4, tTie + 1.6],
               modelos=modelos("theblastedlands", ["roca", "utileria"], incluir="portal"), op=[[tTie + .2, 0], [tTie + .5, 1], *FUERA]))
cA.append(dict(tipo="modelo", gltf=PORTAL, u=PORT[0], v=PORT[1], alto=2.2, giro=-96, t0=tTie + .3, t1=T_FUERA, entra="escala",
               zoom=FUERA))
cA.append(LET(tTie - .1, tTie + 1.0, off(F_, -1.2, -2.0), "TIERRAS DEVASTADAS", "piedra", dy=2.6, px=32))   # sale antes de que la cámara se pegue a la pelea
# --- de cerca, el RELIEVE sube desde la losa (diorama del mapa M pintado) y vuelve a bajar sin corte (R57/U18)
CAJA_D = [0.3847, 0.266, 0.6343, 0.7598]
REL_D = [[tTie + .55, 0], [tTie + 1.3, .5], [tTie + 2.1, 1], [tHora - .35, 1], [tHora + .75, 0]]
cA += [dict(tipo="diorama", caja=CAJA_D, poligono=POL_D, textura=f"{R}/atlas/papel/{DS}_losas.jpg",
            altura=f"{R}/atlas/papel/devastadas_dio_alt.png", pintura=f"{R}/atlas/papel/devastadas_dio_pin.png",
            alto=3.0, zocalo=1.7, estratos=1.4, roca="#5e3526", sueloSuave=True, relieve=REL_D,
            pinturaK=[[tTie + .55, 0], [tTie + 1.6, .3], [tTie + 2.4, 1], [tHora - .5, 1], [tHora + .6, 0]],
            op=[[tTie + .45, 0], [tTie + .5, 1], [tHora + .95, 1], [tHora + 1.0, 0]]),
       dict(tipo="ambiente", niebla=dict(color="#b8653a", densidad=[[tTie + .6, 0], [tTie + 2.0, .007], [tHora - .3, .007], [tHora + .8, 0]])),
       polvo(tTie + .6, 1.4, area=CAJA_D, areaPol=POL_D, n=80, trozos=26, tam=2.0, vel=1.8, sube=1.8, color="#8a5a3c", semilla=45)]

xA = DS2MR(PD(.50, .50))                    # el punto que miran A al final y B al empezar
camA = [dict(t=GA0, u=.53, v=.42, y=0, dist=98, incl=63, giro=-6),
        dict(t=tS0 + .3, u=S0[0] - .045, v=S0[1] + .012, y=0, dist=34, incl=55, giro=-2),     # LLEGA al lobo: él a la derecha
        dict(t=tS1, u=S1[0] - .042, v=S1[1] + .01, y=0, dist=30, incl=53, giro=2),
        dict(t=tS2, u=S2[0] - .040, v=S2[1] + .008, y=0, dist=28, incl=52, giro=5),
        dict(t=tS3, u=S3[0] - .038, v=S3[1] + .008, y=0, dist=30, incl=53, giro=7),
        dict(t=tNum1 - .2, u=PD(.5, .44)[0] + .045, v=PD(.5, .44)[1], y=0, dist=48, incl=57, giro=3),   # roseta izq · clip der
        dict(t=tDest + .7, u=F_[0], v=F_[1] + .01, y=.6, dist=24, incl=50, giro=-4),
        dict(t=tTie + .7, u=F_[0] + .002, v=F_[1], y=2.0, dist=14, incl=44, giro=-10),
        dict(t=tCua + .3, u=F_[0] - .003, v=F_[1], y=2.0, dist=10.5, incl=42, giro=-16),
        dict(t=tHora + .2, u=F_[0] - .002, v=F_[1], y=2.0, dist=13, incl=47, giro=-12),
        dict(t=XF0, u=PD(.50, .50)[0], v=PD(.50, .50)[1], y=0, dist=88, incl=57, giro=-6),
        dict(t=XF1, u=PD(.50, .50)[0], v=PD(.50, .50)[1], y=0, dist=118, incl=58, giro=-6)]
toma("at_gancho", GA0, GA1, cA, camA, sol=SOL, ambientacion=dict(tinte=[1.06, .97, .88], bruma=.26, brumaColor="#9a6a4a"),
     desenfoque=[[GA0, 7], [tS0, 6], [tDest, 7], [tTie + .5, 5], [XF0, 5]], focoRango=.18,
     estrella=["«correr a velocidad épica» → el lobo marrón veloz con su jinete, fantasma dorado, galopa hasta las Tierras Devastadas y se deshace en oro → principio 1"],
     anclas=dict(pelea=[*F_, 1.2], entrada=[*S3, 1.0]))

# ---------------------------------------------------------------------------------------------------------------- B
cB = [PAPEL(MR, gris=.22)]
DEV_W = LZ(MR, 40176, 25552)                               # Tierras Devastadas (zona, world-map)
# los 15 farmeos en su sitio (world-map de Wowhead Forever, 9-dic; los que comparten sitio se separan ±300 px del lienzo)
#   n, lienzo, ícono de clase/profesión (solo los que dice su primera frase del guion; None = no lo dice claro)
FARMEOS = [(15, (20208, 8752), "inv_misc_pelt_wolf_01"),     # Roca Sable de Hielo, Cuna del Invierno: desuello
           (14, (39038, 22023), "inv_misc_pelt_wolf_01"),    # Estepas Ardientes: desuello
           (13, (17568, 11376), "trade_herbalism"),          # Frondavil: herboristería
           (12, (41607, 12168), "trade_fishing"),            # Tierras de la Peste del Este: pesca
           (11, (14478, 17389), None),                       # Desolace (Maraudon)
           (10, (39888, 21808), "inv_misc_pelt_wolf_01"),    # Roca Machacamiedo, Estepas Ardientes: desuello
           (9, (41360, 21488), "classicon_warrior"),         # Krol'dok Stronghold: guerrero
           (8, (38416, 21840), "classicon_rogue"),           # Montaña Roca Negra: pícaro
           (7, (38448, 21360), "classicon_druid"),           # Montaña Roca Negra: druida
           (6, (15356, 20552), "classicon_warlock"),         # La Masacre: brujo
           (5, (41907, 12568), "trade_mining"),              # Tierras de la Peste del Este: minería
           (4, (20096, 10464), None),                        # Cuna del Invierno
           (3, (42096, 11056), None),                        # Zul'Mashar
           (2, (18992, 22448), "classicon_rogue"),           # Zul'Farrak: pícaro (+ Encantamiento)
           (1, (14756, 20952), "classicon_priest")]          # La Masacre: sacerdote
PIN = {n: LZ(MR, *xy) for n, xy, _ in FARMEOS}
SAB_W, DM_W = PIN[15], LZ(MR, 15056, 20752)                # Cuna (el más flojo = p15) · La Masacre (N.º 1)
# «del que menos paga al que más» ★ las banderas de la Horda (la del kit) se clavan del 15 al 1 y cada una sale MÁS ALTA
# que la anterior: lo que paga se vuelve la altura del asta (9-dic: una ruta que las uniera en ese orden cruzaba el mar
# de ida y vuelta 8 veces y era una maraña)
ALTO_B = {n: round(3.0 + .3 * (15 - n), 2) for n, *_ in FARMEOS}     # 15 → 3,0 · 1 → 7,2
for i, (n, xy, _) in enumerate(FARMEOS):
    t0 = tQuin + .02 + .13 * i
    cB.append(dict(tipo="bandera", u=PIN[n][0], v=PIN[n][1], t0=t0, t1=GB1 + 1, alto=ALTO_B[n], giro=-6, ancla=f"b{n}",
                   **({"estrella": "«del que menos paga al que más» → las 15 banderas se clavan del 15 al 1, cada una más alta que la anterior → principio 3"} if n == 15 else {})))
    cB.append(polvo(t0 + .05, .9, u=PIN[n][0], v=PIN[n][1], radio=.006, n=14, tam=1.2, vel=.9, sube=.8, vida=1.0,
                    color="#d9c7a3", op=.75, semilla=70 + n))
s_ = (RECTS[DS]["rect"][1][0] - RECTS[DS]["rect"][0][0]) / (RECTS[MR]["rect"][1][0] - RECTS[MR]["rect"][0][0])
camB = [dict(t=XF0, u=xA[0], v=xA[1], y=0, dist=round(88 * s_, 2), incl=57, giro=-6),
        dict(t=XF1, u=xA[0], v=xA[1], y=0, dist=round(118 * s_, 2), incl=58, giro=-6),
        dict(t=tRonda - .2, u=.50, v=.40, dist=112, incl=60, giro=-4),             # Kalimdor: la Cuna arriba, bajo la franja de la barra
        dict(t=tUno - .2, u=.40, v=.32, dist=95, incl=59, giro=-2),               # Kalimdor a la izquierda (clip a la derecha)
        dict(t=tDoble + .5, u=.38, v=.33, dist=90, incl=58, giro=1),
        dict(t=tQuin + .3, u=.53, v=.47, dist=112, incl=60, giro=0),              # el mundo entero para los 15
        dict(t=tZona, u=.54, v=.48, dist=114, incl=58, giro=3),
        dict(t=GB1, u=.54, v=.48, dist=108, incl=57, giro=5)]
toma("at_gancho_b", GB0, GB1, cB, camB, sol=SOL, ambientacion=dict(tinte=[1.04, .99, .92], bruma=.18, brumaColor="#8a7a62"),
     desenfoque=[[GB0, 5], [tRonda, 4], [tQuin, 4]], focoRango=.24,
     estrella=["«del que menos paga al que más» → las 15 banderas se clavan del 15 al 1, cada una más alta que la anterior → principio 3",
               "«más del doble» → la columna de monedas de La Masacre rebasa la marca de los 41 y sigue hasta el doble (2D) → principio 3"],
     anclas=dict(col_dev=[*DEV_W, 0], col_cuna=[*SAB_W, 0], col_mas=[*DM_W, 0], **{f"g{n}": [*PIN[n], 0] for n in PIN}))

EV2D["at_gancho"] = [[tEpi, "aura «Lobo marrón veloz» (arriba-der.)"], [tGuia, "roseta GUÍA PASADA · N.º 1"],
                     [tMoll, "la molleja cae en la roseta"], [tCua - .4, "reloj de arena 41 de oro / hora"],
                     [tHora, "chat: Recibes botín: [Molleja de buitre]"]]
EV2D["at_gancho_b"] = [[XF0 + .3, "columna de monedas Tierras Devastadas 41"], [tFloj + .1, "columna EL MÁS FLOJO"],
                       [tRonda, "línea de la cifra"], [tCifra, "≈ 41"], [tUno, "N.º 1 La Masacre"], [tMejor, "la columna sube"],
                       [tPasa, "rebasa la línea"], [tMasD, "MÁS DEL DOBLE"], [tQuin + .5, "números 15 → 1 en las banderas"],
                       [tMenos, "destello que sube de la 15 a la 1"],
                       [tZona, "anillo bajo cada bandera"], [tClase, "íconos de clase y profesión"], [tCifra3, "«?» la cifra"]]
T2D["at_gancho"] = dict({k: round(v, 3) for k, v in dict(
    tMil=tMil, tCorr=tCorr, tEpi=tEpi, tMil2=tMil2, tEqui=tEqui, tDosc=tDosc, tMont=tMont, tS0=tS0, tS3=tS3, tGuia=tGuia,
    tNum1=tNum1, tMoll=tMoll, tDest=tDest, tTie=tTie, tCua=tCua, tHora=tHora, tHoy=tHoy, tFloj=tFloj, tRonda=tRonda,
    tCifra=tCifra, tUno=tUno, tMejor=tMejor, tPasa=tPasa, tMasD=tMasD, tDoble=tDoble, tQuin=tQuin, tSes=tSes,
    tMenos=tMenos, tMasQ=tMasQ, tCada=tCada, tZona=tZona, tClase=tClase, tProf=tProf, tCifra3=tCifra3,
    XF0=XF0, XF1=XF1, GA0=GA0, GA1=GA1, GB0=GB0, GB1=GB1).items()},
    golpes_presa=[round(x, 3) for x in (tTie - .05, tTie + .75, tCua - .75)], golpes_buitre=[round(x, 3) for x in (tTie + .35, tTie + 1.15)],
    banderas=[[n, round(tQuin + .02 + .13 * i + .5, 3), ico] for i, (n, _, ico) in enumerate(FARMEOS)],
    partes=[["at_gancho", GA0, GA1], ["at_gancho_b", GB0, GB1]])


# ============================================================================================================================
#  at_regla · 65-103 · «cómo leer el mapa» + la primera regla de Forever. Papel = MUNDO (Kalimdor + Reinos del Este).
#  Travelling O→E: la rosa de los vientos del propio mapa M se vuelve la LEYENDA (4 gemas, 2D) y cada color lanza su hilo
#  a un lugar REAL: oro = Feralas (La Masacre, el N.º 1), gris = Un'Goro (los demosaurios ya no pagan, escena nopaga),
#  rojo = un explorador troll Fustamusgo en el noreste de la Peste del Este (Zul'Mashar, p3), verde = Tierras de la Peste
#  del Oeste (Lágrimas de Arthas, torio y cuero basto existen ahí). Las Estepas/Garganta NO: en el mapa M del mundo
#  están debajo de las letras «REINOS DEL ESTE» (U2). La regla: el troll crece un 20 % al decirlo (mini que actúa),
#  Stratholme y Scholomance (nivel 50+) se marcan en 2D y la carrera FANTASMA: la medición de antes contra la de hoy.
# ============================================================================================================================
r = lambda i: f"regla_{i}"
RG0, RG1 = 65.0, 103.0
rAnt, rLeer, rMapa = W(r(0), "antes"), W(r(0), "leer"), W(r(0), "mapa")
rDor, rPaga, rGris, rYaNo = W(r(0), "dorado"), W(r(0), "paga"), W(r(0), "gris"), W(r(0), "ya")
rRojo, rPeli, rVerde, rRec = W(r(0), "rojo"), W(r(0), "peligro"), W(r(0), "verde"), W(r(0), "recoleccion")
rHier, rVeta, rPiel = W(r(0), "hierbas"), W(r(0), "vetas"), W(r(0), "pieles")
rDos, rReg, rCuen, rFor = W(r(1), "dos"), W(r(1), "reglas"), W(r(1), "cuentas"), W(r(1), "forever")
rPrim, rEnem, rExt, rPeg = W(r(1), "primera"), W(r(1), "enemigos"), W(r(1), "exterior"), W(r(1), "pegan")
rVein, rMaz, rCinc, rDiez = W(r(1), "veinte"), W(r(1), "mazmorras"), W(r(1), "cincuenta"), W(r(1), "diez")
rFarm, rMid, rAntes, rAjus, rHoy, rLento = (W(r(2), "farmeo"), W(r(2), "midio"), W(r(2), "antes"), W(r(2), "ajuste"),
                                            W(r(2), "hoy"), W(r(2), "lento"))
FIN_LEY = E(r(0)) + .15                           # la leyenda termina con su frase

ROSA = [.4225, .855]                              # rosa de los vientos del mapa M del mundo (medida en la textura: anillo r ≈ 3 u)
TROL = WX + "/npc_ok/trol_explorador_fustamusgo.glb"   # Explorador Fustamusgo: el que corre a pedir ayuda en Zul'Mashar (p3)
TR0 = [.966, .176]                                # noreste de la Peste del Este, hacia Zul'Mashar (dentro del papel)
STRAT, SCHOLO = [.9355, .1462], [.9132, .2692]    # Stratholme (Peste del Este 30,6 14,8) · Scholomance (Peste del Oeste 69,7 73,2)
cR = [PAPEL(MR, gris=.24)]
# --- «Dorado es un farmeo que paga hoy»: Feralas (La Masacre, el N.º 1 de la lista) sube en ORO
lFer, POL_FER = ZONA(MR, "feralas", [(rDor - .05, FIN_LEY - .2)], elev=1.3)
lFer[0].update(brillo="#ffc65a", brilloAncho=2.0, brilloK=[[rDor, 0], [rDor + .5, 1], [FIN_LEY - .6, 1], [FIN_LEY, 0]],
               tinte="#ffe2a0", tinteK=[[rDor, .03], [rDor + .5, .35], [FIN_LEY - .4, .35], [FIN_LEY, .03]])
cR += lFer
# --- «Gris, uno que ya no paga»: Un'Goro (los demosaurios, escena nopaga) sube y se DESTIÑE
lUng, POL_UNG = ZONA(MR, "ungoro", [(rGris - .05, FIN_LEY - .2)], elev=1.0)
lUng[0].update(gris=[[rGris, 0], [rYaNo, .2], [rYaNo + .7, .95], [FIN_LEY, .95]], oscuro=[[rYaNo, 0], [rYaNo + .7, .25]])
cR += lUng
# --- «Y verde, recolección»: la Peste del Oeste sube en VERDE (hierbas, vetas y pieles salen en 2D)
lPO, POL_PO = ZONA(MR, "peste_oeste", [(rVerde - .05, rLento + 1.2)], elev=1.2)
lPO[0].update(brillo="#7be37a", brilloAncho=1.8, brilloK=[[rVerde, 0], [rVerde + .5, 1], [rLento, .6], [rLento + 1.2, 0]],
              tinte="#c9f5b8", tinteK=[[rVerde, .03], [rVerde + .5, .28], [rLento + .8, .03]])
cR += lPO
E_HIER, E_VETA, E_PIEL = PM(MR, "peste_oeste", .40, .42), PM(MR, "peste_oeste", .62, .30), PM(MR, "peste_oeste", .52, .62)
for p in (E_HIER, E_VETA, E_PIEL):
    adentro(POL_PO, p)
# --- «Rojo, peligro»: el explorador troll aparece con su ARO ROJO y otea; «la primera»: pelea, y al «veinte por ciento
#     más» CRECE un 20 % (zoom 1 → 1,2) con un latido rojo; cada golpe suyo pega más fuerte (2D: +20 % en rojo)
PJR0, PJR1 = off(TR0, -2.4, .7), off(TR0, -1.05, .25)
GOLPES_TROL = [rEnem + .65, rVein + .95, rVein + 1.75]
cR.append(dict(tipo="modelo", gltf=TROL, u=TR0[0], v=TR0[1], alto=1.65, t0=rRojo + .05, t1=rMaz + .9, entra="escala",
               aro="#ff3b2e", camina=[[rRojo + .05, TR0[0] + .0001, TR0[1]], [rPrim, *TR0], [rPrim + .2, TR0[0] - .0002, TR0[1] + .00005]],
               anims=[[rRojo + .05, "EmoteRoar", 1, False], [rRojo + 1.3, "Stand"], [rPrim - .1, "Ready1H"], [rEnem + .3, "Attack1H", 1.1],
                      [rVein - .2, "BattleRoar", 1.2, False], [rVein + .65, "Attack1H", 1.25], [rMaz + .2, "Ready1H"]],
               zoom=[[rVein - .05, 1], [rVein + .35, 1.2], [rMaz + .3, 1.2], [rMaz + .85, .02]],
               golpes=[rEnem + .55, rPeg - .1], ancla="enemigo"))      # los tajos del orco (brilloK de modelo es FIJO: no curvas)
cR.append(dict(tipo="modelo", gltf=GRUNT_P, u=PJR0[0], v=PJR0[1], alto=1.5, t0=rPrim - .4, t1=rMaz + .9, entra="escala",
               vuelve="el mismo jugador orco de at_p15 y del gancho",
               camina=[[rPrim - .3, *PJR0], [rEnem + .1, *PJR1], [rMaz, PJR1[0] + .0002, PJR1[1] - .00005]],
               anims=[[rPrim - .4, "Run", 1.1], [rEnem + .1, "Attack1H", 1.1], [rVein + .5, "CombatWound", 1.2, False],
                      [rVein + 1.1, "Attack1H", 1.0], [rMaz + .2, "Ready1H"]],
               zoom=[[rMaz + .3, 1], [rMaz + .85, .02]], ancla="jugador",
               golpes=GOLPES_TROL, golpeColor="#ff2a1e"))           # ya crecido, cada tajo del troll le pega en ROJO y lo empuja
cR.append(polvo(rRojo + .1, .8, u=TR0[0], v=TR0[1], radio=.004, n=18, tam=1.0, vel=.8, sube=.6, vida=.9, color="#b98a62", semilla=81))
cR.append(polvo(rVein + .1, .9, u=TR0[0], v=TR0[1], radio=.006, n=26, tam=1.2, vel=1.4, sube=.9, vida=.9, color="#ff6a4a", semilla=82))
# --- «así que un farmeo que se midió ANTES de ese ajuste hoy puede ir más LENTO»: carrera contra el FANTASMA de la
#     medición vieja (azul pálido): misma ruta por la Peste del Este, el fantasma llega y el de hoy se queda atrás
RUTA_C = [off(SCHOLO, 1.4, -3.2), off(SCHOLO, 3.6, -4.2), off(SCHOLO, 6.2, -4.5)]   # u ≤ .975: dentro del papel
def _carrera(t0, t1, carril=0, hasta=1.0):
    a, b, c = [off(p, 0, carril) for p in RUTA_C]
    c = [b[0] + (c[0] - b[0]) * hasta, b[1] + (c[1] - b[1]) * hasta]
    L1, L2 = math.dist((a[0] * 100, a[1] * D_S), (b[0] * 100, b[1] * D_S)), math.dist((b[0] * 100, b[1] * D_S), (c[0] * 100, c[1] * D_S))
    tm = t0 + (t1 - t0) * L1 / (L1 + L2)
    return [[t0, *a], [tm, *b], [t1, *c]]
cR.append(dict(tipo="modelo", gltf=GRUNT_P, u=RUTA_C[0][0], v=RUTA_C[0][1], alto=1.5, t0=rFarm - .35, t1=RG1 + .5, entra="escala",
               fantasma="#a9c8ff", camina=_carrera(rFarm, rAjus + .9, -.42), mancha=False,
               vuelve="el mismo jugador orco, como fantasma de la medición vieja",
               anims=[[rFarm - .35, "Run", 1.25], [rAjus + .9, "EmoteCheer"]], ancla="fantasma"))
cR.append(dict(tipo="modelo", gltf=GRUNT_P, u=RUTA_C[0][0], v=RUTA_C[0][1], alto=1.5, t0=rFarm - .35, t1=RG1 + .5, entra="escala",
               vuelve="el mismo jugador orco", camina=_carrera(rFarm, RG1 + .5, .42, .3),
               anims=[[rFarm - .35, "Run", .95]], ancla="hoy"))
cR.append(dict(tipo="ruta", ruta=RUTA_C, t0=rFarm - .4, dur=1.0, color="#cfe0ff", borde="#2a3a5a", ancho=.12, guion=.5, hueco=.35,
               dy=.06, punta=False, op=[[rFarm - .4, 1], [RG1 - .4, 1], [RG1, 0]]))

camR = [dict(t=RG0, u=ROSA[0] + .01, v=ROSA[1] - .01, y=0, dist=26, incl=54, giro=-8),          # la rosa de los vientos
        dict(t=rMapa + .2, u=ROSA[0] - .02, v=ROSA[1] - .03, y=0, dist=44, incl=52, giro=-6),
        dict(t=rDor + .5, u=.25, v=.77, y=0, dist=78, incl=50, giro=-4),                        # Feralas · Un'Goro · la rosa
        dict(t=rYaNo + .2, u=.27, v=.78, y=0, dist=76, incl=50, giro=-3),
        dict(t=rRojo - .5, u=.58, v=.52, y=0, dist=112, incl=56, giro=-2),                      # salto sobre el Mare Magnum
        dict(t=rPeli + .4, u=TR0[0] - .014, v=TR0[1] + .008, y=.4, dist=24, incl=50, giro=-6),   # LLEGA al troll del aro rojo
        dict(t=rVerde + .5, u=.925, v=.2, y=0, dist=46, incl=50, giro=-4),                      # abre: losa verde + troll
        dict(t=rCuen, u=.928, v=.2, y=0, dist=43, incl=50, giro=-6),
        dict(t=rEnem - .2, u=TR0[0] - .01, v=TR0[1] + .005, y=.8, dist=15.5, incl=47, giro=-10),   # LLEGA a la pelea
        dict(t=rVein + .4, u=TR0[0] - .008, v=TR0[1] + .004, y=.9, dist=13.5, incl=46, giro=-13),
        dict(t=rMaz + .5, u=.93, v=.205, y=0, dist=36, incl=52, giro=-6),                       # Stratholme y Scholomance
        dict(t=rDiez + 1.2, u=.932, v=.205, y=0, dist=34, incl=52, giro=-4),
        dict(t=rMid, u=RUTA_C[1][0] - .004, v=RUTA_C[1][1] + .006, y=.4, dist=20, incl=47, giro=4),   # la carrera
        dict(t=rLento + .4, u=RUTA_C[2][0] - .018, v=RUTA_C[2][1] + .006, y=.4, dist=19, incl=47, giro=7),   # los dos en cuadro
        dict(t=RG1, u=RUTA_C[2][0] - .019, v=RUTA_C[2][1] + .005, y=.4, dist=21, incl=48, giro=8)]
toma("at_regla", RG0, RG1, cR, camR, sol=SOL, ambientacion=dict(tinte=[1.03, 1.0, .95], bruma=.2, brumaColor="#8c8370"),
     desenfoque=[[RG0, 6], [rDor, 5], [rEnem, 6], [rMaz, 5], [rFarm, 6]], focoRango=.2,
     estrella=["«cómo leer el mapa» → la rosa de los vientos del propio mapa M se vuelve la leyenda: cada gema lanza un hilo de su color a un lugar real que sube en losa → principio 1",
               "«pegan un veinte por ciento más» → el explorador troll CRECE un 20 % a media pelea y su golpe sale en rojo → principio 2"],
     anclas=dict(rosa=[*ROSA, 0], rosa_e=[*off(ROSA, 3.0, 0), 0], rosa_n=[*off(ROSA, 0, -3.0), 0], z_oro=[*PM(MR, "feralas", .5, .45), 1.4], z_gris=[*PM(MR, "ungoro", .5, .5), 1.1],
                 z_verde=[*PM(MR, "peste_oeste", .5, .45), 1.3], e_hier=[*E_HIER, 1.3], e_veta=[*E_VETA, 1.3],
                 e_piel=[*E_PIEL, 1.3], strat=[*STRAT, 0], scholo=[*SCHOLO, 1.25]))

EV2D["at_regla"] = [[rLeer, "la rosa del mapa se vuelve leyenda (anillo con 4 engastes)"], [rDor, "gema ORO → hilo a Feralas"],
                    [rGris, "gema GRIS → hilo a Un'Goro"], [rYaNo + .7, "la leyenda se separa y se queda abajo a la izquierda"],
                    [rRojo, "gema ROJA → hilo al explorador troll"], [rVerde, "gema VERDE → hilo a la Peste del Oeste"],
                    [rHier, "Lágrimas de Arthas"], [rVeta, "torio"], [rPiel, "cuero basto"],
                    [rDos, "dos pendones I y II caen"], [rPrim, "el pendón I se enciende"], [rVein, "+20 % en rojo en cada golpe"],
                    [rMaz, "Stratholme y Scholomance: remolino de mazmorra"], [rCinc, "50+"], [rDiez, "+10 %"],
                    [rAntes, "ANTES DEL AJUSTE sobre el fantasma"], [rHoy, "HOY sobre el jugador"], [rLento, "la distancia entre los dos"]]
T2D["at_regla"] = dict({k: round(v - RG0, 3) for k, v in dict(
    rAnt=rAnt, rLeer=rLeer, rMapa=rMapa, rDor=rDor, rPaga=rPaga, rGris=rGris, rYaNo=rYaNo, rRojo=rRojo, rPeli=rPeli,
    rVerde=rVerde, rRec=rRec, rFor=rFor, rHier=rHier, rVeta=rVeta, rPiel=rPiel, rDos=rDos, rReg=rReg, rCuen=rCuen, rPrim=rPrim,
    rEnem=rEnem, rExt=rExt, rPeg=rPeg, rVein=rVein, rMaz=rMaz, rCinc=rCinc, rDiez=rDiez, rFarm=rFarm, rMid=rMid,
    rAntes=rAntes, rAjus=rAjus, rHoy=rHoy, rLento=rLento, FIN_LEY=FIN_LEY, fin=RG1).items()},
    golpes_trol=[round(x - RG0, 3) for x in GOLPES_TROL])


# ============================================================================================================================
os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
json.dump(T2D, open(os.path.join(AQUI, "tomas", "_t2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(dict(_tiempos="global", **EV2D), open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("tomas:", {k: [round(a, 1), round(b, 1)] for k, (a, b) in LISTA.items()})
