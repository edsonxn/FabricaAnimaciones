# -*- coding: utf-8 -*-
"""Elenco y mundo de «Una más y me duermo»: orcos y trols de vanilla, la fila de cuarenta y cámaras con energía. Reusa el motor de ../novela_escolta (solo lectura)."""
import os, sys, math, json; O = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(O, "../novela_escolta"))
import base_e as BE; from base_e import *; from base_e import Toma as _To
O0 = "/videos/novela_orcos/"; ON = O0 + "npc/"; OS = O0 + "set/o_"; OC = O0 + "exp/crudo/"; BD = B.LUGAR
q = lambda t: round(t * 30) / 30
_ROCA = dict(arriba="#7a3a26", horizonte="#d98a58", abajo="#8a4a30", nubes=0, nubeColor="#d98a58")          # R87: lo que asome es más cerro rojo, nunca cielo
BD["valle"] = dict(luzSol=1.35, sol=[-46, 30, 38], fondo="#c9845a", amb=dict(sol=1.1, relleno=.85, solTinte=.35), cielo=_ROCA, nb=NB(.007, "#cf8a5e", "#ffd49a"), exp=1.12, luz=dict(clave=dict(color="#ffe2bc", int=.85, ang=44), contra=dict(color="#ffb878", int=1.35, ang=205)))
BD["creacion"] = dict(luzSol=1.25, sol=[34, 40, 46], fondo="#6a2e18", amb=dict(sol=1.0, relleno=.8, solTinte=.4), cielo=dict(arriba="#4a1e12", horizonte="#a8502a", abajo="#4a2014", nubes=0, nubeColor="#a8502a"), nb=NB(.026, "#a84e28", "#ffb060"), exp=1.15, luz=dict(clave=dict(color="#ffe0bc", int=1.0, ang=40), contra=dict(color="#ff9a4a", int=1.8, ang=205)))
def _cola(L, tc):
    "31-dic: la clave que caía justo en el corte se tiraba y el movimiento se congelaba 2-3 cuadros antes de cada corte; ahora se deja lo que valía un instante antes"
    n = next((i for i, q_ in enumerate(L) if q_[0] >= tc - 1e-6), None)
    if not n or L[n][-1] == "h": return L[:n] if n is not None else L
    p, u = L[n - 1], L[n]; t = tc - 1e-4
    if t <= p[0]: return L[:n]
    k = BE.CU.get(u[-1], BE.CU["l"])((t - p[0]) / (u[0] - p[0])); v = lambda Q: [x for x in Q[1:] if not isinstance(x, str)]; return L[:n] + [[t, *[x + (y - x) * k for x, y in zip(v(p), v(u))], u[-1]]]
_pl = BE.Actor.plano
def _plano(s, t0, t1, *a, **k):
    s.pos = _cola(s.pos, c(t0))
    for n in s.ch: s.ch[n][:] = _cola(s.ch[n], c(t0))
    return _pl(s, t0, t1, *a, **k)
BE.Actor.plano = _plano
class Toma(_To):
    def __init__(s, lugar, t0, t1, luz=None):
        e, y = BE.E, BE.Y0; BE.E, BE.Y0 = O, O0
        try: super().__init__(lugar, t0, t1, luz)
        finally: BE.E, BE.Y0 = e, y
OJ = json.load(open(O + "/npc/ojos.json")) if os.path.exists(O + "/npc/ojos.json") else {}
ESC = dict(roko=1.0, roko2=1.0, thral=1.0, sabio=.98, mio=1.04, orcon=1.08, orca=1.0, tomas=1.0, sinsu=1.0, curita=1.0, trolon=1.05, trola=1.0, zog=.96, peon2=1.0, kaltunk=1.08, yarrog=1.06, sinsu60=1.0)
ROT = dict(baston=[0, 0, 82], daga=[0, 0, 30], hachon=[0, 0, 58])          # la punta hacia arriba y adelante: de punta a la cámara no se leían
def adj(k): return {}
PARP = {k: ["26"] for k in ("roko", "roko2", "roko3", "thral", "thralr", "sabio", "mio", "orcon", "zog", "peon2", "kaltunk", "yarrog")}; PARP["orca"] = ["28"]; PARP["curita"] = PARP["trola"] = ["-EF_Eyelid01"]          # exp/parpados.py; el trol y el jabalí no tienen
SALTA = []                                     # (id del actor, desde, hasta): los ÚNICOS momentos con ojos saltones
def _kv5(L, t):
    n = lambda z: [v for v in z[1:] if not isinstance(v, str)]
    if t <= L[0][0]: return n(L[0])
    for a, b in zip(L, L[1:]):
        if t < b[0]: u = BE.CU.get(b[-1] if isinstance(b[-1], str) else "s", BE.CU["s"])((t - a[0]) / max(1e-6, b[0] - a[0])); return [x + (y - x) * u for x, y in zip(n(a), n(b))]
    return n(L[-1])
