# -*- coding: utf-8 -*-
"""Tomas del KIT ATLAS 3D (Pip-Boy) de «Fallout: los primeros 100 DÍAS después de la GUERRA» (Radio Yermo, 17-dic-2026).
Andamiaje copiado de videos/fo_24_horas/atlas/tomas.py (ayudantes + contrato del HUD); las TOMAS son nuevas.
PISO DE CALIDAD §R73 (receta _ref_forsaken, §8.16) + modelos reales de NV (§8.17): primer video del canal con ellos.
Mapas en ./mapas (Mojave + marcadores del .esm, FO3 yc_pip, FO4 commonwealth_pip) y ./dlc (Zion, Sierra Madre, Divisoria, Big MT).
Papel = el MAPA ORIGINAL del mundo de New Vegas (Pip-Boy, `../mapas/mojave_original.png`) llevado a 6K con ESRGAN y teñido de
fósforo con la rampa de mg_fo (`../mapas/pipboy.py` → `../mapas/mojave_pip.jpg`). El mapa de FNV NO trae letras: los nombres
son marcadores 2D anclados (HUD, `hud.py`), nunca letras inventadas sobre el papel (§9.2). Lugares: `../mapas/lugares.json`
(191 marcadores de Map:FNV_World_Map, u,v = px/1024 del mapa original).
Cada toma se escribe en SEGUNDOS GLOBALES del video anclados a las PALABRAS de la voz (`../timeline.json`); `toma()` lo pasa a
tiempo local. El MP4 entra en efectos.py como FX tipo="video" (bloque TOMAS, como videos/wow_bandas_9dic/efectos.py).
  python atlas/tomas.py      → atlas/tomas/*.json + atlas/tomas/_lista.json (ventanas globales) + atlas/tomas/_hud.json
  python nucleo/atlas3d/turno.py --yo fo_24_horas "python nucleo/atlas3d/render.py videos/fo_24_horas/atlas/tomas/<n>.json videos/fo_24_horas/atlas/render/<n>.mp4"
  python videos/fo_24_horas/atlas/hud.py [<n> …]     → atlas/final/<n>.mp4 (interfaz Pip-Boy anclada + acabado CRT)
Previos del canal con el kit (formas que NO se repiten, U7/§R58): videos/_atlas_yermo (7), videos/fo_mojave_despues (T1-T11)
videos/fo_commonwealth_despues (T1-T12), videos/fo_nv_enemigos (T1-T6) y videos/_atlas_fo_modelos: `chequeo.py --canal radio_yermo` y `repetidos.py`. Sin wow.export en Fallout: el 3D grande solo es diorama del mapa (modo 1); figuras = pegatinas 2D ancladas.

CONTRATO DEL HUD (`HUD[toma] = [...]`, tiempos GLOBALES; lo dibuja hud.py encima del render, con el acabado de fósforo):
  dict(tipo="marcador", ancla=<id de anclas>, t0, t1, titulo, sub=None, color=None|"#hex", lado="arriba"|"abajo", largo=90)
  dict(tipo="pegatina", slug=<pegatinas/slug.png>, ancla=<id> | xy=(x, y) px, t0, t1, tam=260, giro=-4, titulo=None)
       (con ancla: «cb» 30 px por encima del punto; con xy: centrada salvo anc="lt"…)
  dict(tipo="sello", t0, t1, l1, l2=None, color="#hex", xy=(x, y) centro, giro=-8, escala=1)  (sello estampado de mg_fo)
  dict(tipo="aviso", t0, t1, texto, sub=None, xy=(x, y), anc="cm")                      (aviso del Pip-Boy, con sombra)
  dict(tipo="contador", t0, t1, de, a, etiqueta, unidad="", xy=(x, y), anc="cm")        (rueda de `de` a `a` entre t0+.2 y
       t0+1,4 s, curva 1−(1−u)³ de mg_fo.contador; no hay t_a)
  Todo entre y ≈ 90 y 990 px: pestañas en y ≈ 52, línea de abajo en y ≈ 1004. Bahnschrift no trae «→», «▲» ni «▶».
  `python atlas/tomas.py` escribe además tomas/_eventos2d.json (lo que mete el HUD = eventos 2D para el chequeo de huecos).
  dict(tipo="reticula", t0, t1)                                                         (mira cenital con brújula)
  dict(tipo="zona", t, texto) · dict(tipo="anio", t, valor)                             (línea de abajo del marco)
Colores dentro del fósforo (§9.1): RNC = ÁMBAR, Legión = ROJO, House/Lucky 38 = CIAN, Hermandad = ACERO, Khan = ÓXIDO,
bombas = NARANJA, radiación = ÁCIDO, Enclave = MAGENTA. Todo lo demás, verde.
"""
import json
import math
import os
import re
import unicodedata

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = "/videos/fo_24_horas"
W_, H_ = 1920, 1080

_TLP = os.path.join(V, "timeline.json")
if os.path.exists(_TLP):
    TL = json.load(open(_TLP, encoding="utf-8"))
else:                                   # PROVISIONAL (2,5 palabras/s) hasta que el hilo corra `tiempo`: solo para probar
    import importlib.util as _iu
    _sp = _iu.spec_from_file_location("_tlp", os.path.join(AQUI, "_tl_provisional.py")); _m = _iu.module_from_spec(_sp)
    _sp.loader.exec_module(_m); TL = _m.hacer()
    print("⚠ timeline PROVISIONAL (no hay timeline.json): nada de esto se entrega")
FR = {f["key"]: f for e in TL["escenas"] for f in e.get("frases", [])}
ESC = {e["id"]: e for e in TL["escenas"]}
L = {k: v["uv"] for k, v in json.load(open(os.path.join(AQUI, "mapas", "lugares.json"), encoding="utf-8")).items()}
# fuera del mapa (para flechas que salen del Mojave): u,v fuera de [0,1] · area_51 corregida el 3-dic (al NNO del Strip, director T8)
FUERA = {"shady_sands": [-.32, .62], "los_angeles": [-.3, 1.15], "area_51": [.10, -.47], "colorado": [1.4, .15],
         "zion": [1.32, -.1]}

# 15-dic (excepción a §R54): paleta, cámara, HUD y rótulos COMPARTIDOS en estilo_comun.json → la respuesta del usuario sobre
# T1 se aplica ahí y llega a las 11 tomas sin reescribirlas
ESTILO = json.load(open(os.path.join(AQUI, "estilo_comun.json"), encoding="utf-8"))
_PAL = ESTILO["paleta"]
ÁMBAR = AMBAR = _PAL["AMBAR"]
ROJO, CIAN, ACERO, OXIDO, NARANJA, ACIDO, MAGENTA, FOSFORO = (_PAL[k] for k in ("ROJO", "CIAN", "ACERO", "OXIDO", "NARANJA",
                                                                                 "ACIDO", "MAGENTA", "FOSFORO"))
_CAM = ESTILO["camara"]


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9']", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def F(k):
    """inicio GLOBAL de la frase k (p. ej. 'c3_2')."""
    return FR[k]["t0"]


def E(k):
    """fin GLOBAL de la frase k."""
    return FR[k]["t1"]


