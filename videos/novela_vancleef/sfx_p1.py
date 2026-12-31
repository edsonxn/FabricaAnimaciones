# -*- coding: utf-8 -*-
"""Sonidos de cada escena de la parte 1, sacados de su propia toma (pasos de las rutas, golpes de las animaciones, cosas que se toman o se dejan) + los de mano.
python sfx_p1.py [escenas] → toma/render/<escena>_sfx.json = [[segundo local, ruta, volumen], …] (local: 0 = primer cuadro de la escena, que cae en 1/30 exacto).
Todos los archivos van igualados a -16 dBFS en audio/sfx/, así `volumen` (0-1) significa lo mismo en todos. Ambientes: audio/sfx/amb_<escena>.wav, del largo exacto. Sonidos ORIGINALES de WoW (R16)."""
import json, math, os, subprocess, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); J = A + "/../novela_ermitano/audio/juego/%s.ogg"; W = A + "/../wow_oro_1_30/atlas/sfx/%s.ogg"; B = "C:/FabricaPesados/sfx_biblioteca/%s.mp3"; O = A + "/audio/sfx"; SR = 48000; os.makedirs(O, exist_ok=True); os.makedirs(A + "/toma/render", exist_ok=True); hechos = {}
DE = lambda n: next((f % n for f in (J, W, B) if os.path.exists(f % n)), None)
def lee(n):
    p = DE(n); assert p, "falta " + n
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def graba(x, dst): subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", dst], input=x.astype(np.float32).tobytes(), check=True); return os.path.abspath(dst).replace("\\", "/")
def iguala(x):
    k = min(int(.3 * SR), len(x)); q = np.concatenate([[0.], np.cumsum((x.astype(np.float64) ** 2).mean(1))]); e = ((q[k:] - q[:-k]) / k).max() if len(x) < 6 * SR else q[-1] / len(x); return x * min(10 ** (-16 / 20) / max(np.sqrt(e), 1e-6), .89 / max(np.abs(x).max(), 1e-6))