cierra_p = lambda w: 1. if w[4] > .8 or w[0] < .05 else .5 if w[4] > .3 else 0.
def normal(T, x, PA=None):
    "ojos del juego de fábrica; todo el que lleve ojos de caricatura pasa por aquí (elenco, jabalíes y diablillos)"
    x.pq = []; v = x.plano
    def plano(t0, t1, *q, **d):
        """31-dic, Edson: «Normalmente deben de salir los ojos normales del juego». Lo que diga `ojos=` solo se ve dentro de un tramo de SALTA; fuera, la cara del modelo con sus párpados (abiertos, con parpadeo; cerrados donde `ojos` los cerraba)"""
        o = d.get("ojos"); L = [[t0, *o]] if o is not None and isinstance(o[0], (int, float)) else [list(z) for z in (o or [[t0, 1, .8, 0, 0]])]; L = [z if len([v for v in z if not isinstance(v, str)]) > 5 else [*[v for v in z if not isinstance(v, str)][:5], *[0] * (5 - len(z[:5])), 0, *[v for v in z if isinstance(v, str)]] for z in L]
        cl = d.get("clip") or "Stand"; cl = [(t0, cl, {})] if isinstance(cl, str) else [(*z, {})[:3] for z in cl]
        if o is None:                                   # dormido o muerto sin más señas: cerrados
            for a, n_, e in cl:
                if n_ in ("Sleep", "Death"): a = max(a, t0) + (0 if n_ == "Sleep" or "k" in e else .8); L = [z for z in L if z[0] < a] + [[a, 1, .8, 0, 0, 1, "h"]]
        val = lambda t: _kv5(L, t); x.pq = [z for z in x.pq if z[0] < c(t0) - 1e-6]; K = [[c(t0), cierra_p(val(t0)), "h"]]
        for i in range(1, int(round((t1 - t0) * 30)) + 1): t = t0 + i / 30; K.append([t, cierra_p(val(t)), "l"])
        r = 1.1 + (sum(map(ord, x.id)) * 37 % 100) / 60
        for i in range(int((t1 - T.t0) / r) + 2):                       # parpadeo normal: uno cada 1.1-2.7 s, distinto en cada quien, nunca pegado a un corte
            b = T.t0 + r * (i + .55)
            if t0 + .25 < b < t1 - .25: K = [[t, max(v, 1. if 0 <= t - b < .09 else 0.), u] for t, v, u in K]
        x.pq += K; Z = [(max(a, t0), min(b, t1)) for n_, a, b in SALTA if (n_ == x.id or n_[-1] == "*" and x.id.startswith(n_[:-1])) and a < t1 and b > t0]; J = [[t0, 0, .8, 0, 0, 0, "h"]]
        for a, b in Z:
            if a > t0: J.append([a - 1e-3, 0, *val(a)[1:], "h"])
            for i in range(int(round((b - a) * 30)) + 1): t = a + i / 30; w = val(t); e = 1 if a <= t0 + 1e-6 else min(1, (t - a) / .066 * 1.12) if t - a < .1 else 1; J.append([t, w[0] * e, *w[1:], "l"])
            if b < t1 - 1e-6: J += [[b + .066, 0, *val(b)[1:], "l"]]
        d["ojos"] = J; return v(t0, t1, *q, **d)
    x.plano = plano
    if PA:
        fin = x.cierra
        def cierra(): x.k["parp"] = dict(h=PA, k=x.pq or [[T.t0, 0]]); fin()
        x.cierra = cierra
    return x