def W(k, pal, n=0):
    """inicio GLOBAL de la n-ésima palabra de la frase k que empieza por `pal` (sin acentos)."""
    p = _n(pal)
    hits = [w["s"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"{k}: no está «{pal}» ({FR[k]['texto'][:60]}…)")
    return hits[n]


def WE(k, pal, n=0):
    p = _n(pal)
    hits = [w["e"] for w in FR[k]["words"] if _n(w["w"]).startswith(p)]
    return hits[n]


def circulo(c, r, n=28):
    return [[round(c[0] + r * math.cos(a), 4), round(c[1] + r * math.sin(a), 4)] for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def ovalo(c, ru, rv, n=36, giro=0.0):
    g = math.radians(giro)
    out = []
    for a in np.linspace(0, 2 * math.pi, n, endpoint=False):
        x, y = ru * math.cos(a), rv * math.sin(a)
        out.append([round(c[0] + x * math.cos(g) - y * math.sin(g), 4), round(c[1] + x * math.sin(g) + y * math.cos(g), 4)])
    return out


def a_lo_largo(pts, s):
    """punto a la fracción s (0-1) del largo de una polilínea."""
    P = np.array(pts, float)
    seg = np.hypot(*(P[1:] - P[:-1]).T); acu = np.concatenate([[0], np.cumsum(seg)]); s = min(max(s, 0), 1) * acu[-1]
    i = min(int(np.searchsorted(acu, s, side="right")) - 1, len(seg) - 1)
    k = (s - acu[i]) / max(seg[i], 1e-9)
    q = P[i] + (P[i + 1] - P[i]) * k
    return [round(float(q[0]), 4), round(float(q[1]), 4)]


LISTA, HUD = {}, {}
VENTANAS = {}   # toma → [[a, b, beat], …] (GLOBALES): ahí efectos.py aparta la toma y se ve el clip real de debajo (U13)


def toma(nombre, g0, g1, capas, camara, hud=(), **EX):
    """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo (incluye `crecer`, `t0`, `t1`).
    `hud` = lista del CONTRATO DEL HUD (tiempos globales)."""
    g0, g1 = round(g0, 3), round(g1, 3)

    def loc(c):
        c0 = c; c = dict(c)
        if c.get("tipo") == "modelo":
            # 19-dic §R78 (revisor aparte): la sombra del SOL caía lejos, en el mapa bajo la losa → todo se leía FLOTANDO.
            # Los modelos van sin sombra de sol y con mancha de contacto oscura pegada debajo (atlas.js sombraSol/manchaNegra).
            c.setdefault("sombraSol", False); c.setdefault("manchaNegra", True)
        for k in list(c):                                         # t0, t1, t, abre y TODA clave t_* (t_fig, t_falla, t_regla…) = hora
            if (k in ("t0", "t1", "t", "abre", "tNo", "tBaja") or k.startswith("t_")) and isinstance(c.get(k), (int, float)) and not isinstance(c[k], bool):
                c[k] = round(c[k] - g0, 3)
        if isinstance(c.get("manchas"), list):                    # charcos_sangre_er1: manchas [{u, v, t}] = hora
            c["manchas"] = [dict(m, t=round(m["t"] - g0, 3)) if isinstance(m.get("t"), (int, float)) else m for m in c["manchas"]]
        if isinstance(c.get("items"), list):
            c["items"] = [dict(it, t=round(it["t"] - g0, 3)) if isinstance(it.get("t"), (int, float)) else it for it in c["items"]]
        for k in ("relieve", "pinturaK", "elev", "sale", "op", "gris", "tinteK", "dy", "intensidad", "brilloK", "oscuro", "zoom",
                  "sat", "focoK", "quema", "marcha", "giro", "cuenta", "tenso", "tumba", "ritmo", "peligro"):
            if isinstance(c.get(k), list) and c[k] and isinstance(c[k][0], list):
                c[k] = [[round(a - g0, 3), b] for a, b in c[k]]
        if c.get("crecer"):
            c["crecer"] = [round(x - g0, 3) for x in c["crecer"]]
        if c.get("tipo") == "modelo" and isinstance(c.get("camina"), list):   # [[t, u, v], …]
            c["camina"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["camina"]]
        if c.get("tipo") == "jugador_md1" and isinstance(c.get("ruta"), list):   # ruta [[t, u, v], …] en tiempo local
            c["ruta"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["ruta"]]
        if c.get("tipo") == "nidos_nv":                           # puntos = [u, v, t, huevos]
            c["puntos"] = [[p[0], p[1], round(p[2] - g0, 3)] + list(p[3:]) for p in c["puntos"]]
            if isinstance(c.get("rey_t"), (int, float)):
                c["rey_t"] = round(c["rey_t"] - g0, 3)
        if c.get("tipo") == "destellos_horizonte":                 # 18-dic (revisor): `abre` aquí es el ABANICO en grados, no una hora,
            c["abre"] = c0.get("abre", c.get("abre"))              # y `tiempos` sí son horas (los destellos salían 6,8 s tarde)
            if isinstance(c.get("tiempos"), list):
                c["tiempos"] = [round(x - g0, 3) for x in c["tiempos"]]
        if c.get("tipo") == "estela_ast" and isinstance(c.get("pts"), list):   # pts [[t, u, v, h], …] (18-dic: estelas de aviones)
            c["pts"] = [[round(p[0] - g0, 3)] + list(p[1:]) for p in c["pts"]]
        if c.get("tipo") in ("figuras_nv", "chevrones_nv"):                         # puntos = [u, v, t]: el 3.º es tiempo
            c["puntos"] = [[p[0], p[1], round(p[2] - g0, 3)] for p in c["puntos"]]
        return c
    for k in ("desenfoque",):
        if isinstance(EX.get(k), list):
            EX[k] = [[round(a - g0, 3), b] for a, b in EX[k]]
    EX.setdefault("fondo", "#010603")
    r_ = _CAM.get("ritmo", 1.0)
    if r_ < 1 and len(camara) > 1:      # cámara más ágil: cada movimiento dura r_ de su tramo y el resto se queda quieta
        cs = sorted(camara, key=lambda k: k["t"])
        camara = [cs[0]]
        for a_, b_ in zip(cs, cs[1:]):
            th = round(b_["t"] - (b_["t"] - a_["t"]) * r_, 3)
            if th - a_["t"] > .05:
                camara.append(dict(a_, t=th))
            camara.append(b_)
    EX.update(ancho=W_, alto=H_, de=0, a=round(g1 - g0, 3), capas=[loc(c) for c in capas], camara=[loc(c) for c in camara])
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    LISTA[nombre] = [g0, g1]
    HUD[nombre] = [dict(h) for h in hud]


def MAPA(**kw):
    c = dict(tipo="mapa", textura=f"{R}/atlas/mapas/mojave_pip.jpg", segs=64, relieve=0, orla=0, falda="#020a04")
    c.update(kw)
    return c


def cam(t, u, v, dist, incl, giro=0):
    """clave de cámara; dist/incl/giro pasan por estilo_comun.json["camara"] (neutro = 1, 0, 1)."""
    return dict(t=round(t, 3), u=u, v=v, dist=round(dist * _CAM["dist_k"], 3), incl=max(-10, min(85, incl + _CAM["incl_suma"])),
                giro=round(giro * _CAM["giro_k"], 2))


def anclas(**kw):
    """id → [u, v, alto] (alto por defecto .6) para los marcadores del HUD (`.anclas.json` del render)."""
    return {k: [v[0], v[1], v[2] if len(v) > 2 else .6] for k, v in kw.items()}


def polvo(t0, dur=.9, **kw):
    return dict(tipo="polvo", t0=round(t0, 3), dur=dur, **kw)


def LOSA(pol, tramos, elev=.8, grosor=.45, brillo=FOSFORO, ancla=None, tinte=None, tinteK=None, brilloAncho=.38, **kw):
    """losa que sube en cada (t_sube, t_baja) — t_baja None = hasta el final — con glow y polvo por el borde."""
    E_, S_, O_ = [], [], []
    for a, b in tramos:
        E_ += [[a, 0], [a + .8, elev]]; S_ += [[a - .1, 0], [a + .35, 1]]; O_ += [[a - .1, 0], [a, 1]]
        if b is not None:
            E_ += [[b, elev], [b + .7, 0]]; S_ += [[b + .5, 1], [b + 1.1, 0]]; O_ += [[b + 1.0, 1], [b + 1.2, 0]]
    c = dict(tipo="losa", poligono=pol, tinteK=.03, grosor=grosor, elev=E_, sale=S_, op=O_, brillo=brillo, brilloAncho=brilloAncho,
             canto="#1a5a28", **kw)          # 19-dic (revisor): con #04200c el canto lejano salía como puntitos negros
    if tinte:
        c["tinte"] = tinte
    if tinteK is not None:
        c["tinteK"] = tinteK
    if ancla:
        c["ancla"] = ancla
    out = [c]
    for a, _ in tramos:
        out.append(polvo(a, .8, poligono=pol, n=34, trozos=0, tam=.7, vel=.6, sube=.5, color="#4f9a5c", semilla=int(a * 7) % 97))
    return out


def nova(t0, uv, t1=None, radio=1.4, color=ACIDO, cada=1.2, intensidad=30, dy=.05):
    return dict(tipo="nova", u=uv[0], v=uv[1], radio=radio, color=color, t0=round(t0, 3), t1=round(t1 if t1 else t0 + 1.05, 3),
                cada=cada, intensidad=intensidad, dy=dy)


def flecha(de, a, t0, color, dur=1.2, ancho=1.0, arco=4.0, curva=.12, **kw):
    return dict(tipo="flecha", de=de, a=a, t0=round(t0, 3), dur=dur, color=color, ancho=ancho, arco=arco, curva=curva, **kw)


def ruta(pts, t0, dur, color="#a8ffb8", ancho=.55, **kw):
    c = dict(tipo="ruta", ruta=pts, t0=round(t0, 3), dur=dur, color=color, borde="#05210c", ancho=ancho, guion=1.6, hueco=.7,
             punta=True, puntaColor="rgba(200,255,210,1)", puntaColor2="rgba(60,255,110,0)")
    c.update(kw)
    return c


def luz_flash(t, uv, color=NARANJA, pico=260, y=4):
    return dict(tipo="luz", xyz=[round((uv[0] - .5) * 100, 2), y, round((uv[1] - .5) * 100, 2)], color=color, dist=40, decae=1.4,
                intensidad=[[t - .01, 0], [t + .06, pico], [t + .9, 0]])


def vuelo(gltf, ks, frente, tumba=None, estela=None, sombra=None, **kw):
    """18-dic §R78: un avión/vertibird del juego que VUELA por `ks` = [[t, u, v, h], …] (h = altura sobre el papel): la nariz sigue
    el rumbo de cada tramo (`frente` según dónde trae la nariz el .glb, ver CARR), `tumba` = cabeceo, y su ESTELA en el aire
    (estela_ast) con la misma trayectoria si `estela` = dict(color, ancho, …)."""
    # sombra = (altura del suelo, tamaño): mancha en el SUELO bajo el avión (atlas.js `sombraSuelo`), para que no se lea flotando
    if sombra is not None:
        kw = dict(kw, sombraSuelo=sombra[0], mancha=sombra[1])
    c = [dict(tipo="modelo", gltf=gltf, u=ks[0][1], v=ks[0][2], frente=frente, **({} if sombra is not None else {"mancha": False}),
              camina=[[k[0], k[1], k[2]] for k in ks], dy=[[k[0], k[3]] for k in ks], **({"tumba": tumba} if tumba else {}), **kw)]
    if estela is not None:
        e = dict(tipo="estela_ast", pts=[list(k) for k in ks], color="#e8f4ec", ancho=.05, guion=0, cola=2.5, cabeza=False)
        e.update(estela)
        c.append(e)
    return c


M = .4          # cada toma se renderiza .4 s de más a cada lado para el fundido con lo de alrededor (efectos.py: solape .6)


# ---------------------------------------------------------------------------------------- material común
MF = "/videos/_kit_atlas3d/modelos_fo/"
EXV, EXH, EXU = 22, 14, 3.0        # (mapas del Mojave) exageración sobre la escala del relieve: vehículos, personas, utilería
ESC_V, ESC_H = .0028, .005         # 17-dic §R78: escala ABSOLUTA de los .glb de modelo.py (unidades del juego): camión ≈ 0,8 u, persona ≈ 0,38 u


def DIO(n):
    """diorama: relieve REAL (LAND del .esm) + su polígono (pueblos.py → diorama/<n>_*)."""
    d = json.load(open(os.path.join(AQUI, "diorama", f"{n}.json"), encoding="utf-8"))
    d["pol"] = json.load(open(os.path.join(AQUI, "diorama", f"{n}_pol.json"), encoding="utf-8"))
    d["n"] = n
    return d


def capa_dio(D, rel, op, pinturaK, roca="#6e5c49", textura=None):
    return dict(tipo="diorama", caja=D["caja"], textura=textura or f"{R}/atlas/mapas/mojave_pip.jpg", altura=f"{R}/atlas/diorama/{D['n']}_alt.png",
                pintura=f"{R}/atlas/diorama/{D['n']}_pin.png", aguaMapa=f"{R}/atlas/diorama/{D['n']}_agua.png", poligono=D["pol"],
                alto=D["alto"], zocalo=D["zocalo"], exagera=1.0, suavizar=.8, borde=1.6, segs=560, estratos=1.2, roca=roca, paredK=1,
                relieve=rel, pinturaK=pinturaK, op=op)


def alto_dio(D, z):
    return round(D["zocalo"] + D["escala"] * D["estiraY"] * (z - D["hmin"]), 3)


# ---------------------------------------------------------------------------------------- material de Zion (Honest Hearts)
PIP_ZN = f"{R}/atlas/dlc/zion_pip.jpg"
_AZN = json.load(open(os.path.join(AQUI, "dlc", "afin_zion.json"), encoding="utf-8"))["_M"]


def uv_zn(x, y):
    """coordenadas de NVDLC02ZionCanyon (HonestHearts.esm) → u, v del mapa del Pip-Boy de Zion (afín de 46 marcadores)."""
    return [round(x * _AZN[0][0] + y * _AZN[1][0] + _AZN[2][0], 5), round(x * _AZN[0][1] + y * _AZN[1][1] + _AZN[2][1], 5)]


ZN = DIO("zion")
CAMION_ESM = uv_zn(24260, -15037)        # la carretera del norte de Zion en el .esm (wastelandroadcurvelongl), z 5703: cae ~1,2 u
AUTO_ESM = uv_zn(24900, -15180)          # al SUR del trazo del Pip-Boy → los vehículos quedaban fuera de la carretera dibujada

# 18-dic (§R78 ronda 5 · el usuario: «vehículos y aviones MAL en cada escena»). Lo aprendido (estilo_atlas3d §8.17):
#  · .glb de Bethesda: vehículos de tierra con el largo en X y el FRENTE en −X (truck01, car02) → frente=90; aviones y
#    vertibirds con el largo en Z: nariz en −Z (caza dlc04, avión de McCarran) → frente=180; nariz en +Z (B-29, vertibird,
#    avioneta) → frente=0 (con frente=90 volaban DE LADO). `tumba` > 0 = nariz ABAJO si la nariz va en −Z, ARRIBA si va en +Z.
#  · `nivel=0` entierra lo que trae el origen en su centro (car02: medio auto bajo el papel = «mancha oscura») → sin `nivel`.
#  · los vehículos ruedan SOBRE la carretera DIBUJADA del mapa (CARR, medida en zion_pip.jpg), con su mancha de contacto.
CARR = [[.705, .6056], [.715, .604], [.725, .5992], [.735, .5972], [.745, .5985], [.755, .603], [.765, .6064], [.775, .6047],
        [.785, .6035], [.795, .6046]]


def carr(u, lado=0.0):
    """punto de la carretera dibujada en la u dada; `lado` (u) = carril: + al sur (derecha del que va al este), − al norte."""
    us, vs = [p[0] for p in CARR], [p[1] for p in CARR]
    v = float(np.interp(u, us, vs)); dv = float(np.interp(u + .001, us, vs) - np.interp(u - .001, us, vs)) / .002
    n = math.hypot(1, dv)
    return [round(u - lado * dv / n, 5), round(v + lado / n, 5)]


def rodar(uFin, lado, tA, tFreno, tPara, vel=.0032, n=8):
    """claves `camina` por la carretera: velocidad constante hasta tFreno (el motor se muere) y frenada suave hasta tPara."""
    uF = uFin - vel * (tPara - tFreno) / 2; u0 = uF - vel * (tFreno - tA)
    ks = [[round(tA + (tFreno - tA) * i / n, 3), *carr(u0 + (uF - u0) * i / n, lado)] for i in range(n + 1)]
    for i in range(1, 5):
        x = i / 4
        ks.append([round(tFreno + (tPara - tFreno) * x, 3), *carr(uF + (uFin - uF) * (1 - (1 - x) ** 2), lado)])
    return ks


U_CAM, L_CAM, U_AUT, L_AUT = .741, -.0015, .764, .0008     # 19-dic (revisor): con .0030 el auto se salía de la carretera dibujada      # 18-dic (revisor): el auto 2,3 u DELANTE del camión (a 0,75 u se encimaban)
CAMION = carr(U_CAM, L_CAM)
AUTO = carr(U_AUT, L_AUT)
BOCA = uv_zn(28181, -22041)               # nvdlc02canyoncavesentrance03 = la boca de la Cueva de Roca Caída (diario de Randall)
CUEVA = uv_zn(28121, -22834)              # marcador «Cueva de Roca Caída»


# ====================================================================== T1 · GANCHO · intro_1..intro_3 (Zion, ~41 s)
# «…un soldado llamado Randall Clark volvía de acampar por una carretera de Utah… De pronto, el motor de su camión se murió. Y el
# del auto de al lado, también. / Supo enseguida lo que era. Miraba hacia el sur… En los siete minutos siguientes contó doce
# destellos más. Y con cada uno, dieciocho segundos después, temblaba el suelo. / Randall sobrevivió. Y escribió un diario, día por
# día, desde una cueva.»
# (v2 tras chequeo 17-dic: mapa siempre con el norte arriba → el SUR es la parte de abajo del Pip-Boy; 3D grande solo al final)
# Entrada por el mapa del Pip-Boy de Zion con desenfoque → «carretera de Utah»: en la carretera del norte ruedan el camión y el
# auto (modelos del juego, minis) con los faros encendidos → «De pronto»: primer destello al sur, los faros del camión se apagan
# y frena («se murió»), luego los del auto («también») → «Miraba hacia el sur»: la cámara sube y abre el mapa hacia abajo (el sur)
# → ★ «doce destellos»: DESTELLOS_HORIZONTE (capa nueva): doce bolas de luz que suben al sur del cañón, y 1,1 s después de cada
# una el temblor (cámara + los dos vehículos se mecen) y su ola de polvo que sube hacia ellos; contador 1…12 →
# «sobrevivió»: brota el cañón de Zion con su relieve REAL y Randall (figura del juego) baja caminando por la ruta de sus cinco
# días → «diario … cueva»: la boca de la Cueva de Roca Caída se enciende y el diario brilla en la entrada → vuelta al mapa.
def _T1():
    k0, k1, k2 = "intro_1", "intro_2", "intro_3"
    g0, g1 = F(k0) - M, E(k2) + .9 + M
    tRand = W(k0, "randall")
    tUtah = W(k0, "utah")
    tPronto = W(k0, "pronto")
    tMurio = W(k0, "murio")
    tTamb = W(k0, "tambien")
    tSupo = W(k1, "supo")
    tSur = W(k1, "sur")
    tSiete = W(k1, "siete")
    tDoce = W(k1, "doce")
    tDiez = W(k1, "dieciocho")
    tTemb = W(k1, "temblaba")
    tSobre = W(k2, "sobrevivio")
    tDiario = W(k2, "diario")
    tCueva = W(k2, "cueva")
    tVuelta, tMapa = E(k2) + .1, E(k2) + .9
    tSube = tSobre - .5
    tLleno = tSube + 1.2
    ZM = [[tVuelta, 1], [tMapa, .5]]
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tVuelta, 1], [tMapa, 0]]
    RET = 1.1                                        # «dieciocho segundos después», comprimido
    T12 = [round(tDoce - .1 + i * (tTemb + .4 - tDoce) / 11, 3) for i in range(12)]
    TT = [round(tPronto - .1, 3)] + T12              # el destello del pulso + los doce
    c = [MAPA(textura=PIP_ZN)]
    # minis: el camión de Randall y el auto de los ancianos en la carretera del norte, rumbo este; frenan con el pulso y se mecen
    # con cada temblor (el suelo que llega 1,1 s después de cada luz)
    EV = ESC_V
    MEC = [[g0, 0]]
    for t in TT:
        MEC += [[round(t + RET, 3), 0], [round(t + RET + .12, 3), 4], [round(t + RET + .3, 3), -3], [round(t + RET + .55, 3), 0]]
    # 18-dic §R78: ruedan SOBRE la carretera dibujada (rodar), frente al este (frente=90: su frente es −X), apoyados (sin
    # `nivel=0`, que enterraba medio auto), con mancha de contacto; el auto en el carril de al lado y un poco adelante (antes iba
    # metido DENTRO del camión: 0,6 u de separación para un camión de 1,7 u)
    for nom, uF, lado, tOff, anc, mch in (("camion_randall", U_CAM, L_CAM, tMurio, "camion", 1.9),
                                           ("auto_ancianos", U_AUT, L_AUT, tTamb, "auto", 1.6)):
        uv_ = carr(uF, lado)
        c.append(dict(tipo="modelo", gltf=MF + nom + ".glb", u=uv_[0], v=uv_[1], escala=EV, frente=90, mancha=mch,
                      manchaForma=[.95, .42],             # 19-dic: sombra de contacto alargada bajo la carrocería (el largo es X del .glb)
                      camina=rodar(uF, lado, g0, tOff, round(tOff + 1.3, 3)), tumba=MEC,          # el motor muere y frena en punto muerto
                      t0=g0, t1=round(tLleno + .5, 3), op=[[g0, 1], [tLleno - .3, 1], [tLleno + .4, 0]], ancla=anc,     # 18-dic: no se borran con Randall al lado
                      posa="el pulso mató el motor: parado en la carretera ES la frase (y tiembla con cada destello)"))
        for ld in (-.0024, .0024):                   # faros: el charco de luz delante de donde se paran; se apagan con el pulso
            f_ = carr(round(uF + .011, 5), lado + ld)
            c.append(dict(tipo="luz", u=f_[0], v=f_[1], dy=.12, color="#fff2c8", dist=1.6, decae=1.4,
                          intensidad=[[g0, 5], [tOff - .05, 5], [tOff + .08, .5], [tOff + .3, 0]]))
    # el EMP: un anillo que barre el mapa desde el primer destello y apaga todo a su paso
    MED0 = [round((CAMION[0] + AUTO[0]) / 2, 5), round((CAMION[1] + AUTO[1]) / 2, 5)]
    c.append(luz_flash(round(tPronto - .05, 3), MED0, color="#bfe8ff", pico=70, y=2))
    # Randall baja del camión y se queda mirando al sur: camina unos pasos hacia abajo mientras caen los destellos
    PIE0 = [round(CAMION[0] + .004, 5), round(CAMION[1] + .008, 5)]     # 19-dic: su cabeza se montaba en el camión
    PIE1 = [round(CAMION[0] + .006, 5), round(CAMION[1] + .016, 5)]
    # ★ los destellos: al SUR del cañón (abajo en el Pip-Boy), cada uno con su temblor y su ola de polvo retrasados
    c.append(dict(tipo="destellos_horizonte", u=CAMION[0], v=CAMION[1], rumbo=4, dist=10, abre=30, alto=2.2, tam=.6, luz=200, encima=True, polvo=False,   # 18-dic: a tam 2.4 era una mancha
                  tiempos=TT, retardo=RET, amp=.16, semilla=11, op=[[g0, 1], [tSube + .2, 1], [tLleno, 0]],
                  estrella="«contó doce destellos más… dieciocho segundos después, temblaba el suelo» → doce bolas de luz al sur del cañón, "
                           "cada una con su temblor y su ola de polvo retrasados → principio 1 (anticipación: luz primero, golpe después)"))
    # el cañón de Zion brota (relieve REAL) para la caminata y la cueva
    c.append(capa_dio(ZN, REL, op=[[tSube - .05, 0], [tSube + .4, 1], [tMapa + .05, 1], [tMapa + .1, 0]],
                      pinturaK=[[tSube + .3, 0], [tLleno + .4, .85], [tVuelta, .85], [tMapa - .1, 0]], roca="#7a4a36", textura=PIP_ZN))
    c.append(polvo(tSube + .1, 1.1, poligono=ZN["pol"], n=90, trozos=10, tam=1.3, vel=1.0, sube=1.2, color="#b08a6a", op=.5, semilla=3))
    c.append(dict(tipo="modelo", gltf=MF + "zion_pueblo.glb", u=ZN["uv"][0], v=ZN["uv"][1], escala=ZN["escala"], estiraY=ZN["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tMapa + .1, entra="sube", zoom=ZM,
                  decorado="el cañón de Zion entero rodea a la cámara de la cueva (19-dic)",
                  op=[[tSube + .2, 1], [tVuelta + .3, 1], [tMapa - .1, 0]]))
    # Randall baja caminando por el fondo del cañón (la ruta de sus cinco días) hasta la boca de la cueva
    RUTA = [uv_zn(26900, -19600), uv_zn(27500, -20600), uv_zn(27900, -21400), BOCA]
    c.append(ruta([CAMION, uv_zn(25600, -17400)] + RUTA, round(tSube + .3, 3), round(tDiario - tSube - .3, 3), color="#c8ffd0", ancho=.07))
    # Randall: baja del camión y mira al sur mientras caen los destellos; con el cañón ya en 3D baja a pie hasta la cueva
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "randall_pie.glb", u=PIE0[0], v=PIE0[1], escala=ESC_H,
                  nivel=0, mancha=.5, frente=180, t0=round(tSupo - .2, 3), t1=tMapa,
                  # 19-dic (revisor): en el cañón caminaba a la altura del MAPA, enterrado bajo el diorama → sobre el fondo del cañón y más grande
                  dy=[[round(tLleno - .5, 3), 0], [round(tLleno - .4, 3), alto_dio(ZN, 5000)], [round(tCueva, 3), alto_dio(ZN, 4970)]],
                  zoom=[[round(tLleno - .5, 3), 1.7], [round(tLleno - .4, 3), 1.8]],     # 19-dic: a escala 1 no se leía junto al camión
                  camina=[[tSupo, *PIE0], [round(tSube - .2, 3), *PIE1], [round(tLleno - .4, 3), *RUTA[0]], [round(tLleno + .9, 3), *RUTA[1]],
                          [round(tDiario - .2, 3), *RUTA[2]], [round(tCueva, 3), *RUTA[3]]],
                  op=[[tSupo - .2, 0], [tSupo + .2, 1], [tSube - .1, 1], [tSube + .3, 0], [tLleno - .3, 0], [tLleno, 1], [tVuelta, 1], [tMapa - .3, 0]],
                  ancla="randall"))
    YB = alto_dio(ZN, 4970)
    c.append(dict(tipo="cueva", t0=round(tDiario - .4, 3), color="#ffcf7a",
                  boca=dict(u=BOCA[0], v=BOCA[1], dt=0, dur=.6, ancho=.5, giro=15, nieve=False, semilla=5),
                  op=[[tDiario - .4, 1], [tVuelta, 1], [tMapa - .2, 0]]))
    c.append(dict(tipo="modelo", gltf=MF + "diario.glb", u=round(BOCA[0] + .002, 5), v=round(BOCA[1] + .003, 5), escala=.009,
                  nivel=0, dy=round(alto_dio(ZN, 4970) + .05, 3), brillo="#fff2c8", brilloK=.3, giro=200, mancha=False, t0=tDiario - .2, t1=tMapa, entra="sube",
                  op=[[tDiario - .2, 0], [tDiario + .1, 1], [tVuelta + .3, 1], [tMapa - .2, 0]], ancla="diario"))
    c.append(dict(tipo="luz", u=BOCA[0], v=BOCA[1], dy=YB + .4, color="#ffcf7a", dist=2.5, decae=1.3,
                  intensidad=[[tDiario - .3, 0], [tDiario + .4, 22], [tVuelta, 22], [tMapa, 0]]))
    # cámara: norte arriba siempre (giro ≤ ±25); inclinación 45-70
    CEN = ZN["uv"]
    MED = [round((CAMION[0] + AUTO[0]) / 2, 5), round((CAMION[1] + AUTO[1]) / 2, 5)]
    VISTA = [round(MED[0] + .01, 5), round(MED[1] + .035, 5)]     # 19-dic (revisor): vehículos bajo el HUD → más al centro          # carretera arriba, el sur del cañón abajo
    cam_ = [cam(g0, CEN[0], round(CEN[1] - .03, 5), 48, 64, 0),
            cam(tRand + .3, round(MED[0] - .004, 5), MED[1], 7.0, 40, 22),  # 18-dic §R78: de 3/4 desde el sureste (ven de frente)
            cam(tPronto, round(MED[0] - .002, 5), MED[1], 6.0, 36, 24),     # los dos vehículos, faros
            cam(tTamb + .4, MED[0], MED[1], 5.6, 38, 18),
            cam(tSur, VISTA[0], round(VISTA[1] - .03, 5), 16, 54, 0),       # abre hacia el sur (abajo)
            cam(tDoce, VISTA[0], VISTA[1], 21, 52, 4),
            cam(tTemb + .5, VISTA[0], VISTA[1], 23, 54, 8),
            cam(round(tSube + .7, 3), CEN[0], round(CEN[1] - .02, 5), 20, 56, 8),
            dict(cam(tLleno + .4, RUTA[1][0], RUTA[1][1], 9, 56, 12), sobre=alto_dio(ZN, 5000)),
            dict(cam(tDiario + .2, BOCA[0], round(BOCA[1] - .005, 5), 8.0, 68, 4), sobre=YB),     # 19-dic (revisor): Randall cortado arriba y la cueva tapada por la roca → más cenital   # 19-dic (revisor): se veían los cortes del diorama → más cerca    # 18-dic (revisor): metida en las rocas → más alta
            dict(cam(tCueva + .3, BOCA[0], round(BOCA[1] - .004, 5), 7.5, 68, 8), sobre=YB),
            cam(tMapa, CEN[0], CEN[1], 30, 58, 6),
            cam(g1, CEN[0], CEN[1], 44, 62, 0)]
    hud = [dict(tipo="zona", t=g0, texto="UTAH · ZION"),
           dict(tipo="anio", t=g0, valor="23-OCT-2077"),
           dict(tipo="marcador", ancla="camion", t0=tRand - .1, t1=tPronto - .2, titulo="RANDALL CLARK", sub="SOLDADO DE PERMISO"),
           dict(tipo="aviso", t0=tMurio, t1=tSur - .3, texto="PULSO ELECTROMAGNÉTICO", sub="MOTORES APAGADOS", xy=(960, 170)),
           dict(tipo="marcador", ancla="auto", t0=tTamb, t1=tSur - .3, titulo="EL AUTO DE AL LADO", lado="abajo"),
           dict(tipo="marcador", ancla="camion", t0=tUtah - .1, t1=tPronto + .4, titulo="CARRETERA DE UTAH", lado="abajo"),
           dict(tipo="reticula", t0=tSupo, t1=tSiete),
           dict(tipo="marcador", ancla="randall", t0=tSur - .2, t1=tDoce, titulo="MIRA AL SUR", lado="abajo"),
           dict(tipo="aviso", t0=tSiete, t1=tDoce + .5, texto="7 MINUTOS", sub="MIRANDO AL SUR", xy=(1640, 330))]
    for i, t in enumerate(T12):
        hud.append(dict(tipo="contador", t0=round(t - .2, 3), t1=round(T12[i + 1] - .2, 3) if i < 11 else round(tSube, 3), de=i, a=i + 1,
                        etiqueta="DESTELLOS", xy=(1640, 200)))
    hud += [dict(tipo="aviso", t0=tDiez - .1, t1=tTemb + 1.0, texto="+18 s", sub="LUZ PRIMERO · TEMBLOR DESPUÉS", xy=(1640, 330)),
            dict(tipo="sello", t0=tTemb + .3, t1=tSube, l1="TEMBLOR", l2="×12", color=NARANJA, xy=(300, 820), giro=-8),
            dict(tipo="marcador", ancla="randall", t0=tLleno, t1=tDiario - .1, titulo="5 DÍAS A PIE", lado="abajo"),
            dict(tipo="marcador", ancla="diario", t0=tDiario, t1=tVuelta, titulo="CUEVA DE ROCA CAÍDA", sub="EL DIARIO DE RANDALL")]
    toma("T1", g0, g1, c, cam_, hud=hud, sol=[60, 30, -80], ambientacion=True, fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 10], [tRand, 4], [tSube, 3], [tVuelta, 3], [tMapa, 6], [g1, 14]],
         estrella=["«contó doce destellos más… dieciocho segundos después, temblaba el suelo» → doce bolas de luz al sur del cañón, "
                   "cada una con su temblor y su ola de polvo retrasados → principio 1 (anticipación: luz primero, golpe después)"],
         anclas=anclas(                                       # 19-dic (revisor): randall lo da su capa modelo (antes fijo en RUTA[1]: el marcador señalaba mapa vacío)
                       diario=[BOCA[0], round(BOCA[1] + .003, 5), YB + .3]))


