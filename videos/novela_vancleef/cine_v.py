# -*- coding: utf-8 -*-
"""Dirección de la parte 1 de «La niña del barco» (copiado de novela_ermitano/cine.py): d = Dir("obra", "obra", eje) → d.gente(...), d.v(cuando, tipo, a, b, ...), d.cam(...), d.fin().
cuando = segundos del VIDEO, "c3" (empieza la línea), ("c3", +1.2) o ("fin", "c3", +.3). TODO sale de tiempos.json y voz.json: si cambian, se vuelve a correr la escena y ya."""
import json, math, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "../../nucleo/atlas3d")]
import comun1; from comun1 import U, VELA, LUNA; from novela import WX, corte; from libreto import E
V = json.load(open(A + "/voz.json", encoding="utf8")); TT = json.load(open(A + "/tiempos.json", encoding="utf8")); T, S = TT["voz"], TT["esc"]
ALTO, MU = int(os.environ.get("ALTO", 1080)), int(os.environ.get("MU", 16)); SAL = os.environ.get("SAL", "toma"); PIEZA = U + "set/%s.glb"
OC = "Main-hand|Off-hand|Shield|Shoulder"; H_, M_ = .85, .62      # cuánto abre la quijada
P = dict(hope=dict(m="hope", altoYd=1.88, habla=M_), hope_b=dict(m="hope_b", altoYd=1.88, habla=M_), marda=dict(m="marda", altoYd=1.95, habla=M_, oculta=OC + "|Head_Item"), mayor=dict(m="marda_mayor", altoYd=1.95, habla=M_, oculta=OC + "|Head_Item"), nina=dict(m="nina", altoYd=1.28, contacto=.8, habla=.7, cuello=dict(abajo=30, lado=40)),
         edwin=dict(m="edwin", altoYd=2.05, habla=H_, oculta="Main-hand|Off-hand|Head_Item", cara="seria", aj="exp/npc/v_edwin.adj.json"), mam=dict(m="mamporro", altoYd=2.9, habla=.8), verde=dict(m="verdetez", altoYd=1.3, habla=.8, oculta="Main-hand|Off-hand"), nuevo=dict(m="nuevo", altoYd=1.98, habla=H_), tomas=dict(m="tomas", altoYd=2.02, habla=H_),
         gryan=dict(m="gryan", altoYd=2.08, habla=H_, oculta="Main-hand|Off-hand"), sombra=dict(m="sombra", altoYd=1.99, habla=H_), olmo=dict(m="olmo", altoYd=2.05, habla=H_, oculta="Main-hand|Off-hand"), ines=dict(m="ines", altoYd=1.92, habla=M_), fen=dict(m="fendrel", altoYd=2.0, habla=H_), salma=dict(m="salma", altoYd=1.86, habla=M_), saldean=dict(m="saldean", altoYd=1.98, habla=H_), ceniza=dict(m="nina_ceniza", altoYd=1.28, contacto=.8, habla=.7, cuello=dict(abajo=30, lado=40)), oso=dict(m="oso", altoYd=1.5, parpadeo=False), ga=dict(m="grifo_a", altoYd=3.3, parpadeo=False), gb=dict(m="grifo_b", altoYd=3.3, parpadeo=False), cocinitas=dict(m="cocinitas", altoYd=1.45, parpadeo=False),
         **{f"d{k}": dict(m=f"defias_{k}", altoYd=1.9 if k in "cg" else 2.0, oculta="Main-hand|Off-hand|Shield") for k in "abcdefg"}, **{f"p{k}": dict(m=f"pobre_{k}", altoYd=1.88 if k in "cf" else 1.97) for k in "abcdefg"},
         tomas_viejo=dict(m="tomas_viejo", altoYd=2.0, habla=H_), hope_p=dict(m="hope_b_p", altoYd=1.88, habla=M_), **{f"p{k}_p": dict(m=f"pobre_{k}_p", altoYd=1.88 if k in "cf" else 1.97) for k in "abcdefg"})   # _p = con el pañuelo Defias (prenda Head_Item)
