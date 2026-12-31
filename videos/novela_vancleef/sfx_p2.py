# -*- coding: utf-8 -*-
"""Sonidos de las 8 escenas de la segunda mitad. Mismo motor que sfx_p1.py (pasos, golpes y cosas salen de la toma); aquí va lo propio.
python sfx_p2.py [escenas] → toma/render/<escena>_sfx.json. Sonidos nuevos del juego: audio/juego/ (exp/sonidos.py). `canon` relee sonidos_canon.py: si Gavilán mueve un golpe, basta volver a correr esto."""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt
import sfx_p1 as S
A = S.A; N = A + "/audio/juego/%s.ogg"; S.DE = lambda n: next((f % n for f in (N, S.J, S.W, S.B) if os.path.exists(f % n)), None)
S.PISO.update(camino="tierra", tomas="tierra", sopa2="tierra"); S.PESO.update(oso=(.7, 1.3), salma=(1.05, .8), saldean=(.95, 1.))
S.AMB.update(cena=[("amb_minas", .13), ("oleaje", .05), ("amb_fuego", .06)], canon=[("amb_minas", .15), ("oleaje", .15), ("amb_fuego", .08)], ropero=[("amb_minas", .12), ("oleaje", .05)], papi=[("amb_minas", .13), ("oleaje", .07)],
             camino=[("amb_paramos_n", .24)], cocina=[("amb_fuego", .17), ("amb_paramos_n", .05)], tomas=[("lluvia", .26), ("amb_fuego", .07)], sopa2=[("amb_ocaso2", .24), ("amb_fuego", .13)])
ANI0 = dict(S.ANI); GOLPES = ("Attack1H", "AttackOff", "Attack1HPierce", "Parry1H", "AttackRifle", "SpellCastDirected", "SpellCastOmni")
METAL = ["esp_metal", "metal_b", "escudo1", "escudo2"]
def fuerza(q): return float(q.split("fuerza")[1].strip(" )").split()[0]) if "fuerza" in q else .6
def golpes_canon():
    subprocess.run([sys.executable, "-X", "utf8", A + "/sonidos_canon.py"], check=True, stdout=subprocess.DEVNULL); L = []; r = 0
    for x in json.load(open(A + "/sonidos_canon.json", encoding="utf8")):
        t, q = x["t"], x["que"]; f = fuerza(q)
        if q.startswith("escudazo"): L += [(t, "escudazo", .5, 1), (t + .06, "escudo3", .4, .9)]
        elif q.startswith("fogonazo"): L += [(t, "fuego", .5, 1.4)]
        elif q.startswith("CAÑONAZO"): L += [(t, "canonazo", 1., .8), (t, "explosion", .9, .6), (t + .05, "temblor", .7, 1), (t + .3, "canon_polvo", .5, .8), (t + .85, "mazo_escudo", .8, .55), (t + 1.25, "metal_a", .55, .6), (t + 1.5, "mazo_escudo", .6, .7), (t + .5, "madera2", .5, .6)]
        elif q.startswith("choque mam"): L += [(t, "mazo_escudo", .95, .8), (t + .03, "madera2", .6, .55), (t + .05, "temblor", .4, 1.2)]
        elif q.startswith("choque") and "–mam" in q: L += [(t, "mazo_carne", .5, 1), (t + .15, "tauren_her%d" % (r % 2 + 1), .5, .9)]; r += 1
        elif q.startswith("choque oso"): L += [(t, "carne_herida", .5, .9)]
        elif q.startswith("choque"): L += [(t, METAL[r % 4], .4 + .3 * f, .94 + .05 * (r % 3))]; r += 1
        elif q.startswith("zarpazo"): L += [(t, "oso_ataque_a", .55, 1)]
        elif q.startswith("mordida"): L += [(t, "oso_ataque_b", .55, 1)]
        elif q.startswith("rugido del oso"): L += [(t, "oso_aggro_a", .7, .92)]
        elif q.startswith("rugido de Mam"): L += [(t, "tauren_crit", .85, .85)]
        elif q.startswith("Fendrel"): L += [(t, "hielo_nova", .7, 1)] + [(t + .15 + .06 * i, "hielo_brota", .42, .85 + .06 * i) for i in range(5)]
        elif q.startswith("polvo"): L += [(t, "madera2", .9, .5), (t, "temblor", .6, 1), (t + .1, "madera4", .6, .65), (t + .25, "madera1", .45, .7)]
        elif q.startswith("patada"): L += [(t + .12, "mazo_carne", .55, 1.1), (t + .5, "cuero1", .4, .8)]
        elif "baja el mazo" in q: L += [(t, "tauren_at1", .7, .9)]
        elif q.startswith("Inés"): L += [(t, "cura", .5, 1)]
        elif q.startswith("disparo"): L += [(t, "fusil%d" % (r % 3 + 1), .7, 1)]; r += 1
        elif q.startswith("bola de hielo"): L += [(t, "hielo_brota", .4, 1.1), (t + .28, "hielo_golpe", .6, 1)]
        elif "toca la cubierta" in q: L += [(t, "madera2", min(1, .5 + .3 * f), .45), (t, "cuero1", .6, .5), (t + .04, "temblor", .28 * f, .9)]
        elif q.startswith("cae"): pass      # el golpe del cuerpo ya lo pone la animación Death
        else: raise SystemExit("sin sonido para: " + q)
    return L