# ====================================================================== T2 · BLACK MOUNTAIN · c1_5..c1_6 (~32 s)
# «Mientras, en el Mojave, en la estación de Black Mountain, alguien del personal escribía su registro… Dios mío, está pasando de
# verdad. Lanzamientos por todas partes. La computadora dice que faltan dos minutos para el primer impacto. / El registro siguiente
# casi no se lee: apenas puedo escribir; la montaña nos protegió de la explosión, pero hay demasiada radiación. Y la última letra
# se repite, hasta que se acaba la nota.»
# Mapa 2D del Pip-Boy (norte arriba) → Black Mountain sube en LOSA con glow y la terminal del juego gira encima mientras el
# registro se teclea en el HUD → «lanzamientos»: estelas que cruzan TODO el Mojave desde fuera del mapa → «dos minutos»: cuenta
# atrás → «primer impacto»: un destello al noreste → c1_6: la montaña BROTA en 3D (relieve real) y ★ ONDA_SOMBRA (capa nueva): el
# frente de la explosión se abre en anillo, choca con Black Mountain y se PARTE: detrás queda una cuña verde «a salvo»… y la
# radiación se cuela por los bordes → «la última letra se repite»: la terminal escribe NNNNN… hasta que la nota se corta → mapa.
BM = DIO("black_mountain")


def _T2():
    k0, k1 = "c1_5", "c1_6"
    g0, g1 = F(k0) - M, E(k1) + .3
    tMoj = W(k0, "mojave"); tBlack = W(k0, "black"); tPers = W(k0, "personal"); tReg = W(k0, "registro")
    tDios = W(k0, "dios"); tLanz = W(k0, "lanzamientos"); tComp = W(k0, "computadora"); tMin = W(k0, "minutos")
    tImp = W(k0, "impacto")
    tSig = W(k1, "siguiente"); tApen = W(k1, "apenas"); tMont = W(k1, "montana"); tExpl = W(k1, "explosion")
    tRad = W(k1, "radiacion"); tUlt = W(k1, "ultima"); tRep = W(k1, "repite"); tAcab = W(k1, "acaba")
    CEN = BM["uv"]
    ORI = [.62, .40]                                                  # el primer impacto (noreste de la montaña)
    tSube = tApen - .2                                                # la montaña brota en 3D
    tLleno = tSube + 1.2
    tBaja = tAcab - .4                                                # ≤ 14 s de 3D grande
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja, 1], [tBaja + .7, 0]]
    c = [MAPA()]
    c += LOSA(BM["pol"], [(tBlack - .1, tSube + .2)], elev=.7, ancla="bm")
    # la terminal del juego sobre la losa: gira despacio (vitrina) y su pantalla late con cada línea del registro
    c.append(dict(tipo="modelo", gltf=MF + "terminal_sm.glb", u=CEN[0], v=round(CEN[1] + .004, 5), escala=.006, nivel=0, dy=.75,
                  giro=[[tPers - .2, 150], [tSube + .5, 330]], mancha=False, t0=tPers - .2, t1=tSube + .6, entra="sube",
                  op=[[tPers - .2, 0], [tPers + .1, 1], [tSube, 1], [tSube + .5, 0]], ancla="terminal"))
    c.append(dict(tipo="luz", u=CEN[0], v=round(CEN[1] + .004, 5), dy=1.2, color="#7dffb0", dist=2.2, decae=1.4,
                  intensidad=[[tPers - .2, 0], [tReg, 10], [tDios, 18], [tDios + .3, 8], [tLanz, 18], [tLanz + .3, 8], [tComp, 18], [tSube + .5, 0]]))
    # «lanzamientos por todas partes»: estelas que cruzan el Mojave desde fuera del mapa, escalonadas
    BL = [([.05, -.10], L["the_strip_north_gate"]), ([.98, -.05], L["nellis_air_force_base"]), ([-.08, .55], L["camp_mccarran"]),
          ([1.1, .70], L["hoover_dam"]), ([.30, 1.10], L["clark_field"]), ([.85, 1.05], L["helios_one"]),
          ([-.10, .20], L["jacobstown"]), ([1.05, .25], L["bitter_springs"])]
    for i, (de, a) in enumerate(BL):
        c.append(flecha(de, a, tLanz - .15 + i * .32, NARANJA if i % 2 else "#ffe08a", dur=2.6, ancho=.55, arco=9, curva=.08))
    # «primer impacto»: el destello al noreste
    c.append(nova(tImp + .15, ORI, radio=2.2, color="#ffe6a8", cada=1.4, intensidad=60, dy=.1))
    c.append(luz_flash(tImp + .15, ORI, color="#ffd89a", pico=320, y=5))
    # c1_6: la montaña BROTA (relieve real) con su estación y la antena del juego
    c.append(capa_dio(BM, REL, [[tSube - .05, 0], [tSube + .4, 1], [tBaja + .3, 1], [tBaja + .7, 0]],
                      [[tSube + .3, 0], [tLleno + .4, .85], [tBaja, .85], [tBaja + .5, 0]], roca="#5e5448"))
    c.append(polvo(tSube + .1, 1.0, poligono=BM["pol"], n=90, trozos=12, tam=.6, vel=.5, sube=.7, color="#9a8a76", op=.5, semilla=41))
    c.append(dict(tipo="modelo", gltf=MF + "black_mountain_pueblo.glb", u=CEN[0], v=CEN[1], escala=BM["escala"], estiraY=BM["estiraY"],
                  nivel=0, giro=0, mancha=False, t0=tSube + .2, t1=tBaja + .7, entra="sube", op=[[tSube + .2, 1], [tBaja, 1], [tBaja + .5, 0]]))
    c.append(dict(tipo="modelo", gltf=MF + "antena_black_mountain.glb", u=CEN[0], v=CEN[1], escala=round(BM["escala"] * 2.5, 7), nivel=0,
                  giro=200, mancha=False, t0=tSube + .4, t1=tBaja + .7, entra="sube", ancla="antena",
                  op=[[tSube + .4, 0], [tSube + .7, 1], [tBaja, 1], [tBaja + .5, 0]]))
    # ★ la onda que se parte contra la montaña; la radiación se cuela por los bordes de la sombra
    c.append(dict(tipo="onda_sombra", u=ORI[0], v=ORI[1], refugio=CEN, t0=round(tExpl - .5, 3), dur=2.4, rmax=26, alto=2.2, cuna=34,
                  color="#ffcf8a", colorSalvo="#3fae68", colorRad="#9dff3a", tRad=round(tRad - .2, 3), semilla=7,
                  op=[[tExpl - .5, 1], [tBaja, 1], [tBaja + .6, 0]], ancla="sombra",
                  estrella="«la montaña nos protegió de la explosión, pero hay demasiada radiación» → el anillo de la explosión choca con "
                           "Black Mountain y se PARTE: cuña verde a salvo detrás… y la radiación se cuela por los bordes → principio 5 (acción secundaria: la radiación sigue a la onda)"))
    c.append(luz_flash(tExpl - .5, ORI, color="#ffd89a", pico=260, y=5))
    YC = alto_dio(BM, 8896)
    c.append(dict(tipo="luz", u=CEN[0], v=CEN[1], dy=YC + .4, color="#9dff3a", dist=3.5, decae=1.3,
                  intensidad=[[tRad - .3, 0], [tRad + .6, 14], [tUlt, 14], [tRep, 6], [tAcab, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#0a0c08", abajo="#3a4030", op=[[tSube + .3, 0], [tLleno, .8], [tBaja, .8], [tBaja + .6, 0]]),
                  niebla=dict(color="#28301c", densidad=[[tSube + .2, 0], [tLleno, .02], [tBaja, .02], [tBaja + .6, 0]])))
    MED = [round((CEN[0] + ORI[0]) / 2, 5), round((CEN[1] + ORI[1]) / 2, 5)]
    cam_ = [cam(g0, .56, .45, 60, 64, 0),                                         # todo el Mojave
            cam(tBlack + .3, CEN[0], CEN[1], 16, 56, -6),                        # Black Mountain sube en losa
            cam(tReg + .3, CEN[0], round(CEN[1] + .008, 5), 12, 54, -10),         # la terminal girando
            cam(tLanz + .2, .56, .45, 64, 62, 0),                               # estelas por todo el mapa
            cam(tImp, .58, .46, 50, 60, 4),
            cam(tSube + .3, CEN[0], round(CEN[1] + .006, 5), 19, 54, 8),                         # la montaña brota
            cam(tExpl - .6, MED[0], MED[1] + .01, 30, 58, 10),                  # la onda, de arriba: se ve partirse
            cam(tExpl + 1.6, MED[0], MED[1] + .02, 32, 60, 12),
            cam(tRad + .2, round(MED[0] - .01, 5), round(MED[1] + .03, 5), 26, 54, 16),   # la radiación entra por los bordes de la sombra
            cam(tRep, round(MED[0] - .015, 5), round(MED[1] + .035, 5), 24, 52, 20),
            cam(tBaja + .7, CEN[0], CEN[1], 22, 58, 6),
            cam(g1, .56, .48, 40, 62, 0)]
    hud = [dict(tipo="zona", t=g0, texto="MOJAVE · BLACK MOUNTAIN"),
           dict(tipo="anio", t=g0, valor="23-OCT-2077 · 09:47"),
           dict(tipo="marcador", ancla="bm", t0=tBlack, t1=tPers, titulo="BLACK MOUNTAIN", sub="ESTACIÓN DE RADAR"),
           dict(tipo="terminal", t0=tReg - .1, t1=tSube, xy=(80, 610), ancho=860, titulo="ROBCO TERMLINK · REGISTRO DEL PERSONAL",
                lineas=[[tDios, "DIOS MÍO, ESTÁ PASANDO DE VERDAD."], [tLanz + .2, "LANZAMIENTOS POR TODAS PARTES."],
                        [tComp + .1, "PRIMER IMPACTO EN 2 MIN."]], rojo=2),
           dict(tipo="contador", t0=tMin - .1, t1=tImp + .2, de=120, a=0, etiqueta="SEGUNDOS PARA EL IMPACTO", xy=(1640, 200)),
           dict(tipo="marcador", ancla="sombra", t0=tExpl + 1.0, t1=tRad, titulo="A SALVO", sub="LA SOMBRA DE LA MONTAÑA", lado="abajo"),
           dict(tipo="terminal", t0=tApen - .2, t1=tAcab + .2, xy=(80, 610), ancho=860, titulo="ROBCO TERMLINK · REGISTRO SIGUIENTE",
                lineas=[[tApen, "APENAS PUEDO ESCRIBIR."], [tMont, "LA MONTAÑA NOS PROTEGIÓ."], [tRad - .3, "DEMASIADA RADIACIÓN"],
                        [tRep - .3, "NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN"]], rojo=3, color_orden="#ff6a4a"),
           dict(tipo="sello", t0=tAcab - .1, t1=g1, l1="FIN DEL", l2="REGISTRO", color=ROJO, xy=(1500, 820), giro=-8)]
    toma("T2", g0, g1, c, cam_, hud=hud, sol=[-50, 40, -60], ambientacion=True, fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 12], [tBlack, 4], [tLanz, 6], [tSube, 3], [tBaja, 3], [g1, 10]],
         estrella=["«la montaña nos protegió de la explosión, pero hay demasiada radiación» → el anillo de la explosión choca con "
                   "Black Mountain y se PARTE: cuña verde a salvo detrás… y la radiación se cuela por los bordes → principio 5 (acción secundaria: la radiación sigue a la onda)"],
         anclas=anclas(bm=[*CEN, .9], terminal=[CEN[0], round(CEN[1] + .004, 5), 1.3]))