PUNO = lambda mano="R", punto=(0, 0, 0), eje=(1, 0, 0), cara=(0, -1, 0): dict(modo="puno", mano=mano, punto=list(punto), eje=list(eje), cara=list(cara))
def lleva(glb, mano="R", de=None, a=None, esc=1., ag=None, **k): return dict(gltf=PIEZA % glb, esc=esc, agarra=ag or PUNO(mano), **({"de": t(de)} if de is not None else {}), **({"a": t(a)} if a is not None else {}), **k)
def t(c):
    if isinstance(c, (int, float)): return c
    if isinstance(c, str): return T[c] - .15
    return T[c[1]] + V[c[1]]["dur"] + (c[2] if len(c) > 2 else 0) if c[0] == "fin" else T[c[0]] + c[1]
fin = lambda l, o=0: T[l] + V[l]["dur"] + o
def aligera(f):
    """cada cuerpo pasa a su versión sin las animaciones que no se usan (memoria del navegador)"""
    import re, ligero; q = open(f, encoding="utf8").read(); usa = set(re.findall(r'"([A-Z][A-Za-z0-9]{2,})"', q)); q = re.sub(r"/npc/([a-z_0-9]+)\.glb", lambda m: f"/npc/{ligero.asegura(m[1], usa)}.glb", q); open(f, "w", encoding="utf8", newline="").write(q)
# ARRANQUE SUAVE (30-dic, Ajolote: en `sopa` Marda brincaba 13 px en un cuadro al echar a andar): toda caminata que sale de estar parado, a la vista y a media toma, entra en .3 s.
# Quedan fuera las que siguen a otra caminata (harían pausa), las que empiezan en un corte, las caídas y las escenas ya aprobadas en video. En `sopa` solo la que se veía (lo demás del video está aprobado; lo de Hope en 5.77 era un respingo del giro, ya corregido en capas_vancleef.js).
SIN_ARRANQUE = {"cien", "cocina", "cena", "tomas"}; SOLO_ARRANQUE = {"sopa": {("marda", 24.70)}}
def arranques(s):
    if s.n in SIN_ARRANQUE: return
    C = [c[0] for c in s.cu]; o = []
    for c in s.e.capas:
        if c.get("tipo") != "actor": continue
        for i, q in enumerate(c.get("tramos") or []):
            k = q.get("camina"); a = c["tramos"][i - 1] if i else None
            if not k or a is None or q.get("arranca") or q.get("oculto") or a.get("oculto") or q.get("cae") or str(q.get("andar", "")).startswith("WADead"): continue
            z = k[0][0]
            if a.get("camina") and a["camina"][-1][0] > z - .1 and q["de"] > z - .1 or any(-.04 <= x - z < .25 for x in C) or not s.a < z < s.b: continue
            if s.n in SOLO_ARRANQUE and not any(c["id"] == w and abs(z - s.a - x) < .06 for w, x in SOLO_ARRANQUE[s.n]): continue
            q["arranca"] = .3; o.append(f"{c['id']} {z - s.a:.2f}" + (" ¡suelo!" if q.get("suelo") else "") + (f" (dura {k[-1][0] - z:.1f})" if k[-1][0] - z < .7 else ""))
    print(f"  {s.n}: arranque suave en {len(o)}: " + ", ".join(o))