def mano(n, T, F, a):
    d = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); de = lambda t: [c for c in d["capas"] if c["tipo"] == t]; t = lambda l, m=0.: T[l] + m - a; f = lambda l, m=0.: F(l) + m - a; L = []
    if n == "canon":
        k = next(c for c in de("movil") if "campana" in c["gltf"])["claves"]; mazo = next(c for c in de("movil") if "mazo.glb" in c["gltf"])["golpe"][0][0] - a
        cae = next(x[0] for c in de("actor") if c["id"] == "mam" for x in c["acciones"] if x[1] == "KneelStart") - a + .1      # Mamporro se desploma
        L = golpes_canon() + [(x[0] - a, "campana", .5 if x[0] - a < 7.9 else .3, 1.5) for x in k if abs(x[5]) > 10] + [(.75, "fuego", .3, 1.6), (1.9, "fuego", .22, 1.8), (9.9, "grito_h1", .4, 1), (20.3, "grito_h2", .32, 1), (24.35, "tauren_at2", .4, .8), (cae, "tauren_muere", .75, .85), (mazo, "mazo_escudo", .5, .6), (mazo, "madera1", .5, .6)]
        g = sorted(x[0] + .28 / x[2] - a for c in de("actor") if c["id"] in ("b0", "b1", "b2") for x in c.get("acciones", []) if x[1] == "Attack1H")      # garrotazos contra el muro de hielo
        L += [y for i, x in enumerate(g) for y in ((x, "madera4", .5, .8 + .08 * i), (x + .01, "hielo_brota", .4, 1.35 + .1 * i))]
    if n == "cena":
        r = [(33.3 + .11 * i, "moneda1", .05 + .011 * i, 1.5 + .1 * (i % 3)) for i in range(18)]; k = de("tiembla")[0]["cae"]["t"]
        L = r + [(33.25, "temblor", .4, .8), (k[1] - a, "moneda2", .3, 1.3), (k[3] - a, "moneda2", .4, 1.1), (k[4] - a, "moneda1", .22, 1.3), (k[5] - a, "moneda1", .16, 1.4), (26.9, "madera3", .14, 1.6), (27.6, "madera4", .3, 1.5), (t("j2", -.8), "moneda1", .2, 1), (f("j4b", .3), "moneda1", .22, 1.1), (f("j4b", .9), "moneda2", .16, 1.2)]
    if n == "ropero":
        p = {c["id"]: c for c in de("puertas")}; roto = p["mamp_i"]["a"] - a; cierra = next(x[0] for x in p["ropero"]["hojas"][0]["op"][1:]) - a; dd = sorted({round(x["t0"] - a, 1) for c in de("dados") for x in c["lista"]}); dd = [x for i, x in enumerate(dd) if not i or x - dd[i - 1] > .5]; ch = sorted((c for c in de("chispazo") if not c.get("sinChispas")), key=lambda c: c["t"]); ch = [c for i, c in enumerate(ch) if not i or c["t"] - ch[i - 1]["t"] > .1]      # un destello que sube en dos capas suena una vez (30-dic)
        L = [(.3, "tela1", .25, 1), (2.0, "tela2", .2, 1), (cierra, "puerta", .35, 1.1), (cierra + .7, "madera2", .4, 1.1), (roto - .02, "madera1", .9, .6), (roto, "mazo_madera", .9, .7), (roto + .13, "madera4", .8, .7), (roto + .3, "madera2", .6, .8), (roto + .05, "explosion", .5, .7), (15.2, "desenvaina", .5, 1)]
        L += [(c["t"] - a, METAL[i % 4], .65, .95 + .04 * (i % 3)) for i, c in enumerate(ch)] + [(c["t"] - a, "fusil%d" % (i % 3 + 1), .75, 1) for i, c in enumerate(de("tiro"))] + [(c["t"] - a + c["vuelo"], "hielo_golpe", .6, 1) for c in de("conjuro")]
        g = next(c["t"] for c in de("chispazo") if c.get("sinChispas") and c["t"] - a > 20) - a      # el cuerpo contra el ropero
        L += [(g, "madera2", 1., .5), (g, "cuero1", .8, .6), (g + .08, "mazo_madera", .6, .6), (g, "temblor", 1., .9), (g, "explosion", .8, .5), (g + 2.35, "cuero3", .4, .6), (g + 2.75, "tela1", .4, .7), (g + 3.1, "madera2", .4, .5)]
        L += [(x, "moneda%d" % (i % 2 + 1), .32, 1 + .08 * (i % 3)) for i, x in enumerate((38.4, 38.9, 42.6, 43.1, 46.35, 46.8, 47.25, 50.4))] + [(53.1, "tela2", .4, .8)] + [(x + q, "madera4", v * (1.5 if i == len(dd) - 1 else 1), 2.3) for i, x in enumerate(dd) for q, v in ((.12, .5), (.34, .45), (.55, .4), (.74, .32), (.9, .22))]
        L += [(g + 4.6 + .95 * i, "latido2", .22, 1) for i in range(5)]
    if n == "papi":
        o = [x for x in de("puertas") if x["id"] == "ropero"][0]["hojas"][0]["op"]; L = [(o[1][0] - a, "puerta", .4, .72), (o[1][0] - a + 1.7, "madera3", .22, .6), (t("m2", 3.2), "tela1", .3, .8)]
    if n == "camino":
        z = de("deshace")[0]; q = z["t"] - a; L = [(q - .55, "cuero3", .25, 1.4), (q, "gema", .3, 1.3), (q + .1, "desvanece", .35, 1.1)] + [(x, "cuerda1", .10, 1.5) for x in (3.1, 5.2, 10.6, 25.4)]
    if n == "cocina":
        s = de("sirve")[0]["t"] - a; BEBE = "bebe1" if os.path.exists(N % "bebe1") else "agua_a"      # tragos = `BE` de actos_p2.py + .7 s de subida
        L = [(1.2, "tela1", .3, .9), (s + .1, "agua_a", .32, 1.1), (s + .6, "agua_b", .26, 1.2)] + [(x, BEBE, .3, 1.05) for x in (s + 4.38, t("o7", .8), t("o10", 2.42))]
    if n == "tomas":
        s = de("sirve")[0]["t"] - a; L = [(s + .1, "agua_a", .32, 1.1), (s + .6, "agua_b", .28, 1), (.8, "agua_a", .12, .9), (6.0, "agua_a", .12, .9), (s + 1.86, "tela2", .3, 1), (s + 2.2, "tela1", .2, .9), (s + 3.15, "madera4", .16, 1.8)]
    if n == "sopa2":
        L = [(c["op"][0][0] - a, "fuego", .55 if c.get("sigue") == "antorcha4" else .42, 1.1) for c in de("fogata") if c.get("sigue")] + [(13.4, "madera1", .4, 1.2), (13.62, "madera4", .28, 1.4), (14.6, "tela2", .35, 1), (15.3, "tela1", .3, 1), (1.9, "agua_a", .25, 1)] + [(16.0 + .33 * i, "tela%d" % (i % 2 + 1), .2, .9 + .05 * i) for i in range(6)] + [(t("p16", -1.6 + .95 * i), "latido2", .18, 1) for i in range(5)]
    return L