# ====================================================================== T3 · NELLIS → CLARK FIELD → EL STRIP · c1_7..c1_9 (~35 s)
# «Desde la base Nellis despegaron cazas y bombarderos para responder al ataque. Ninguno volvió. Varias ojivas cayeron sobre la
# base, y Clark Field, con su planta de energía, quedó convertido en una fuga radiactiva. / Y en Las Vegas pasó algo peor. Las
# defensas de la ciudad derribaron casi todo lo que venía, y la gente salió a las calles a celebrar. / Después, el viento trajo la
# lluvia radiactiva de todas las bombas que estallaron alrededor. Los que celebraban murieron igual.»
# Todo sobre el mapa 2D del Pip-Boy (norte arriba): Nellis sube en LOSA; el bombardero y el caza del juego (minis) ruedan por la
# pista y despegan hacia el noreste hasta salirse del mapa (contador «REGRESARON 0») → tres misiles caen en vertical sobre la base
# → la cámara baja al sur: Clark Field revienta y su fuga se derrama en verde → el Strip sube en LOSA, las ojivas que vienen
# estallan EN EL AIRE y la gente (peones) sale a las calles → ★ LLUVIA_VIENTO (capa nueva): las nubes verdes de TODAS las bombas
# de alrededor viajan con el viento hasta la ciudad y llueve verde sobre los que celebraban → «murieron igual».
NL = DIO("nellis")
_VG = json.load(open(os.path.join(V, "..", "_atlas_fo_modelos", "atlas", "diorama", "vegas.json"), encoding="utf-8"))
_VG["pol"] = json.load(open(os.path.join(V, "..", "_atlas_fo_modelos", "atlas", "diorama", "vegas_pol.json"), encoding="utf-8"))


def _T3():
    k0, k1, k2 = "c1_7", "c1_8", "c1_9"
    g0, g1 = F(k0) - M, E(k2) + .9 + M
    tNel = W(k0, "nellis"); tDesp = W(k0, "despegaron"); tCaz = W(k0, "cazas"); tBomb = W(k0, "bombarderos")
    tNing = W(k0, "ninguno"); tOji = W(k0, "ojivas"); tBase = W(k0, "base", 1); tClark = W(k0, "clark"); tPlanta = W(k0, "planta")   # 18-dic (revisor): tBase = la 2.ª «base» («sobre la base», la de las ojivas)
    tFuga = W(k0, "fuga")
    tVeg = W(k1, "vegas"); tPeor = W(k1, "peor"); tDef = W(k1, "defensas"); tDerr = W(k1, "derribaron"); tGente = W(k1, "gente")
    tCel = W(k1, "celebrar")
    tViento = W(k2, "viento"); tLluv = W(k2, "lluvia"); tAlr = W(k2, "alrededor"); tCelb = W(k2, "celebraban"); tMur = W(k2, "murieron")
    NC = NL["uv"]; CF = L["clark_field"]; VC = _VG["uv"]
    c = [MAPA()]
    c += LOSA(NL["pol"], [(tNel - .1, tClark - .3)], elev=.6, ancla="nellis")
    # los aviones del juego ruedan por la pista y despegan al noreste; se salen del mapa y no vuelven
    PISTA0 = [round(NC[0] - .012, 5), round(NC[1] + .006, 5)]; PISTA1 = [round(NC[0] + .006, 5), round(NC[1] - .002, 5)]
    # 18-dic §R78 (ronda 5): con frente=90 volaban DE LADO y a .55 se hundían en la losa (.6) → nariz al rumbo (caza: nariz −Z,
    # frente 180; B-29: nariz +Z, frente 0), sobre la pista, despegue con la nariz arriba y ESTELA blanca que sube al noreste
    # 18-dic (ronda 6, repetidos.py): el caza del juego (dlc04fighterjet) es el avión de Point Lookout y va en T6 → los «cazas» de
    # Nellis = la avioneta de hélice (caza de los 50, nariz +Z, frente 0); `ancla` fija para el marcador CAZA
    # 18-dic (revisor, ronda 7): la avioneta no se leía como caza → T3 = el caza a reacción; el piloto de la Marina (T6) = la avioneta.
    # Cada avión en su propia línea (dd .014) para que las estelas no se crucen
    for nom, anc, esc, t_, dd, fr, sg in (("caza", "caza", .0015, tCaz, 0.0, 180, -1), ("bombardero", "bombardero", .0008, tBomb, .014, 0, 1)):
        p0 = [PISTA0[0], round(PISTA0[1] + dd, 5)]; p1 = [PISTA1[0], round(PISTA1[1] + dd, 5)]
        p2 = [round(p1[0] + .014, 5), round(p1[1] - .009, 5)]
        lejos = [round(p1[0] + .16, 5), round(p1[1] - .16, 5)]
        tA = round(t_ - .6, 3); tB = round(t_ + .5, 3); tB2 = round(tB + .7, 3); tC = round(tNing + .3, 3)
        KS = [[tA, *p0, .64], [tB, *p1, .64], [tB2, *p2, 1.5], [tC, *lejos, 7.0]]
        c += vuelo(MF + nom + ".glb", KS, fr, escala=esc, tumba=[[tB, 0], [tB + .35, 12 * sg], [tC, 9 * sg]], sombra=(.6, 1.1 if sg < 0 else 2.3),
                   t0=tA - .2, t1=tC + .2, entra="sube", op=[[tA - .2, 0], [tA, 1], [tC - .4, 1], [tC, 0]], ancla=anc)
        if sg > 0:                                   # 19-dic (revisor): la estela del caza le cruzaba el ala → solo el B-29 deja estela
            c.append(dict(tipo="estela_ast", pts=[[tB2, *p2, 1.5], [tC, *lejos, 7.0]], color="#9fb0a8", ancho=.03,
                          guion=0, cola=2.2, cabeza=False, op=[[tB2, 1], [tC + .6, 1], [tC + 1.4, 0]]))
    # «varias ojivas cayeron sobre la base»: tres misiles en vertical, con su cráter
    for i, (du, dv) in enumerate(((-.01, .004), (.008, -.006), (.002, .012))):
        tt = round(tOji + .5 + i * .4, 3)       # 19-dic (revisor): revientan DURANTE «varias ojivas cayeron sobre la base»
        c.append(dict(tipo="misil_nv", u=round(NC[0] + du, 5), v=round(NC[1] + dv, 5), t=tt, caida=1.2, de=[.02 + .01 * i, -.05], alto=24,
                      radio=1.6, color=NARANJA, rad=None, op=[[tt - 1.4, 0], [tt - 1.3, 1], [tClark, 1], [tClark + .4, 0]]))
    c.append(luz_flash(tOji + .5, NC, color=NARANJA, pico=300))
    # «Clark Field … fuga radiactiva»: la planta revienta y la fuga se derrama en verde
    c.append(dict(tipo="misil_nv", u=CF[0], v=CF[1], t=round(tPlanta + .1, 3), caida=1.1, de=[-.02, -.05], alto=24, radio=2.0,
                  color=NARANJA, rad=ACIDO, ancla="clark", op=[[tPlanta - 1.1, 0], [tPlanta - 1.0, 1], [tVeg, 1], [tVeg + .5, 0]]))
    c.append(dict(tipo="region", poligono=ovalo(CF, .03, .022, 40, 25), color=ACIDO, borde=ACIDO, elev=.03, opMax=.32,
                  crecer=[tFuga - .2, tFuga + 1.4], op=[[tFuga - .2, 0], [tFuga + .3, 1], [tVeg, 1], [tVeg + .5, 0]]))
    # el Strip sube en LOSA; las defensas revientan en el aire lo que venía
    c += LOSA(_VG["pol"], [(tVeg - .1, None)], elev=.6, ancla="strip", brillo="#ffd38a")
    OJ = []
    for i, (a_, b_) in enumerate((([.30, .02, 16], [.47, .25]), ([.70, .02, 16], [.51, .26]), ([.25, .45, 15], [.48, .28]),
                                  ([.75, .40, 15], [.52, .29]), ([.45, -.05, 17], [.50, .24]), ([.62, .55, 15], [.505, .30]))):
        OJ.append(dict(e=round(i * .35, 3), a=a_, b=b_, T=2.6, golpe=round(1.6 + (i % 3) * .15, 3)))
    c.append(dict(tipo="ojivas_t11", t0=round(tDef - .9, 3), ojivas=OJ, centro=VC, yRadar=.9, color="#ffb347", cian="#ffe08a",
                  humo="#e9e0cf", vida=2.4, paso=.07, tam=.8, op=[[tDef - .9, 1], [tGente + .5, 1], [tGente + 1.0, 0]]))
    # «la gente salió a las calles a celebrar»: peones que salen y dan vueltas por el Strip
    CAL = [[round(VC[0] - .01, 5), round(VC[1] - .02, 5)], [VC[0], VC[1]], [round(VC[0] + .006, 5), round(VC[1] + .02, 5)],
           [round(VC[0] - .006, 5), round(VC[1] + .03, 5)]]
    c.append(dict(tipo="peones", ruta=CAL, n=7, sep=1.05, alto=1.3, color="#d8c070", oro="#fff0a8", t0=tGente - .2,
                  marcha=[[tGente, 0], [tMur, .8]], lider=0, op=[[tGente - .2, 0], [tGente + .2, 1], [tMur + .3, 1], [tMur + 1.2, 0]],
                  ancla="gente"))
    c.append(dict(tipo="luz", u=VC[0], v=VC[1], dy=1.6, color="#ffd38a", dist=6, decae=1.3,
                  intensidad=[[tGente - .3, 0], [tCel, 26], [tViento, 20], [tLluv + .5, 4], [tMur, 0]]))
    # ★ las bombas de ALREDEDOR estallan lejos y sus nubes viajan con el viento hasta la ciudad: llueve verde
    FUENTES = [NC, CF, [.22, .16], [.78, .30], [.33, .48], [.70, .50]]
    for i, f in enumerate(FUENTES[2:]):
        c.append(dict(tipo="hongo_cw", u=f[0], v=f[1], t0=round(tViento - .7 + i * .2, 3), alto=7, radio=2.4, luz=900, semilla=20 + i,
                      op=[[tViento - .7, 1], [tLluv - .2, 1], [tLluv + .5, 0]]))
    c.append(dict(tipo="lluvia_viento", u=VC[0], v=VC[1], radio=6, fuentes=FUENTES, t0=round(tViento - .4, 3), viaje=2.6,
                  t1=round(g1 - .6, 3), color="#c2cc84", alto=4, gotas=1300, semilla=17, ancla="lluvia",
                  op=[[tViento - .4, 1], [g1, 1]],
                  estrella="«el viento trajo la lluvia radiactiva de todas las bombas que estallaron alrededor» → las nubes verdes de "
                           "TODAS las bombas viajan por el mapa hasta la ciudad y llueve verde sobre los que celebraban → principio 2 "
                           "(acción continua: la amenaza viaja y llega tarde)"))
    cam_ = [cam(g0, NC[0], round(NC[1] + .02, 5), 26, 60, 0),
            cam(tNel + .3, NC[0], NC[1], 12, 54, -8),
            cam(tCaz - .2, round((PISTA0[0] + PISTA1[0]) / 2, 5), round((PISTA0[1] + PISTA1[1]) / 2 + .004, 5), 9.0, 44, 24),   # los aviones en la pista, de 3/4 (18-dic: dentro de cuadro)
            cam(tBomb + .6, round(PISTA1[0] + .03, 5), round(PISTA1[1] - .022, 5), 11, 40, 16),   # despegan al noreste
            cam(tNing + .2, round(NC[0] + .06, 5), round(NC[1] - .02, 5), 22, 58, 0),
            cam(tOji, NC[0], NC[1], 14, 56, 6),                                     # los misiles sobre la base
            cam(tClark + .2, round((NC[0] + CF[0]) / 2, 5), round((NC[1] + CF[1]) / 2, 5), 62, 64, 0),   # vuelo al sur
            cam(tPlanta, CF[0], CF[1], 16, 56, -6),
            cam(tFuga + .8, CF[0], CF[1], 13, 54, -10),
            cam(tVeg + .2, round((CF[0] + VC[0]) / 2, 5), round((CF[1] + VC[1]) / 2, 5), 60, 64, 0),
            cam(tDef, VC[0], round(VC[1] + .03, 5), 28, 42, 4),                      # las ojivas revientan en el aire (18-dic: más horizonte, se ve el cielo)
            cam(tGente + .2, VC[0], round(VC[1] + .008, 5), 13, 52, 8),   # 19-dic (revisor): los peones salían cortados arriba                               # la gente en la calle
            cam(tViento - .9, .50, .38, 78, 64, 0),                                   # todas las bombas de alrededor
            cam(tViento + 1.2, VC[0], round(VC[1] + .05, 5), 52, 62, 0),              # sus nubes viajan hacia la ciudad
            cam(tLluv + 1.0, VC[0], round(VC[1] + .01, 5), 20, 54, 6),
            cam(tMur, VC[0], round(VC[1] + .006, 5), 13, 54, 10),
            cam(g1, VC[0], round(VC[1] + .02, 5), 30, 60, 0)]
    hud = [dict(tipo="zona", t=g0, texto="MOJAVE · NELLIS"),
           dict(tipo="anio", t=g0, valor="23-OCT-2077"),
           dict(tipo="marcador", ancla="nellis", t0=tNel, t1=tCaz - .3, titulo="BASE AÉREA NELLIS"),
           dict(tipo="marcador", ancla="caza", t0=tCaz, t1=tBomb - .2, titulo="CAZA", lado="abajo"),
           dict(tipo="marcador", ancla="bombardero", t0=tBomb, t1=tNing - .2, titulo="BOMBARDERO", lado="abajo"),
           dict(tipo="contador", t0=tNing - .3, t1=tOji, de=2, a=0, etiqueta="REGRESARON", xy=(1640, 200)),
           dict(tipo="marcador", ancla="clark", t0=tClark + .2, t1=tVeg - .3, titulo="CLARK FIELD", sub="PLANTA DE ENERGÍA · FUGA RADIACTIVA"),
           dict(tipo="zona", t=tVeg, texto="MOJAVE · LAS VEGAS"),
           dict(tipo="aviso", t0=tDerr, t1=tGente, texto="DEFENSAS DE LA CIUDAD", sub="DERRIBAN CASI TODO", xy=(1640, 330)),
           dict(tipo="marcador", ancla="gente", t0=tGente + .2, t1=tViento - .2, titulo="A CELEBRAR", lado="abajo"),
           dict(tipo="aviso", t0=tViento + .2, t1=tCelb, texto="LLUVIA RADIACTIVA", sub="DE TODAS LAS BOMBAS DE ALREDEDOR", xy=(1640, 330)),
           dict(tipo="marcador", ancla="gente", t0=tCelb - .2, t1=tMur - .2, titulo="LOS QUE CELEBRABAN", lado="abajo"),
           dict(tipo="sello", t0=tMur - .1, t1=g1, l1="MURIERON", l2="IGUAL", color=ROJO, xy=(300, 820), giro=-8)]
    toma("T3", g0, g1, c, cam_, hud=hud, sol=[40, 50, -70], ambientacion=True, fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 10], [tNel, 4], [tClark, 7], [tPlanta, 4], [tVeg, 7], [tDef, 4], [g1, 12]],
         estrella=["«el viento trajo la lluvia radiactiva de todas las bombas que estallaron alrededor» → las nubes verdes de "
                   "TODAS las bombas viajan por el mapa hasta la ciudad y llueve verde sobre los que celebraban → principio 2 "
                   "(acción continua: la amenaza viaja y llega tarde)"],
         anclas=anclas(nellis=[*NC, .8], strip=[*VC, .8], gente=[*VC, 1.4]))