class Dir:
    def __init__(s, n, lugar, eje, yg=0.):
        s.n = n; s.a, s.b = S[n]; s.e = comun1.escena(lugar, s.a, s.b, yg); s.yg = yg; s.eje = eje; s.L = [(l[0], l[1], l[2]) for l in E[n]["lineas"]]; s.ad = []; s.cu = []
    def gente(s, q, tramos, ve=(), acc=(), a_quien=None, quieto=(), papel=None, oye=None, id=None, **k):
        """a_quien: {línea: a quién la dice} (o un id fijo); quieto: líneas sin gesto automático (o True); papel: modelo del cuerpo si no es el suyo"""
        c = dict(oculta=OC, **{z: y for z, y in P[papel or q].items() if z != "oculta"}); c["oculta"] = P[papel or q].get("oculta", OC); m = c.pop("m"); aj = c.pop("aj", f"npc/{m}.adj.json"); m = f"{U}npc/{m}.glb"; c.update({"adjuntos": json.load(open(f"{A}/{aj}"))} if os.path.exists(f"{A}/{aj}") else {}); c.update(k); mias = [l for l in s.L if l[1] == q]; dest = lambda l: (a_quien or {}).get(l, (a_quien or {}).get("*", next(iter(x for x in s.eje if x != q), None))) if not isinstance(a_quien, str) else a_quien
        auto = [(s.a - 1, dest(None))]
        for l, w, x in s.L:
            if w == q: auto.append((T[l] - .45, dest(l)))
            elif w in s.eje or w == oye: auto.append((T[l] - .2, w))
        man = sorted((t(x), y) for x, y in ve); auto = [(x, y) for x, y in auto if y and not any(-.5 < x - z < .45 for z, _ in man)]; L = sorted(man + auto, key=lambda z: z[0]); M = []
        for x in L:
            if not M or M[-1][1] != x[1]: M.append(x)
        man = [(t(x[0]), *x[1:]) for x in acc]; G = []; n = 0; lee = [(max(q["de"], s.a - 1) if "de" in q else s.a - 1, min(q.get("a", s.b + 1), s.b + 1)) for q in k.get("lleva", ()) if "entre" in q]   # quien lee una hoja la sostiene de verdad
        postura = lambda x: next((p[3].get("reposo", "") if len(p) > 3 else "" for p in reversed(tramos) if (t(p[0]) if p[0] else 0) <= x or p is tramos[0]), "")   # los gestos de hablar son de pie: a un hincado o sentado lo paran de golpe
        man += [(x + .05, "EmoteReadLoop", 1, y - x) for x, y in lee if not any(z[1] == "EmoteReadLoop" and abs(z[0] - x) < 1.2 for z in man) and not postura(x + .1).startswith(("Sit", "Kneel"))]
        for l, w, x in mias:
            if postura(T[l] + .1).startswith(("Kneel", "Sit", "Sleep", "Death")): continue
            if quieto is True or l in quieto or any(x0 - .3 < T[l] < y0 for x0, y0 in lee) or any(-.6 < z[0] - T[l] < .5 for z in man) or V[l]["dur"] < .55: continue
            g = ("EmoteTalkQuestion", .8) if "?" in x and n % 2 else (("EmoteTalkSubdued", .75), ("EmoteTalk", .82), ("EmoteTalkSubdued", .85))[n % 3]; G.append((T[l] + .02, *g)); n += 1
            if V[l]["dur"] > 5: G.append((T[l] + 3.4, "EmoteTalkSubdued", .78))
        s.e.actor(id or q, m, [(t(x[0]) if x[0] else 0, [(t(p[0]), *p[1:]) for p in x[1]] if isinstance(x[1], list) else x[1], *x[2:]) for x in tramos], voz=[(T[l], V[l]) for l, _, _ in mias], ve=[[x, (*y, .85) if isinstance(y, (tuple, list)) and len(y) == 2 else y] for x, y in M] or None, acciones=[list(z) for z in sorted(man + G)], **c)
    def v(yo, c, tipo, a, b=None, **k):
        """tipos: pp cara · pm medio · pg los dos de cuerpo entero · dos perfil de dos · ho sobre el hombro de b · ma parte del cuerpo (hueso=) · hoja lo que a tiene entre las manos"""
        z = t(c); g = k.pop("s", yo.eje.get(a, 1)); emp = k.pop("emp", None)
        if tipo == "ho": q = dict(hombro=g, atras=1.0, sep=.55, fov=31, hasta=dict(atras=.85)); q.update(k)
        elif tipo == "hoja": q = dict(papel=k.pop("cual", 1), en=z + .9, hasta=dict(aire=1.1)); q.update(k)
        else:
            q = dict(pp=dict(ang=22, lejos=1.42, h=.87, fov=33), pm=dict(ang=27, lejos=2.25, h=.8, fov=36), pg=dict(ang=62, medio=.5, lejos=5.2, h=.6, alto=.35, fov=42), dos=dict(ang=80, medio=.5, lejos=3.7, h=.8, alto=.1, fov=38), ma=dict(ang=35, lejos=1.0, alto=.18, fov=36, sigue=True))[tipo]; q.update(k); q["ang"] *= g if tipo != "ma" or "s" in k else g
            if "hasta" not in q: q["hasta"] = dict(lejos=round(q["lejos"] * (emp or (.88 if tipo == "pp" else .92)), 2))
        yo.e.plano(z, a, b, **q); yo.cu.append((z, tipo, a))
    def lib(s, c, x, z, y, dist, incl, giro, fov=40, hasta=None, **k): s.e.libre(t(c), x, z, y, dist, incl, giro, fov, hasta=hasta, **k); s.cu.append((t(c), "lib", ""))
    def pon(s, glb, x, z, y, giro=0, esc=1, de=None, a=None, incl=0, **k):
        """objeto con ventana de tiempo"""
        u, v = s.e.uv(x, z); g, i = math.radians(giro) / 2, math.radians(incl) / 2; glb = glb if glb.startswith("/") else (PIEZA % glb if "/" not in glb else WX + glb + ".glb")
        s.ad.append(dict(gltf=glb, u=u, v=v, yg=y, q=[math.cos(g) * math.sin(i), math.sin(g) * math.cos(i), -math.sin(g) * math.sin(i), math.cos(g) * math.cos(i)], esc=esc, **({"de": corte(t(de))} if de is not None else {}), **({"a": corte(t(a))} if a is not None else {}), **k))
    def carta(s, c, glb, x, z, y, giro, de, a=None, esc=1, **k):
        """hoja sobre el regazo de quien está sentado (giro = hacia su cara) y, en c, el plano por encima de su hombro"""
        s.pon(glb, x, z, y, giro, esc, de=de, a=a, incl=40); s.lib(c, x, z, y, .66, 52, giro, 46, hasta=dict(dist=.57), **k)
    def capa(s, tipo, x=None, z=None, **k): s.e.capas.append(dict(tipo=tipo, **({"u": s.e.uv(x, z)[0], "v": s.e.uv(x, z)[1]} if x is not None else {}), **k))
    def cam(s, c, *a, **k): z = t(c); comun1.cam(s.e, z, *a, **k); s.cu.append((z, "cam", ""))
    def fin(s, luz=None, **k):
        if s.ad: s.e.capas.append(dict(tipo="adornos", lista=s.ad))
        s.cu.sort(key=lambda c: c[0]); s.e.lista.sort(key=lambda p: p["de"]); assert len(s.cu) == len(s.e.lista); i = 1
        while i < len(s.cu):      # si una voz nueva deja un plano de menos de medio segundo, se quita y el anterior sigue
            z = (s.cu[i + 1][0] if i + 1 < len(s.cu) else s.b) - s.cu[i][0]
            if z < .5: print(f"  {s.n}: quitado el plano {s.cu[i][1]} {s.cu[i][2]} de {z:.1f} s en +{s.cu[i][0] - s.a:.1f}"); s.cu.pop(i); s.e.lista.pop(i)
            else: i += 1
        C = [max(s.a, c[0]) for c in s.cu] + [s.b]
        for q in [q for c in s.e.capas for q in c.get("lleva") or []] + [q for q in s.ad if not q.pop("suelto", 0)]:      # lo que aparece o se va a menos de .5 s de un corte, lo hace EN el corte
            if q.pop("exacto", 0): continue
            for w in ("de", "a"):
                z = min(C[:-1], key=lambda x: abs(x - q.get(w, -1e9)))
                if w in q and abs(z - q[w]) < .5: q[w] = corte(z)
        for i, (c, d) in enumerate(zip(C, C[1:])):
            if d - c < .7 or d - c > 4.2: print(f"  {s.n}: plano {i} ({s.cu[i][1]} {s.cu[i][2]}) dura {d - c:.1f} s en +{c - s.a:.1f}")
        arranques(s); s.e.lista.sort(key=lambda p: p["de"]); s.e.L = dict(s.e.L, **k); s.e.L["luz"] = luz or s.e.L["luz"]; os.makedirs(f"{A}/{SAL}", exist_ok=True); comun1.cierra(s.e, f"{A}/{SAL}/{s.n}.json", ALTO, MU); aligera(f"{A}/{SAL}/{s.n}.json"); s.n in SIN_ARRANQUE or os.system(f'python "{A}/luz_corte.py" "{A}/{SAL}/{s.n}.json"'); print(f"{s.n}: {len(s.cu)} planos en {s.b - s.a:.0f} s, media {(s.b - s.a) / len(s.cu):.1f} s")