def pj(T, k, id=None, arma=None, jarra=False, **kw):
    """personaje por su clave del elenco; lleva 0 = arma en la derecha, 1 = jarra"""
    a = json.load(open(f"{O}/npc/{k}.adj.json")); L = []
    if arma: L.append(dict(gltf=OC + arma + ".glb", hueso="HandR", esc=1.0, pos=a["manoR"], rot=ROT.get(arma, [0, 0, 42])))
    if jarra: L.append(dict(gltf=OS + "jarra.glb", hueso="HandR", esc=1.0, en=[0, -.02, 0], base=True))
    oj = dict(OJ[k], brillo=.14, color="#dcdcd4") if k in OJ else None; f = {len(L) - 1: (0, 0, 0)} if jarra else {}; kw.setdefault("anclaY", .4)
    x = T.actor(id or k, gltf=ON + k + ".glb", esc=ESC[k], borde=["#ffcf9a", .4], sombra=[.62, .6], ojos=oj, lleva=L, firme=f, **kw)
    return normal(T, x, PARP.get(k))
PASO = 1.35; CAB = -2.15                       # la fila corre hacia −x; el primero está en CAB y la tierra de los jabalíes en 0,0
RUTA = lambda i: (CAB - PASO * i, .10 * math.sin(i * 2.4))
TIPOS = ["orcon", "trola", "mio", "orca", "trolon", "tomas"]; ARMAS = ["maza", "hacha", "espada", "baston", "hachon", "daga"]
class Fila:
    """los de la fila (0 = el primero). Cada uno con su desfase; unos brincan, como siempre."""
    def __init__(s, T, N=40, fuera=(), armas=None):
        s.T, s.N, s.P = T, N, {}
        for i in range(N):
            if i in fuera: continue
            k = "orcon" if i == 0 else "trolon" if i == 39 else TIPOS[(i * 7 + i // 6) % 6]; s.P[i] = (k, pj(T, k, f"f{i}", arma=armas or ("maza" if i == 0 else ARMAS[(i * 5 + i // 7) % 6])))
    def plano(s, t0, t1, quien=None, corre=0, **K):
        """corre = lugares que ya avanzó la fila; K puede traer funciones (i) → valor"""
        for i, (k, a) in s.P.items():
            if quien is not None and i not in quien: continue
            x, z = RUTA(i - corre); d = {n: (v(i) if callable(v) else v) for n, v in K.items()}; d = {n: v for n, v in d.items() if v is not None}
            d.setdefault("pos", (x, z)); d.setdefault("giro", 5 * math.sin(i * 1.7)); d.setdefault("clip", [(t0, "Stand", dict(desde=(i * .83) % 2.9, vel=1.15))])
            if i % 9 == 4 and "alza" not in d and "corre_" not in d: d["alza"] = [[t0 + .5 * n + h, v, c] for n in range(int((t1 - t0) / .5) + 1) for h, v, c in ((0, 0, "i"), (.22, .62, "o"), (.44, 0, "i"))]
            p = d.pop("pos"); a.plano(t0, t1, p, d.pop("giro"), **d)
def fija(T, t, p, m, f): T.cam(t, p, m, f, p, m, f)
def mueve(T, t0, K):
    """cámara por claves: K = [(t, (pos), (mira), fov, curva)]; curva l s i o → se parte en tramitos (la cámara solo sabe ir pareja)"""
    f = {"l": lambda u: u, "s": lambda u: u * u * (3 - 2 * u), "i": lambda u: u ** 3, "o": lambda u: 1 - (1 - u) ** 3}
    a = K[0]; T.cam(t0, a[1], a[2], a[3], a[1], a[2], a[3]) if a[0] > t0 + 1e-6 else None
    for a, b in zip(K, K[1:]):
        n = max(1, round((b[0] - a[0]) / .1)) if (b[4] if len(b) > 4 else "s") != "l" else 1; g = f[b[4] if len(b) > 4 else "s"]; m = lambda A_, B_, u: tuple(p + (r - p) * u for p, r in zip(A_, B_))
        for j in range(n): u, v = g(j / n), g((j + 1) / n); T.cam(a[0] + (b[0] - a[0]) * j / n, m(a[1], b[1], u), m(a[2], b[2], u), a[3] + (b[3] - a[3]) * u, m(a[1], b[1], v), m(a[2], b[2], v), a[3] + (b[3] - a[3]) * v)
def garrote(x):
    "31-dic: segunda cachiporra «firme» (lleva 1): apunta a donde diga f1=[[t, 0, 0, grados]] sin girar con la mano; 0 = derecho al frente. Para que los golpes sí peguen"
    x.lleva.append(dict(gltf=OC + "cachiporra.glb", hueso="HandR", esc=1.0, en=[0, -.02, 0], base=False)); x.bf[len(x.lleva) - 1] = (0, 0, 62); return x
def poc(t0, h, F, H, a=14, l=0., b=-14, x=180, reb=.26):
    "golpe: el puño termina a F yardas al frente y H de alto con el cuerpo doblado a grados; b = hacia dónde queda la cachiporra"
    r = math.radians(a); f = lambda F, H: (F * math.cos(r) - H * math.sin(r), F * math.sin(r) + H * math.cos(r)); A, B_ = f(F, H), f(F - .06, H + reb)
    return dict(l0=False, l1=True, mR=[[t0, -.05, 2.35, .35, 1], [h, *A, l, 1, "i"], [h + .08, *B_, l, 1, "o"]], vuelco=[[t0, 0, 8], [h, 0, -a, "i"], [h + .1, 0, -a]], f1=[[t0, 0, 0, 118], [h, x, 0, b + a, "i"], [h + .08, x, 0, b + a + 115 * reb, "o"]])
def cosa(T, n, K, ve, esc=1, rot=((0, 0, 0, 0),), u=OS, **k): T.capa("cosa", gltf=u + n + ".glb", esc=esc, pos=[list(x) for x in K], rot=[list(x) for x in rot], ve=[list(v) for v in (ve if isinstance(ve[0], (list, tuple)) else [ve])], **k)
def terrones(T, t, x, z, n=9, v=2.6, r=1.0, hasta=None, s=0):
    "pedazos de tierra que saltan y caen"
    import random; R = random.Random(int(t * 100) + s); y = T.a(x, z)
    for i in range(n):
        a = i / n * 6.283 + R.random(); d = r * (.6 + .8 * R.random()); h = .5 + v * .35 * R.random(); D = .42 + .2 * R.random(); X, Z = x + d * math.cos(a), z + d * math.sin(a); g = R.uniform(-400, 400)
        cosa(T, "terron", [[t, x, y, z], [t + D * .45, x + (X - x) * .5, y + h, z + (Z - z) * .5, "o"], [t + D, X, T.a(X, Z) + .03, Z, "i"]], (t, hasta or t + D + .5), .5 + .7 * R.random(), [[t, 0, 0, 0], [t + D, g, 0, g, "l"]])
TIERRA = "#c98a5c"
def remata(f, t1):
    "31-dic: el visor cree que el último plano dura 5 s y la cámara se quedaba corta; se le pone un tope al final (escenas 8 en adelante; las de antes ya se revisaron así)"
    d = json.load(open(f, encoding="utf-8")); L = next(c for c in d["capas"] if c["tipo"] == "planos")["lista"]; L.append(dict(de=round(t1, 5), libre={**L[-1]["libre"], **L[-1].get("hasta", {})})); json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False)
def cierra(T, x, C, ap=4):
    al = int(sys.argv[1]) if len(sys.argv) > 1 else 1080; su = sys.argv[2] if len(sys.argv) > 2 else ("_p" if al < 1080 else ""); ap = ap if isinstance(ap, (list, tuple)) else [ap] * len(C)
    for d in T.pv: d.setdefault("color", TIERRA)
    if x[:2] in ("e8", "e9") or x[:3] in ("e10", "e11", "e12"):          # 1-ene: la nube no se cuela al plano siguiente (salvo sigue=True: misma cámara)
        for d in T.pv: f_ = [u for u in C if u > d["t"] + .02]; d.pop("sigue", None) or (f_ and d.setdefault("hasta", c(f_[0])))
    T.act = {k: v for k, v in T.act.items() if "giro" in v.ch}          # los que no salen en esta toma
    T.arma(); T.L = dict(T.L, rev=dict(ap=corta(*zip(C, ap)), bloom=.6, umbral=.74, con=1.14, exp=T.L["exp"])); os.makedirs(f"{O}/toma", exist_ok=True); T.cierra(f"{O}/toma/{x}{su}.json", alto=al); remata(f"{O}/toma/{x}{su}.json", T.t1) if x[:2] in ("e8", "e9") or x[:3] in ("e10", "e11", "e12") else None; print("toma", x, su, round(T.t0, 2), round(T.t1, 2))