def sorda(p, hz):
    """como se oye desde adentro del ropero"""
    q = p[:-4] + f"_s{hz}.wav"
    if not os.path.exists(q):
        x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "2", "-ar", str(S.SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2); S.graba(sosfilt(butter(2, hz, "low", fs=S.SR, output="sos"), x, axis=0) * 1.15, q)
    return q
def hace(n):
    S.ANI = {k: v for k, v in ANI0.items() if not (n in ("canon", "ropero") and k in GOLPES)}; S.mano = mano; S.hace(n)
    if n == "canon":      # los golpes por encima de la música; pasos y ambiente igual
        P = f"{A}/toma/render/canon_sfx.json"; L = json.load(open(P, encoding="utf8")); json.dump([[t, f, v if v < .3 or "/amb_" in f else round(min(1.2, v * 1.35), 3)] for t, f, v in L], open(P, "w", encoding="utf8"), ensure_ascii=False, indent=0)
    if n != "ropero": return
    P = f"{A}/toma/render/ropero_sfx.json"; L = json.load(open(P, encoding="utf8")); d = json.load(open(f"{A}/toma/ropero.json", encoding="utf8")); a = d["de"]
    op = next(c for c in d["capas"] if c["tipo"] == "puertas" and c["id"] == "ropero")["hojas"][0]["op"]; c0 = op[1][0] - a + .7; g = max(c["t"] for c in d["capas"] if c["tipo"] == "chispazo") - a; dentro = lambda t, f: abs(t - g) < .12 or "latido" in f
    json.dump([[t, f if t < c0 or "/amb_" in f or dentro(t, f) else sorda(f, 2400 if t < g + 4 else 4200), v] for t, f, v in L], open(P, "w", encoding="utf8"), ensure_ascii=False, indent=0)
if __name__ == "__main__": [hace(n) for n in sys.argv[1:] or "cena canon ropero papi camino cocina tomas sopa2".split()]