def son(n, tono=1., largo=None):
    """archivo igualado; tono > 1 = más agudo y corto"""
    k = f"{n}_{int(tono * 100)}" + (f"_{int(largo * 10)}" if largo else "")
    if k not in hechos:
        x = lee(n)
        if tono != 1: x = np.stack([np.interp(np.arange(0, len(x), tono), np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
        if largo: x = x[:int(largo * SR)]
        x = iguala(x); f = min(int(.25 * SR), len(x) // 3); x[-f:] *= np.linspace(1, 0, f)[:, None]; hechos[k] = graba(x, f"{O}/{k}.wav")
    return hechos[k]
def ambiente(n, dur, capas):
    s = np.zeros((int(dur * SR), 2))
    for a, v in capas:
        x = iguala(lee(a)); c = min(int(.5 * SR), len(x) // 4); r = np.linspace(0, 1, c)[:, None]; x[:c] = x[:c] * r + x[-c:] * (1 - r); x = x[:-c]; s += np.tile(x, (len(s) // len(x) + 1, 1))[:len(s)] * v      # vuelta sin salto
    e = int(.12 * SR); s[:e] *= np.linspace(0, 1, e)[:, None]; s[-e:] *= np.linspace(1, 0, e)[:, None]; return graba(s, f"{O}/amb_{n}.wav")
PISO = dict(sopa="tierra", escolta="tierra"); PESO = dict(mam=(.75, 1.7), nina=(1.45, .55), hope=(1.05, .8), edwin=(.92, 1.15)); JEFES = {"hope", "marda", "nina", "edwin", "mam", "verde", "nuevo", "tomas", "gryan", "sombra", "olmo", "ines", "fen", "cocinitas"}
AMB = dict(sopa=[("amb_dia", .30), ("amb_fuego", .16), ("wow_estofado_poniente__burbujas", .07)], asamblea=[("amb_tonoA", .14), ("oleaje", .12), ("amb_fuego", .17)], cien=[("amb_tonoA", .15), ("oleaje", .14)], obra=[("amb_tonoA", .13), ("oleaje", .17)], carta=[("amb_tonoA", .13), ("oleaje", .08), ("amb_fuego", .06)],
           despedida=[("amb_tonoA", .15), ("oleaje", .15)], encargo=[("amb_dia", .12), ("amb_fuego", .08)], escolta=[("amb_ocaso2", .26), ("amb_dia", .10)])
# animación → sonidos: (retraso, archivo, volumen, tono)
ANI = dict(Attack1H=[(.28, "esp_metal", .5, 1)], AttackOff=[(.28, "esp_metal", .45, 1.12)], Attack1HPierce=[(.28, "esp_carne1", .5, 1)], Parry1H=[(.12, "esp_metal", .4, .9)], CombatWound=[(.05, "carne_herida", .4, 1)], Death=[(.05, "carne_muere", .45, 1), (.95, "cuero1", .5, .7)], AttackBow=[(.45, "cuerda3", .3, 1.8)], AttackRifle=[(.12, "explosion", .5, 1.7)],
           SpellCastDirected=[(.25, "fuego", .4, 1)], SpellCastOmni=[(.25, "gema", .4, .8)], EmoteUseStanding=[(.15, "tela2", .2, 1)], UseStandingLoop=[(.1, "papel2", .3, 1)], EmoteBow=[(.1, "cuero3", .22, 1)], Cower=[(0, "tela1", .3, 1.1)], EmoteShout=[], EmoteWave=[(.1, "tela2", .18, 1.1)], AttackUnarmed=[(.3, "tela2", .25, 1.2)], Jump=[(.1, "murloc_aggro_a", .55, 1)])
# cosa que aparece en la mano o en la mesa → sonido
COSA = dict(carta=("papel1", .3), sobre=("papel2", .35), lista=("papel3", .3), hoja_mision=("papel3", .35), pan=("cuero3", .22), plato_sopa=("moneda1", .20), reloj_cuelga=("moneda2", .32), martillo=("cuero3", .25), arma_=("desenvaina", .4), arco=("cuero2", .25), plaguedgrainsack=("cuero1", .4), cobija_atada=("tela1", .4), deadminepowderkeg=("madera2", .42), pluma=("pluma3", .2), cajon=("madera3", .3), flecha=("madera1", .65))
def mano(n, T, F, a):
    """lo que no se deduce de la toma"""
    t = lambda l, m=0.: T[l] + m - a; f = lambda l, m=0.: F(l) + m - a; L = []
    if n == "sopa": L = [(x, "agua_a", .16, .9) for x in (.4, 1.6, f("a4", -.4), t("a6", .5), t("a7", .4), f("a7", .5), f("a8", .5))] + [(6.8, "pajaro1", .12, 1), (f("a9", .4), "agua_b", .28, 1)]
    if n == "asamblea": L = [(t("b3", .35), "madera2", .5, .8), (t("b8", -.35), "madera1", .5, .8), (f("b12", .1), "murloc_aggro_b", .5, 1), (f("b12", .6), "madera4", .3, 1.6), (f("b13", .15), "murloc_ataque_a", .4, 1)] + [(x, "papel1", .22, 1) for x in (t("b1", -.3), t("b12", -.3), t("b16", -.3))] + [(12.18, "madera3", .16, .7), (12.33, "madera4", .13, .8), (12.47, "madera2", .10, .75)]      # cuatro piratas se paran de sus cajas
    if n == "cien": L = [(1.15, "barril", .55, 1), (t("d7", -1.3), "barril", .4, .8), (t("d7", -1.08), "madera2", .22, .7), (2.5, "madera2", .5, .7), (f("d11", .5), "moneda1", .35, 1.2)] + [(1.3 + .16 * i, "madera%d" % (i % 4 + 1), .34 - .03 * i, .7) for i in range(8)] + [(t("d11", .1 + .7 * i), "latido2", .15, 1) for i in range(1)]
    if n == "obra": L = [(x, "madera%d" % (i % 4 + 1), .10 + .05 * (i % 3), 1.7 + .1 * (i % 2)) for i, x in enumerate(np.arange(.5, t("c13"), .93))] + [(t("c6", .2), "cuerda1", .15, 1), (f("c14", -.5), "metal_a", .5, 1), (46.24, "moneda2", .4, 1), (46.25, "madera2", .3, 1.1), (46.42, "moneda1", .16, 1.3)]      # el reloj cae en el cajón, que ya está abierto (30-dic)
    if n == "carta": L = [(t("f1", x), "pluma1", .16, 1) for x in ()] + [(.1, "pluma1", .22, 1), (1.6, "pluma2", .18, 1), (f("f9", .1), "madera1", .5, 1.1), (f("f9", .34), "madera1", .5, 1.1), (f("f8", 1.7), "madera3", .4, .8), (f("f8", 2.6), "madera2", .45, .75)]
    if n == "despedida": L = [(f("g3", .4), "tela2", .35, .9), (t("g6", -.4), "madera3", .18, .7)]
    if n == "encargo": L = [(t("h10", 1.7 + q), "madera4", v, 2.3) for q, v in ((.15, .25), (.4, .25), (.62, .22), (.8, .17), (.93, .12))] + [(f("h3", .1), "papel2", .2, 1), (f("h12", .2), "papel3", .35, 1), (f("h16", 2.0), "papel2", .4, 1)]
    if n == "escolta": L = [(3.0, "pajaro2", .10, 1), (f("i11", -.18), "cuerda3", .4, 2.2), (f("i11", -.1), "hacha_critico", .5, 1.2), (f("i13", 1.0), "buitre_aggro", .10, 1), (f("i11", .15 + 4.0), "cuero1", .6, .7), (f("i11", .15 + 5.38), "fuego", .5, 1.3), (f("i11", .15 + 5.7), "explosion", .55, 1.1), (f("i11", .15 + 5.75), "fuego", .5, .9)]
    return L
def hace(n):
    from cine_v import T, fin as F
    d = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); a, b = d["de"], d["a"]; m = next(c for c in d["capas"] if c["tipo"] == "mundo")["marco"]; an, al = m[1] - m[0], m[3] - m[2]; L = [(0, ambiente(n, b - a, AMB[n]), 1.)]; rng = np.random.default_rng(7); suelo = PISO.get(n, "madera"); np_ = 0
    pl = next(c for c in d["capas"] if c["tipo"] == "planos")["lista"]; foco = lambda t: next((p for p in reversed(pl) if p["de"] <= t), pl[0]).get("a")
    for c in d["capas"]:
        if c["tipo"] == "dados" and c["id"] == "barril": continue
        if c["tipo"] in ("adornos",):
            for x in c["lista"]:
                k = next((k for k in COSA if k in x["gltf"].rsplit("/", 1)[-1]), None)
                if k and a + .1 < x.get("de", -9) < b: L.append((x["de"] - a, son(COSA[k][0]), COSA[k][1]))
        if c["tipo"] != "actor": continue
        q = c["id"]; to, ve = PESO.get(q, (1., .9)); jefe = q in JEFES; oculto = [(x["de"], c["tramos"][i + 1]["de"] if i + 1 < len(c["tramos"]) else 1e9) for i, x in enumerate(c["tramos"]) if x.get("oculto")]; ve *= 1 if jefe else .4
        for i, x in enumerate(c["tramos"]):
            K = x.get("camina")
            if not K or x.get("oculto"): continue
            sig = c["tramos"][i + 1]["de"] if i + 1 < len(c["tramos"]) else 1e9; paso = x.get("zancada", 2.1) / 2; acum = paso * .5
            for (t0, u0, v0), (t1, u1, v1) in zip(K, K[1:]):
                l = math.hypot((u1 - u0) * an, (v1 - v0) * al)
                if l < .02 or t1 <= t0: continue
                s = paso - acum
                while s <= l:
                    t = t0 + (t1 - t0) * s / l
                    if max(a, x["de"]) <= t < min(b, sig): v = (.20 if x.get("andar") != "Run" else .27) * ve * (1.25 if foco(t) == q else (.42 if n == "escolta" else .75)); L.append((t - a, son(f"{suelo}{np_ % (3 if suelo == 'tierra' else 4) + 1}", round(to * (1 + .06 * (np_ % 3 - 1)), 2)), v * rng.uniform(.8, 1.1))); np_ += 1
                    s += paso
                acum = (acum + l) % paso
        tapa = lambda t: any(p <= t < r for p, r in oculto)
        for x in c.get("acciones", []):
            if x[1] == "WAHammerLoop":
                for k in range(int((x[3] if len(x) > 3 else 2) / .95)):
                    if jefe and a <= x[0] + .45 + .95 * k < b: L.append((x[0] + .45 + .95 * k - a, son("metal_b", 1.1), .42))
            for dt, s, v, tn in ANI.get(x[1], []):
                cur = x[6] if len(x) > 6 else None; des = x[4] if len(x) > 4 and x[4] else 0      # curva [segundo, segundo del clip] o arranque a media animación: el sonido sigue al clip (30-dic)
                if dt < (cur[0][1] if cur else des):
                    if x[1] != "Death": continue
                    dt = cur[0][1] if cur else des      # el quejido se oye aunque la caída arranque a medias
                t = x[0] + (next((p + (r - p) * (dt - q0) / (q1 - q0) for (p, q0), (r, q1) in zip(cur, cur[1:]) if q0 <= dt <= q1 and q1 > q0), cur[-1][0]) if cur else (dt - des) / x[2])
                if a <= t < b and not tapa(t) and not (x[1] == "Jump" and q != "cocinitas") and not (x[1] == "Attack1H" and q == "cocinitas"): L.append((t - a, son(s, tn), v * (1 if jefe or x[1] in ("AttackBow", "CombatWound", "Death", "Attack1H", "Parry1H") else .4)))
        for x in c.get("lleva", []):
            k = next((k for k in COSA if k in (x.get("gltf") or str(x.get("papel"))).rsplit("/", 1)[-1]), None)
            if k and a + .1 < x.get("de", -9) < b: L.append((x["de"] - a, son(COSA[k][0]), COSA[k][1]))
    L += [(t, son(s, tn), v) for t, s, v, tn in mano(n, T, F, a) if 0 <= t < b - a]; L.sort(); L = [x for i, x in enumerate(L) if not any(y[1] == x[1] and abs(y[0] - x[0]) < .05 for y in L[max(0, i - 6):i])]
    json.dump([[round(t, 3), s, round(float(v), 3)] for t, s, v in L], open(f"{A}/toma/render/{n}_sfx.json", "w", encoding="utf8"), ensure_ascii=False, indent=0); assert abs(a * 30 - round(a * 30)) < .02, f"{n} no empieza en 1/30: {a}"; print(f"{n}: {len(L)} sonidos ({np_} pasos) en {b - a:.1f} s, empieza en el cuadro {round(a * 30)}")
if __name__ == "__main__": [hace(n) for n in sys.argv[1:] or "sopa asamblea cien obra carta despedida encargo escolta".split()]
