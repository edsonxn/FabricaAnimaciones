# -*- coding: utf-8 -*-
"""Suelo fino y noche negra de los exteriores (Ajolote, 24-dic-2026).
  python suelo_aj.py arma [plaza camino cementerio choza]   → suelo_v/<set>_mascara.png + suelo_v/<set>_piedras.glb (sin GPU)
  python suelo_aj.py fino [plaza camino cementerio choza_noche] → set_f/<set>.glb: texturas ×4, postes con buena madera y costales fuera de los pies (GPU: en turno.py)
  python suelo_aj.py toma <escena>…                          → toma_aj/s_<escena>.json, a partir de toma3/ (o toma_final/), para probar
Para las tomas de verdad: from suelo_aj import aplica; aplica(d, "plaza")   (después de vestido.viste). No toca cámaras, tiempos, gestos ni la altura del piso."""
import json, math, os, sys, numpy as np
from PIL import Image, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, os.path.join(A, "../../nucleo/atlas3d")]; W = "/videos/novela_ermitano/suelo_v/"; L = "/videos/_kit_atlas3d/suelo_fino/losetas/"
LADO = dict(plaza=75, camino=75, cementerio=70, choza=60); BASE = dict(choza2="choza", choza_noche="choza")
c = np.clip
CAMINO = dict(plaza=lambda X, Z: c(c(1.25 - np.hypot(X, Z) / 13, 0, 1) + c(1.25 - np.abs(Z - 4 * np.sin(X * .06)) / 4, 0, 1) + c(1.2 - np.abs(X - 2.2) / 3.2, 0, 1) * (Z < 0) * (Z > -46), 0, 1),      # la calle, el ruedo del pozo y el paso a la alcaldía
              camino=lambda X, Z: c(c(1.35 - np.abs(X - 4 - 2.2 * np.sin(Z * .07)) / 2.1, 0, 1) + c(1.2 - np.hypot(X, Z) / 3.6, 0, 1), 0, 1),
              cementerio=lambda X, Z: c(1.2 - np.abs(X - 3.2 - 2.5 * np.sin(Z * .12)) / 1.6, 0, 1),
              choza=lambda X, Z: c(1.25 - np.abs(X + 1.5 - 3.2 * np.sin((Z - 7) * .09)) / 1.7, 0, 1) * (Z > 5))
T = lambda n, yd, t, b: dict(url=f"{L}{n}.webp", yd=yd, tinte=t, bulto=b)
CAPAS = dict(tierra=T("duskwooddirt", 3.1, [.40, .36, .33], .05), tierra2=T("duskwooddirt2", 3.7, [.62, .60, .58], .06), pasto=T("duskwoodgrassthorns", 2.6, [.46, .47, .40], .03), camino=T("duskwoodrockgravel", 2.6, [.30, .27, .24], .07))
EMPEDRADO = T("duskwoodcobblestone", 3.6, [.30, .29, .28], .06)
#              arriba, horizonte, abajo, nubes, color de nube, niebla, fondo: casi negro; la niebla queda un punto más clara que el cielo para que casas y árboles se recorten
NEGRO = dict(ocaso=("#020308", "#060912", "#04060c", .30, "#0b101c", "#080c15", "#030409"),
             noche=("#020308", "#060a13", "#04060b", .28, "#0b101b", "#0d1321", "#030408"),
             amanecer=("#040609", "#0b0e13", "#07090c", .35, "#10141a", "#12161d", "#050609"))
VELA = ("#020305", "#06080b", "#040506", .25, "#0a0c10", "#090b0f", "#030304")      # entre troncos la bruma del amanecer se veía gris junto a las demás noches
# abiertos donde la gente se perdía contra la noche: se alumbra a ELLOS (farol de frente y luna por detrás), nunca el fondo
LUZ = {("plaza", 38): dict(clave=dict(color="#ffb878", int=2.2, ang=40), contra=dict(color="#8fb0ff", int=3.2, ang=195, alto=2.2, lejos=6))}
# figuras sueltas del fondo que se perdían: luna por detrás solo a ellas (Nela, a la izquierda del abierto de la tumba)
FILO = dict(tumba=[dict(de=1226, a=1230.51, u=.563333, v=.448333, yg=3.4, desde=[-.6, 4.4, 3.4], int=5, abre=15)],
            cementerio=[dict(de=272, a=277.21, u=.5035, v=.501, yg=-.5, desde=[-2.6, 2.6, 3], color="#ffb878", int=4, abre=21)])      # el abierto: Nela agachada y el muerto se perdían en lo negro