# ====================================================================== T4 · WASHINGTON: CAROL → FORT BANNISTER → GERMANTOWN · c2_2..c2_4 (~47 s)
# «Su padre se detuvo a ayudar a una familia a entrar al refugio. Hubo un destello. Carol despertó horas después, y encontró la
# sombra de su padre marcada en el concreto. La ciudad ardió durante semanas, quizá meses. / Fort Bannister… varios impactos
# directos, y su superficie quedó convertida en un cráter. / En Germantown, una unidad sanitaria… A las enfermeras no se lo
# dijeron… El registro siguiente dice: esto no puede haber pasado. Alcanzaron Washington. Más bombas.»
# Mapa 2D del Yermo Capital (Pip-Boy de Fallout 3, norte arriba): en el centro de DC sube la puerta de un refugio; la familia
# (figuras del juego) entra y el padre se queda fuera con el brazo tendido → ★ SOMBRA_NUCLEAR (capa nueva): destello, el padre
# desaparece y en el concreto blanqueado queda SU SILUETA con el brazo tendido → la ciudad arde (fuego por todo DC, contador de
# semanas) → Fort Bannister sube en LOSA, tres impactos y el suelo se agrieta y se abre en CRÁTER → Germantown: la comisaría
# sube con las literas de la unidad sanitaria; el registro se teclea y, con «más bombas», estelas que entran a Washington.
YC = f"{R}/atlas/mapas/yc_pip.jpg"
LY = {k: v["uv"] for k, v in json.load(open(os.path.join(AQUI, "mapas", "yc_lugares.json"), encoding="utf-8")).items()}


def _T4():
    k0, k1, k2 = "c2_2", "c2_3", "c2_4"
    g0, g1 = F(k0) - M, E(k2) + .3
    tPad = W(k0, "padre"); tFam = W(k0, "familia"); tRef = W(k0, "refugio"); tDest = W(k0, "destello"); tCarol = W(k0, "carol")
    tSomb = W(k0, "sombra"); tConc = W(k0, "concreto"); tCiud = W(k0, "ciudad"); tArd = W(k0, "ardio"); tMeses = W(k0, "meses")
    tFort = W(k1, "fort"); tImp = W(k1, "impactos"); tSup = W(k1, "superficie"); tCrat = W(k1, "crater")
    tGer = W(k2, "germantown"); tSan = W(k2, "sanitaria"); tChino = W(k2, "chino"); tEnf = W(k2, "enfermeras"); tReg = W(k2, "registro")
    tPas = W(k2, "pasado"); tAlc = W(k2, "alcanzaron"); tBombas = W(k2, "bombas")
    PC = [.845, .758]; PU = [round(PC[0] + .007, 5), round(PC[1] - .002, 5)]
    FB = LY["fort_bannister"]; GT = LY["germantown_police_hq"]
    c = [MAPA(textura=YC)]
    # la puerta del refugio sube del papel; la familia entra; el padre se queda fuera, con el brazo tendido
    # (17-dic, R78) refugio_puerta.glb salía con la malla rota en pedazos: el refugio va con su marcador del HUD
    for i, (ini, fin) in enumerate((([PC[0] - .006, PC[1] + .004], PU), ([PC[0] - .008, PC[1] + .001], [PU[0], PU[1] + .001]))):
        c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "civil_traje_pie.glb", u=ini[0], v=ini[1], escala=ESC_H, nivel=0,
                      mancha=False, frente=180, t0=tPad - .3, t1=tDest,
                      camina=[[tFam - .2 + i * .2, *ini], [round(tDest - .6 + i * .15, 3), *fin]],
                      op=[[tPad - .3, 0], [tPad, 1], [tDest - .5 + i * .15, 1], [tDest - .3 + i * .15, 0]]))
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "civil_traje_pie.glb", u=PC[0], v=PC[1], escala=round(ESC_H * 1.1, 6), nivel=0,
                  mancha=False, frente=180, t0=tPad - .3, t1=tDest + .05, camina=[[tPad, round(PC[0] - .004, 5), PC[1]], [tRef, *PC]],
                  op=[[tPad - .3, 0], [tPad, 1], [tDest, 1], [tDest + .04, 0]], ancla="padre"))
    c.append(dict(tipo="sombra_nuclear", u=PC[0], v=PC[1], t=tDest, tam=.42, giro=70, radio=1.6, ancla="sombra",
                  op=[[tDest, 1], [tFort - .5, 1], [tFort, 0]],
                  estrella="«encontró la sombra de su padre marcada en el concreto» → destello, el padre desaparece y en el concreto "
                           "blanqueado queda SU silueta con el brazo tendido → principio 6 (pose clara: la silueta cuenta qué hacía)"))
    # «la ciudad ardió durante semanas, quizá meses»
    r_ = __import__("random").Random(24)
    FU = [[round(.78 + r_.random() * .2, 4), round(.66 + r_.random() * .22, 4), round(.35 + r_.random() * .35, 3)] for _ in range(14)]
    c.append(dict(tipo="fuego", puntos=FU, llamas=5, chispas=18, humo=3, semilla=24, op=[[tCiud - .2, 0], [tArd, 1], [tFort - .3, 1], [tFort + .3, 0]]))
    # Fort Bannister: losa, tres impactos y el CRÁTER
    c += LOSA(circulo(FB, .042), [(tFort - .1, tGer - .4)], elev=.6, ancla="fort")
    for i in range(3):
        c.append(luz_flash(tImp - .1 + i * .4, [FB[0] + (i - 1) * .008, FB[1] + (i % 2) * .006], color="#ffd09a", pico=240, y=3))
    c.append(polvo(tImp + .2, 1.2, poligono=circulo(FB, .03), n=70, trozos=14, tam=.8, vel=.9, sube=1.1, color="#9a8a76", op=.55, semilla=44))
    c.append(dict(tipo="agujero_nv", u=FB[0], v=FB[1], t_grietas=round(tImp + .5, 3), dur_grietas=1.1, t0=round(tSup - .1, 3), radio=1.3,
                  largo=4.5, n=10, semilla=13, ancla="crater", op=[[tSup - .1, 1], [tGer - .4, 1], [tGer, 0]]))
    # Germantown: la comisaría sube con las literas de la unidad sanitaria; tiemblan con «más bombas»
    c += LOSA(circulo(GT, .04), [(tGer - .1, None)], elev=.6, ancla="germantown")
    TB = [[g0, 0], [tAlc, 0], [tAlc + .12, 5], [tAlc + .3, -4], [tAlc + .55, 0], [tBombas, 0], [tBombas + .12, 6], [tBombas + .3, -5], [tBombas + .6, 0]]
    for i, (du, dv, gi) in enumerate(((-.006, -.003, 0), (.0, .004, 90), (.007, -.002, 0))):
        c.append(dict(tipo="modelo", gltf=MF + "litera.glb", u=round(GT[0] + du, 5), v=round(GT[1] + dv, 5), escala=.0011, nivel=0, dy=.6,
                      giro=gi, mancha=False, tumba=TB, t0=tSan - .3 + i * .15, t1=g1, entra="sube",
                      op=[[tSan - .3 + i * .15, 0], [tSan + i * .15, 1], [g1, 1]]))
    DC = LY["white_house_plaza"]
    for i, de in enumerate(([.98, .02], [1.05, .45], [.55, -.05], [1.0, 1.05])):
        c.append(flecha(de, [round(DC[0] + (i - 1.5) * .02, 4), round(DC[1] + (i % 2) * .02, 4)], tAlc - .1 + i * .3, NARANJA, dur=2.0, ancho=.5, arco=8, curva=.1))
    c.append(luz_flash(tBombas + .3, DC, color="#ffd09a", pico=260, y=4))
    cam_ = [cam(g0, .80, .74, 30, 62, 0),
            cam(tPad + .2, PC[0], round(PC[1] + .006, 5), 7.5, 52, -10),           # el padre, la familia, la puerta
            cam(tRef + .6, round(PC[0] + .003, 5), round(PC[1] + .005, 5), 6.5, 50, -16),
            cam(tCarol, PC[0], round(PC[1] + .003, 5), 5.5, 58, -8),                # la sombra, de más arriba
            cam(tConc + .4, PC[0], round(PC[1] + .002, 5), 5.0, 62, -4),
            cam(tCiud + .3, .86, .76, 22, 60, 4),                                   # DC arde
            cam(tMeses, .85, .76, 26, 62, 6),
            cam(tFort + .2, FB[0], round(FB[1] + .014, 5), 19, 58, -6),              # vuelo al oeste: Fort Bannister
            cam(tSup + .3, FB[0], round(FB[1] + .008, 5), 14, 56, -10),
            cam(tCrat + .5, FB[0], round(FB[1] + .006, 5), 14.5, 60, -4),
            cam(tGer + .2, GT[0], round(GT[1] + .014, 5), 18, 58, 6),                # Germantown
            cam(tEnf, GT[0], round(GT[1] + .008, 5), 13, 54, 12),
            cam(tAlc, .70, .52, 52, 62, 0),                                         # «alcanzaron Washington»
            cam(g1, .72, .55, 56, 64, 0)]
    hud = [dict(tipo="zona", t=g0, texto="YERMO CAPITAL · WASHINGTON"),
           dict(tipo="anio", t=g0, valor="23-OCT-2077"),
           dict(tipo="marcador", ancla="padre", t0=tPad, t1=tDest - .1, titulo="EL PADRE DE CAROL", lado="abajo"),
           dict(tipo="marcador", ancla="refugio", t0=tRef, t1=tDest - .1, titulo="REFUGIO"),
           dict(tipo="marcador", ancla="sombra", t0=tSomb - .1, t1=tCiud, titulo="SU SOMBRA", sub="MARCADA EN EL CONCRETO", lado="abajo"),
           dict(tipo="contador", t0=tArd - .2, t1=tFort - .3, de=0, a=12, etiqueta="SEMANAS ARDIENDO", xy=(1640, 200)),
           dict(tipo="marcador", ancla="fort", t0=tFort, t1=tSup - .2, titulo="FORT BANNISTER", sub="BLANCO PRIORITARIO"),
           dict(tipo="contador", t0=tImp - .2, t1=tSup, de=0, a=3, etiqueta="IMPACTOS DIRECTOS", xy=(1640, 200)),
           dict(tipo="marcador", ancla="crater", t0=tCrat - .2, t1=tGer - .4, titulo="CRÁTER", lado="abajo"),
           dict(tipo="marcador", ancla="germantown", t0=tGer, t1=tEnf - .2, titulo="GERMANTOWN", sub="UNIDAD SANITARIA"),
           dict(tipo="aviso", t0=tEnf - .1, t1=tReg - .2, texto="A LAS ENFERMERAS", sub="NO SE LO DIJERON", xy=(1640, 330)),
           dict(tipo="terminal", t0=tReg - .1, t1=g1, xy=(80, 610), ancho=760, titulo="ROBCO TERMLINK · UNIDAD SANITARIA",
                lineas=[[tPas - 1.0, "ESTO NO PUEDE HABER PASADO."], [tAlc, "ALCANZARON WASHINGTON."], [tBombas - .2, "MÁS BOMBAS."]], rojo=2)]
    toma("T4", g0, g1, c, cam_, hud=hud, sol=[-40, 45, -60], ambientacion=True, fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 10], [tPad, 3], [tCiud, 5], [tFort, 4], [tGer, 4], [tAlc, 6], [g1, 10]],
         estrella=["«encontró la sombra de su padre marcada en el concreto» → destello, el padre desaparece y en el concreto "
                   "blanqueado queda SU silueta con el brazo tendido → principio 6 (pose clara: la silueta cuenta qué hacía)"],
         anclas=anclas(fort=[*FB, .8], germantown=[*GT, .8], padre=[*PC, .5], refugio=[*PU, .4]))


# ====================================================================== T6 · LAMPLIGHT → RUMBO A POINT LOOKOUT · c2_5..c2_7 (~37 s)
# «Y cerca de ahí, en unas cavernas turísticas llamadas Lamplight, media escuela primaria estaba de excursión. Ochenta y dos niños.
# Ya recogían para irse, cuando la cueva tembló y se fue la luz. / Un maestro salió a ver qué pasaba, y volvió con una sola
# palabra: nubes. Nubes en forma de hongo. / Y sobre Point Lookout, un piloto de la Marina reportaba destellos en el horizonte.
# Sin combustible, sin visibilidad. Su caja negra dice, más o menos: estoy ciego aquí afuera. Su paracaídas…»
# Del centro de DC al oeste del mapa del Yermo Capital: las cavernas de Lamplight suben en LOSA → ★ LINTERNAS (capa nueva): 82
# lucecitas (los niños) aparecen una a una; con «recogían» echan a andar hacia la salida, con «tembló» tiemblan y parpadean, y
# con «se fue la luz» se apagan TODAS en cascada → una sola luz (el maestro) sale por la ruta y vuelve → «nubes»: sello, y
# VENTANA al clip real de los hongos → la cámara cruza el mapa hacia el sureste: la ruta del avión, a ciegas, zigzaguea sin
# rumbo (combustible a 0, visibilidad 0) y se sale del mapa rumbo a Point Lookout (su paracaídas = clip real de Pilot's Landing).