def aplica(d, n, cielo=True, suelo=True):
    from vestido import LISTAS
    mu = next(q for q in d["capas"] if q["tipo"] == "mundo"); s = os.path.basename(mu["gltf"])[:-4]; b = BASE.get(s, s)
    if cielo:
        a, h, ab, k, nc, ni, fo = VELA if n == "vela" else NEGRO[LISTAS[n]]; d["fondo"] = fo
        for q in d["capas"]:
            if q["tipo"] == "ambiente": q["cielo"] = {**q.get("cielo", {}), **dict(arriba=a, horizonte=h, abajo=ab, nubes=k, nubeColor=nc)}
            if q["tipo"] == "planos":
                for p in q["lista"]:
                    if (n, round(p["de"])) in LUZ: p["luz"] = LUZ[n, round(p["de"])]
            if n == "vela" and q["tipo"] == "pro": q["niebla"]["densidad"] = .045      # amanece: los cantos de los troncos del fondo salían como tubos de luz
            if q["tipo"] == "pro" and "niebla" in q: q["niebla"].update(color=ni, colorNoche=ni, rayos=min(q["niebla"].get("rayos", .4), .07))      # el color de los rayos (ámbar) se suma a la bruma y pintaba una franja café en el horizonte
    if suelo and b in LADO:
        m = "/nucleo/atlas3d/capas_suelo.js"; r = LADO[b]; d["modulos"] = d["modulos"] + [m] * (m not in d["modulos"]); mu["anexos"] = mu.get("anexos", []) + [f"{W}{b}_piedras.glb"]; fino = f"/videos/novela_ermitano/set_f/{s}.glb"
        if os.path.exists(f"{A}/set_f/{s}.glb"): mu["gltf"] = fino
        d["capas"].insert(d["capas"].index(mu) + 1, dict(tipo="suelo_fino", malla="^suelo$", marco=[-r, r, -r, r], mascara=f"{W}{b}_mascara.png", capas={**CAPAS, **(dict(camino=EMPEDRADO) if b == "plaza" else {})}))
        if n in FILO: d["capas"].append(dict(tipo="filo", lista=FILO[n]))
    return d
# el paladín de `final` se para en (9.2, -3.4), encima del costal; Nela en `batalla` pisa el otro
MUEVE = dict(plaza=[("sack01", 9.4, -3.1, 10.5, -3.0), ("sack02", 2.6, -1.9, 3.1, -1.5)])
def fino(n):
    import texturas_finas as F
    e, s = f"{A}/set_v/{n}.glb", f"{A}/set_f/{n}.glb"; os.makedirs(f"{A}/set_f", exist_ok=True); t = s[:-4] + "_t.tmp"
    if n in ("plaza", "camino"): F.madera(e, t, "signpost02", "lamppost_7111404", MUEVE.get(n, ())); e = t
    F.glb(e, s, 256, None, "suelo|tierra|lejos|luces")
    if os.path.exists(t): os.remove(t)
    if n in ("choza_noche", "cementerio"): F.monticulo(s, s, "dirtmound")      # los montículos de tumba eran polígonos de 26 vértices
def arma(n):
    from arma_set import Set, WX
    from viste import Viste, piezas, altura
    import viste_sets as V
    os.makedirs(f"{A}/suelo_v", exist_ok=True); r = LADO[n]; N = 1024; v = np.linspace(-r, r, N); X, Z = np.meshgrid(v, v); alt = altura(f"{A}/set_v/{n}.glb"); R = CAMINO[n](X, Z); g = np.random.default_rng(5)
    # pie de las cosas: por dónde tocan el piso casas, bancas, tumbas y cercas (muestras de sus triángulos a menos de .5 yd del suelo)
    H = np.zeros((N, N)); q = 2 * r / N
    for P, _, _, I, m in piezas(f"{A}/set_v/{n}.glb", r"suelo|lejos|luces"):
        t = P[I.reshape(-1, 3)]; ar = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) / 2; k = np.minimum((ar / (q * q) * 3).astype(int) + 1, 4000); j = np.repeat(np.arange(len(t)), k); a, b = g.random(len(j)), g.random(len(j)); f = a + b > 1; a[f], b[f] = 1 - a[f], 1 - b[f]
        p = t[j, 0] + (t[j, 1] - t[j, 0]) * a[:, None] + (t[j, 2] - t[j, 0]) * b[:, None]; y = p[:, 1] - alt(p[:, 0], p[:, 2]); p = p[(y > -.4) & (y < .5) & (np.abs(p[:, 0]) < r) & (np.abs(p[:, 2]) < r)]; H[((p[:, 2] + r) / q).astype(int).clip(0, N - 1), ((p[:, 0] + r) / q).astype(int).clip(0, N - 1)] = 1
    bl = lambda M, yd: np.asarray(Image.fromarray((M * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(yd / q)), float) / 255; pie = c(bl(H, .22) * 1.7, 0, 1); orilla = c(bl(H, .8) * 2.2, 0, 1)
    ru = np.asarray(Image.fromarray((g.random((26, 26)) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC), float) / 255
    G = c((1 - R) * c(.45 + 1.1 * (ru - .35), 0, 1) + orilla * .65 * c(1.2 - R * .6, 0, 1), 0, 1); Rm = R * (.62 + .38 * ru) if n == "plaza" else R * (.25 + .42 * ru)
    if n == "plaza": tt = 1 - c((2.7 + 1.1 * (ru - .5) - np.hypot((X - .33) * .8, Z - 8.32)) / 1.5, 0, 1); Rm, G = Rm * tt, G * tt      # `lecciones`: Bram traza la B en TIERRA, no en piedra
    Image.fromarray((np.stack([Rm, G, pie], -1) * 255).astype(np.uint8)).save(f"{A}/suelo_v/{n}_mascara.png")
    # piedritas y matas bajas, solo donde la cámara anda cerca; nunca bajo una cosa ni donde alguien pisa
    pies, ojos = [], []; toma = [q for k, x in V.TOMAS.items() if BASE.get(k, k) == n for q in x.split()]
    for q0 in toma:
        for en in (.05, .5, .95):
            for z in V.camaras(q0, en=en): ojos.append(z["cam"][[0, 2]]); pies += [p[[0, 2]] for _, _, p in z["gente"]]
    ad = []      # huellas, letras, faroles, papeles: la utilería que cuenta la historia no se tapa
    for q0 in toma:
        d = json.load(open(f"{A}/toma3/{q0}.json", encoding="utf-8")); ad += [((o["u"] - .5) * 2 * r, (o["v"] - .5) * 2 * r) for k in d["capas"] if k["tipo"] == "adornos" for o in k["lista"] if "u" in o]
    pies, ojos, ad = np.array(pies), np.array(ojos), np.array(ad or [(1e6, 1e6)]); val = lambda M, x, z: M[int(c((z + r) / q, 0, N - 1)), int(c((x + r) / q, 0, N - 1))]; HO = bl(H, .15)
    s = Set(); w = Viste(s, WX, None, V.SITIOS); zona = lambda radio: (lambda e: tuple(ojos[e.integers(len(ojos))] + (lambda a, d: np.array([math.cos(a), math.sin(a)]) * d)(e.uniform(0, 6.283), radio * math.sqrt(e.random()))))
    fuera = lambda x, z: abs(x) > r - 2 or abs(z) > r - 2 or val(HO, x, z) > .12 or n == "choza" and abs(x) < 6.6 and abs(z) < 7
    D = lambda M, x, z: np.hypot(M[:, 0] - x, M[:, 1] - z).min(); P0 = "world/azeroth/elwynn/passivedoodads/detail/elwynndetailrocks/elwynndetailrock0"
    w.regados((P0 + "1.glb", P0 + "2.glb"), 900, alt, zona(11), 3, (.07, .24), lambda x, z: fuera(x, z) or min(D(pies, x, z), D(ad, x, z)) < .35, hunde=.02, tinte=(.62, .58, .54), grupos=150, junto=.7)
    w.regados((P0 + "1.glb", P0 + "2.glb"), 70, alt, zona(14), 4, (.3, .62), lambda x, z: fuera(x, z) or min(D(pies, x, z), D(ad, x, z)) < 1.1 or D(ojos, x, z) < 1.4 or val(R, x, z) > .5, hunde=.05, tinte=(.55, .53, .50))
    w.regados(V.HIERBA, 700, alt, zona(13), 6, (.10, .24), lambda x, z: fuera(x, z) or min(D(pies, x, z), D(ad, x, z)) < 2 or D(ojos, x, z) < .9 or val(G, x, z) < .5 or n == "choza" and math.hypot(x - 4.2, z + 9.4) < 5.5, hunde=.02, grupos=110, junto=.8)
    if n == "choza":      # tierra suelta y piedras al pie del montículo, que tape el borde; ni sobre el farol, ni la cruz, ni donde se arrodilla la gente
        anillo = lambda e: (lambda a, k: (4.2 + 1.02 * k * math.cos(a), -9.6 + 1.58 * k * math.sin(a)))(e.uniform(0, 6.283), e.normal(1, .07))
        w.regados((P0 + "1.glb", P0 + "2.glb"), 130, alt, anillo, 8, (.05, .17), lambda x, z: math.hypot(x - 5.1, z + 8.8) < .4 or math.hypot(x - 4.2, z + 11.2) < .3 or math.hypot(x - 4.2, z + 8.6) < .35, hunde=.03, tinte=(.50, .43, .36))
    w.cierra(); s.guarda(f"{A}/suelo_v/{n}_piedras.glb")
if __name__ == "__main__":
    q, *a = sys.argv[1:]
    if q == "arma": [arma(n) for n in a or LADO]
    elif q == "fino": [fino(n) for n in a or ("plaza", "camino", "cementerio", "choza_noche")]
    else:
        os.makedirs(f"{A}/toma_aj", exist_ok=True)
        for n in a:
            f = next(f for f in (f"{A}/toma3/{n}.json", f"{A}/toma_final/{n}.json") if os.path.exists(f)); d = json.load(open(f, encoding="utf-8")); d = d if "capas" in d else json.load(open(f"{A}/toma3/{n}.json", encoding="utf-8")); json.dump(aplica(d, n), open(f"{A}/toma_aj/s_{n}.json", "w", encoding="utf-8"), ensure_ascii=False); print(n, os.path.relpath(f, A))