def _T6():
    k0, k1, k2 = "c2_5", "c2_6", "c2_7"
    g0, g1 = F(k0) - M, W(k2, "paracaidas") + .2
    tCerca = W(k0, "cerca"); tLamp = W(k0, "lamplight"); tEsc = W(k0, "escuela"); tOch = W(k0, "ochenta"); tNin = W(k0, "ninos")
    tRec = W(k0, "recogian"); tTemb = W(k0, "temblo"); tLuz = W(k0, "luz")
    tMae = W(k1, "maestro"); tVol = W(k1, "volvio"); tNub = W(k1, "nubes"); tNub2 = W(k1, "nubes", 1); tHongo = WE(k1, "hongo")
    tPoint = W(k2, "point"); tPil = W(k2, "piloto"); tDest = W(k2, "destellos"); tComb = W(k2, "combustible"); tVis = W(k2, "visibilidad")
    tCaja = W(k2, "caja"); tCiego = W(k2, "ciego"); tAfuera = W(k2, "afuera")
    LL = LY["little_lamplight"]; SAL = [round(LL[0] + .012, 5), round(LL[1] - .014, 5)]
    c = [MAPA(textura=YC)]
    c += LOSA(circulo(LL, .044), [(tLamp - .1, tPoint - .3)], elev=.6, ancla="lamplight")
    c.append(dict(tipo="linternas", u=LL[0], v=LL[1], radio=3.0, n=82, tam=.55, t0=round(tOch - .3, 3), t_recoge=round(tRec, 3),
                  t_tiembla=round(tTemb - .1, 3), t_apaga=round(tLuz - .1, 3), salida=SAL, dy=1.3, semilla=82,     # 19-dic (revisor): a tam 1,1 la losa las rebanaba en medias cúpulas
                  ancla="ninos",   # 18-dic (revisor): a .85 la losa las cortaba
                  op=[[tOch - .3, 1], [tPoint - .3, 1], [tPoint, 0]],
                  estrella="«Ochenta y dos niños… la cueva tembló y se fue la luz» → 82 linternas que aparecen una a una, echan a andar, "
                           "tiemblan y se apagan TODAS en cascada → principio 3 (escalonado: el apagón recorre la cueva)"))
    # el maestro: una sola luz que sale por la boca y vuelve
    # 18-dic §R78 (ronda 5): la ruta gruesa (.18) se leía como una «barrita amarilla» → ruta fina y el MAESTRO de cuerpo entero
    # (civil del juego) que sale, mira y vuelve, con su linterna encendida
    AFU = [round(SAL[0] + .008, 5), round(SAL[1] - .006, 5)]
    # 18-dic (revisor): la ruta suelta no llegaba a sus pies → fuera; el maestro con menos tinte (se veía maniquí) y su linterna
    tM1 = round(tMae + (tNub - tMae) * .45, 3); tM2 = round(tMae + (tNub - tMae) * .6, 3)
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "esclavo_pie.glb", u=LL[0], v=LL[1], escala=round(ESC_H * 1.6, 5),
                  dy=.62, frente=180, mancha=1.2, brillo="#ffe2a0", brilloK=.1, t0=round(tMae - .2, 3), t1=round(tNub + .3, 3),
                  camina=[[round(tMae, 3), *LL], [round(tMae + (tNub - tMae) * .3, 3), *SAL], [tM1, *AFU], [tM2, *AFU],
                          [round(tMae + (tNub - tMae) * .8, 3), *SAL], [round(tNub, 3), *LL]],
                  op=[[tMae - .2, 0], [tMae, 1], [tNub, 1], [tNub + .3, 0]], ancla="maestro"))
    c.append(dict(tipo="luz", u=LL[0], v=LL[1], dy=1.4, color="#ff6a3a", dist=3.5, decae=1.3,
                  intensidad=[[tTemb - .2, 0], [tTemb, 10], [tTemb + .15, 2], [tTemb + .3, 9], [tLuz, 0]]))
    VENTANAS["T6"] = [[round(tNub2 - .1, 3), round(tHongo + .5, 3), "c2_6: «nubes en forma de hongo» = clip real de los hongos"]]
    # rumbo a Point Lookout: el vuelo a ciegas sobre el sureste del mapa, hasta salirse
    ZZ = [[.70, .70], [.76, .78], [.72, .84], [.80, .86], [.77, .93], [.86, .92], [.87, .94]]    # 18-dic (revisor): termina DENTRO del cuadro (el mapa acaba en v≈.97)
    for _ in range(3):                                            # 18-dic: curvas suavizadas (Chaikin) para que el avión gire, no salte
        ZZ = [ZZ[0]] + [q for a_, b_ in zip(ZZ, ZZ[1:]) for q in ([.75 * a_[0] + .25 * b_[0], .75 * a_[1] + .25 * b_[1]],
                                                                   [.25 * a_[0] + .75 * b_[0], .25 * a_[1] + .75 * b_[1]])] + [ZZ[-1]]
    ZZ = [[round(p_[0], 4), round(p_[1], 4)] for p_ in ZZ]
    tZ0, tZ1 = round(tPoint + .3, 3), round(tAfuera, 3)     # 19-dic (revisor): el avión entra con «Point Lookout», no 2 s después
    c.append(ruta(ZZ, tZ0, round(tZ1 - tZ0, 3), color="#9fe8ff", ancho=.15, guion=.8, hueco=.9, punta=False))
    # 18-dic §R78 (ronda 5): el avión ya no es el punto de luz de la ruta → el CAZA del juego (nariz −Z, frente 180) vuela a la
    # cabeza de la ruta, perdiendo altura (sin combustible), con la nariz siguiendo cada vuelta
    _P = np.array(ZZ); _s = np.concatenate([[0], np.cumsum(np.hypot(*(_P[1:] - _P[:-1]).T))]); _s /= _s[-1]
    KZ = [[round(tZ0 + (tZ1 - tZ0) * float(f), 3), p_[0], p_[1], round(2.2 - 1.0 * float(f), 3)] for f, p_ in zip(_s, ZZ)]
    # 18-dic (ronda 8): el caza a reacción va en T3 (Nellis); el avión del piloto de la Marina = la avioneta de hélice (nariz +Z:
    # tumba < 0 = nariz ABAJO, perdiendo altura sin combustible)
    c += vuelo(MF + "avioneta.glb", KZ, 0, escala=.0028, sombra=(0, 2.2), tumba=[[tZ0, 0], [tComb, -6], [tCiego, -10]], t0=round(tZ0 - .1, 3), t1=round(g1, 3),
               op=[[tZ0 - .1, 0], [tZ0 + .2, 1]], ancla="avion")
    # ↑ 19-dic (revisor): sin estela (en el aire no seguía la ruta del suelo y salía del ala); la sombra sí va sobre la ruta
    def _zz(t):
        for a_, b_ in zip(KZ, KZ[1:]):
            if t <= b_[0]:
                f_ = 0 if b_[0] == a_[0] else max(0, (t - a_[0]) / (b_[0] - a_[0]))
                return [round(a_[1] + (b_[1] - a_[1]) * f_, 5), round(a_[2] + (b_[2] - a_[2]) * f_, 5)]
        return KZ[-1][1:3]
    # «un piloto reportaba destellos en el horizonte»: destellos al noroeste (Washington), detrás del avión
    c.append(dict(tipo="destellos_horizonte", u=KZ[0][1], v=KZ[0][2], rumbo=215, dist=7, abre=25, alto=1.8, tam=.55, luz=140, encima=True,
                  polvo=False, tiempos=[round(tDest - .2 + .45 * i, 3) for i in range(5)], retardo=99, amp=0, semilla=66,
                  op=[[tPoint - .1, 0], [tPoint, 1], [tComb + .5, 1], [tComb + 1.2, 0]]))
    c.append(dict(tipo="luz", u=.86, v=.92, dy=6, color="#fff0c8", dist=40, decae=1.2,
                  intensidad=[[tDest - .1, 0], [tDest, 60], [tDest + .3, 5], [tDest + .6, 50], [tDest + .9, 0]]))
    cam_ = [cam(g0, .70, .62, 40, 62, 0),
            cam(tLamp + .2, LL[0] + .01, round(LL[1] + .014, 5), 19, 58, 6),          # «cerca de ahí»: Lamplight
            cam(tNin + .3, LL[0], round(LL[1] + .008, 5), 13, 56, 10),              # las 82 linternas
            cam(tTemb + .5, LL[0], round(LL[1] + .006, 5), 12, 60, 4),
            dict(cam(tMae + .3, SAL[0], round(SAL[1] - .004, 5), 9.0, 50, 10), sobre=0.5),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)     # 19-dic (revisor): salía bajo la franja de arriba                 # 18-dic (revisor): la cámara SIGUE al maestro (el cuadro abarca ~2 u)
            dict(cam(tM1, AFU[0], round(AFU[1] - .005, 5), 9.0, 52, 10), sobre=0.5),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)       # afuera, mirando
            dict(cam(tVol + .3, SAL[0], round(SAL[1] - .003, 5), 9.5, 52, 8), sobre=0.5),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)
            cam(tPoint, *[round(x, 5) for x in _zz(tPoint + .5)], 24, 58, 0),            # 19-dic (revisor): la cámara SIGUE al avión
            cam(tComb, *[round(x, 5) for x in _zz(tComb)], 22, 58, -6),
            cam(tCiego, *[round(x, 5) for x in _zz(tCiego)], 20, 56, -8),
            cam(g1, *[round(x, 5) for x in _zz(g1)], 20, 56, -4)]
    hud = [dict(tipo="zona", t=g0, texto="YERMO CAPITAL · LAMPLIGHT"),
           dict(tipo="anio", t=g0, valor="23-OCT-2077"),
           dict(tipo="marcador", ancla="lamplight", t0=tLamp, t1=tOch - .3, titulo="CAVERNAS DE LAMPLIGHT", sub="EXCURSIÓN ESCOLAR"),
           dict(tipo="contador", t0=tOch - .3, t1=tTemb, de=0, a=82, etiqueta="NIÑOS", xy=(1640, 200)),
           dict(tipo="marcador", ancla="ninos", t0=tRec - .1, t1=tTemb - .1, titulo="RECOGEN PARA IRSE", lado="abajo"),
           dict(tipo="aviso", t0=tLuz, t1=tMae, texto="SIN LUZ", sub="LA CUEVA TEMBLÓ", xy=(1640, 330)),
           dict(tipo="marcador", ancla="maestro", t0=tMae, t1=tNub - .2, titulo="EL MAESTRO SALE", lado="abajo"),
           dict(tipo="sello", t0=tNub - .1, t1=tNub2 - .1, l1="«NUBES»", l2="UNA SOLA PALABRA", color=NARANJA, xy=(1450, 820), giro=-6),
           dict(tipo="zona", t=tPoint, texto="RUMBO A POINT LOOKOUT"),
           dict(tipo="aviso", t0=tPil, t1=tComb - .2, texto="PILOTO DE LA MARINA", sub="DESTELLOS EN EL HORIZONTE", xy=(1640, 330)),
           dict(tipo="contador", t0=tComb - .2, t1=tVis, de=12, a=0, etiqueta="COMBUSTIBLE %", xy=(1640, 200)),
           dict(tipo="contador", t0=tVis - .1, t1=tCaja, de=100, a=0, etiqueta="VISIBILIDAD %", xy=(1640, 200)),
           dict(tipo="terminal", t0=tCaja - .2, t1=g1, xy=(80, 650), ancho=760, titulo="CAJA NEGRA · ARMADA",
                lineas=[[tCiego - .4, "ESTOY CIEGO AQUÍ AFUERA."]], rojo=0, color_orden="#9fe8ff")]
    toma("T6", g0, g1, c, cam_, hud=hud, sol=[-60, 35, -50], ambientacion=True, fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 10], [tLamp, 4], [tLuz, 4], [tLuz + .6, 8], [tMae, 5], [tPoint, 7], [tComb, 4], [g1, 10]],
         estrella=["«Ochenta y dos niños… la cueva tembló y se fue la luz» → 82 linternas que aparecen una a una, echan a andar, "
                   "tiemblan y se apagan TODAS en cascada → principio 3 (escalonado: el apagón recorre la cueva)"],
         anclas=anclas(lamplight=[*LL, .8], ninos=[*SAL, .9]))


# ====================================================================== T5 · BOSTON: FENWAY → VUELO 1665 → CONCORD · c3_2..c3_5 (~58 s)
# «Esa misma tarde, en el estadio Fenway, se iba a jugar el séptimo partido de la Serie Mundial. Hoy, ahí está Diamond City. / Los
# aviones caían del cielo. La caja negra del vuelo mil seiscientos sesenta y cinco se corta en una frase: ¿qué demonios es eso? Una
# luz, desde el norte. / En Concord, un vertibird del ejército se estrelló contra el techo del Museo de la Libertad… el mismo techo
# donde, doscientos diez años después, encuentras tu primera servoarmadura. / El copiloto murió en el choque, y el piloto, al día
# siguiente. Al segundo día… mataron a tiros a dos soldados más. Otro huyó, y el sargento desertó rumbo a Boston…»
# Mapa 2D del Pip-Boy de la Commonwealth (norte arriba): Fenway sube en LOSA y su placa se TACHA → «DIAMOND CITY» → estelas que
# caen por todo el mapa (los aviones) → al sur, el sitio del vuelo 1665 con la brújula que gira al NORTE y la luz que llega de
# allá → ★ al norte, Concord: el vertibird del juego CAE del cielo, se estrella contra el techo del museo y rebota; contador de
# años 2077 → 2287 → las tumbas del juego brotan una por día (copiloto, piloto, dos soldados) y el sargento se va a pie por
# una ruta larga hasta Boston.
CW = f"{R}/atlas/mapas/commonwealth_pip.jpg"
LC = {k: v["uv"] for k, v in json.load(open(os.path.join(AQUI, "mapas", "cw_lugares.json"), encoding="utf-8")).items()}


def _T5():
    k0, k1, k2, k3 = "c3_2", "c3_3", "c3_4", "c3_5"
    g0, g1 = F(k0) - M, E(k3) + .9 + M
    tFen = W(k0, "fenway"); tSept = W(k0, "septimo"); tSerie = W(k0, "serie"); tHoy = W(k0, "hoy"); tDia = W(k0, "diamond")
    tAv = W(k1, "aviones"); tCielo = W(k1, "cielo"); tCaja = W(k1, "caja"); tFrase = W(k1, "frase"); tDem = W(k1, "demonios")
    tLuz = W(k1, "luz"); tNorte = W(k1, "norte")
    tCon = W(k2, "concord"); tVert = W(k2, "vertibird"); tEstr = W(k2, "estrello"); tMuseo = W(k2, "museo"); tPulso = W(k2, "pulso")
    tTecho2 = W(k2, "techo", 1); tDosc = W(k2, "doscientos"); tServo = W(k2, "servoarmadura")
    tCop = W(k3, "copiloto"); tPil = W(k3, "piloto"); tSeg = W(k3, "segundo"); tMat = W(k3, "mataron"); tSold = W(k3, "soldados")
    tOtro = W(k3, "otro"); tSarg = W(k3, "sargento"); tBos = W(k3, "boston"); tConc = W(k3, "concepto"); tExis = W(k3, "existe")
    DCY = LC["diamond_city"]; F65 = LC["skylanes_flight_1665"]; MUS = LC["museum_of_freedom"]; BC = LC["boston_common"]
    c = [MAPA(textura=CW)]
    c += LOSA(circulo(DCY, .034), [(tFen - .1, tAv)], elev=.6, ancla="fenway", brillo="#ffd38a")
    # «los aviones caían del cielo»: estelas que bajan en picada por todo el mapa
    # 18-dic §R78 (ronda 5): antes eran flechas sueltas → AVIONES del juego (el de pasajeros de McCarran y la avioneta) que caen
    # en picada con la nariz abajo y su estela de fuego, y revientan al tocar el suelo
    # 18-dic §R78 (ronda 6): a 70 de distancia los aviones no se veían y nacían fuera de cuadro → caen alrededor de Diamond City,
    # dentro del encuadre (cámara a 26), y todos los del mismo modelo
    for i, (de, a) in enumerate((([.44, .47], [.455, .515]), ([.53, .47], [.505, .505]), ([.57, .55], [.535, .565]),
                                 ([.39, .565], [.43, .585]), ([.50, .615], [.49, .575]))):
        ta = round(tAv - .3 + i * .2, 3); tb = round(ta + 1.7, 3)     # 18-dic: más juntos, para que aterricen antes de que la cámara se vaya
        md = [round(de[0] + (a[0] - de[0]) * .55, 4), round(de[1] + (a[1] - de[1]) * .55, 4)]
        # 18-dic (ronda 6): avion_comercial (nv_mccomplane01) trae las alas DOBLADAS hacia arriba → nv_mccomplane02 (entero, nariz −Z)
        nom, fr, esc, sg = "avion_comercial_b", 180, .0012, 1
        c += vuelo(MF + nom + ".glb", [[ta, *de, 8.0], [round(ta + .9, 3), *md, 4.0], [tb, *a, .2]], fr, escala=esc, sombra=(0, 3.0),
                   tumba=[[ta, 18 * sg], [tb, 34 * sg]], t0=ta, t1=round(tb + .05, 3), op=[[ta, 0], [ta + .15, 1]],
                   estela=dict(color="#ffc890", ancho=.07, cola=1.4, op=[[ta, 1], [tb + .4, 1], [tb + 1.2, 0]]))   # 19-dic: a .2 era una lámina
        c.append(luz_flash(tb, a, color="#ff9a4a", pico=160, y=2))
        c.append(polvo(tb, .9, poligono=circulo(a, .012), n=40, trozos=10, tam=1.0, vel=1.2, sube=1.4, color="#ffb070", op=.7, semilla=40 + i))
    c += LOSA(circulo(F65, .034), [(tCaja - .2, tCon - .3)], elev=.6, ancla="f65")
    c.append(luz_flash(tLuz, [F65[0], round(F65[1] - .25, 4)], color="#fff4d0", pico=380, y=8))
    # el vuelo 1665 (el avión de pasajeros del juego) cruza su losa rumbo al norte; con la luz se le corta todo y se estrella
    tCh = round(tLuz + 1.0, 3); CH = [round(F65[0] + .002, 5), round(F65[1] - .003, 5)]   # 19-dic (revisor): en el centro de la losa (el avión mide 3,6 u)     # 18-dic: choca antes de que la cámara viaje a Concord
    t65 = round(max(tCaja - .3, tAv + 3.7), 3)       # 18-dic: entra cuando la cámara ya llegó a su losa (antes nacía fuera de cuadro)
    c += vuelo(MF + "avion_comercial_b.glb", [[t65, round(F65[0] - .014, 5), round(F65[1] + .036, 5), 3.0],
                                            [round(tLuz + .1, 3), round(F65[0] - .002, 5), round(F65[1] + .006, 5), 2.6],
                                            [tCh, *CH, .66]], 180, escala=.0011, sombra=(.6, 2.8),
               tumba=[[tLuz + .1, 0], [tLuz + .5, 20], [tCh, 16], [tCh + .15, 4], [tCh + .4, 8]], t0=t65, t1=round(tCon - .1, 3),
               op=[[t65, 0], [t65 + .1, 1], [tCon - .4, 1], [tCon - .1, 0]], ancla="avion1665",
               vuelve="uno de los aviones que caían: la voz se acerca al vuelo 1665 de la misma frase",
               estela=dict(color="#e8f4ec", ancho=.07, cola=4.0, op=[[tCaja, 1], [tCh, 1], [tCh + .8, 0]]))
    c.append(luz_flash(tCh, CH, color="#ff9a4a", pico=200, y=1.5))
    c.append(polvo(tCh, 1.0, poligono=circulo(CH, .01), n=50, trozos=12, tam=.7, vel=.9, sube=1.0, color="#c0a080", op=.6, semilla=65))
    # ★ Concord: el vertibird del juego cae del cielo y se estrella contra el techo del Museo de la Libertad
    c += LOSA(circulo(MUS, .034), [(tCon - .1, tSarg - .2)], elev=.6, ancla="museo")     # 19-dic (revisor): bajaba de golpe en «copiloto» → sigue con las tumbas
    # 18-dic (revisor, ronda 7): nacía a dy 9 fuera de cuadro, flotaba sobre el techo (sin mancha: su sombra quedaba lejos) y
    # salía cortado arriba → nace DENTRO del encuadre de Concord; al tocar el techo se cambia por el MISMO vertibird estrellado,
    # apoyado (mancha), muy ladeado, con humo que sigue saliendo
    A0 = [round(MUS[0] - .012, 5), round(MUS[1] - .004, 5)]     # 19-dic (revisor): nacía cortado arriba
    VT = [round(MUS[0] + .001, 5), round(MUS[1] + .001, 5)]     # sobre el techo del museo
    A1 = [round(A0[0] + .007, 5), round(A0[1] + .003, 5)]
    c += vuelo(MF + "vertibird_navarro.glb", [[round(tVert - .3, 3), *A0, 3.2], [round(tVert + .7, 3), *A1, 2.0], [tEstr, *VT, .66]], 0, escala=.0026, sombra=(.6, 2.4),
               tumba=[[tVert - .3, -6], [tEstr - .1, -26]],
               t0=round(tVert - .3, 3), t1=round(tEstr + .05, 3), op=[[tVert - .3, 0], [tVert - .1, 1], [tEstr, 1], [tEstr + .03, 0]],
               estela=dict(color="#8a8478", ancho=.05, cola=1.2, op=[[tVert - .3, 1], [tEstr, 1], [tEstr + .8, 0]]),   # 19-dic: la naranja era una «barrita»
               estrella="«un vertibird del ejército se estrelló contra el techo del Museo de la Libertad» → el vertibird del juego CAE "
                        "del cielo con los motores muertos, cabeceando, y golpea el techo con polvo y fogonazo → principio 4 (peso: golpe y rebote)")
    _dir = [round(VT[0] - (VT[0] - A1[0]) * .05, 5), round(VT[1] - (VT[1] - A1[1]) * .05, 5)]
    c.append(dict(tipo="modelo", gltf=MF + "vertibird_navarro.glb", u=VT[0], v=VT[1], escala=.0026, frente=0, mancha=2.6, dy=.58,
                  camina=[[round(tEstr - .02, 3), *_dir], [tEstr, *VT]],
                  tumba=[[tEstr, -26], [tEstr + .12, -4], [tEstr + .35, -20], [tEstr + .7, -12], [tEstr + 1.1, -16], [tCop, -16]],
                  t0=round(tEstr - .02, 3), t1=round(tSarg + .5, 3), op=[[tEstr - .02, 0], [tEstr, 1], [tSarg, 1], [tSarg + .4, 0]],
                  vuelve="el MISMO vertibird que acaba de caer, ya estrellado", ancla="vertibird",
                  posa="estrellado en el techo del museo: ahí se queda (y ahí está la servoarmadura)"))
    c.append(polvo(round(tEstr + .4, 3), 6.0, poligono=circulo(VT, .006), n=40, trozos=0, tam=1.0, vel=.25, sube=2.4, color="#3c3a34", op=.45, semilla=78))
    c.append(polvo(tEstr, 1.1, poligono=circulo(MUS, .018), n=70, trozos=0, tam=.6, vel=.9, sube=1.0, color="#a09080", op=.6, semilla=77))
    c.append(luz_flash(tEstr, MUS, color="#ff9a4a", pico=220, y=2))
    # las muertes, una por día: tumbas del juego que brotan junto al museo
    for nom, tt, dd in (("tumba_1", tCop, (-.009, .021)), ("tumba_2", tPil, (.008, .021)), ("tumba_3", tSold, (-.003, .026)),
                        ("tumba_3", tSold, (.004, .026))):       # 19-dic (revisor): se metían en el vertibird → al sur de él
        c.append(dict(tipo="modelo", gltf=MF + nom + ".glb", u=round(MUS[0] + dd[0], 5), v=round(MUS[1] + dd[1], 5), escala=.013,
                      giro=180, mancha=1.2, dy=.6, t0=tt - .2, t1=tSarg + .5, entra="sube", op=[[tt - .2, 0], [tt + .1, 1], [tSarg, 1], [tSarg + .4, 0]]))
        # ↑ 18-dic (revisor): con nivel=0 y sin mancha flotaban y eran diminutas
    SARG = [MUS, [.36, .22], [.42, .30], [.47, .38], [.53, .44], BC]
    c.append(ruta([MUS, [round(MUS[0] - .03, 5), round(MUS[1] + .02, 5)]], round(tOtro, 3), 1.2, color="#c8d0c0", ancho=.18))
    c.append(ruta(SARG, round(tSarg - .1, 3), round(tBos - tSarg + .4, 3), color="#ffe2a0", ancho=.14))
    cam_ = [cam(g0, .48, .50, 36, 62, 0),
            cam(tFen + .2, DCY[0], round(DCY[1] + .01, 5), 17, 56, -8),              # Fenway
            cam(tHoy, DCY[0], round(DCY[1] + .008, 5), 15, 60, -4),
            cam(tAv + .2, .48, .545, 26, 60, 0),                                      # los aviones caen sobre Boston
            cam(tAv + 2.3, .48, .545, 25, 60, 0),                                     # quieta hasta que revienta el último
            cam(max(tCaja + .2, tAv + 3.6), F65[0], round(F65[1] - .01, 5), 19, 58, 6),              # el vuelo 1665
            cam(tLuz, F65[0], round(F65[1] - .025, 5), 22, 58, 0),                    # la luz
            cam(round(tLuz + 1.6, 3), CH[0], CH[1], 18, 56, 0),                        # 18-dic (revisor): quieta en el choque del 1665
            cam(tCon + .2, round(MUS[0] - .004, 5), round(MUS[1] + .002, 5), 18, 58, -6),   # 19-dic: el vertibird nace arriba a la izquierda              # Concord
            dict(cam(tEstr + .3, VT[0], round(VT[1] - .012, 5), 10.5, 44, -18), sobre=0.9),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)        # el vertibird en el techo, de 3/4 (entero, no cortado arriba)
            dict(cam(tServo, VT[0], round(VT[1] - .012, 5), 10.0, 46, -10), sobre=0.9),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)
            dict(cam(tCop + .2, MUS[0], round(MUS[1] + .010, 5), 12, 56, 4), sobre=0.9),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)     # 19-dic: vertibird + tumbas dentro de cuadro             # las tumbas
            dict(cam(tSold + .4, MUS[0], round(MUS[1] + .011, 5), 12, 56, 6), sobre=0.9),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)
            cam(tSarg + .2, .42, .28, 26, 60, 4),                                    # el sargento, a Boston
            cam(tBos + .4, .50, .38, 32, 62, 0),
            cam(g1, .52, .42, 36, 62, 0)]
    hud = [dict(tipo="zona", t=g0, texto="COMMONWEALTH · BOSTON"),
           dict(tipo="anio", t=g0, valor="23-OCT-2077"),
           dict(tipo="tachon", t0=tFen - .1, t1=tAv - .2, falso="ESTADIO FENWAY", sub="SERIE MUNDIAL · JUEGO 7", tacha=round(tHoy, 3),
                real="DIAMOND CITY", color="#ffd38a", xy=(1500, 300)),
           dict(tipo="marcador", ancla="f65", t0=tCaja, t1=tLuz - .2, titulo="VUELO 1665", sub="«¿QUÉ DEMONIOS ES ESO?»"),
           dict(tipo="brujula", t0=tDem - .2, t1=tCon - .2, de=200, a=0, t_giro=round(tLuz - .3, 3), marca="N", xy=(960, 940)),
           dict(tipo="marcador", ancla="museo", t0=tCon, t1=tVert - .1, titulo="CONCORD", sub="MUSEO DE LA LIBERTAD"),
           dict(tipo="aviso", t0=tPulso - .1, t1=tTecho2 - .2, texto="PULSO ELECTROMAGNÉTICO", sub="EL VERTIBIRD SE ESTRELLA", xy=(1640, 330)),
           dict(tipo="contador", t0=tDosc - .2, t1=tCop - .3, de=2077, a=2287, etiqueta="AÑO", xy=(1640, 200)),
           dict(tipo="marcador", ancla="vertibird", t0=tServo - .3, t1=tCop - .2, titulo="TU PRIMERA SERVOARMADURA", lado="abajo"),
           dict(tipo="contador", t0=tCop - .2, t1=tOtro, de=1, a=2, etiqueta="DÍA", xy=(1640, 200)),
           dict(tipo="marcador", ancla="museo", t0=tMat, t1=tOtro - .1, titulo="4 MUERTOS", sub="COPILOTO · PILOTO · 2 SOLDADOS", lado="abajo"),
           dict(tipo="aviso", t0=tConc - .3, t1=g1, texto="«SI ESE CONCEPTO", sub="TODAVÍA EXISTE»", xy=(1640, 330))]
    toma("T5", g0, g1, c, cam_, hud=hud, sol=[20, 75, -45], ambientacion=True,     # 18-dic (Tlacuache): sol alto, sombras pegadas a lo que cae fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 10], [tFen, 4], [tAv, 7], [tCaja, 4], [tCon, 4], [tSarg, 6], [g1, 10]],
         estrella=["«un vertibird del ejército se estrelló contra el techo del Museo de la Libertad» → el vertibird del juego cae "
                   "del cielo, se estrella contra el techo y rebota → principio 4 (peso: el golpe y el rebote venden la caída)"],
         anclas=anclas(fenway=[*DCY, .8], f65=[*F65, .8], museo=[*MUS, .9], vertibird=[*MUS, 1.2]))


# ====================================================================== T7 · LA CUEVA DE ZION · c6_1..c6_6 (~80 s)
# «Randall Clark llegó a Zion a pie, cinco días después. Al sexto día le escribió una carta a su esposa… / …los dos ancianos del
# auto de al lado quedaron ciegos… Con una sola bala. / Se refugió en una cueva que había usado un equipo de geólogos… dejaron
# todo… / Al octavo día cayó lluvia negra, y el contador Geiger empezó a saltar. Aun así, embotelló agua del fondo de la cueva. /
# Al día diez, el Geiger marcaba letal a cuatro metros y medio de la entrada… / …en la nación navajo… turistas extranjeros… los
# Caballos Muertos de Honest Hearts… inglés, navajo, y alemán.»
# Mapa 2D del Pip-Boy de Zion (norte arriba; el mismo de T1, otra forma): la ruta de los cinco días se dibuja con Randall andando
# y el contador de días → la carta (portapapeles del juego) en la boca → arriba, en la carretera, el auto de los ancianos y el sello
# «UNA SOLA BALA» → el cañón BROTA (relieve real) alrededor de la cueva: el equipo que dejaron los geólogos → lluvia NEGRA (remolino
# oscuro) y ★ GEIGER (capa nueva): anillos que laten cada vez más rápido y pasan de verde a rojo; botellas del juego en fila →
# vuelta al mapa: el CÍRCULO LETAL en la entrada con su cota de 4,5 m → al sur, el campamento de los Caballos Muertos sube con
# sus tiendas y su guerrero; las dos fichas (turistas + navajos) chocan y queda «CABALLOS MUERTOS».
CABM = uv_zn(27983, -29280)


def _T7():
    k1, k2, k3, k4, k5, k6 = "c6_1", "c6_2", "c6_3", "c6_4", "c6_5", "c6_6"
    g0, g1 = F(k1) - M, E(k6) + .9 + M
    tRand = W(k1, "randall"); tZion = W(k1, "zion"); tCinco = W(k1, "cinco"); tSexto = W(k1, "sexto"); tCarta = W(k1, "carta")
    tEsp = W(k1, "esposa"); tHijo = W(k1, "hijo")
    tConf = W(k2, "confiesa"); tCarr = W(k2, "carretera"); tAnc = W(k2, "ancianos"); tCieg = W(k2, "ciegos"); tSento = W(k2, "sento")
    tBala = W(k2, "bala"); tAhorro = W(k2, "ahorro"); tFuer = W(k3, "fueron")
    tCueva = W(k3, "cueva"); tGeo = W(k3, "geologos"); tTodo = W(k3, "todo"); tFam = W(k3, "familias")
    tOct = W(k4, "octavo"); tLluv = W(k4, "lluvia"); tGeig = W(k4, "geiger"); tSalt = W(k4, "saltar"); tEmb = W(k4, "embotello")
    tDiez = W(k5, "diez"); tLetal = W(k5, "letal"); tMetros = W(k5, "metros"); tCuenta = W(k5, "cuenta"); tNunca = W(k5, "nunca")
    tNav = W(k6, "navajo"); tTur = W(k6, "turistas"); tMez = W(k6, "mezclaron"); tCab = W(k6, "caballos"); tIdi = W(k6, "idioma")
    tAle = W(k6, "aleman")
    tSube = tCueva - .3; tBaja = tFam - .9        # 19-dic (plan B de Tlacuache): la cueva la cuenta el clip REAL (ventana 724,8-732,6); el 3D baja antes de que vuelva el Atlas                 # 3D grande: ≤ 14 s alrededor de la cueva (luego, mapa 2D)
    # 19-dic (plan B de Tlacuache, tope a la cueva): el beat scene-085 (clip REAL de Fallen Rock Cave) tapa el 3D de la cueva
    _b = {x["id"]: x for x in json.load(open(os.path.join(AQUI, "..", "beats.json"), encoding="utf-8"))}
    VENTANAS["T7"] = [[_b["scene-085"]["t0"], _b["scene-085"]["t1"], "c6_3: «se refugió en una cueva… dejaron todo» = clip real de Fallen Rock Cave"]]
    tBaja = _b["scene-085"]["t1"] - 1.3     # el diorama ya bajó cuando acaba el clip (MASTER 19-dic: a 733,2 s aún se veía la cueva)
    tLleno = tSube + 1.2
    REL = [[tSube, 0], [tSube + .3, .3], [tSube + .8, .8], [tLleno, 1], [tBaja, 1], [tBaja + .7, 0]]
    YB = alto_dio(ZN, 4970)
    PIE7 = [round(CAMION[0] + .002, 5), round(CAMION[1] + .005, 5)]      # junto a la puerta del camión (no dentro)
    RUTA5 = [PIE7, uv_zn(25600, -17400), uv_zn(26900, -19600), uv_zn(27500, -20600), uv_zn(27900, -21400), BOCA]
    LET = [round(BOCA[0] + .012, 5), round(BOCA[1] + .004, 5)]
    c = [MAPA(textura=PIP_ZN)]
    # 18-dic §R78 (ronda 5): ruta fina y sin cabeza de luz (de cerca, la cabeza era un globo verde y el trazo, una «línea blanca»
    # que cruzaba el auto); el camión de Randall se queda abandonado en la carretera DIBUJADA, junto al auto de los ancianos
    c.append(ruta(RUTA5, round(tRand, 3), round(tSexto - tRand, 3), color="#c8ffd0", ancho=.05, punta=False,
                op=[[tRand, 1], [tBala + .4, 1], [tBala + 1.2, 0]]))
    c.append(dict(tipo="modelo", gltf=MF + "camion_randall.glb", u=CAMION[0], v=CAMION[1], escala=ESC_V, frente=90, mancha=1.9, manchaForma=[.95, .42],
                  camina=[[g0, *carr(U_CAM - .002, L_CAM)], [g0 + .01, *CAMION]], t0=g0, t1=round(tBala + 1.0, 3),
                  vuelve="el camión de Randall de T1, abandonado donde murió el motor", posa="chatarra abandonada en la carretera: no se mueve",
                  op=[[g0, 1], [tBala + .5, 1], [tBala + 1.0, 0]], ancla="camion"))
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "randall_pie.glb", u=PIE7[0], v=PIE7[1], escala=.006, mancha=.6, brillo="#d8ffe0", brilloK=.15,
                  frente=180, t0=tRand - .2, t1=tCarr, vuelve="Randall Clark, el mismo soldado de T1 (la voz lo vuelve a nombrar)",
                  camina=[[tRand, *PIE7]] + [[round(tRand + (tSexto - tRand) * (i + 1) / 5, 3), *p] for i, p in enumerate(RUTA5[1:])],
                  op=[[tRand - .2, 0], [tRand + .1, 1], [tSexto, 1], [tSexto + .5, 0]], ancla="randall"))     # entra en la cueva
    # 18-dic (revisor): la carta no se veía → más grande, levantada junto a Randall y con brillo
    c.append(dict(tipo="modelo", gltf=MF + "portapapeles.glb", u=round(BOCA[0] - .004, 5), v=round(BOCA[1] + .004, 5), escala=.013, nivel=0, dy=.45,
                  giro=[[tCarta - .2, 160], [tConf, 250]], mancha=.7, brillo="#fff2c8", brilloK=.35, t0=tCarta - .2, t1=tConf + .3, entra="sube",
                  op=[[tCarta - .2, 0], [tCarta + .1, 1], [tConf, 1], [tConf + .3, 0]], ancla="carta"))
    # la carretera: el auto de los ancianos (el mismo de T1)
    c.append(dict(tipo="modelo", gltf=MF + "auto_ancianos.glb", u=AUTO[0], v=AUTO[1], escala=ESC_V, mancha=1.6, manchaForma=[.95, .42],
                  vuelve="el auto de los ancianos de T1 (la voz vuelve a él)", posa="el auto donde murieron los ancianos: no se mueve", camina=[[tAnc - .4, *carr(U_AUT - .002, L_AUT)], [tAnc - .39, *AUTO]],
                  frente=90, tumba=[[tBala - .05, 0], [tBala + .05, 3], [tBala + .3, 0]], t0=tAnc - .4, t1=tBala + 1.0, entra="sube",
                  op=[[tAnc - .4, 0], [tAnc - .1, 1], [tBala + .5, 1], [tBala + 1.0, 0]], ancla="auto"))
    # 18-dic (revisor, ronda 7): «los dos ancianos ciegos» no salían → del juego, posados: él SENTADO contra el auto (deathpose1),
    # ella tendida de lado junto a él (floorsleep); mismo tamaño que Randall (≈ 1/2 del largo del auto)
    # 19-dic (revisor): la anciana metía la cabeza en el auto y salía tendida antes del disparo → ella cae tendida en el disparo, apartada
    # 19-dic (revisor, ronda 10): «los dos ancianos» = DOS figuras sentadas contra el auto desde que la voz los nombra
    for nom, dd, gi, ta in (("anciano_sentado", (-.0025, .0052), 180, tAnc - .4), ("anciano_sentado", (.0015, .0054), 165, tAnc - .4)):
        c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + nom + ".glb", u=round(AUTO[0] + dd[0], 5), v=round(AUTO[1] + dd[1], 5),
                      escala=.006, giro=gi, mancha=.7, t0=ta, t1=tBala + 1.0, entra="sube",
                      posa="los dos ancianos ciegos junto a su auto: no se mueven",
                      op=[[ta, 0], [ta + .3, 1], [tBala + .5, 1], [tBala + 1.0, 0]]))
    # el cañón brota alrededor de la cueva; el equipo que dejaron los geólogos
    c.append(capa_dio(ZN, REL, op=[[tSube - .05, 0], [tSube + .4, 1], [tBaja + .3, 1], [tBaja + .7, 0]],
                      pinturaK=[[tSube + .3, 0], [tLleno + .4, .85], [tBaja, .85], [tBaja + .5, 0]], roca="#6e4434", textura=PIP_ZN))
    c.append(polvo(tSube + .1, 1.0, poligono=ZN["pol"], n=80, trozos=10, tam=1.2, vel=1.0, sube=1.1, color="#b08a6a", op=.5, semilla=8))
    # 19-dic (revisor, ronda 10): sin la boca no se entendía la cueva → la MISMA cueva de T1 (la voz vuelve a ella), con su luz cálida
    c.append(dict(tipo="cueva", t0=round(tGeo - .4, 3), color="#ffcf7a", vuelve="la cueva de Randall de T1: la voz vuelve a ella",
                  boca=dict(u=BOCA[0], v=BOCA[1], dt=0, dur=.6, ancho=.6, giro=25, nieve=False, semilla=7),
                  op=[[tGeo - .4, 0], [tGeo, 1], [tBaja, 1], [tBaja + .4, 0]]))
    c.append(dict(tipo="luz", u=BOCA[0], v=BOCA[1], dy=YB + .5, color="#ffcf7a", dist=3.5, decae=1.2,
                  intensidad=[[tGeo - .3, 0], [tGeo + .3, 30], [tBaja, 30], [tBaja + .4, 0]]))
    # 19-dic (revisor): flotaban junto al acantilado y el colchón salía de canto → radio y barril pegados a la boca, sobre su suelo
    # 19-dic (revisor, ronda 11): flotaban sobre la grieta → al pie del diario de T1 (suelo comprobado a la altura YB)
    for nom, dd, gi in ():   # 19-dic (plan B): sin barril ni radio (flotaban; el tramo lo tapa el clip real de la cueva)
        c.append(dict(tipo="modelo", gltf=MF + nom + ".glb", u=round(BOCA[0] + dd[0], 5), v=round(BOCA[1] + dd[1], 5), escala=.013,
                      dy=YB, giro=gi, mancha=.9, t0=tGeo - .2, t1=tBaja + .5, entra="sube", tumba=[[tTodo, 0], [tTodo + .15, 6], [tTodo + .4, 0]],
                      # ↑ 18-dic (revisor): apoyados (sin nivel=0) con su mancha
                      op=[[tGeo - .2, 0], [tGeo + .1, 1], [tBaja, 1], [tBaja + .4, 0]]))
    c.append(dict(tipo="ventisca", u=BOCA[0], v=BOCA[1], radio=3.2, alto=3.5, n=1600, tam=.22, t0=round(tLluv - .2, 3), vel=1.0,
                  color="#4a4d42", semilla=4, op=[[tLluv - .2, 0], [tLluv + .4, 1], [tEmb + .5, 1], [tEmb + 1.2, 0]]))
    # ↑ 18-dic (revisor): la lluvia negra no se veía → más gotas, más grandes
    c.append(dict(tipo="geiger", u=BOCA[0], v=BOCA[1], t0=round(tGeig - .1, 3), t1=round(tCuenta, 3), t_letal=round(tLetal, 3), letal=1.0, radio=2.6,
                  dy=.1, ritmo=[[tGeig, 1.2], [tSalt, 4], [tDiez, 7], [tLetal, 11]], peligro=[[tGeig, 0], [tEmb, .4], [tLetal, 1]],
                  op=[[tGeig - .1, 1], [tNunca + .6, 1], [tNav - .3, 0]], ancla="geiger",
                  estrella="«el contador Geiger empezó a saltar… letal a cuatro metros y medio de la entrada» → anillos que laten cada vez "
                           "más rápido y pasan de verde a rojo, y el círculo letal en la boca → principio 8 (ritmo: el tempo sube con el peligro)"))
    for i in range(4):
        c.append(dict(tipo="modelo", gltf=MF + "nuka_quartz.glb", u=round(BOCA[0] - .005 + i * .003, 5), v=round(BOCA[1] + .006, 5), escala=.008, nivel=0,
                      dy=.1, giro=0, mancha=False, t0=tEmb + i * .3, t1=tCuenta + .5, entra="sube", tumba=[[tEmb + i * .3, 0], [tDiez, 0], [tDiez + .2, 4], [tDiez + .5, 0], [tLetal, 0], [tLetal + .2, -5], [tLetal + .5, 0]],
                      op=[[tEmb + i * .3, 0], [tEmb + .2 + i * .3, 1], [tCuenta, 1], [tCuenta + .4, 0]]))
    # los Caballos Muertos, al sur
    c += LOSA(circulo(CABM, .042), [(tNav - .1, None)], elev=.6, ancla="cabm", brillo="#ffd38a")
    for nom, dd, gi in (("tienda_caballos_a", (-.013, .004), 20), ("tienda_caballos_b", (.013, -.004), 200)):
        c.append(dict(tipo="modelo", gltf=MF + nom + ".glb", u=round(CABM[0] + dd[0], 5), v=round(CABM[1] + dd[1], 5), escala=.007, nivel=0, dy=.6,
                      giro=gi, mancha=False, t0=tCab - .3, t1=g1, entra="sube", op=[[tCab - .3, 0], [tCab, 1], [g1, 1]]))
    c.append(dict(tipo="modelo", adjuntos="tal cual", gltf=MF + "caballo_muerto_pie.glb", u=round(CABM[0] - .004, 5), v=round(CABM[1] + .008, 5),
                  escala=.009, nivel=0, dy=.6, mancha=False, frente=180, t0=tCab - .1, t1=g1,
                  camina=[[tCab, round(CABM[0] - .004, 5), round(CABM[1] + .008, 5)], [round(tAle, 3), round(CABM[0] + .002, 5), round(CABM[1] + .006, 5)]],
                  op=[[tCab - .1, 0], [tCab + .2, 1], [g1, 1]], ancla="guerrero"))
    cam_ = [cam(g0, ZN["uv"][0], round(ZN["uv"][1] - .02, 5), 36, 62, 0),
            cam(tCinco, round((CAMION[0] + BOCA[0]) / 2, 5), round((CAMION[1] + BOCA[1]) / 2, 5), 7, 40, 6),     # los cinco días (18-dic: de 3/4, no a plomo)
            cam(tSexto + .2, BOCA[0], round(BOCA[1] + .006, 5), 6, 40, 10),          # la carta
            cam(tConf + .3, round((CAMION[0] + BOCA[0]) / 2, 5), round((CAMION[1] + BOCA[1]) / 2, 5), 12, 58, 4),
            dict(cam(tAnc, AUTO[0], round(AUTO[1] + .003, 5), 4.6, 34, 22), sobre=0.3),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)             # el auto y los dos ancianos, de 3/4
            cam(tBala + .4, round((AUTO[0] + CAMION[0]) / 2, 5), round((AUTO[1] + CAMION[1]) / 2, 5), 6.2, 42, 16),
            cam(tSube + .3, BOCA[0], BOCA[1], 14, 54, 6),                            # el cañón brota
            dict(cam(tGeo + .3, round(BOCA[0] + .001, 5), round(BOCA[1] - .001, 5), 11.0, 64, 12), sobre=YB),     # 19-dic (revisor, ronda 11): entre paredes no se leía → más alta     # 19-dic (revisor): de 3/4 y más lejos, se ve la boca de la cueva     # 19-dic: más cenital, la boca y el equipo a la vista     # 18-dic: el equipo de 3/4, en el centro
            dict(cam(tTodo + .3, round(BOCA[0] + .0015, 5), round(BOCA[1] + .0005, 5), 9.5, 62, 14), sobre=YB),
            cam(max(tBaja + .7, tTodo + .6), BOCA[0], round(BOCA[1] + .006, 5), 9, 56, 10),           # vuelta al mapa: la lluvia negra
            cam(tEmb + .2, BOCA[0], round(BOCA[1] + .006, 5), 5.5, 50, 14),           # las botellas, el Geiger
            cam(tCuenta, BOCA[0], round(BOCA[1] + .004, 5), 7.5, 60, 4),
            cam(tNav + .3, round((BOCA[0] + CABM[0]) / 2, 5), round((BOCA[1] + CABM[1]) / 2, 5), 24, 62, 0),
            dict(cam(tCab + .3, CABM[0], round(CABM[1] + .001, 5), 9.0, 52, -8), sobre=0.9),   # 19-dic: mira a la altura del objeto (sueloSuave lo dejaba arriba del cuadro)     # 19-dic (revisor): el campamento quedaba arriba            # los Caballos Muertos
            dict(cam(g1, CABM[0], round(CABM[1] + .001, 5), 10, 54, -4), sobre=.9)]
    hud = [dict(tipo="zona", t=g0, texto="UTAH · ZION"),
           dict(tipo="anio", t=g0, valor="OCT-NOV 2077"),
           dict(tipo="marcador", ancla="randall", t0=tZion - .2, t1=tCinco + 1.5, titulo="RANDALL CLARK", sub="A PIE HASTA ZION", lado="abajo"),
           dict(tipo="aviso", t0=tEsp - .2, t1=tConf - .2, texto="SU ESPOSA Y SU HIJO", sub="EN EL PRIMER DESTELLO", xy=(1640, 330)),
           dict(tipo="aviso", t0=tConf - .1, t1=tAnc - .1, texto="LA CONFESIÓN", sub="LO QUE PASÓ EN LA CARRETERA", xy=(1640, 330)),
           dict(tipo="aviso", t0=tSento - .1, t1=tAhorro - .2, texto="«VOY POR AYUDA»", xy=(1640, 330)),
           dict(tipo="aviso", t0=tAhorro - .1, t1=tBala - .2, texto="LES AHORRÓ", sub="LO QUE VENÍA", xy=(1640, 330)),
           dict(tipo="contador", t0=tRand, t1=tSexto + .2, de=1, a=6, etiqueta="DÍA", xy=(1640, 200)),
           dict(tipo="marcador", ancla="carta", t0=tCarta, t1=tConf - .1, titulo="CARTA A SU ESPOSA", sub="DÍA 6"),
           dict(tipo="marcador", ancla="auto", t0=tAnc + .1, t1=tBala - .2, titulo="LOS DOS ANCIANOS", sub="CIEGOS", lado="abajo"),
           dict(tipo="sello", t0=tBala - .1, t1=tCueva - .3, l1="UNA SOLA", l2="BALA", color=ROJO, xy=(1500, 820), giro=-8),
           dict(tipo="marcador", ancla="carta", t0=tGeo, t1=min(tLluv - .2, VENTANAS["T7"][0][1]), titulo="EL EQUIPO DE LOS GEÓLOGOS", sub="LO DEJARON TODO"),
           dict(tipo="aviso", t0=tFuer - .1, t1=tFam - .4, texto="SE FUERON", sub="AL CAER LAS BOMBAS", xy=(1640, 330)),
           dict(tipo="aviso", t0=tFam - .3, t1=tOct - .3, texto="«TENÍAN FAMILIAS", sub="A LAS QUE VOLVER»", xy=(1640, 330)),
           dict(tipo="contador", t0=tOct - .2, t1=tDiez + .3, de=8, a=10, etiqueta="DÍA", xy=(1640, 200)),
           dict(tipo="aviso", t0=tLluv, t1=tGeig, texto="LLUVIA NEGRA", sub="DÍA 8", xy=(1640, 330)),
           dict(tipo="marcador", ancla="geiger", t0=tEmb, t1=tLetal - .2, titulo="AGUA DEL FONDO", sub="EMBOTELLADA", lado="abajo"),
           dict(tipo="cota", t0=tLetal, t1=tCuenta, de="geiger", a="letal", texto="4,5 m · LETAL", color="#ff5a3a"),
           dict(tipo="aviso", t0=tCuenta - .1, t1=tNunca - .2, texto="O BAJA LA RADIACIÓN", sub="ANTES DE QUE SE ACABE EL AGUA", xy=(1640, 330)),
           dict(tipo="sello", t0=tNunca - .1, t1=tNav - .2, l1="O NUNCA", l2="SALE", color=ROJO, xy=(1500, 820), giro=-8),
           dict(tipo="zona", t=tNav, texto="ZION · NACIÓN NAVAJO"),
           dict(tipo="marcador", ancla="cabm", t0=tNav, t1=tTur - .3, titulo="NACIÓN NAVAJO", sub="TURISTAS VARADOS"),
           dict(tipo="mezcla", t0=tTur - .2, t1=tIdi - .2, a="TURISTAS EXTRANJEROS", b="NAVAJOS", t_a=round(tTur, 3), t_b=round(tMez, 3),
                resultado="CABALLOS MUERTOS", sobre="cabm", color="#ffd38a"),
           dict(tipo="aviso", t0=tIdi, t1=g1, texto="INGLÉS · NAVAJO · ALEMÁN", sub="SU IDIOMA", xy=(1640, 330))]
    toma("T7", g0, g1, c, cam_, hud=hud, sol=[60, 30, -80], ambientacion=True, fondo="#010603", focoRango=.14,
         desenfoque=[[g0, 10], [tRand, 4], [tAnc, 3], [tSube, 3], [tBaja, 3], [tNav, 6], [tCab, 4], [g1, 10]],
         estrella=["«el contador Geiger empezó a saltar… letal a cuatro metros y medio de la entrada» → anillos que laten cada vez "
                   "más rápido y pasan de verde a rojo, y el círculo letal en la boca → principio 8 (ritmo: el tempo sube con el peligro)"],
         anclas=anclas(carta=[BOCA[0], round(BOCA[1] + .004, 5), YB + .3],       # randall/auto: de su capa modelo (18-dic)
                       geiger=[*BOCA, YB + .2], letal=[*LET, YB + .2], cabm=[*CABM, .9], guerrero=[*CABM, 1.2]))


def _hoja_eventos():
    EV = {"_tiempos": "global"}
    for n, hs in HUD.items():
        EV[n] = sorted([[round(h.get("t0", h.get("t", 0)), 3),
                         f"{h['tipo']} {h.get('titulo') or h.get('texto') or h.get('l1') or h.get('etiqueta') or h.get('slug') or h.get('valor', '')}"]
                        for h in hs if h["tipo"] in ("marcador", "pegatina", "aviso", "sello", "contador", "reticula", "anio", "foto",
                                                     "terminal", "espejismo", "interferencia", "misiones", "ficha_vats", "brujula", "explorado", "mezcla", "cota", "quemadura", "sin_icono", "tachon")]
                       + [[round(d[0], 3), f"ficha_vats {d[1]}"] for h in hs if h["tipo"] == "ficha_vats" for d in h["datos"]]
                       + [[round(h["golpe"], 3), "ficha_vats golpe"] for h in hs if h["tipo"] == "ficha_vats" and h.get("golpe")]
                       + [[round(h["nada"], 3), "misiones SIN MISIÓN"] for h in hs if h["tipo"] == "misiones"]
                       + [[round(l[0], 3), f"terminal línea {l[1]}"] for h in hs if h["tipo"] == "terminal" for l in h["lineas"][1:]]
                       + [[round(f[0] + .3, 3), f"sin_icono tacha {f[1]}"] for h in hs if h["tipo"] == "sin_icono" for f in h["filas"]]
                       + [[round(h["tacha"] + .35, 3), f"tachon {h['real']}"] for h in hs if h["tipo"] == "tachon"])
    return EV


if __name__ == "__main__":
    for f in [g for k, g in sorted(globals().items()) if re.fullmatch(r"_T\d+", k)]:
        f()
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(HUD, open(os.path.join(AQUI, "tomas", "_hud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(VENTANAS, open(os.path.join(AQUI, "tomas", "_ventanas.json"), "w", encoding="utf-8"), indent=1)
    json.dump(_hoja_eventos(), open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for n, (a, b) in LISTA.items():
        print(f"{n:24s} {a:8.2f} → {b:8.2f}  ({b - a:5.1f} s)")
