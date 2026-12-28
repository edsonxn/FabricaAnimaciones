# -*- coding: utf-8 -*-
"""mc_mobs_secretos · las tomas Atlas VOXEL (docs/estilo_atlas3d.md §11 y §8.16). Gavilán, 27-dic-2026.
  python -X utf8 videos/mc_mobs_secretos/atlas/tomas.py [T1 …]   → atlas/tomas/<T>.json + <T>_sfx.json
Todo en BLOQUES del mapa de su mundo (x este, y arriba, z sur); la cámara siempre mira al norte (giro ≤ ±35°). Tiempos por palabra."""
import json, math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tiempos import w, f, PROVISIONAL  # noqa: E402
import tomas_def as TD  # noqa: E402
import mundos as MU  # noqa: E402
sys.path.insert(0, os.path.join(MU.RAIZ, "nucleo", "atlas3d", "minecraft"))
import aire as AIRE  # noqa: E402
R = "/videos/mc_mobs_secretos/atlas"
MOBS = R + "/capas_mobs.js"


class Toma:
    def __init__(self, n, mundo=None, marco=None, b=None):
        self.n, self.m = n, marco
        self.t0, self.t1 = TD.TOMAS[n]
        self.ZJ = json.load(open(os.path.join(AQUI, "voxel", (mundo or n) + ".json"), encoding="utf-8"))
        self.MP, self.A, self.N = self.ZJ["mapa"], self.ZJ["alturas"], self.ZJ["n"]
        self.b = self.MP["bloque"]
        if marco is None:
            k = self.ZJ["marco"]
            self.m = MU.Marco(k["x0"], k["z0"], k["n"], k["girado"], k["base"])

    def L(self, t):
        return round(t - self.t0, 3)

    def p(self, x, y, z):                                         # real → punto del mapa (bloques)
        return [round(q, 3) for q in self.m.pto(x, y, z)]

    def sobre(self, x, z, dy=0):                                  # punto del mapa sobre el suelo real de (x, z)
        a, y, c = self.m.pto(x, 0, z)
        return [round(a, 3), self.A[int(c) * self.N + int(a)] + dy, round(c, 3)]

    def camP(self, t, q, dist, incl, giro=0, fov=35):             # t LOCAL; q = punto del MAPA en bloques
        d = dict(t=round(t, 3), u=round(self.MP["u0"] + q[0] * self.b / 100, 5), v=round(self.MP["v0"] + q[2] * self.b / 100, 5),
                 y=round(.002 + q[1] * self.b, 4), dist=round(dist * self.b, 3), incl=incl, giro=giro, fov=fov)
        assert abs(giro) <= 35, d
        return d

    def cam(self, t, x, y, z, dist, incl, giro=0, fov=35):
        return self.camP(t, self.p(x, y, z), dist, incl, giro, fov)

    def camOjo(self, t, ojo, mira, fov=35):                        # cámara en `ojo` mirando a `mira` (bloques del mapa); giro e incl salen solos
        d = [ojo[i] - mira[i] for i in range(3)]; D = math.hypot(*d)
        return self.camP(t, mira, D, round(math.degrees(math.asin(d[1] / D)), 3), round(math.degrees(math.atan2(d[0], d[2])), 3), fov)

    def escribe(self, capas, camara, hora="dia", vida=True, aire=None, suelo=None, smin=24, **EX):
        EX.setdefault("dofSano", True); EX.setdefault("nearAuto", True); EX.setdefault("focoRango", .2)
        EX.setdefault("ambientacion", dict(sol=1.3))
        if suelo is not None: EX["sombra"] = dict(suelo=round(suelo * self.b, 3), min=smin)   # piso alto (en BLOQUES; atlas.js lo quiere en unidades): sin esto la caja de sombra se corta y la luz de las paredes brinca con la cámara
        EX["modulos"] = [MOBS]
        for q in capas:                                            # firma §R58 de un mob = su modelo y su piel (repetidos.py lee `icono`)
            if q["tipo"] == "mob_mc": q.setdefault("icono", os.path.basename(str(q.get("tex") or q["mob"])))
            if q["tipo"] == "mob_mc" and q["mob"] in ("enderman", "phantom", "creaking", "warden"): q.setdefault("ojosDia", [[t_, float(h_ in ("dia", "dorada"))] for t_, h_ in ([[0, hora]] if isinstance(hora, str) else hora)])   # con sol, los ojos van con su color exacto; de noche brillan (aditivos)
        camara.sort(key=lambda q: q["t"])
        EX.update(ancho=1920, alto=1080, de=0, a=round(self.t1 - self.t0, 3), capas=capas, camara=camara)
        EX = AIRE.pon(EX, hora=hora, vida=vida, **(aire or {}))
        os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
        json.dump(EX, open(os.path.join(AQUI, "tomas", self.n + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(self.n, round(self.t1 - self.t0, 2), "s", len(EX["capas"]), "capas", len(camara), "llaves")


def mapa(id_):
    return dict(tipo="mapa", textura=f"{R}/voxel/{id_}_mapa.jpg", segs=8, relieve=0, falda=False)


def zona(id_, estrella, horneados, hondo=40, **k):
    return dict(tipo="voxel", datos=f"{R}/voxel/{id_}.json", id=k.pop("id", "zona"), hondo=hondo, estrella=estrella, _horneados=horneados, **k)


def sfx(n, filas):                                                  # [segundo local, ruta desde la raíz, volumen]
    json.dump([[round(a, 3), b, c] for a, b, c in sorted(filas)], open(os.path.join(AQUI, "tomas", n + "_sfx.json"), "w", encoding="utf-8"), indent=0)


def cuadros(n, ts):                                                  # anclas que cuadros.py saca para la hoja de revisión (se rehacen con el timeline)
    p = os.path.join(AQUI, "cuadros.json"); D = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    o = sorted({round(q, 2) for q in ts}); D[n] = [q for i, q in enumerate(o) if not i or q - o[i - 1] > .025]; json.dump(D, open(p, "w", encoding="utf-8"))


# ================================================================================================== ELENCO (hoja de control, no es una toma)
ELENCO = [  # nombre, alto, ancho (bloques), extra
    ("phantom", 1.2, 2.3, dict(y=6)), ("villager", 2, 1, {}), ("villager_baby", 1.15, .8, {}), ("zombie", 2, 1.1, {}), ("creeper", 1.7, .8, {}), ("strider", 2.2, 1.4, {}), ("strider", 2.2, 1.4, dict(tex="entity/strider/strider_cold.png")),
    ("parrot", 1, .7, {}), ("iron_golem", 2.9, 1.9, {}), ("ghast", 7, 5, dict(y=7)), ("cat", .8, 1.2, {}), ("creaking", 3, 1.6, {}), ("rabbit", .8, .6, {}), ("rabbit", .8, .6, dict(tex="entity/rabbit/toast.png")),
    ("rabbit_baby", .5, .5, dict(tex="entity/rabbit/white.png")), ("cow", 1.5, 1.6, {}), ("warden", 3, 2.2, {}), ("ravager", 2.4, 2.6, {}), ("pillager", 2, 1, {}), ("evoker", 2, 1, dict(brazos="cruzados")), ("evoker", 2.4, 1.2, dict(conjura=1)),
    ("axolotl", .8, 1.2, {}), ("axolotl", .8, 1.2, dict(tex="entity/axolotl/axolotl_blue.png")), ("enderman", 3, 1.1, dict(lleva="grass_block")), ("player", 2, 1, {}), ("ender_dragon", 7, 11, dict(y=10)), ("wolf", 1, 1, None)]
ELENCO = [e for e in ELENCO if e[3] is not None]


def elenco():
    TD.TOMAS["elenco"] = (0.0, float(len(ELENCO))); T = Toma("elenco"); c = [mapa("elenco"), zona("elenco", "elenco", [])]; cam = []
    for i, (m, h, an, k) in enumerate(ELENCO):
        k = dict(k); y = k.pop("y", 5); s = max(an * 1.15, .8) * .75
        for x, r in ((32 - s * 2, 38), (32, 0), (32 + s * 2, -145)): c.append(dict(tipo="mob_mc", mob=m, x=x, z=32, y=y, rumbo=r, t0=i, t1=i + 1, **k))
        d = max(h * 2.1, (4 * s + an) * 1.08)
        for q in (.02, .98): cam.append(T.camP(i + q, [32, (y if y == 5 else y) + (h * .47 if y == 5 else 0), 32], d, 9, 0, 35))
    T.escribe(c, cam, hora="dia", vida=False, desenfoque=0)


# ================================================================================================== T1 · GANCHO (p13_0-3)
def circulo(C, r, a0, w_, t0, t1, y=1.2, paso=.3):                    # vuelo en círculo: claves [t, x, y, z]
    n = int((t1 - t0) / paso) + 2
    return [[round(t0 + i * paso, 3), round(C[0] + r * math.sin(a0 + w_ * i * paso), 3), round(C[1] + y * math.sin(a0 * 1.7 + 1.3 * w_ * i * paso), 3), round(C[2] + r * .75 * math.cos(a0 + w_ * i * paso), 3)] for i in range(n)]


def T1():
    T = Toma("T1"); L = T.L; a, b, k, s = (f"p13_{q}" for q in range(4)); W = lambda *q, **z: L(w(*q, **z))  # noqa: E731
    F = MU.G1 + 1                                                    # piso de la casa
    CARA = [65.5, F + 1.18, 67.05]; TOCA = [62.5, F + 1.05, 66.5]     # la cara del bebé sentado en su cama · la boca del tocadiscos
    ts = W(a, "this", fin=True) + .2                                # efectos.py: sfx("demo_phantom", "Listen to this|fin", mas=.2); |fin = final de la última PALABRA, no de la frase (dos gritos: ts y ts + 1,05)
    t_be, t_mo, t_ow, t_he = W(b, "baby"), W(k, "monster"), W(k, "own"), W(s, "heavy")
    fin = L(T.t1); OJO1 = (67.2, 22.2, 98.5)                          # donde está la cámara cuando el phantom le llena el cuadro
    c = [mapa("T1"),
         zona("T1", "«Listen to THIS» → una aldea dormida de noche, con UNA casa a medio techo encendida: de ahí sale el grito → principio 1", []),
         dict(tipo="luna_mc", dir=[.05, .285, -.957], tam=230),
         dict(tipo="luz_mc", en=[63.6, F + 3, 67.2], color="#ffae57", radio=11, k=[[0, 4.2], [ts + 2, 2.4], [fin, 2.4]]),
         dict(tipo="luz_mc", en=[66.1, F + 1.9, 68.6], color="#ffc890", radio=4.5, k=[[0, 0], [t_be - 1.2, 0], [t_be - .2, 1.5], [fin, 1.5]], titila=.05),
         dict(tipo="cama_mc", en=[65, F, 66], color="red", mira="norte", tiembla=[[t_ow, 0], [t_ow + .2, 1], [W(k, "screaming", fin=True), 1], [W(k, "screaming", fin=True) + .3, 0]]),
         dict(tipo="ambiente", niebla=dict(color="#0c1a3a", densidad=[[0, .006], [fin, .006]]))]
    # --- EL PHANTOM: silueta en la luna → roza la casa → la cara llena el cuadro en el 2.º grito → pasa por encima de la cámara
    c.append(dict(tipo="mob_mc", mob="phantom", id="ph1", escala=1.9, t0=0, t1=2.25, aleteo=[[0, 1], [ts, 1], [ts + .2, .35], [ts + 1.0, .5], [ts + 1.3, 1.6]], banco=.12, ojos=[[0, 1], [ts + .5, 1], [ts + .95, 1.7]], ancla="phantom",
                  vuelo=[[-.4, 67.2, 30.9, 79], [ts * .45, 69.0, 31.2, 78.3], [ts - .05, 70.0, 30.5, 78.8], [ts + .5, 66.4, 25.0, 79], [ts + .86, 66.9, 22.6, 90], [ts + 1.12, 67.15, 22.35, 95.3], [ts + 1.235, 67.3, 23.9, 98.8], [ts + 1.35, 67.5, 27, 107]],
                  encara=[[ts + .55, 0], [ts + .85, .85], [ts + 1.12, .85], [ts + 1.2, 0]],
                  estrella="«Listen to THIS» [grito] → un phantom cruza la luna, baja en picada rozando la casa y su cara con los ojos verdes llena el cuadro → principio 2"))
    # «That's a phantom»: da la vuelta y cruza de frente, por encima del tejado, antes de que la cámara baje a la cama
    t_ph = W(b, "phantom")
    c.append(dict(tipo="mob_mc", mob="phantom", id="ph1b", escala=1.9, t0=ts + 1.42, t1=t_ph + 1.6, banco=.3, ojos=1.5, encara=[[t_ph - .4, 0], [t_ph, .45], [t_ph + .5, .45], [t_ph + .8, 0]], vuelve="el mismo phantom: acaba de pasar sobre la cámara, rodea el tejado y vuelve de cara cuando la voz lo nombra",
                  vuelo=[[ts + 1.42, 67.4, 27.6, 98], [ts + 1.64, 67.2, 25.6, 86], [ts + 2.0, 66.2, 25.2, 73], [ts + 2.45, 61.5, 26, 60], [ts + 2.85, 55, 26.4, 56], [ts + 3.2, 52.6, 25.4, 59.5], [t_ph - .1, 57, 23.4, 64.5], [t_ph + .15, 62.5, 22, 67], [t_ph + .6, 69, 21.6, 72], [t_ph + 1.05, 78, 24, 78], [t_ph + 1.6, 92, 31, 88]]))
    c.append(dict(tipo="estela_mob", de="ph1", t0=ts + .1, t1=ts + 1.3, vida=3.4, color="#8fa6ff", n=700, tam=.17, envergadura=2.6, op=[[0, 1], [t_be - .4, 1], [t_be + .5, 0]]))
    # --- EL BEBÉ, sentado en su cama, llorando
    gr = [[0, .5], [W(b, "scream") - .1, .5], [W(b, "scream") + .15, 1], [W(b, "baby", fin=True) + .8, 1], [W(b, "baby", fin=True) + 1.1, .35], [t_ow - .1, .35], [t_ow + .15, 1], [W(k, "screaming", fin=True) + .2, 1], [W(k, "screaming", fin=True) + .6, .4], [fin, .4]]
    c.append(dict(tipo="mob_mc", mob="villager_baby", id="bebe", x=65.5, z=66.62, y=F + .27, rumbo=0, siempre=0, sentado=1, grita=gr, tiembla=gr, sinSombra=True, ancla="bebe",
                  estrella="«that scream belongs to a real BABY» → la estela lleva hasta la cama: un bebé sentado llorando, no un monstruo → principio 1"))
    c.append(dict(tipo="lagrimas_mc", sigue="bebe", en=[65.5, F + 1.18, 67.0], t0=0, t1=fin, n=16, tam=.026, op=gr))
    # --- EL DISEÑADOR DE SONIDO entra por su lado y se para junto al tocadiscos que graba
    tx = W(k, "Samuel") - 1.3
    c.append(dict(tipo="mob_mc", mob="player", id="samuel", x=60.8, z=70.6, camina=[[tx, 60.7, 71.2], [tx + 1.25, 61.35, 67.75]], yk=F, rumboK=[[tx + 1.1, 55], [tx + 1.5, 100], [t_he, 100], [t_he + .4, 170]], t0=tx, ofrece=[[t_ow - .5, 0], [t_ow - .15, .75], [t_he, .75], [t_he + .3, 0]],
                  mira=[dict(t0=tx + 1.2, t1=t_mo - .1, a=CARA), dict(t0=t_mo + .1, t1=W(k, "sleep", fin=True) + .2, a=[64, F + 9, 60]), dict(t0=t_ow - .3, t1=t_he, a=CARA)], ancla="samuel",
                  estrella="«sound designer Samuel ÅBERG needed a voice» → el diseñador entra junto a su tocadiscos, a un paso de la cama → principio 1"))
    # --- «the monster that hunts you when you don't sleep»: pasa rasante por el techo abierto
    tm = t_mo - .15; te = W(k, "sleep", fin=True) + .15; d = te - tm
    c.append(dict(tipo="mob_mc", mob="phantom", id="ph2", escala=1.9, t0=tm, t1=te + .5, banco=.3, ojos=1.4, vuelve="el mismo monstruo: la voz lo nombra y pasa por encima del techo roto",
                  vuelo=[[tm - .2, 84, 27, 52], [tm + d * .3, 73.5, 22.6, 60], [tm + d * .62, 67.2, 20.6, 63.5], [te, 60.5, 23.8, 65], [te + .5, 52, 28, 64]]))
    # --- ANILLOS DE VOZ
    oro, piel, verde, mor = "#ffd873", "#fff3cf", "#4dffa6", "#9a5cff"
    it = [dict(t=W(b, "scream") + i * .42, dur=1.5, de=[65.5, F + 1.75, 66.8], a=[65.5, F + 6.6, 66.4], r=[.3, 2.3], c=[piel, oro], ruido=[0, .1]) for i in range(5)]
    c.append(dict(tipo="anillos_voz", origen=CARA, items=[{**q, "t": round(q["t"], 3)} for q in it], n=44, tam=.055, entra=.16, t0=round(it[0]["t"], 3),
                  estrella="«that SCREAM» → el llanto se ve: anillos hechos con la forma de su onda salen de la boca del bebé → principio 1"))
    n2 = max(4, int((W(k, "screaming", fin=True) - t_ow) / .38))
    c.append(dict(tipo="anillos_voz", origen=CARA, items=[dict(t=round(t_ow - .1 + i * .38, 3), dur=.95, de=[64.95, F + 1.2, 67.0], a=TOCA, r=[.12, .7], c=[piel, oro], ruido=[0, .05]) for i in range(n2)], n=36, tam=.06, t0=round(t_ow - .1, 3), semilla=9, vuelve="el mismo llanto: ahora se graba",
                  estrella="«he used RECORDINGS of his own baby son» → los mismos anillos cruzan la cama y se meten en el tocadiscos → principio 2"))
    # --- «buried under heavy effects»: salen torcidos y verdes, y cada uno sube al cielo y se vuelve un phantom
    C = [66.4, 30.2, 46]; tb = W(s, "buried")
    nace = [W(s, "sky") - .15, W(s, "every") + .02, W(s, "world") + .05]; nace = [nace[0], max(nace[1], nace[0] + .4), max(nace[2], nace[0] + .8)]
    ang = [-1.05, 1.05, 3.14]; OM = 1.05                              # ángulos en el ÚLTIMO cuadro: izquierda, derecha y detrás en medio
    vv = [circulo([C[0], C[1] + dy, C[2]], 8.5, q - OM * (fin - t), OM, t, fin + .6) for q, t, dy in zip(ang, nace, (1.0, -.4, 3.6))]
    vv[1] = [[q[0], round(q[1] + 9 * max(0, 1 - (q[0] - nace[1]) / 1.3), 3), *q[2:]] for q in vv[1]]      # nace 9 bloques más a la DERECHA (delante de la luna): el primero ya viene de la izquierda y se encimaban
    c.append(dict(tipo="anillos_voz", origen=TOCA, items=[dict(t=round(tb - .05 + i * .4, 3), dur=1.5, a=[62.9 + .3 * i, F + 4.4 + .3 * i, 66.8], r=[.3, 1.9], c=[oro, mor if i % 2 else verde], ruido=[.15, 1], ecos=2, eco=.1) for i in range(max(3, int((t_he - tb) / .4) + 1))], n=40, tam=.075, t0=round(tb - .05, 3), semilla=21, vuelve="el mismo llanto, ya deformado",
                  estrella="«BURIED the sound under heavy effects» → del tocadiscos salen los mismos anillos, dobles, torcidos y verdes → principio 2"))
    c.append(dict(tipo="anillos_voz", origen=[63.6, F + 4, 66.6], items=[dict(t=round(t - 1.25, 3), dur=1.3, a=v[0][1:], r=[.8, 3.2], c=[verde, "#b8ffd9"], ruido=[1, .5], ecos=2, eco=.09, sube=.8) for t, v in zip(nace, vv)], n=52, tam=.12, t0=round(nace[0] - 1.25, 3), semilla=33, vuelve="el mismo llanto, camino del cielo",
                  estrella="«put it in the SKY» → cada anillo sube por el techo roto hasta la luna → principio 2"))
    for i, (t, v) in enumerate(zip(nace, vv)):
        c.append(dict(tipo="mob_mc", mob="phantom", id=f"cielo{i}", escala=2.3, t0=round(t, 3), aparece=round(t, 3), vuelo=v, banco=.35, ojos=1.5, fase=i * 2.1, encara=[[W(s, "world") - .1, 0], [W(s, "world") + .35, .8]], **({"ancla": "cielo"} if i == 0 else {}),
                      **(dict(vuelve="el monstruo del principio, multiplicado", estrella="«the sky of EVERY WORLD» → de cada anillo nace un phantom; acaban tres en círculo frente a la luna cuadrada → principio 1") if i == 0 else dict(vuelve="otro anillo, otro phantom: son tres"))))
    c.append(dict(tipo="luz_mc", en=[62.5, F + 2.4, 67], color="#ffcf73", radio=9, k=[[tb - .1, 0], [tb + .25, 1.3], [tb + .6, 1.3], [tb + 1.5, 0], [fin, 0]], titila=.3))        # empieza dorada como los anillos y vira a verde con ellos
    c.append(dict(tipo="luz_mc", en=[62.5, F + 2.4, 67], color="#59ffae", radio=9, k=[[tb + .5, 0], [tb + 1.6, 1.3], [t_he + .6, 1.3], [max(nace[0], t_he + .7), .3], [fin, .3]], titila=.3))
    O = T.camOjo
    cam = [O(0, (68.6, 23.4, 106), (66.2, 25.2, 66), 44), O(L(T.t0) + ts, (67.9, 22.7, 101.5), (66, 24.2, 66), 42), O(ts + .55, (67.4, 22.3, 99.2), (66.5, 23.2, 68), 42), O(ts + 1.2, (*OJO1[:2], 98.2), (66.8, 22.6, 68), 44),
           O(ts + 1.75, (67, 21.4, 93), (65.6, 19.8, 66), 43), O(t_ph - .1, (66.8, 20.6, 86), (65.0, 19.6, 66), 43), O(t_ph + .6, (66.7, 20, 83), (65.6, 18.6, 66.4), 42), O(t_ph + 1.5, (66.7, F + 4.6, 75.6), (65.45, F + 1.4, 66.7), 39), O(t_be - .15, (66.6, F + 2.2, 71.0), (65.45, F + 1.2, 66.8), 36), O(W(b, "baby", fin=True) + .55, (66.35, F + 1.55, 69.4), (65.45, F + 1.22, 66.8), 34),
           O(W(k, "Samuel") - .35, (66.0, F + 2.0, 71.6), (63.9, F + 1.2, 66.9), 45), O(W(k, "voice"), (65.7, F + 1.9, 71.5), (64.0, F + 1.35, 67), 45),
           O(tm + d * .3, (64.8, F + 1.3, 71.3), (66.4, F + 6.6, 62), 52), O(te - .67, (64.8, F + 1.3, 71.3), (65.4, F + 6.4, 62), 52),
           O(t_ow - .1, (64.6, F + 2.0, 71.7), (63.45, F + 1.15, 66.8), 46), O(W(k, "screaming", fin=True), (64.4, F + 1.85, 71.2), (63.4, F + 1.1, 66.7), 45),
           O(tb + .35, (64.7, F + 2.2, 71.2), (63.0, F + 1.9, 66.5), 43), O(t_he + .15, (65.5, F + 3.0, 72.4), (63.9, F + 3.6, 66), 46),
           O(nace[0] - .25, (67.4, 18.6, 76.5), (66.4, 26.0, 52), 45), O(nace[0] + .5, (67.2, 19.4, 78.5), (66.4, 29.2, 48), 42), O(fin, (67, 19.9, 77), (66.3, 30.4, 46), 38)]
    T.escribe(c, cam, hora="noche", suelo=F, smin=90, sol=[-40, 62, 50], desenfoque=[[0, 1.5], [ts + 1.5, 1.5], [t_be, 3.5], [t_he, 3], [nace[0], 1.5], [fin, 1.5]], aire=dict(nubesY=70, nubes=.2, solTam=.01, solK=1.5, rellenoK=1.7))
    cuadros("T1", [10.8, 19.2, 19.5, 19.8, 20.1, 20.3, .05, ts - .5, ts - .1, ts + .5, ts + .85, *[2.2 + i / 30 for i in range(4)], 2.45, 2.7, 2.9, 3.2, 3.6, 4.0, 4.3, 6.2, 6.9, 7.8, 9.8, 10.4, 11.1, 12.2, 13.6, 13.8, 14.1, 14.3, 15.0, 15.7, 16.9, 17.7, t_ph - .1, t_ph + .3, t_ph + .7, t_ph + 1.5, (t_ph + 1.5 + t_be) / 2, t_be + .1, W(b, "baby", fin=True) + .7, W(k, "Samuel"), tx + .8, W(k, "voice"), tm + d * .35, tm + d * .55, tm + d * .8, (te + t_ow) / 2, t_ow + .4,
                   W(k, "screaming") + .2, tb + .3, t_he, (t_he + nace[0]) / 2, nace[0] + .15, nace[1] + .2, nace[2] + .2, fin - .1])
    K = "videos/_kit_atlas3d/modelos_mc/sounds/"
    sfx("T1", [(max(0, ts - .55), K + "mob/phantom/flap1.ogg", .5), (ts + 1.2, K + "mob/phantom/swoop1.ogg", .8), (tx + .1, K + "step/wood1.ogg", .35), (tx + .5, K + "step/wood2.ogg", .35), (tx + .9, K + "step/wood3.ogg", .35),
               (tm + d * .3, K + "mob/phantom/flap2.ogg", .55), (tm + d * .55, K + "mob/phantom/swoop2.ogg", .55), *[(t, K + f"mob/phantom/flap{i + 3}.ogg", .45) for i, t in enumerate(nace)]])


# ================================================================================================== T13 · EL COLAPSO (p1_3-6)
K = "videos/_kit_atlas3d/modelos_mc/sounds/"


def _W(n):
    t0 = TD.TOMAS[n][0]; return lambda *q, **z: round(w(*q, **z) - t0, 3)


def t13_tiempos():
    """qué bloque se va y cuándo (segundos locales). Lo usan el horno (mundos.T13) y la toma: si cambia el timeline, se hornea otra vez."""
    W = _W("T13"); g = MU.T13G; ta = W("p1_3", "designed") - .35; te = W("p1_5", "one"); tb = W("p1_4", "endermen") + .5; tc = W("p1_5", "blocks")
    ag = dict(e1=(ta, (52, g, 91)), e2=(tb, (43, g, 88)), e3=(te, (60, g, 91)), e4=(tc + .3, (68, g, 88)), e5=(W("p1_6", "hilariously") + .7, (47, g, 90)))
    fijos = {p: round(t, 2) for t, p in ag.values()}
    for i, y in enumerate(range(g - 1, 21, -1)):                      # al quitar el bloque de «one», la columna de abajo se vacía hasta el Nether
        for x in (60, 61) if y < g - 2 else (60,):
            for z in (91, 90) if y < g - 1 else (91,): fijos[(x, y, z)] = round(te + .35 + i * .085, 2)
    quietos = {(52, g, 90), (52, g, 89), (52, g - 1, 90)}              # donde se queda parado el último enderman
    return dict(ag=ag, fijos=fijos, quietos=quietos, t0=W("p1_6", "slow") - .5, t1=W("p1_6", "side") + .3, cuantos=.72)


def T13():
    T = Toma("T13"); W = _W("T13"); g = MU.T13G; F = g + 1; q = t13_tiempos(); ag = q["ag"]; fin = T.L(T.t1); O = T.camOjo
    t_end, t_col, t_dim, t_blk, t_key, t_one, t_hil, t_et = W("p1_4", "endermen"), W("p1_4", "collapse"), W("p1_4", "dimensions"), W("p1_5", "blocks"), W("p1_5", "key"), W("p1_5", "one"), W("p1_6", "hilariously"), W("p1_6", "eternity")
    tem = [[0, 0], [t_col - .1, 0], [t_col + .15, 1], [t_dim + .8, .6], [t_dim + 1.6, 0], [fin, 0]]                                   # el tirón del colapso
    baja = [[0, 0], [t_col - .1, 0], [t_dim + .5, -5], [t_one, -5.4], [t_hil + .6, -6], [fin, -17]]
    sube = [[0, 0], [t_col - .1, 0], [t_dim + .5, 3.4], [t_one, 3.6], [t_hil + .6, 4.4], [fin, 13.5]]
    def sacude(k, eje, s): return [[round(t_col + i * .07, 3), round(k * math.sin(i * 2.4 + s) * max(0, 1 - i * .07 / (t_dim - t_col + 1.1)), 3)] for i in range(int((t_dim - t_col + 1.2) / .07))]  # noqa: E704
    c = [mapa("T13"),
         zona("T13", "«the collapse of ALL DIMENSIONS» → el mundo cortado como pastel: pasto, cuevas, Nether debajo y la isla del End encima → principio 1", [round(t, 2) for t, _ in ag.values()] + [round(t_one + i * .3, 2) for i in range(1, 5)] + [round(q["t0"] + i * .5, 2) for i in range(int((fin - q["t0"]) / .5))], hondo=60),
         zona("T13n", "«collapse» → el Nether sube y choca con el sobremundo; al final asoma por los huecos → principio 2", [], hondo=60, id="nether", mueve=dict(y=sube, x=sacude(.35, "x", 0), z=[[0, .04]])),
         zona("T13e", "«collapse» → la isla del End baja del cielo hacia el pasto → principio 2", [], hondo=80, id="end", mueve=dict(y=baja, x=sacude(.3, "x", 2)))]
    # ángulo del sol: quieto hasta «slow»; después los días pasan cada vez más rápido y acaba amaneciendo detrás del último enderman
    t_s = W("p1_6", "slow") - .2; ang = [[0, 52], [t_s, 64], [t_s + 1.5, 64 + 200], [t_et - .1, 360 + 180], [fin - 1.0, 720 + 330], [fin, 1080 + 13]]
    def an(t):
        for (a, x), (b, y) in zip(ang, ang[1:]):
            if t <= b: return x + (y - x) * (t - a) / (b - a)
        return ang[-1][1]
    hora = []; t = 0.0
    while t < fin + .1:
        s = math.sin(math.radians(an(t))); h = "dia" if s > .42 else "dorada" if s > -.05 else "noche"
        if not hora or hora[-1][1] != h or t - hora[-1][0] > 3: hora.append([round(t, 2), h])
        t += .05
    c.append(dict(tipo="astros_mc", ang=ang, estrella="«they have ETERNITY on their side» → sol y luna pasan cada vez más rápido y a cada vuelta faltan más bloques → principio 2"))
    # --- los endermen
    gb = "grass_block"; toma = lambda k: [round(ag[k][0], 3), *ag[k][1], "toma"]  # noqa: E731
    ids = ["e1", "e2", "e3", "e4", "e5"]
    c.append(dict(tipo="mob_mc", mob="enderman", id="e1", camina=[[-1.2, 47.2, 86.2], [ag["e1"][0] - .5, 52.5, 90.1]], rumboK=[[-1, 55], [ag["e1"][0] - .7, 50], [ag["e1"][0] - .3, 0], [t_end, 0], [t_end + .5, 12], [fin, 12]], lleva=gb, agarra=[toma("e1")], ancla="enderman",
                  mira=[dict(t0=ag["e1"][0] - .8, t1=ag["e1"][0] + .5, a=[52.5, g + .4, 91.5], max=.8), dict(t0=W("p1_3", "secret") - .5, t1=t_end + .6, a="camara", max=.9), dict(t0=t_et, t1=fin + 1, a="camara", max=.7)],
                  estrella="«a well-kept SECRET» → el enderman saca un bloque del borde del mundo, lo carga y voltea a vernos → principio 1"))
    c.append(dict(tipo="mob_mc", mob="enderman", id="e2", camina=[[.6, 36.5, 80.5], [3.6, 41.2, 86.2], [ag["e2"][0] - .4, 43.2, 86.9], [t_one, 43.2, 86.9], [t_one + 3, 39.5, 84.5]], lleva=gb, agarra=[toma("e2")], vuelve="son varios: la voz dice «the endermen», en plural"))
    c.append(dict(tipo="mob_mc", mob="enderman", id="e3", camina=[[t_end - .4, 63.5, 82], [t_dim + .8, 60.5, 88.9]], rumboK=[[t_end, -25], [t_dim + .6, -15], [t_dim + 1, 0], [t_one + 1.8, 0], [t_one + 2.2, 70]], t1=t_hil + 1.5, lleva=gb, agarra=[toma("e3")], ancla="ladron", mira=[dict(t0=t_blk, t1=t_one + .3, a=[60.5, g + .5, 91.5], max=.8), dict(t0=t_one + .5, t1=t_one + 2.4, a=[60.5, 26, 91], max=.8)],
                  vuelve="otro enderman: este quita «one at a time»", estrella="«taking them away, ONE at a time» → quita UN bloque del borde y debajo se vacía la columna hasta el Nether → principio 2"))
    c.append(dict(tipo="mob_mc", mob="enderman", id="e4", camina=[[0, 76, 80], [4.2, 70.5, 86.5], [ag["e4"][0] - .4, 68.4, 86.7], [t_one + 1, 68.4, 86.7], [fin, 63, 81]], lleva=gb, agarra=[toma("e4")], vuelve="son varios"))
    c.append(dict(tipo="mob_mc", mob="enderman", id="e5", camina=[[t_dim, 41, 84], [t_hil + .3, 47.4, 88.6]], rumboK=[[t_dim, 45], [t_hil, 40], [t_hil + .4, 0]], t1=t_et + .35, lleva=gb, agarra=[toma("e5")], vuelve="son varios"))
    R_ = __import__("random").Random(4)
    for i, (x, z, a, b) in enumerate(((66, 88, t_hil + .4, t_et - .3), (74, 86, t_hil + 1.2, t_et + .8), (57, 85, t_hil + 1.8, t_et + .2), (35, 88, t_hil + 1.0, t_et + .6), (80, 89, t_et - .4, fin + 1), (70.5, 90, t_et + .1, fin + 1), (41, 90, t_et - .1, fin + 1))):
        c.append(dict(tipo="mob_mc", mob="enderman", id=f"x{i}", x=x + .5, z=z + .5, rumbo=R_.choice((-40, -15, 20, 50)), t0=round(a, 2), t1=round(b, 2), lleva=gb, y=F, vuelve="se teletransportan: cada vez son más")); ids.append(f"x{i}")
    c.append(dict(tipo="ambiente", niebla=dict(color="#b9cdf0", densidad=[[0, .0012], [fin, .0012]])))
    c.append(dict(tipo="portal_mc", de=ids, n=30, tam=.12))
    c.append(dict(tipo="luz_mc", en=[60.8, 24, 92.5], color="#ff5a1f", radio=13, k=[[0, 0], [t_one + .5, 0], [t_one + 1.2, 5], [fin, 5]], titila=.3))
    for i, (x, z) in enumerate(((24, 84), (62, 82), (100, 84))): c.append(dict(tipo="luz_mc", en=[x, 9, z], color="#ff7a2c", radio=34, k=[[0, 3.2], [fin, 3.2]], fase=i * 2, titila=.18))
    cam = [O(0, (49.8, F + 2.4, 106), (54.9, F + 1.75, 90), 34), O(ag["e1"][0], (50.6, F + 2.2, 103.4), (55.2, F + 1.7, 90), 34), O(W("p1_3", "secret"), (51.4, F + 2.1, 100.6), (54.9, F + 1.75, 90.2), 34), O(t_end - .1, (51.4, F + 2.3, 101), (55, F + 1.7, 90.2), 35),
           O(t_end + .75, (55, 42, 134), (60, 37, 90), 36), O(t_col + .1, (62, 44, 172), (64, 37.2, 91), 36), O(t_dim + .9, (62.4, 44, 168.5), (64, 37, 91), 36), O(t_blk + .1, (56, 41.5, 122), (55.5, 38, 90), 36),
           O(t_key + .1, (54.4, F + 2.6, 99), (53.1, F + 1.35, 90.3), 36), O(W("p1_5", "existence"), (54.8, F + 2.6, 99), (53.3, F + 1.35, 90.3), 36), O(W("p1_5", "taking") + .2, (63.6, F + 5.2, 104.6), (60.2, F + 2.0, 90.6), 38), O(t_one + .2, (63.9, F + 5.0, 104.4), (60.2, F + 1.9, 90.6), 38), O(t_one + 1.4, (64.2, F + 4.0, 110), (60.4, 35.4, 91), 47),
           O(t_hil + .5, (47, 47, 131), (60, 37.6, 89), 40), O(t_s + 1.5, (43, 47, 131), (60, 37.8, 89), 40), O(t_et - .2, (40.5, 44.6, 122), (56.5, 38.2, 89), 40), O(W("p1_6", "side"), (44.8, F + 2.6, 103), (53.4, F + 2.3, 90), 38), O(fin, (45.2, F + 2.4, 102), (53.4, F + 2.3, 90), 38)]
    T.escribe(c, cam, hora=hora, suelo=g + 1, sol=[-40, 60, 60], desenfoque=[[0, 3], [t_end, 2.5], [t_end + .8, 0], [t_blk, 0], [t_key, 2.5], [t_one + 1.5, 1], [t_hil + .5, 0], [t_et, 0], [fin, 2]], aire=dict(nubesY=52, nubes=.8, solTam=.01, bruma=[[0, 1], [t_end, 1], [t_end + 1, .25], [t_blk, .3], [t_key, 1], [fin, .6]]))
    cuadros("T13", [3.49, 5.84, 12.69, 16.73, 23.61, .1, 1.2, ag["e1"][0] - .1, ag["e1"][0] + .2, ag["e1"][0] + .6, W("p1_3", "secret"), t_end + .1, t_end + .6, t_end + 1.1, t_col + .2, t_dim, t_dim + .8, t_blk + .1, t_key + .1, W("p1_5", "existence"), W("p1_5", "taking") + .2, t_one - .1, t_one + .2, t_one + .7, t_one + 1.4, t_hil, t_hil + .6, t_s + .3, t_s + .9, t_s + 1.6, t_et - .5, t_et, t_et + .5, W("p1_6", "side"), fin - .05])
    E_ = K + "mob/endermen/"
    sfx("T13", [(max(0, ag["e1"][0] - 1.4), K + "step/grass1.ogg", .3), (max(0, ag["e1"][0] - .8), K + "step/grass3.ogg", .3), (ag["e1"][0], K + "dig/grass2.ogg", .7), (W("p1_3", "secret") - .3, E_ + "idle3.ogg", .4), (ag["e2"][0], K + "dig/grass1.ogg", .4), (t_col, K + "portal/trigger.ogg", .35), (t_col + .1, K + "dig/stone2.ogg", .6), (t_col + .45, K + "dig/stone4.ogg", .5),
                (ag["e4"][0], K + "dig/grass3.ogg", .35), *[(t_one + .4 + i * .17, K + f"dig/stone{i % 4 + 1}.ogg", .4) for i in range(6)], (t_one + 1.2, K + "liquid/lavapop.ogg", .5), (ag["e5"][0], K + "dig/grass4.ogg", .5), *[(a, E_ + ("portal.ogg" if i % 2 else "portal2.ogg"), .28) for i, a in enumerate((t_hil + .4, t_hil + 1.2, t_et - .3, t_et + .2))],
                *[(q["t0"] + 1 + i * .28, K + f"dig/{'grass' if i % 3 else 'stone'}{i % 4 + 1}.ogg", .3) for i in range(int((fin - q["t0"] - 1.2) / .28))]])


# ================================================================================================== T14 · EL HOYO DE TU JARDÍN Y LOS TRECE (p1_7, cierre_0)
def t14_tiempos():
    W = _W("T14"); a = W("cierre_0", "Thirteen") - .95
    return W("p1_7", "filled") + .12, {m: round(a + i * .085, 2) for i, (m, _, _) in enumerate(MU.T14FILA)}


def T14():
    T = Toma("T14"); W = _W("T14"); g = MU.T14G; F = g + 1; O = T.camOjo; fin = T.L(T.t1); t_tapa, sale = t14_tiempos(); Z = MU.T14Z; z1 = "cierre_0"
    t_for, t_gli, t_pro, t_13 = W("p1_7", "forgot"), W("p1_7", "glitch"), W("p1_7", "progress"), W(z1, "Thirteen")
    # cada uno se apaga cuando la voz dice su secreto; los que no se nombran, en el hueco siguiente (orden de la lista: 13 → 1)
    n = dict(phantom=W(z1, "baby", fin=True), creeper=W(z1, "gun", fin=True), zombie=W(z1, "man", fin=True), ghast=W(z1, "cat", fin=True), rabbit=W(z1, "pet", fin=True) + .06, enderman=W(z1, "world", fin=True) + .35)
    n["strider"] = (n["creeper"] + n["zombie"]) / 2 - .1; n["parrot"] = n["zombie"] + .3; n["iron_golem"] = n["zombie"] + .6; n["creaking"] = n["ghast"] + .4
    for i, m in enumerate(("warden", "ravager", "axolotl")): n[m] = n["rabbit"] + .45 + i * .38
    n = {k: round(v, 2) for k, v in n.items()}
    c = [mapa("T14"), zona("T14", "«that HOLE you found in your LAWN» → el jardín de una casa con un solo bloque que falta → principio 1", [t_tapa, *sale.values()], hondo=60)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#c9b9c4", densidad=[[0, .0015], [fin, .0015]])))
    ang = [[0, 118], [t_pro + 1, 128], [t_13 + 2, 160], [n["ghast"], 172], [fin, 186]]
    c.append(dict(tipo="astros_mc", ang=ang, ancho=.62, alto=.5, frente=55))
    # --- el jugador tapa el hoyo con tierra y se va a su casa
    c.append(dict(tipo="mob_mc", mob="player", id="tu", camina=[[-.6, 62.3, 83.6], [.75, 64.9, 82.6], [t_for - .25, 64.9, 82.6], [t_for + 3.2, 53.5, 86.6]], rumboK=[[0, 75], [.7, 88], [t_for - .25, 88], [t_for + .15, -70], [t_for + .4, -72]], ofrece=[[.5, 0], [.9, .5], [t_tapa - .12, .5], [t_tapa + .05, 1], [t_tapa + .3, 0]], t0=0, t1=t_for + 3.3,
                  mira=[dict(t0=.1, t1=t_for - .2, a=[66.5, g + .3, 82.5])], ancla="tu", vuelve="aquí es el espectador, no Samuel: la voz dice «you»", estrella="«the one you FILLED with DIRT» → el jugador se asoma al hoyo, lo tapa con tierra y se va → principio 1"))
    c.append(dict(tipo="bloque_mano", sigue="tu", bloque="dirt", k=[[0, 1], [t_tapa - .02, 1], [t_tapa, 0]]))
    # --- el enderman lo miraba desde la puerta de la cerca, con el bloque que falta en los brazos
    t_v = t_pro + 1.75
    c.append(dict(tipo="mob_mc", mob="enderman", id="ladron", x=66.5, z=73.2, y=F, rumbo=0, lleva="grass_block", t0=0, t1=t_v, mira=[dict(t0=.1, t1=t_gli, a=[66.5, g + .5, 82.5], max=.6), dict(t0=t_gli + .1, t1=t_v, a="camara", max=.6)], ancla="enderman",
                  estrella="«wasn't a GLITCH. It was PROGRESS» → el enderman estaba en la puerta de la cerca, con TU bloque en los brazos → principio 1"))
    # --- LOS TRECE
    esc = dict(phantom=1.25, creeper=1.15, strider=.85, zombie=1.1, parrot=1.9, iron_golem=.95, ghast=.52, creaking=.95, rabbit=2.1, warden=.95, ravager=.95, axolotl=1.7, enderman=1)
    X = dict(phantom=dict(aleteo=1.1, ojos=[[0, 1.4], [n["phantom"], 1.4], [n["phantom"] + .12, 0]]), creeper=dict(blanco=[[n["creeper"] - .5, 0], [n["creeper"] - .35, .5], [n["creeper"] - .2, 0], [n["creeper"] - .08, .6], [n["creeper"], 0]]),
             strider=dict(tiembla=1), zombie=dict(agresivo=True), parrot=dict(baila=.55), iron_golem=dict(flor=[[0, 0], [t_13, 0], [t_13 + .6, 1]]), rabbit=dict(tex="entity/rabbit/toast.png"), warden=dict(antenas=.6, late=dict(cada=1.0), ojos=[[0, 1], [n["warden"], 1], [n["warden"] + .12, 0]]), ravager=dict(boca=[[t_13, 0], [t_13 + .5, .7], [t_13 + 1.6, .2], [n["ravager"] - .5, .2], [n["ravager"] - .2, .8]]),
             creaking=dict(anims=[dict(a="creaking.sway", bucle=True)], ojos=[[0, 1], [n["creaking"], 1], [n["creaking"] + .12, 0]]), axolotl=dict(anims=[dict(a="axolotl.idle_floor", bucle=True)]), enderman=dict(lleva="grass_block", ojos=[[0, 1.3], [fin - .3, 1.6]]))
    lam = []
    for m, x0, an in MU.T14FILA:
        k = dict(X.get(m, {})); a = sale[m]; o = n[m]; y = F + 1; x = x0 + an / 2; z = Z + (1 if an > 1 else .5)
        for i in range(an): lam += [dict(en=[x0 + i, g + 1, Z + j], on=a + .3, off=o) for j in range(2 if an > 1 else 1)]
        if m == "phantom": k.update(vuelo=[[round(a - .5 + i * .5, 2), round(x + .25 * math.sin(i * .9), 2), round(F + 3.4 + .22 * math.sin(i * 1.3), 2), z] for i in range(24)], siempre=0, banco=0, cabeceo=0)
        elif m == "ghast": k.update(vuelo=[[round(a - .5 + i * .5, 2), x, round(F + 2.4 + .25 * math.sin(i * .8), 2), z] for i in range(24)], siempre=0, banco=0, cabeceo=0)
        else: k.update(x=x, z=z, y=y, rumbo=round((66 - x) * .9, 1))
        if m == "enderman": k.update(t0=round(max(a, t_v + .12), 2)); a = k["t0"]
        gris = [[o - .02, "#ffffff"], [o + .1, "#10131f"]]
        c.append(dict(tipo="mob_mc", mob=m, id="f_" + m, escala=esc[m], aparece=a, tinte=gris if m != "enderman" else [[o, "#ffffff"], [o + .1, "#30304a"]], vuelve="el reparto de la lista: los trece en fila", **({"t0": a} | k),
                      **({"ancla": "fila", "estrella": "«THIRTEEN mobs you thought you knew» → los trece protagonistas saltan a su lámpara en el orden de la lista → principio 1"} if m == "phantom" else {"estrella": "«the slow END of the WORLD» → solo queda el enderman con el bloque en los brazos; se apaga su lámpara y quedan sus ojos → principio 1"} if m == "enderman" else {})))
    c.append(dict(tipo="lamparas_mc", items=[{**q, "on": round(q["on"], 2)} for q in lam], estrella="«a baby, a gun, a sick man, a cat, a lost pet» → a cada secreto nombrado se apaga su lámpara y el mob queda a oscuras → principio 2"))
    for i, (x, ms) in enumerate(((52, ("phantom", "creeper")), (58, ("strider", "zombie", "parrot")), (64.5, ("iron_golem", "ghast")), (72, ("creaking", "rabbit", "warden")), (79.5, ("ravager", "axolotl", "enderman")))):   # la luz de las lámparas sobre los mobs, por tramos
        ap = max(n[q] for q in ms); c.append(dict(tipo="luz_mc", en=[x, F + 2.2, Z + 3.4], color="#ffc27a", radio=8, k=[[0, 0], [sale[ms[0]] + .3, 0], [sale[ms[0]] + .5, 2.2], [ap - .05, 2.2], [ap + .1, 0]], fase=i))
    c.append(dict(tipo="portal_mc", de=["ladron", "f_enderman"], n=30, tam=.1))
    c.append(dict(tipo="luz_mc", en=[81.4, F + 2.6, Z + 3.6], color="#ffc27a", radio=9, k=[[0, 0], [n["enderman"] - .05, 0], [n["enderman"] + .1, .8], [fin, .8]]))                 # rescoldo de su lámpara: el cierre no se va a negro
    c.append(dict(tipo="luz_mc", en=[83.6, F + 4.2, Z - 3.5], color="#a9c0ff", radio=14, k=[[0, 0], [W(z1, "slow") + .2, 0], [W(z1, "slow") + .8, 7], [fin, 9]], titila=0))        # contorno de luna por detrás
    b, gu, si, ca, pe, en = (n[q] for q in ("phantom", "creeper", "zombie", "ghast", "rabbit", "enderman"))
    cam = [O(0, (67.4, F + 6.9, 86.9), (65.3, F + .1, 82.7), 35), O(t_tapa + .1, (67.3, F + 6.0, 86.3), (65.5, F + .15, 82.6), 35), O(t_for - .1, (67.4, F + 5.2, 86.9), (65.6, F + .3, 82.3), 36), O(t_for + 1.0, (67.6, F + 2.7, 91), (65.6, F + 1.6, 76), 36), O(t_gli + .1, (67.2, F + 2.5, 90.4), (66.4, F + 1.9, 74), 31), O(t_pro + .9, (67.0, F + 2.4, 88.6), (66.4, F + 1.95, 74), 31),
           O(t_13 - .55, (69.2, F + 8.0, 91.5), (66.6, F + 2.2, 57), 37), O(t_13 + 1.4, (66.4, F + 6.2, 86.5), (65.9, F + 2.3, 57), 38), O(b - .45, (56, F + 3.8, 72.5), (56.2, F + 2.5, 57), 38), O(gu, (56.6, F + 3.6, 71.8), (57, F + 2.4, 57), 38), O(si, (60, F + 3.4, 72), (60.6, F + 2.5, 57), 38), O(ca - .1, (66, F + 3.6, 72.6), (66.2, F + 2.7, 57), 38), O(pe - .5, (71.2, F + 2.7, 67.4), (71.6, F + 2.0, 57), 35), O(pe + .15, (71.6, F + 2.7, 67.3), (72.0, F + 2.0, 57), 35),
           O(W(z1, "slow"), (78, F + 3.1, 71.5), (78.4, F + 2.4, 57), 37), O(W(z1, "world"), (80.6, F + 2.6, 67), (81.3, F + 2.5, 57), 36), O(fin, (81, F + 2.5, 64.4), (81.4, F + 2.55, 57), 36)]
    c.append(dict(tipo="apagon_mc", k=[[0, .56], [t_gli, .56], [t_13 + .5, 1], [W(z1, "slow"), 1], [W(z1, "slow") + .8, 1.9], [fin, 2.1]]))                                  # el sol del mediodía quemaba el pasto y la tierra
    T.escribe(c, cam, hora=[[0, "dia"], [t_pro + .5, "dia"], [t_13 + 1.5, "dorada"], [si, "dorada"], [W(z1, "slow") + .3, "noche"]], suelo=F, sol=[-40, 60, 55], desenfoque=[[0, 3], [t_for, 3], [t_gli, 3.5], [t_13 - .5, 1], [t_13 + 1, 1], [b, 2.5], [fin, 3]], aire=dict(nubesY=46, nubes=.7, solTam=.01, solK=.84))
    cuadros("T14", [4.79, 6.01, 6.92, 15.35, 17.3, 17.8, .05, .8, 1.6, t_tapa - .05, t_tapa + .3, t_for, t_for + .5, t_for + 1.0, t_gli + .1, t_pro + .3, t_pro + 1.2, t_v - .1, t_13 - .8, t_13 - .4, t_13 + .2, t_13 + 1.3, b - .4, b + .2, gu - .1, gu + .3, si - .1, si + .5, ca - .1, ca + .3, pe - .1, pe + .4, W(z1, "slow"), W(z1, "end", fin=True), W(z1, "world"), en + .3, fin - .05])
    mb = K + "mob/"
    sfx("T14", [(.15, K + "step/grass1.ogg", .4), (.5, K + "step/grass2.ogg", .4), (t_tapa, K + "dig/gravel1.ogg", .7), *[(t_for + .1 + i * .42, K + f"step/grass{i % 4 + 1}.ogg", .32 - i * .04) for i in range(5)], (t_gli - .7, mb + "endermen/idle2.ogg", .4), (t_v, mb + "endermen/portal.ogg", .45), (sale["enderman"] + .35, mb + "endermen/portal2.ogg", .35),
                *[(v, K + "dig/stone1.ogg", .22) for v in list(sale.values())[::2]], *[(v, K + "step/stone2.ogg", .6) for v in n.values()], (n["phantom"] - .3, mb + "phantom/flap3.ogg", .3)])


# ================================================================================================== T11 · EL RAVAGER HECHO DE VOCES (p3_1-7)
def T11():
    T = Toma("T11"); W = _W("T11"); g = MU.T11G; F = g + 1; O = T.camOjo; fin = T.L(T.t1); a = "p3_1"
    t_bull, t_pil, t_vil, t_lis, t_dy = W(a, "bull"), W(a, "pillagers"), W(a, "village"), W(a, "listen"), W(a, "dying")
    t_rav, d_rav = W("p3_2", "ravager"), W("p3_2", "ravager", fin=True) + .25
    t_p, t_len, d_p = W("p3_3", "pillager"), W("p3_3", "slowed"), W("p3_3", "percent", fin=True) + .3; d_pl = W("p3_3", "percent", fin=True) + 1.9
    t_same, t_only, t_files = W("p3_4", "same"), W("p3_4", "only"), W("p3_4", "files")
    t_v, t_ref, d_v = W("p3_5", "villager"), W("p3_5", "refusing"), W("p3_5", "trade", fin=True) + .2; d_vl = d_v + .95
    t_r2, t_br, d_br = W("p3_6", "ravager"), W("p3_6", "breathing"), W("p3_6", "breathing", fin=True) + .35
    t_e, t_too, t_arm, t_bea, t_voz, t_peo = W("p3_7", "evoker"), W("p3_7", "too"), W("p3_7", "armor"), W("p3_7", "beast"), W("p3_7", "voices"), W("p3_7", "people")
    PI_, VI, EV = (56.3, 61.5), (71.7, 61.8), (56.6, 62.2); BOCA = [64, F + 1.25, 64.1]
    c = [mapa("T11"), zona("T11", "«the pillagers ride into your VILLAGE» → plaza de una aldea saqueada, con casas ardiendo → principio 1", [], hondo=60)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#8a6a62", densidad=[[0, .002], [fin, .002]])))
    c.append(dict(tipo="astros_mc", ang=[[0, 163], [t_same, 176], [fin, 188]], frente=24, ancho=.8, alto=.55, tamSol=170))
    # --- la carga: el ravager viene por la calle con su jinete y se planta en el disco
    ti, tf = t_bull - 1.0, t_vil + .55; zi = 33.0; rz = lambda t: zi + (62 - zi) * (lambda x: x * x * (3 - 2 * x))(min(1, max(0, (t - ti) / (tf - ti))))  # noqa: E731
    cab = [[0, .3], [ti - .1, 1], [ti + .3, .5], [tf, .5], [tf + .5, 1], [t_lis, .25], [fin, .25]]
    c.append(dict(tipo="mob_mc", mob="ravager", id="rav", camina=[[ti, 64, zi], [tf, 64, 62]], rumbo=0, rumboK=[[0, 24], [ti - .2, 14], [ti + .5, 0], [t_rav, 0], [t_rav + .4, 12]], respira=1, cabecea=cab, boca=[[0, 0], [ti - .3, 0], [ti, .5], [ti + .5, .1], [d_rav - .05, .05], [d_rav + .15, 1], [d_rav + 1.1, .8], [d_rav + 1.5, .3]], dano=[round(d_rav, 2)], muere=round(d_rav + 1.25, 2),
                  mira=[dict(t0=t_lis - .2, t1=d_rav + .2, a="camara", max=.5)], ancla="ravager", estrella="«a big, angry BULL that the pillagers RIDE into your village» → el ravager embiste por la calle con su jinete y se planta frente a la cámara → principio 1"))
    c.append(dict(tipo="mob_mc", mob="pillager", id="jin", camina=[[ti, 64, zi - .15], [tf, 64, 61.85]], yk=[[0, F + 1.5]], rumboK=[[0, 24], [ti - .2, 14], [ti + .5, 0]], sentado=1, ballesta=1, sinSombra=True, t1=tf + .35, vuelve="el jinete es el pillager que se oye después"))
    c.append(dict(tipo="mob_mc", mob="pillager", id="pil", t0=round(tf + .35, 3), camina=[[tf + .35, 64, 61.85], [tf + 1.0, 60.4, 62], [t_dy + 1.2, *PI_], [d_vl - 3.2, *PI_], [d_vl + .5, 47, 63]], yk=[[tf + .35, F + 1.5], [tf + .55, F + 1.75], [tf + 1.0, F]], rumboK=[[tf + .35, 0], [tf + .6, -85], [t_dy + .8, -85], [t_dy + 1.3, 22], [t_len, 22], [t_len + .5, 40], [d_vl - 3.3, 40], [d_vl - 2.9, -85]], sentado=[[tf + .35, 1], [tf + .6, 0]], ballesta=1,
                  dano=[round(d_p, 2), round(d_pl, 2)], mira=[dict(t0=t_p - .4, t1=t_len, a="camara", max=.7)], ancla="pillager", vuelve="se bajó del ravager", estrella="«this is a PILLAGER, one of the raiders who ride it» → el jinete ya está en el suelo con su ballesta y grita su propia onda → principio 1"))
    c.append(dict(tipo="item_mano", sigue=["jin", "pil"], hueso="right_arm", tex="crossbow_standby", pos=[.5, -12.5, 1.4], rot=[0, 0, 135], tam=.85))
    # --- el segundo ravager: aparece de la nube de humo y abre la boca con la voz de los demás
    b2 = [[t_len, 0], [d_pl + .1, 0], [d_pl + .5, 1], [d_pl + 1.9, .85], [d_pl + 2.4, .05], [t_same, .05], [t_same + .3, .8], [t_same + 1.2, .1], [d_vl, .05], [d_vl + .35, .8], [d_vl + 1.1, .7], [d_vl + 1.4, .05], [d_br, .1], [d_br + .7, .55], [d_br + 1.4, .15], [d_br + 2.1, .5], [d_br + 2.6, .1], [t_too, .1], [t_too + .8, .6], [t_arm, .25], [t_bea, .3], [t_bea + .5, 1], [fin, .9]]
    c.append(dict(tipo="mob_mc", mob="ravager", id="rav2", x=64, z=62, y=F, t0=round(t_len - .1, 2), aparece=round(t_len - .1, 2), rumboK=[[t_len, -28], [t_only, -28], [t_only + .8, 0], [t_v, 0], [t_v + .8, 26], [d_vl + 1.2, 26], [t_r2, 10], [t_e - .4, 10], [t_e + .3, -30]], respira=[[t_len, .8], [t_br - .2, 1], [t_br, 2.4], [d_br + 2.4, 2.4], [d_br + 3, 1]], boca=b2, vuelve="el ravager otra vez en el disco: ahora le entran las voces",
                  mira=[dict(t0=t_r2 - .1, t1=t_e - .3, a="camara", max=.5)], estrella="«slowed down to seventy percent… it's the SAME SCREAM» → la onda del pillager entra en la boca del ravager y él la suelta más grande y más lenta → principio 2"))
    ne = "#ffffff"
    c.append(dict(tipo="mob_mc", mob="villager", id="ald", camina=[[t_only - .3, 69.2, 50], [t_v + .2, *VI]], t0=round(t_only - .3, 2), aparece=round(t_only - .3, 2), rumboK=[[t_only, 0], [t_only + .6, 0], [t_only + .8, 12], [t_v - .2, 12], [t_v + .3, -14], [d_vl + 2, -14]], t1=t_e - .2, tinte=[[t_only, "#15131c"], [t_files, "#15131c"], [t_v, ne]], niega=[[t_ref - .2, 0], [t_ref + .1, 1], [d_vl + .9, 1], [d_vl + 1.3, 0]], ancla="aldeano",
                  estrella="«this is a VILLAGER, REFUSING a trade» → sale de la oscuridad y niega con la cabeza → principio 1"))
    c.append(dict(tipo="mob_mc", mob="evoker", id="evo", camina=[[t_only - .1, 60.6, 50.5], [d_br - .3, 60.6, 50.5], [d_br + .02, 60.6, 50.6]], t0=round(t_only - .1, 2), t1=t_r2, aparece=round(t_only - .1, 2), rumbo=0, tinte="#15131c", brazos="cruzados"))
    c.append(dict(tipo="mob_mc", mob="evoker", id="evo2", x=EV[0], z=EV[1], y=F, rumbo=26, t0=round(t_e - 1.2, 2), brazos="cruzados", conjura=[[t_e - .1, 0], [t_e + .3, 1], [fin, 1]], ancla="evoker", vuelve="es el que estaba a oscuras al fondo", mira=[dict(t0=t_e, t1=t_too + .3, a="camara", max=.6)], estrella="«there's an EVOKER in there too» → levanta los brazos y su voz también entra al ravager → principio 1"))
    for i, (z0, x1, z1, d) in enumerate(((49, 47.5, 55.5, 0), (47, 48.5, 53, .55))):                                               # detrás del saqueador, dos aldeanos corren a esconderse
        c.append(dict(tipo="mob_mc", mob="villager" if i == 0 else "villager_baby", id=f"huye{i}", camina=[[t_p + .7 + d, 60.5, z0], [t_len - .3 + d, x1, z1]], t0=round(t_p + .7 + d, 2), t1=t_len + .3 + d, vuelve="los aldeanos de la aldea que asaltan", **({"estrella": "«one of the RAIDERS» → detrás del pillager los aldeanos corren a esconderse → principio 1"} if i == 0 else {})))
    # --- las ondas de voz
    gr, am, ma, mo = "#d8dce6", "#ff5a3c", "#7be08a", "#c58bff"
    def ondas(t0, n, cada, dur, de, a_, r, col, **k): return [dict(t=round(t0 + i * cada, 3), dur=dur, de=list(de), a=list(a_), r=r, c=col, **k) for i in range(n)]
    c.append(dict(tipo="anillos_voz", origen=BOCA, items=ondas(d_rav + .05, 7, .24, .95, [63.2, F + 1.0, 64.0], [59.4, F + 2.6, 65.0], [.12, .8], [am, "#ffb27a"], ruido=[.3, .9]), n=44, tam=.07, t0=round(d_rav, 3), semilla=5, vuelve="el grito se ve como anillo de onda en todo el video", estrella="«let's listen to one DYING» → el grito sale en anillos rojos, se pone rojo y cae de lado como en el juego → principio 1"))
    Pm = [PI_[0] + .2, F + 1.62, PI_[1] + .55]; Vm = [VI[0] - .2, F + 1.6, VI[1] + .6]; Em = [EV[0] + .3, F + 1.62, EV[1] + .55]; B2 = [63.3, F + 1.2, 63.8]; B3 = [64.8, F + 1.2, 63.8]
    Pm[1] -= .25; Vm[1] -= .25; Em[1] -= .25                                      # la boca, no los ojos
    c.append(dict(tipo="anillos_voz", origen=Pm, items=ondas(d_p, 6, .15, .55, Pm, [59.4, F + 1.9, 63.6], [.1, .75], [gr, gr], ruido=[.2, .3]) + ondas(d_pl, 6, .3, 1.2, Pm, B2, [.12, .62], [gr, am], ruido=[.1, .1]) + ondas(d_pl + .7, 5, .34, 1.3, [65.0, F + 1.1, 63.9], [68.2, F + 2.7, 64.6], [.14, .85], [am, "#ffb27a"], ruido=[.2, .8]) + ondas(t_same - .1, 4, .28, 1.0, Pm, [60.1, F + 1.9, 64.4], [.12, .9], [am, am], ruido=[.2, .5]) + ondas(t_same - .1, 4, .28, 1.0, [65.0, F + 1.1, 63.9], [68.2, F + 2.5, 64.6], [.12, .7], [am, am], ruido=[.2, .5]),
                  n=40, tam=.06, t0=round(d_p, 3), semilla=12, vuelve="la voz del pillager", estrella="«first at normal speed, then SLOWED down» → anillos cortos y rápidos; luego los mismos, el doble de lentos, hasta la boca del ravager → principio 2"))
    c.append(dict(tipo="anillos_voz", origen=Vm, items=ondas(d_v, 3, .16, .55, Vm, [69.6, F + 1.9, 63.6], [.1, .7], [ma, ma], ruido=[.15, .3]) + ondas(d_vl, 4, .27, .95, Vm, B3, [.12, .6], [ma, am], ruido=[.1, .1]) + ondas(d_br, 5, .5, 1.5, [65.0, F + 1.1, 64.1], [66.9, F + 1.8, 64.6], [.1, .42], [am, "#ffb27a"], ruido=[.05, .25]), n=40, tam=.06, t0=round(d_v, 3), semilla=18, vuelve="la voz del aldeano"))
    c.append(dict(tipo="anillos_voz", origen=Em, items=ondas(t_too - .1, 6, .32, 1.6, Em, B2, [.14, .6], [mo, am], ruido=[.1, .15]) + ondas(t_voz - .6, 5, .3, 1.5, Em, B2, [.14, .6], [mo, am], ruido=[.1, .15]) + ondas(t_voz - .5, 5, .3, 1.5, [58, F + 4.6, 60], B2, [.14, .6], [gr, am], ruido=[.1, .15]) + ondas(t_voz - .35, 5, .3, 1.5, [61, F + .7, 66.4], B2, [.14, .6], [ma, am], ruido=[.1, .15]), n=36, tam=.06, t0=round(t_too - .1, 3), semilla=27, vuelve="todas las voces juntas",
                  estrella="«the beast speaks with the VOICES OF PEOPLE» → las ondas gris, verde y morada entran a la misma boca → principio 2"))
    # --- fuego, humo y nubes de muerte/aparición
    fu = json.load(open(os.path.join(AQUI, "voxel", "T11_fuego.json"))); c.append(dict(tipo="fuego_mc", items=[dict(en=q, alto=1 + .4 * (i % 3) / 2) for i, q in enumerate(fu)]))
    hu = fu[::max(1, len(fu) // 9)][:9]
    em = [dict(en=[q[0] + .5, q[1] + 1, q[2] + .5], t0=-6, t1=fin + 1, n=9, tex="big_smoke", cuadros=12, vida=4.4, vel=[.5, 1.5, 0], caos=.22, area=[.6, .2, .6], tam=1.7, crece=1.1, color="#4a4444", op=.75) for q in hu]
    em += [dict(en=[q[0] + .5, q[1] + .6, q[2] + .5], t0=-2, t1=fin + 1, n=5, tex="flame", vida=1.7, vel=[.3, 1.6, .1], caos=.5, area=[.5, .3, .5], tam=.22, suma=True) for q in hu]
    nube = lambda t, q, n=34: dict(en=q, t0=t, n=n, tex="generic", cuadros=8, alreves=True, vida=.9, vel=[0, .7, 0], caos=1.6, area=[1.1, .8, 1.1], tam=.62, frena=2.5, color="#f1efe9")  # noqa: E731
    em += [nube(round(d_rav + 2.2, 2), [65.2, F + .8, 62]), nube(round(t_len - .15, 2), [64, F + 1.2, 62], 44), nube(round(t_only - .35, 2), [69.2, F + 1, 50.6], 12), nube(round(t_only - .15, 2), [60.6, F + 1, 51.1], 12)]
    em += [dict(en=[64, F + .2, rz(ti + (tf - ti) * k) - .8], t0=round(ti + (tf - ti) * k, 2), n=9, tex="generic", cuadros=8, alreves=True, vida=1.0, vel=[0, .5, -.4], caos=1.0, area=[1, .1, .5], tam=.55, frena=2, color="#9c8468") for k in [.12 + .062 * i for i in range(14)]]
    em += [dict(en=[EV[0] + s, F + 2.35, EV[1] + .1], t0=round(t_e + .15, 2), t1=fin, n=16, tex="generic", cuadros=8, alreves=True, vida=.8, vel=[0, .5, 0], caos=.4, area=[.12, .12, .12], tam=.22, color="#b07bff", suma=True) for s in (-.75, .75)]
    c.append(dict(tipo="motas_mc", em=em))
    for q, col, k in (((54.5, F + 2.6, 63.8), "#ffc27a", [[t_p - 1.4, 0], [t_p - .8, 3.4], [d_vl - 3.4, 3.4], [d_vl - 2.8, 0]]), ((71.6, F + 2.8, 64), "#ffc27a", [[t_files, 0], [t_v, 3.4], [d_vl + 1.2, 3.4], [d_vl + 2, .6]]), ((56.6, F + 2.8, 64.4), "#c79bff", [[t_e - .3, 0], [t_e + .3, 3.6], [fin, 3.6]]), ((64.6, F + 2.7, 66), "#ffb27a", [[0, 0], [t_rav - .6, 0], [t_rav, 2.4], [fin, 2.4]])):
        c.append(dict(tipo="luz_mc", en=list(q), color=col, radio=9, k=[[round(x, 3), y] for x, y in sorted(k)]))
    for i, q in enumerate(((52, F + 6, 47), (54, F + 6, 31), (61, F + 3, 49), (69, F + 3, 47))): c.append(dict(tipo="luz_mc", en=list(q), color="#ff7a30", radio=17, k=[[0, 3.2], [t_only - .4, 3.2], [t_only, 5], [fin, 5]], fase=i * 1.7, titila=.35))
    cam = [O(0, (61.2, F + 1.3, zi + 5.4), (64.3, F + 1.75, zi), 40), O(ti, (61.4, F + 1.1, zi + 6.3), (64, F + 1.6, zi), 42), *[O(ti + (tf - ti) * k, (61.4 + 1.2 * k, F + 1.0 + .7 * k, rz(ti + (tf - ti) * k) + 6.8 + .6 * k), (64, F + 1.35 + .35 * k, rz(ti + (tf - ti) * k)), 43) for k in (.2, .35, .5, .65, .8, 1)],
           O(t_lis, (62.4, F + 1.9, 69.9), (63.4, F + 1.2, 62), 41), O(t_rav - .5, (64.9, F + 1.9, 69.8), (64, F + .75, 62.2), 38), O(d_rav + 2.3, (65.2, F + 1.8, 69.2), (64.2, F + .5, 62.2), 38),
           O(t_p - .3, (58.6, F + 1.9, 66.9), (56.9, F + 1.25, 61.5), 34), O(W("p3_3", "normal"), (57.8, F + 1.8, 66.6), (56.8, F + 1.2, 61.5), 33), O(t_len + .4, (60.9, F + 2.2, 71.9), (60.3, F + .65, 62), 40), O(d_pl + 2.4, (60.0, F + 2.0, 71.5), (60.3, F + .6, 62), 40), O(t_same + 1.0, (60.4, F + 2.0, 71.2), (60.4, F + .9, 62), 40),
           O(t_only + .6, (63.4, F + 4.4, 73.5), (64.6, F + 1.9, 54), 41), O(t_files, (65.4, F + 4.0, 72.2), (65.6, F + 1.6, 55), 40), O(t_v + .5, (70.2, F + 1.9, 67.2), (71.4, F + 1.25, 61.8), 34), O(d_v - .3, (70.0, F + 1.9, 67.4), (71.0, F + 1.0, 61.8), 35), O(d_v + .35, (68.2, F + 2.0, 71), (67.9, F + .6, 62), 40), O(d_vl + 1.2, (67.8, F + 2.0, 71), (67.9, F + .6, 62), 40),
           O(t_r2 + .2, (66.4, F + 1.7, 67.8), (64.2, F + 1.0, 62.4), 37), O(d_br + 2.4, (65.8, F + 1.6, 68.4), (64.4, F + 1.3, 62.5), 40), O(t_e + .25, (60.6, F + 2.0, 72.1), (60.3, F + 1.05, 62), 32), O(fin, (60.1, F + 1.8, 71.6), (60.3, F + 1.05, 62), 32)]
    T.escribe(c, cam, hora=[[0, "dorada"], [t_same, "dorada"], [t_only + 1.2, "noche"]], suelo=F, sol=[-45, 34, 30], desenfoque=[[0, 3], [ti + .5, 1.5], [t_rav, 3], [t_only, 1], [t_v, 3.5], [t_r2, 4], [fin, 3]], aire=dict(nubesY=44, nubes=0, solTam=.01))
    cuadros("T11", [.05, 1.0, ti + .3, t_bull + .3, ti + (tf - ti) * .5, t_pil + .4, t_vil, tf + .2, tf + .55, tf + .9, t_lis + .3, t_dy + .3, t_rav, d_rav + .1, d_rav + .7, d_rav + 1.5, d_rav + 1.9, d_rav + 2.3, t_p, W("p3_3", "normal"), t_len, t_len + .5, d_p + .2, d_p + .7, d_pl + .5, d_pl + 1.4, d_pl + 2.2, t_same + .4, t_only, t_only + .7, t_files, t_v + .1, t_ref + .4, d_v + .2, d_vl + .3, d_vl + .9, t_r2, d_br + .1, d_br + .8, d_br + 2, t_e, t_e + .4, t_too + .6, t_arm + .3, t_bea + .5, t_voz + .3, t_peo + .3, fin - .1])
    m = K + "mob/ravager/"; lib = [(0, t_lis + .6), (t_p - .9, t_len + 1), (t_same, t_v - .3), (t_r2 - .8, t_br)]                    # fuera de los sonidos demo
    sfx("T11", [(.3, m + "idle1.ogg", .45), (ti - .15, m + "idle4.ogg", .4), *[(ti + .35 + i * .3, m + f"step{i % 5 + 1}.ogg", .7) for i in range(int((tf - ti - .3) / .3))], (tf + .1, K + "dig/gravel1.ogg", .4), (tf + 1.0, K + "step/stone1.ogg", .5), *[(tf + 1.4 + i * .36, K + f"step/stone{i % 4 + 1}.ogg", .28) for i in range(3)],
                *[(x, K + "block/campfire/crackle" + str(i % 6 + 1) + ".ogg", .5) for i, x in enumerate(q + j * 1.3 for q, z in lib for j in range(int((z - q) / 1.3)))], (t_len - .1, K + "dig/stone3.ogg", .4), (t_e + .1, K + "mob/evocation_illager/prepare_summon.ogg", .3)])


# ================================================================================================== T12 · 1 ENTRE 1 200 (p2_1-5)
BANCO = dict(cols=40, filas=30, x0=43.0, dx=1.077, z0=44.0, dz=1.13, y0=10.6, sube=.24)     # 40 x 30 = 1 200 lugares


def T12():
    T = Toma("T12"); W = _W("T12"); O = T.camOjo; fin = T.L(T.t1); q = BANCO; SUP = MU.T12S
    def lugar(k, f): return q["x0"] + k * q["dx"], q["y0"] + q["sube"] * (q["filas"] - 1 - f), q["z0"] + f * q["dz"]  # noqa: E704
    AZ = (22, 28); PA, PB, PC = (24, 29), (26, 29), (25, 29); xa, ya, za = lugar(*AZ); (ax, ay, az), (bx, by, bz), (cx, cy, cz) = lugar(*PA), lugar(*PB), lugar(*PC)
    t_bl, t_ra, t_br, t_one, t_bal, t_cou = W("p2_1", "blue"), W("p2_1", "rarest"), W("p2_1", "breed"), W("p2_1", "chance") - .2, W("p2_2", "balance"), W("p2_2", "count")
    t_ax, t_mil, t_left, t_wh = W("p2_3", "axolotl"), W("p2_3", "thousand"), W("p2_3", "left"), W("p2_3", "whole"); t_ho, t_ca, t_xo, t_ci, t_al, t_go = W("p2_4", "home"), W("p2_4", "canals"), W("p2_4", "Xochimilco"), W("p2_4", "City"), W("p2_4", "almost"), W("p2_4", "gone", fin=True)
    t_b2, t_two, t_hope, t_odds, t_ent = W("p2_5", "breed"), W("p2_5", "two"), W("p2_5", "blue"), W("p2_5", "odds"), W("p2_5", "entire")
    t_sale, t_entra = t_ho - .5, t_al - .55                                # la cámara cruza la superficie (y 23.9) justo en esas llaves
    esc = .74; idle = [dict(a="axolotl.idle_underwater", bucle=True)]; nada = [dict(a="axolotl.swim", bucle=True)]; tx = lambda n: f"entity/axolotl/axolotl_{n}.png"  # noqa: E731
    c = [mapa("T12"), zona("T12", "«the canals of XOCHIMILCO» → chinampas con ahuejotes y cempasúchil, trajineras y los volcanes; debajo, la laguna → principio 1", [], hondo=60),
         zona("T12c", "«the CANALS» → la laguna se vuelve una cuadrícula de chinampas con canales angostos → principio 2", [], hondo=60, id="chinampas", op=[[0, 0], [t_sale + .05, 0], [t_sale + .06, 1], [t_entra - .06, 1], [t_entra - .05, 0]]),
         zona("T12b", "«their last HOME» → una trajinera cruza por encima de los ajolotes → principio 1", [], hondo=60, id="trajinera", mueve=dict(x=[[0, -14], [t_ho - .6, -9], [t_go, 9], [fin, 16]], y=[[i * .5, round(.07 * math.sin(i * .9), 3)] for i in range(int(fin * 2) + 2)]))]
    c.append(dict(tipo="ambiente", niebla=dict(color="#c9ddf2", densidad=[[0, .0014], [fin, .0014]])))
    luz = [[0, 1], [t_wh - .7, 1], [t_wh - .1, 0], [t_ho - .85, 0], [t_ho - .2, 1], [t_al - .7, .95], [t_go, .1], [t_two - .3, .22], [fin, .1]]
    c.append(dict(tipo="agua_mc", sup=SUP, color="#2f8fc0", hondo="#03101c", k=luz, tinte=.24, bruma=.42, densidad=.011, sigue="ambiente de la escena"))
    c.append(dict(tipo="apagon_mc", k=[[t, .1 + .64 * v] for t, v in luz[:4]] + [[t_sale, .74], [t_sale + .3, 1], [t_entra - .2, 1], [t_entra, .74], [t_go, .2], [t_two - .3, .34], [fin, .24]]))
    # plantillas de pose (bajo el mundo): el cardumen copia de ellas
    pl = [f"p{i}" for i in range(6)]
    for i, k in enumerate(pl): c.append(dict(tipo="mob_mc", mob="axolotl", id=k, x=20.5 + i * 3, z=20.5, y=-40, escala=esc, sinSombra=True, anims=[dict(a="axolotl.idle_underwater" if i % 2 else "axolotl.swim", bucle=True, vel=round(.8 + .13 * i, 2), desde=round(i * .37, 2))], vuelve="plantilla de pose del cardumen, fuera de cuadro"))
    # EL AZUL
    c.append(dict(tipo="mob_mc", mob="axolotl", id="azul", tex=tx("blue"), vuelo=[[round(i * .6, 2), round(xa + .06 * math.sin(i * .7), 3), round(ya + .1 * math.sin(i * .5), 3), za] for i in range(int(fin / .6) + 3)], siempre=0, banco=0, cabeceo=0, escala=[esc][0], anims=idle, ancla="azul", sinSombra=True, icono="axolotl_blue.png",
                  enciende=[dict(h=["body"], op=[[0, 0], [t_wh - .5, 0], [t_wh, .45], [t_ho - .7, .45], [t_ho - .2, 0], [t_go - .6, 0], [t_go, .55], [t_odds, .6], [t_ent, .9], [fin, .9]], color="#3f63ff")], estrella="«the BLUE ONE is the rarest thing you can breed» → el ajolote azul, de frente y solo → principio 1"))
    # los padres: se encuentran, corazones, nace una cría que NO es azul… y otra, y otra
    def pareja(i, a, b, fr, t0, tj, tb, t1, na, nb, ba, **k):                                       # entran por detrás de la cámara, no cruzan frente al azul
        z = az + 3.2; y = ay + .5; xm = (a + b) / 2
        c.append(dict(tipo="mob_mc", mob="axolotl", id=f"pa{i}", tex=tx(na), vuelo=[[t0, xm + .3, y + 1.3, z + 7], [tj, xm - .72, y, z], [tb + .9, xm - .72, y, z], [t1, a, ay, az]], arranca=True, frena=True, siempre=None, rumboK=[[t0, 172], [tj - .5, 150], [tj, 90], [tb + .8, 90], [tb + 1.6, 0]], banco=.2, escala=esc, anims=nada, t0=round(t0, 2), sinSombra=True, **k))
        c.append(dict(tipo="mob_mc", mob="axolotl", id=f"pb{i}", tex=tx(nb), vuelo=[[t0, xm + 3.6, y + 1.3, z + 7], [tj, xm + .72, y, z], [tb + .9, xm + .72, y, z], [t1, b, by, bz]], arranca=True, frena=True, rumboK=[[t0, -172], [tj - .5, -150], [tj, -90], [tb + .8, -90], [tb + 1.6, 0]], banco=.2, escala=esc, anims=nada, t0=round(t0, 2), sinSombra=True, vuelve="el otro de la pareja"))
        c.append(dict(tipo="mob_mc", mob="axolotl", id=f"cr{i}", tex=tx(ba), vuelo=[[tb, xm, y + .1, z + .15], [tb + .9, xm, y + .35, z + .3], [t1, cx, cy, cz]], siempre=0, banco=0, cabeceo=0, escala=[esc * .5, esc * .5][0], aparece=round(tb, 2), t0=round(tb, 2), anims=nada, sinSombra=True, vuelve="la cría: nunca sale azul"))
        return [dict(en=[xm + s * .35, y + .55, z + .2], t0=round(tj + .1 + j * .22, 2), n=1, tex="heart", vida=1.0, vel=[s * .3, .7, 0], caos=.5, area=[.3, .15, .1], tam=.22, frena=1.2) for j in range(3) for s in (-1, 1)] + [dict(en=[xm, y + .2, z + .2], t0=round(tb, 2), n=8, tex="bubble", vida=.9, vel=[0, 1.1, 0], caos=1.0, area=[.2, .2, .2], tam=.16, frena=1)]
    em = pareja(1, ax, bx, 1, t_ra - .6, t_br - .1, t_br + .75, t_one + 3.0, "lucy", "wild", "gold", estrella="«the rarest thing you can BREED» → una pareja se junta, salen corazones y nace una cría… que no es azul → principio 1")
    c[-3]["t1"] = c[-2]["t1"] = c[-1]["t1"] = round(t_al, 2)
    em += pareja(2, ax, bx, 1, t_b2 - .7, t_two + .5, t_hope + .25, fin + 1, "cyan", "lucy", "wild", ancla="pareja")
    # LOS 1 200
    c.append(dict(tipo="banco_mc", de=pl, **q, huecos=[list(AZ), list(PA), list(PB), list(PC)], tex=[tx(k) for k in ("lucy", "wild", "gold", "cyan")], semilla=12, items=[dict(t=round(x, 2), que=q_) for x, q_ in ((t_one - .1, "nacen los primeros"), (t_one + 2.6, "van 300"), (t_bal, "van 800"), (t_cou, "la cuadrícula se completa: 1 200"), (t_wh - .1, "todo se apaga menos ellos"), (t_al - .35, "se apagan por bandas"), (t_odds - .1, "vuelven a encenderse"))], nace=dict(t=round(t_one - .1, 2), dur=round(t_cou - t_one - .4, 2), de=[ax, az]), apaga=dict(t=round(t_al - .35, 2), dur=round(t_go - t_al + .1, 2), de=[xa, za], bandas=9),
                  vuelve=dict(t=round(t_odds - .1, 2), dur=round(t_ent - t_odds + .5, 2), de=[xa, za], k=.5), brillo=[[0, .05], [t_wh - .7, .05], [t_wh - .1, .5], [t_ho - .7, .5], [t_ho - .2, .05], [t_al - .7, .1], [t_al - .3, .4], [t_odds, .4], [t_ent, .22], [fin, .22]], ancla="banco",
                  estrella="«ONE chance in one thousand two hundred… it's a COUNT» → nacen de uno en uno hasta llenar la cuadrícula: 40 x 30 = 1 200 ajolotes contables y uno solo azul; en «almost gone» se apagan por bandas → principio 2"))
    # sobre el agua, uno silvestre nada junto a la orilla mientras se ve Xochimilco
    c.append(dict(tipo="mob_mc", mob="axolotl", id="canal", tex=tx("wild"), vuelo=[[t_ho - .9, 60.5, SUP + .6, 97.5], [t_ca, 62, SUP + .62, 95], [t_ci - .4, 65.2, SUP + .6, 90.5], [t_al - .2, 66.5, SUP + .56, 84]], anims=nada, escala=1.7, banco=.1, t0=round(t_ho - .9, 2), t1=round(t_al - .1, 2), sinSombra=True, vuelve="el ajolote silvestre en su canal", estrella="«Their last HOME is the canals» → un ajolote pardo cruza a flor de agua, con la trajinera detrás → principio 1"))
    em += [dict(en=[64 + dx, 11, z], t0=-3, t1=fin + 1, n=16, tex="bubble", vida=6, vel=[0, 1.7, 0], caos=.35, area=[9, 1, 6], tam=.17, op=.8) for dx, z in ((-12, 60), (12, 60), (0, 80), (-10, 84), (12, 84))]
    em += [dict(en=[xa, ya + .3, za + .1], t0=round(t_odds, 2), t1=fin + 1, n=22, tex="glow", vida=1.1, vel=[0, .35, .1], caos=.7, area=[.55, .25, .35], tam=.34, suma=True, color="#4f78ff", op=.8)]     # halo azul: es el único
    for x0, z0, t0_ in ((64.3, 105, t_sale), (65.4, 102.5, t_entra)):                              # el agua que se abre delante del lente al cruzar la superficie
        em += [dict(en=[x0, SUP + .85, z0 - 1.5], t0=round(t0_ - .13 + i * .035, 3), n=26, tex=tx_, vida=.42, vel=[0, .9, 0], caos=1.6, area=[1.3, .35, .3], tam=.3, op=.95, **k_) for i in range(4) for tx_, k_ in (("bubble", {}), ("splash", dict(cuadros=4)))]
    c.append(dict(tipo="motas_mc", em=em))
    c.append(dict(tipo="luz_mc", en=[xa, ya + 1.6, za + 1.6], color="#8fa8ff", radio=6, k=[[0, 1.6], [t_one, 1.2], [t_one + 1, 0], [t_go - .5, 0], [t_go, 3], [fin, 3]]))
    zz = az + 3.2
    cam = [O(0, (xa + 1.1, ya + .6, za + 3.4), (xa + .1, ya + .24, za), 32), O(t_ra, (xa + .6, ya + .5, za + 2.6), (xa + .05, ya + .24, za), 32), O(t_br - .1, (ax + 1.0, ay + 1.35, zz + 5.0), (ax + 1.05, ay + .75, zz), 34), O(t_br + 1.0, (ax + 1.1, ay + 1.4, zz + 4.8), (ax + 1.05, ay + .8, zz), 34),
           O(t_one + 1.4, (ax - .5, ay + 4.2, zz + 10), (ax - .6, ay + 1.0, az - 4), 44), O(t_one + 3.6, (65, 20.2, 95), (64.4, 14.2, 66), 50), O(t_cou, (64.4, 21.6, 103.5), (64, 13.4, 64), 50), O(t_cou + .7, (64, 21.6, 103), (64, 13.4, 64), 50),
           O(t_ax - .1, (56.5, 15.0, 85.5), (60, 13.3, 70), 44), O(t_ax + 1.0, (60.5, 14.4, 83.5), (62.5, 13.0, 70), 44), O(t_mil + .2, (64.2, 21.4, 102), (64, 15.4, 64), 50), O(t_wh + .9, (64.2, 21.6, 104), (64, 15.4, 64), 50),
           O(t_sale - .12, (64.3, 23.0, 105), (64.2, 20.9, 60), 48), O(t_sale + .1, (64.3, 24.7, 105), (64.2, 22.0, 60), 48), O(t_ca - .1, (64.4, 27.4, 106), (64.4, 24.0, 68), 48), O(t_xo + .7, (64.8, 34.5, 107), (64.4, 22.0, 70), 48), O(t_ci + .5, (65.2, 32.5, 105), (64.8, 21.5, 72), 47), O(t_entra - .1, (65.4, 24.7, 102.6), (65, 18.6, 70), 48), O(t_entra + .1, (65.4, 23.0, 102.3), (65, 17.4, 70), 48), O(t_al - .1, (65.5, 20.6, 100), (65, 13.2, 66), 48), O(t_go - .3, (66.4, 17.4, 93), (66.2, 12.4, 72), 44), O(t_b2 - .4, (xa + 1.0, ya + .9, za + 6.2), (xa + .2, ya + .3, za), 36),
           O(t_two + .5, (ax + .9, ay + 1.5, zz + 5.6), (ax + .3, ay + .7, zz), 36), O(t_hope + .7, (ax + .8, ay + 1.5, zz + 5.0), (ax + .5, ay + .75, zz), 36), O(t_ent - .1, (xa + .5, ya + 2.9, za + 8.2), (xa, ya + .55, za - 3), 42), O(fin, (xa + .2, ya + 4.4, za + 11.5), (xa - .1, ya + .9, za - 5), 44)]
    T.escribe(c, cam, hora="dia", suelo=11, sol=[-38, 60, 42], desenfoque=[[0, 3.5], [t_br + 1, 3.5], [t_one + 2, 1], [t_wh, 1], [t_ca, 1], [t_go, 1.5], [t_b2, 3], [t_hope + .7, 3], [t_ent, 1], [fin, 1]], aire=dict(nubesY=52, nubes=.8, solTam=.01))
    cuadros("T12", [.05, t_bl, t_ra, t_br - .3, t_br + .3, t_br + .9, t_one, t_one + .5, t_one + 1.4, t_one + 2.5, t_one + 3.6, t_bal, t_cou, t_cou + .6, t_ax - .3, t_ax + .3, t_ax + 1, t_mil, t_mil + .6, t_left, t_wh - .3, t_wh + .4, t_wh + 1, t_ho - .5, 18.74, 18.82, 18.86, 18.90, t_ho, t_ca + .2, t_xo + .3, t_ci, t_ci + .6, t_al - .6, 23.40, 23.43, 23.46, t_al, t_al + .4, t_go, t_b2 - .4, t_two, t_two + .6, t_hope, t_hope + .5, t_odds + .2, t_ent, t_ent + .5, fin - .05])
    A_, P_ = K + "mob/axolotl/", R[1:] + "/sonidos/"
    sfx("T12", [(0, P_ + "enter1.ogg", .3), (.1, P_ + "ambiente_a.ogg", .3), (t_bl + .3, A_ + "idle1.ogg", .4), (t_br, A_ + "idle3.ogg", .35), (t_br + .75, K + "random/pop.ogg", .35), *[(t_one + i * .33, P_ + f"bubble{i % 3 + 1}.ogg", .22) for i in range(17)], (t_ax, P_ + "swim3.ogg", .3),
                (t_wh - .4, P_ + "oscuro.ogg", .5), (t_ho - .45, P_ + "exit1.ogg", .45), (t_ho + .5, P_ + "splash.ogg", .25), (t_ca + 1.2, P_ + "swim2.ogg", .3), (t_al - .55, P_ + "enter1.ogg", .4), (t_al - .4, P_ + "ambiente_b.ogg", .3), *[(t_al - .3 + i * .16, P_ + "bubble2.ogg", .3) for i in range(9)], (t_two + .5, A_ + "idle4.ogg", .35), (t_hope + .25, K + "random/pop.ogg", .35)])


# ================================================================================================== T10 · LA VACA Y LAS ALMAS (p4_1-6)
def T10():
    T = Toma("T10"); W = _W("T10"); F = MU.T10G + 1; O = T.camOjo; fin = T.L(T.t1); a = "p4_1"
    t_des, t_right, t_first, t_dark, t_cow = W(a, "designs"), W(a, "right", fin=True), W(a, "first"), W(a, "dark"), W(a, "cow")
    t_tst, t_c2, t_cave, t_lig, t_flk = W("p4_2", "darkness"), W("p4_2", "cow"), W("p4_2", "cave"), W("p4_2", "lights"), W("p4_2", "flicker"); t_fin, t_che, t_glo, t_rib, t_sou = W("p4_3", "final"), W("p4_3", "chest"), W("p4_3", "glowing"), W("p4_3", "ribs"), W("p4_3", "souls")
    t_s2, t_imp, t_lis, t_bre, DH = W("p4_4", "souls"), W("p4_4", "important"), W("p4_4", "listen"), W("p4_4", "breathe"), W("p4_4", "heart", fin=True) + .1
    t_war, t_bli, t_eye, t_spe, t_per, t_bug, t_int = W("p4_5", "warden"), W("p4_5", "blind"), W("p4_5", "eyes"), W("p4_5", "Spectator"), W("p4_5", "perfectly"), W("p4_5", "bug"), W("p4_5", "intended"); t_s3, t_ins, t_gl2, t_hb = W("p4_6", "souls"), W("p4_6", "inside"), W("p4_6", "glow"), W("p4_6", "heartbeat")
    X, Z = 64, 58.5; te = t_fin - 1.15; tp = t_spe + .45; tv = t_s3 - .45; pe = Z + .42                     # te emerge · tp la cámara entra en su cabeza · tv vuelve la oscuridad
    c = [mapa("T10"), zona("T10", "«they put a plain cow in a CAVE» → Deep Dark cerrado: sculk, calzada y marco de la ciudad antigua, linternas de alma → principio 1", [], hondo=60)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#1d434e", color2="#7f9aa8", mezcla=[[0, 0], [tp, 0], [tp + .35, 1], [tv - .3, 1], [tv - .2, 0]], densidad=[[0, .022], [tp, .022], [tp + .35, .004], [tv - .3, .004], [tv - .2, .022]])))
    # la luz de la cueva: parpadeo (prueba de la vaca), latidos y modo Espectador
    ap = [(t_right + .45, t_right + .85), (t_lig + .1, t_lig + .26), (t_flk + .05, t_flk + .2), (t_flk + .5, t_flk + .62), (t_flk + .85, t_flk + 1.1), (t_flk + 1.35, t_flk + 1.45), (te - .2, te + .3), (te + .75, te + .85), (te + 1.2, te + 1.3)]
    lz = [[0, .0], [.5, 1]]
    for u, v in ap: lz += [[u - .03, 1], [u, .03], [v, .03], [v + .03, 1]]
    esc = lambda k: [[round(x, 3), round(y * k, 3)] for x, y in lz] + [[round(tv - .3, 3), k], [round(tv - .2, 3), .03 * k], [round(tv + .1, 3), .03 * k], [round(tv + .3, 3), k], [round(fin - .3, 3), k], [round(fin - .1, 3), .1 * k]]  # noqa: E731
    base = [[x, .7 + 4.1 * y] for x, y in lz] + [[tp, 4.8], [tp + .35, 3.3], [tv - .3, 3.3], [tv - .2, .7], [tv + .1, .7], [tv + .3, 4.8], [fin, 4.6]]
    c.append(dict(tipo="apagon_mc", k=[[round(x, 3), round(y, 3)] for x, y in base], sol=[[0, 0], [fin, 0]]))
    for i, (x, z) in enumerate(MU.T10L): c.append(dict(tipo="luz_mc", en=[x + .5, F + 2.5, z + .5], color="#5fe3e8", radio=15, k=esc(30), fase=i * 1.3, titila=.12))
    c.append(dict(tipo="luz_mc", en=[X - 3.4, F + 3.4, Z + 5.5], color="#a9d8e0", radio=16, k=esc(30)))
    c.append(dict(tipo="luz_mc", en=[X + 1.6, F + 3.6, Z - 3.2], color="#7ff0ec", radio=9, k=esc(16)))                       # contraluz: lo recorta del fondo
    lat = [round(x, 2) for x in [t_des - .6, t_right - .1, te + 3.2, *[t_glo - .15 + .52 * i for i in range(8)], t_s2 + .1, t_imp + .1, t_lis - .2, t_bre + .2, DH + .3, DH + 1.2, DH + 2.1, t_war - .3, t_bli + .3, t_eye - .6, t_s3 + .1, t_s3 + 1.3, t_ins + .1, t_ins + .8, t_gl2 + .1, t_gl2 + .6, t_hb + .1, t_hb + .55, t_hb + .95]]
    pul = [[0, 0]]
    for x in lat: pul += [[x - .02, max(0, pul[-1][1] * .2)], [x + .05, 1], [x + .5, .12]]
    pul = sorted([[round(x, 3), y] for x, y in pul]); pul = [q for i, q in enumerate(pul) if i == 0 or q[0] > pul[i - 1][0]]
    c.append(dict(tipo="luz_mc", en=[X, F + 1.6, Z + 1.7], color="#3fe0d8", radio=5, k=[[x, y * (0 if t_right + .5 < x < te + 2.4 or tp - .3 < x < tv else 3.2)] for x, y in pul]))
    # los 175 diseños: el mismo monstruo cambia de forma en la penumbra hasta quedar como es
    c.append(dict(tipo="mob_mc", mob="warden", id="w0", x=X, z=Z, y=F, rumboK=[[0, -16], [t_right, 8]], t1=round(t_right + .7, 2), disenos=[[0, 1], [t_right - .55, 1], [t_right - .54, 0]], tinte=[[0, "#8fa6ad"], [t_right - .6, "#8fa6ad"], [t_right - .3, "#ffffff"]], antenas=[[0, 0], [t_right - .5, 0], [t_right - .4, 1]], late=lat, ancla="warden",
                  estrella="«a hundred seventy-five DESIGNS to get this monster right» → el warden cambia de cabeza, brazos y cuernos nueve veces por segundo hasta quedar en el del juego → principio 1"))
    c.append(dict(tipo="mob_mc", mob="cow", id="vaca", y=F, zancada=.5, camina=[[t_right + .3, 58.4, 49.5], [t_cow + 1.2, X, Z + .6], [t_flk + .3, X, Z + .6], [te - .3, X + .5, Z + 1.0]], rumboK=[[t_right, 24], [t_cow + .9, 24], [t_cow + 1.6, 38], [t_flk, 38], [t_flk + .6, 12]], t0=round(t_right + .7, 2), t1=round(te, 2), mira=[dict(t0=t_c2 - .2, t1=t_lig, a="camara", max=.8), dict(t0=t_lig + .2, t1=te, a=[70, F + 2, 60], max=.9)], ancla="vaca",
                  estrella="«the first one that walked in the dark was a COW» → tras el apagón, donde estaba el monstruo camina una vaca normal → principio 1"))
    c.append(dict(tipo="motas_mc", t0=round(t_c2, 2), em=[dict(en=[x + .5, F + .5, z + .5], t0=round(t_c2 + i * .22, 2), n=7, tex="sculk_charge", cuadros=7, vida=.7, vel=[(X - x) * .5, 1.0, (Z + .6 - z) * .5], caos=.4, area=[.2, .1, .2], tam=.34, frena=1, suma=True) for i, (x, z) in enumerate(((60, 63), (69, 60), (57, 56), (62, 68), (60, 63), (69, 60), (62, 68)))],
                  estrella="«a plain cow in a CAVE» → los sensores de sculk oyen sus pasos y chispean → principio 1", vuelve="chispas de sculk"))
    # el definitivo sale del sculk donde estaba la vaca
    c.append(dict(tipo="mob_mc", mob="warden", id="w1", x=X, z=Z, y=F, t0=round(te, 2), op=[[te, 1], [tp + .32, 1], [tp + .33, 0], [tv - .15, 0], [tv - .14, 1], [fin + 1, 1]], rumboK=[[te, 0], [t_s2 - .6, 0], [t_imp, 22], [t_bre, 14], [DH - .4, 4], [t_war, 0], [t_eye - .75, 0], [t_eye + .15, 180], [tv - .16, 180], [tv - .15, 8]], anims=[dict(a="warden.emerge", t0=round(te, 2), vel=2.2, funde=.02), dict(a="warden.sniff", t0=round(t_war + .1, 2), vel=1.6)],
                  paso=[0, 0][0], costillas=[[t_glo - .3, 0], [t_rib + .3, .5], [t_s2 + 1.5, .5], [t_lis, .12], [DH, .45], [t_war - .4, 0], [t_ins - .5, 0], [t_ins + .3, .55], [fin, .6]], latePiso=[[t_glo - .2, 0], [t_glo, .38], [t_lis - .2, .38], [t_lis + .3, 0]], respira=[[te + 3, .4], [t_lis, .5], [t_bre, 1.6], [t_war, .6], [fin, .8]], antenas=[[0, .5], [fin, .5]], late=lat, vuelve="es el mismo warden, ya terminado", ancla="warden2",
                  estrella="«in the FINAL version, look at its chest» → en el apagón la vaca ya no está: el warden sale del sculk en ese mismo lugar → principio 2"))
    # Steve pasa agachado frente a su cara; luego se le ve por los ojos del warden
    c.append(dict(tipo="mob_mc", mob="player", id="steve", y=F, zancada=.45, camina=[[t_war - 1.2, 69.2, 61.3], [t_eye - .5, 61.0, 61.5], [tp + .29, 58.6, 60.6], [tp + .3, 60.2, 50.6], [t_per + .5, 62.6, 49.6], [t_bug - .3, 62.6, 49.6], [t_bug + 2.0, 65.6, 50.2], [tv, 65.6, 50.2]], rumboK=[[t_war - 1.2, -90], [t_eye - .5, -90], [t_eye, -110], [tp + .29, -110], [tp + .3, 113], [t_per + .3, 113], [t_per + .7, 6], [t_bug - .4, 6], [t_bug - .1, 82], [t_bug + 1.9, 82], [t_bug + 2.3, -12]], agacha=[[0, 1], [t_per + .3, 1], [t_per + .6, 0]], ofrece=[[t_per + .7, 0], [t_per + 1, 1], [t_bug - .6, 1], [t_bug - .3, 0]],
                  vuelve="un jugador cualquiera", t0=round(t_war - 1.2, 2), t1=round(tv, 2), mira=[dict(t0=t_war + .1, t1=t_eye - .6, a="w1", max=.9), dict(t0=t_per + .6, t1=tv, a="camara", max=1)], ancla="steve", estrella="«the warden is BLIND» → un jugador pasa agachado frente a su cara y no lo nota → principio 1"))
    c.append(dict(tipo="mob_mc", mob="cow", id="vaca2", y=F, camina=[[t_spe + .3, 71.5, 47.5], [t_bug + .4, 69.9, 47.6], [t_int - .4, 69.9, 47.6], [tv + .5, 71.0, 46.4]], rumboK=[[t_spe, -60], [t_bug + .3, -60], [t_bug + .8, -8], [t_int, -8], [t_int + .4, 130]], t0=round(t_spe, 2), t1=round(tv, 2), vuelve="la vaca de la prueba, sana y salva", estrella="«it can see PERFECTLY» → por sus ojos la cueva entera se ilumina: el jugador, la vaca y la ciudad antigua → principio 2"))
    # almas
    alma = lambda en, t0, t1, n, **k: dict(en=en, t0=round(t0, 2), t1=round(t1, 2), n=n, tex="sculk_soul", cuadros=11, suma=True, color="#9ffcf2", **{**dict(vida=1.7, vel=[0, .55, .25], caos=.18, area=[.28, .22, .05], tam=.2), **k})  # noqa: E731
    PE = [X, F + 1.55, pe]; em = [alma(PE, t_glo, t_s2 - .2, 9, vida=1.9, vel=[0, .3, .18], tam=.19), alma([X, F + 1.7, pe + .1], t_s2 - .4, t_lis, 34, vida=3.0, vel=[0, 1.0, .5], caos=.9, area=[.3, .3, .1], tam=.3), alma(PE, DH - .4, DH + 2.6, 8, vida=1.5, vel=[0, .25, .1], tam=.15), alma(PE, t_s3, fin + .5, 14, vida=2.0, vel=[0, .35, .2], tam=.19)]
    em += [dict(en=[X, F + .1, Z + .2], t0=round(te + .1 + i * .16, 2), n=9, tex="sculk_charge", cuadros=7, vida=.8, vel=[0, 1.5, 0], caos=1.8, area=[.8, .1, .8], tam=.42, frena=1.5, suma=True) for i in range(11)]
    em += [dict(en=[X, F + 2.55, Z + .8], t0=round(x, 2), n=7, tex="generic", cuadros=8, alreves=True, vida=1.3, vel=[-.45, -.15, .9], caos=.2, area=[.2, .05, .05], tam=.15, frena=1.4, color="#7fb4bc", op=.25) for x in (t_bre,)]
    em += [dict(en=[X + dx, F + 5, z], t0=-6, t1=fin + 1, n=12, tex="glow", vida=7, vel=[.05, -.25, 0], caos=.25, area=[8, 4, 6], tam=.07, suma=True, color="#4fd6cf", op=.6) for dx, z in ((-8, 52), (8, 52), (0, 64))]
    c.append(dict(tipo="motas_mc", em=em))
    cam = [O(0, (61.6, F + 1.2, 66.6), (65.2, F + 1.75, Z), 36), O(t_right + .4, (62.6, F + 1.3, 65.0), (65.0, F + 1.75, Z), 36), O(t_right + .65, (61.4, F + 1.1, 55.4), (59.0, F + .8, 50.0), 40), O(t_dark + .2, (64.0, F + 1.1, 59.8), (61.4, F + .75, 54.4), 38), O(t_cow + .9, (66.1, F + 1.2, 63.6), (64.0, F + .75, Z + .5), 36), O(t_tst + .3, (65.8, F + 1.3, 63.6), (64, F + .8, Z + .6), 34),
           O(t_cave + .2, (62.4, F + 2.5, 68.6), (64, F + 1.5, 58), 44), O(te - .4, (62.7, F + 2.2, 66.8), (64, F + 1.3, 58), 42), O(te + .3, (62.6, F + 1.7, 67.8), (64, F + 1.5, Z), 40), O(t_che - .1, (62.8, F + 1.7, 66.8), (64, F + 1.7, Z), 38), O(t_glo + .2, (64.7, F + 1.75, 61.6), (64, F + 1.5, Z + .3), 38), O(t_sou + .6, (64.4, F + 1.6, 61.0), (64, F + 1.52, Z + .3), 38),
           O(t_s2 - .1, (65.9, F + .7, 61.7), (64, F + 1.9, Z + .2), 42), O(t_imp + .2, (66.6, F + .45, 62.4), (64, F + 2.25, Z), 42), O(t_lis, (65.7, F + 1.0, 62.4), (64, F + 2.35, Z), 38), O(t_bre + .5, (64.9, F + 1.9, 62.3), (64, F + 2.3, Z), 36), O(DH + .1, (64.5, F + 1.65, 61.2), (64, F + 1.55, Z + .3), 37), O(DH + 2.5, (64.3, F + 1.6, 60.8), (64, F + 1.55, Z + .3), 36),
           O(t_bli - .4, (65.0, F + 1.9, 67.2), (64, F + 1.65, Z), 38), O(t_eye - .4, (64.6, F + 2.0, 66.8), (64, F + 1.75, Z), 38), O(t_spe - .1, (64.1, F + 2.6, 63.6), (64, F + 2.4, Z), 44), O(tp + .3, (64, F + 2.55, 59.2), (63.4, F + 2.3, 50), 58), O(t_per + .2, (63.9, F + 2.6, 57.8), (63.2, F + 1.9, 48), 62), O(t_bug - .2, (63.9, F + 2.62, 57.6), (62.9, F + 1.9, 48), 60), O(t_bug + 1.8, (64.1, F + 2.6, 57.4), (66.4, F + 1.9, 48), 60), O(tv - .25, (64.1, F + 2.6, 57.3), (66.2, F + 2.1, 48), 60),
           O(tv - .05, (66.0, F + 1.2, 65.0), (64, F + 1.75, Z), 40), O(t_s3 + 1.2, (65.6, F + 1.3, 64.2), (64, F + 1.75, Z), 39), O(t_gl2, (64.5, F + 1.6, 61.4), (64, F + 1.55, Z + .3), 38), O(fin, (64.2, F + 1.6, 60.7), (64, F + 1.55, Z + .3), 37)]
    T.escribe(c, cam, hora=[[0, "noche"], [tp, "noche"], [tp + .35, "dia"], [tv - .3, "dia"], [tv - .2, "noche"]], suelo=F, smin=90, sol=[-20, 70, 30], desenfoque=[[0, 3], [t_cave, 1], [te, 2], [t_glo, 3], [t_imp, 2.5], [DH, 3], [t_bli, 2], [tp, .5], [tv, 2], [fin, 3]], aire=dict(nubesY=90, nubes=0, solTam=.01))
    cuadros("T10", [.3, .8, t_des, t_des + .5, t_right - .4, t_right + .1, t_right + .95, t_first + .3, t_dark, t_cow, t_tst, t_c2, t_cave, t_lig + .18, t_lig + .4, t_flk + .4, t_flk + 1.3, te + .1, te + .65, t_fin, t_fin + .6, te + 2.6, t_che + .3, t_glo, t_rib, t_sou, t_sou + .8, t_s2, t_imp, t_lis, t_bre, t_bre + .7, DH + .1, DH + .36, DH + .8, DH + 1.26, 30.8, 31.3, 31.8, 32.3, 32.8, 33.3, 33.7, t_war, t_bli, t_bli + .8, t_eye - .3, t_eye + .1, t_spe, tp + .1, tp + .3, tp + .5, t_per, t_per + 1.2, t_bug, t_bug + 1, t_int, t_int + 1, tv + .05, t_s3, t_ins, t_gl2, t_hb + .15, fin - .35, fin - .05])
    m = K + "mob/warden/"; P_ = R[1:] + "/sonidos/"
    sfx("T10", [(.1, K + "ambient/cave/cave13.ogg", .35), *[(t_des - .8 + i * .22, m + f"tendril_clicks_{i % 6 + 1}.ogg", .22) for i in range(10)], (t_right - .5, m + "ambient_4.ogg", .35), *[(t_right + .9 + i * .42, P_ + f"vaca_paso{i % 4 + 1}.ogg", .4) for i in range(8)], (t_cow + .35, P_ + "vaca1.ogg", .5), *[(u, K + "random/click.ogg", .3) for u, v in ap[1:6]], (t_flk + .9, P_ + "vaca3.ogg", .35),
                (te, m + "emerge.ogg", .55), (t_sou + .2, m + "ambient_7.ogg", .25), *[(t_war + .1 + i * .4, K + f"step/stone{i % 4 + 1}.ogg", .14) for i in range(6)], (t_war + .2, m + "sniff_1.ogg", .35), (tp, K + "random/orb.ogg", .2), (t_per + .3, P_ + "vaca2.ogg", .25), (tv - .25, m + "ambient_2.ogg", .3), *[(x, m + f"heartbeat_{i % 4 + 1}.ogg", .6) for i, x in enumerate(lat[-9:])]])


# ================================================================================================== T8 · SOLO SE MUEVE SI NO MIRAS (p6_1-5)
def suav(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)


def eventos2d(n, L):                                                 # lo que entra y no es una capa con t0 (un parpadeo, una parte que se enciende)
    p = os.path.join(AQUI, "tomas", "_eventos2d.json"); D = json.load(open(p, encoding="utf-8")); D["_tiempos"] = "local"; D[n] = [[round(t, 2), q] for t, q in L]; json.dump(D, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def T8():
    T = Toma("T8"); W = _W("T8"); F = MU.T8G + 1; O = T.camOjo; fin = T.L(T.t1); a, b, h, n, u = (f"p6_{i}" for i in range(1, 6))
    t_look, t_this = W(a, "look"), W(a, "this", fin=True)
    t_wood, t_twig, t_leaf, t_old, t_chair, t_floor = W(b, "wood"), W(b, "twigs"), W(b, "dead"), W(b, "old"), W(b, "chair"), W(b, "floor", fin=True)
    t_walk, t_bone, t_teeth = W(h, "walk"), W(h, "bones"), W(h, "teeth"); t_man, t_ant, t_gave, t_crk, t_knu = W(n, "man"), W(n, "Anthony"), W(n, "gave"), W(n, "cracking"), W(n, "knuckles")
    t_hear, t_clo, t_gar, t_per = W(u, "hear"), W(u, "closer"), W(u, "Pale"), W(u, "person")
    gira = t_this + 2.45                                             # Steve voltea cuando termina el sonido demo
    # LOS PARPADEOS: [segundo, x, z, rumbo, (animación congelada, segundo de ella)]. Entre uno y otro el creaking NO se mueve
    P = [(t_twig - .28, 64.9, 64.9, -8, ("creaking.attack", .12)), (t_old - .12, 65.0, 65.2, 10, ("creaking.twitch", .9)), (t_floor + .25, 64.9, 64.2, 0, ("creaking.walk", .1)),
         (t_walk - .1, 64.9, 65.0, 0, ("creaking.walk", .32)), (t_walk + .42, 64.9, 65.8, 0, ("creaking.walk", .66)), (t_bone + .06, 64.9, 66.5, 0, ("creaking.walk", .95)), (t_teeth - .6, 64.8, 66.9, -4, ("creaking.sway", .14)),
         (t_man - .3, 63.6, 65.2, 14, ("creaking.twitch", .3)), (t_hear - .5, 64.6, 57.5, 0, ("creaking.walk", .3)), (t_clo - .32, 64.5, 61.2, 0, ("creaking.walk", .85)), (t_clo + .3, 64.5, 64.6, 0, ("creaking.walk", .3)), (t_gar + .02, 64.4, 67.4, 0, ("creaking.walk", .85)), (t_gar + .72, 64.35, 69.5, 0, ("creaking.attack", .1))]
    pe = [t_per - .1, t_per + .72]                                   # «a person»: por un parpadeo, en su lugar hay un hombre
    c = [mapa("T8"), zona("T8", "«a creaking in the PALE GARDEN» → claro gris bajo la tormenta, entre robles pálidos con musgo colgando → principio 1", [], hondo=60)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#aeb3b0", densidad=[[0, .0075], [fin, .0075]])))
    c.append(dict(tipo="cielo_gris", arriba="#8f979c", abajo="#c4c8c4")); c.append(dict(tipo="aguacero_mc", x0=52, x1=77, z0=40, z1=63.5, y0=F, alto=13, n=210, op=.27))
    # --- el jugador voltea hacia nosotros y el creaking camina a su espalda; en cuanto lo mira, estatua
    c.append(dict(tipo="mob_mc", mob="player", id="steve", camina=[[0, 62.1, 67.6], [gira + .75, 62.1, 67.6], [gira + 1.7, 59.4, 71.6]], y=F, rumboK=[[0, 172], [t_look - .15, 172], [t_look + .3, 14], [gira - .1, 14], [gira + .22, 148], [gira + .8, 148], [gira + 1.0, -40]], t0=0, t1=gira + 1.75, mira=[dict(t0=t_look + .3, t1=gira - .15, a="camara", max=.6), dict(t0=gira + .05, t1=gira + .8, a="creak", max=.9)], ancla="steve", vuelve="el jugador que somos nosotros",
                  estrella="«it only moves when you LOOK AWAY» → Steve voltea hacia la cámara y a su espalda el creaking echa a andar; al mirarlo, se congela → principio 1"))
    cam_ = [[0, 64.4, 55.2], [t_look + .32, 64.4, 55.2], [gira + .1, 63.7, 64.4]]; ru = [[0, 0]]; an = [dict(a="creaking.walk", t0=gira + .12, t1=round(P[0][0], 3), vel=1e-6, desde=.55, funde=.05)]
    ult = (63.7, 64.4, 0)
    for i, (t, x, z, r, (q, s)) in enumerate(P):
        sig = P[i + 1][0] if i + 1 < len(P) else fin + 1; cam_ += [[round(t - .005, 3), ult[0], ult[1]], [round(t + .005, 3), x, z]]; ru += [[round(t - .005, 3), ult[2]], [round(t + .005, 3), r]]; ult = (x, z, r); an.append(dict(a=q, t0=round(t, 3), t1=round(sig, 3), vel=1e-6, desde=s, funde=.001))
    cam_ += [[pe[1] - .005, ult[0], ult[1]], [pe[1] + .005, 64.35, 70.75]]; an[-1]["t1"] = pe[1]; an.append(dict(a="creaking.attack", t0=pe[1], t1=fin + 1, vel=1e-6, desde=.1, funde=.001))
    def prende(hs, t0, t1, k=.55, col="#ffd9a0"): return dict(h=hs, op=[[0, 0], [round(t0 - .04, 3), 0], [round(t0 + .12, 3), k], [round(t1 - .3, 3), k * .8], [round(t1, 3), 0]], color=col)
    c.append(dict(tipo="mob_mc", mob="creaking", id="creak", y=F, camina=cam_, rumboK=ru, anims=an, op=[[0, 1], [pe[0], 1], [pe[0] + .001, 0], [pe[1], 0], [pe[1] + .001, 1]], ojos=1, ancla="creaking",
                  enciende=[prende(["body", "head"], t_wood, t_twig - .1, .5), prende(["right_arm", "left_arm"], t_twig, t_leaf, .7, "#d8f0a8"), prende(["left_leg", "right_leg"], t_walk, t_bone + 1.0, .8, "#fff6e0"), prende(["right_arm", "left_arm"], t_knu - .02, t_knu + 1.1, .9, "#fff0d0")],
                  estrella="«there's WOOD in there: twigs, dead leaves» → a cada ingrediente un parpadeo: el creaking amanece en otra pose y se le enciende la parte que suena a eso → principio 2"))
    c.append(dict(tipo="parpado_mc", t=[round(p[0], 3) for p in P] + [round(x, 3) for x in pe], cierra=.2))
    # --- la silla vieja que cruza el suelo
    c.append(dict(tipo="silla_mc", t0=round(t_old - .12, 3), t1=round(t_floor + .25, 3), rumbo=-62, ladea=13, bloque="oak_planks", escala=1.15, camino=[[t_old, 70.2, F, 66.6], [t_chair, 69.0, F, 66.7], [t_floor + .15, 64.7, F, 67.3]], estrella="«an old CHAIR dragged across the floor» → una silla de tablones con una pata corta cruza a tirones frente a él, dejando astillas → principio 1"))
    # --- los dientes
    c.append(dict(tipo="dientes_mc", sigue="creak", hueso="head", pos=[0, 1.7, 4.6], tam=1.0, abre=.62, op=[[t_teeth - .42, 0], [t_teeth - .25, 1.15], [t_teeth - .15, 1], [t_man - .32, 1], [t_man - .3, 0]], muerde=[round(t_teeth + x, 3) for x in (0, .22, .44, .62, .8, .98)], t0=round(t_teeth - .42, 3), estrella="«he also recorded TEETH» → en la cara de madera aparece una dentadura de hueso que castañetea → principio 1"))
    # --- el hombre de Mojang, tronándose los nudillos
    TOC = (65.7, 65.9); tr = [round(x, 3) for x in (t_crk + .02, t_crk + .42, t_knu + .02, t_knu + .34, t_knu + .72)]
    c.append(dict(tipo="mob_mc", mob="player", id="toczek", tex="entity/player/wide/kai.png", y=F, camina=[[t_man - .3, 71.6, 61.6], [t_ant + .15, *TOC]], rumboK=[[t_man - .3, -48], [t_ant - .1, -48], [t_ant + .35, -6]], t0=round(t_man - .3, 3), t1=round(P[8][0], 3), zancada=.7, nudillos=[[t_gave - .35, 0], [t_gave + .1, 1], [t_knu + 1.2, 1]], truena=tr, mira=[dict(t0=t_ant - .3, t1=t_gave, a="camara", max=.8)], ancla="toczek",
                  estrella="«a man at Mojang, ANTHONY TOCZEK… his own KNUCKLES» → un hombre llega junto al monstruo, se truena los nudillos y el crujido entra en los brazos de madera → principio 1"))
    MA = [TOC[0] - .08, F + 1.12, TOC[1] + .62]; DE = [64.25, F + 1.25, 65.7]
    c.append(dict(tipo="anillos_voz", origen=MA, items=[dict(t=round(x, 3), dur=.75, a=DE, r=[.06, .5], c=["#fff6de", "#ffb36a"], ruido=[.3, .7]) for x in tr for x in (x, x + .1)], n=30, tam=.05, t0=tr[0], semilla=61, vuelve="el sonido se ve como anillo en todo el video", estrella="«the CRACKING of his own knuckles» → cada tronido salta en anillos de sus manos al brazo del creaking → principio 2"))
    # --- «part of what you hear is a PERSON»
    c.append(dict(tipo="mob_mc", mob="player", id="persona", tex="entity/player/wide/kai.png", x=64.35, z=69.5, y=F, rumbo=0, t0=round(pe[0], 3), t1=round(pe[1], 3), nudillos=1, truena=[round(t_per + .1, 3)], mira=[dict(t0=pe[0] - .4, t1=pe[1] + .5, a="camara", max=.6)], ancla="persona", vuelve="el mismo hombre de los nudillos", estrella="«part of what you hear is a PERSON» → un parpadeo y, en el lugar exacto del monstruo, está el hombre; otro, y vuelve el monstruo, encima → principio 2"))
    # --- hojas, astillas y gotas
    em = [dict(en=[64.9, F + 2.2, 65.2], t0=round(t_leaf - .02 + i * .12, 2), n=14, tex="pale_oak", cuadros=12, vida=2.2, vel=[0, -.55, .5], caos=1.1, area=[.6, .7, .3], tam=.24, frena=1.1) for i in range(3)]
    em += [dict(en=[65, F + 7, z], t0=-6, t1=fin + 1, n=16, tex="pale_oak", cuadros=12, vida=6, vel=[.35, -1.1, .1], caos=.4, area=[8, 1.5, 6], tam=.18) for z in (50, 62)]
    em += [dict(en=[x, F, z], t0=-2, t1=fin + 1, n=26, tex="splash", cuadros=4, vida=.35, vel=[0, .5, 0], caos=.3, area=[4.5, .02, 4], tam=.13, op=.7) for x, z in ((61, 56), (68, 56), (61, 65), (68, 65))]
    em += [dict(en=[69.0 - 4.3 * (i / 9), F + .1, 66.8 + .6 * i / 9], t0=round(t_chair + (t_floor + .15 - t_chair) * i / 9, 2), n=6, tex="generic", cuadros=8, alreves=True, vida=.6, vel=[.5, .7, .2], caos=.7, area=[.2, .05, .2], tam=.2, frena=2, color="#c9a56c") for i in range(9)]
    c.append(dict(tipo="motas_mc", em=em))
    c.append(dict(tipo="luz_mc", en=[63.6, F + 3.0, 69.2], color="#fff1da", radio=9, k=[[0, 0], [t_wood - .4, 0], [t_wood + .1, 1.6], [fin, 1.6]], titila=0))
    cam = [O(0, (65.2, F + 1.75, 73.4), (63.3, F + 1.35, 63), 37), O(t_look + .3, (64.7, F + 1.7, 72.4), (63.1, F + 1.45, 64), 37), O(gira, (64.1, F + 1.75, 72.0), (62.95, F + 1.45, 65), 38), O(gira + .75, (64.0, F + 1.75, 71.2), (63.2, F + 1.5, 64.6), 38),
           O(t_twig, (64.1, F + 1.85, 70.2), (64.05, F + 1.45, 65), 39), O(t_leaf + .5, (64.4, F + 1.9, 70.3), (64.1, F + 1.45, 65), 40), O(t_old + .1, (64.7, F + 1.75, 71.6), (64.4, F + 1.3, 65), 42), O(t_floor + .1, (64.6, F + 1.6, 71.4), (64.2, F + 1.3, 65), 42),
           O(t_walk - .3, (63.2, F + 1.2, 70.6), (64.05, F + 1.15, 65.6), 41), O(t_bone + .5, (62.9, F + 1.15, 71.5), (63.95, F + 1.2, 66.3), 41), O(t_teeth - .5, (63.8, F + 2.0, 70.9), (64.2, F + 1.95, 66.9), 34), O(t_teeth + 1.0, (63.95, F + 2.15, 70.3), (64.25, F + 2.05, 66.9), 33),
           O(t_man - .305, (63.95, F + 2.12, 70.35), (64.25, F + 2.0, 66.9), 33), O(t_man - .295, (62.9, F + 1.85, 72.2), (63.1, F + 1.45, 65.5), 41), O(t_gave, (63.1, F + 1.75, 71.8), (63.08, F + 1.4, 65.6), 40), O(t_crk, (63.3, F + 1.75, 71.5), (63.13, F + 1.4, 65.6), 39), O(t_knu + .8, (63.2, F + 1.75, 71.2), (63.13, F + 1.4, 65.6), 39),
           O(t_hear - .4, (63.9, F + 1.65, 73.2), (63.9, F + 1.55, 62), 40), O(t_gar + .5, (63.7, F + 1.65, 73.4), (63.75, F + 1.55, 66), 41), O(t_per - .2, (63.6, F + 1.65, 73.3), (63.65, F + 1.5, 69), 42), O(pe[1], (63.6, F + 1.75, 73.7), (63.68, F + 1.85, 70), 43), O(fin, (63.65, F + 1.85, 73.5), (63.72, F + 2.0, 70), 43)]
    T.escribe(c, cam, hora="dia", suelo=F, sol=[-30, 66, 44], desenfoque=[[0, 2], [gira, 2], [t_wood, 3], [t_man, 3], [t_hear, 1.5], [fin, 2.5]], aire=dict(nubesY=60, nubes=0, solTam=.01, solK=.62, rellenoK=1.25, bruma=.4))
    partes = [(t_wood, "madera: se enciende el tronco"), (t_leaf, "hojas muertas"), (t_bone, "piernas de hueso"), (t_knu, "brazos encendidos por los nudillos")]
    eventos2d("T8", [(gira + .1, "Steve lo mira y se congela")] + partes + [(p[0], "parpadeo: otra pose, otro lugar") for p in P])
    cuadros("T8", [.05, 1.0, t_look + .1, t_look + .8, 3.6, t_this + .5, t_this + 1.5, gira - .2, gira + .25, t_wood, t_wood + .4, P[0][0], P[0][0] + .15, t_twig + .3, t_leaf + .4, t_old + .15, t_chair + .3, t_chair + .9, t_floor + .05, t_floor + .5, t_walk + .15, t_walk + .7, t_bone + .4, t_teeth - .7, t_teeth - .2, t_teeth + .1, t_teeth + .33, t_man + .2, t_ant, t_ant + .6, t_gave + .3, t_crk + .15, t_crk + .5, t_knu + .15, t_knu + .8, t_hear, t_clo - .1, t_clo + .5, t_gar + .3, t_gar + 1, W(u, "part"), t_per + .1, t_per + .5, pe[1] + .15, fin - .05])
    m = K + "mob/creaking/creaking_"
    sfx("T8", [(.1, m + "freeze1.ogg", .25), (t_look + .35, m + "unfreeze1.ogg", .35), (gira + .12, m + "freeze2.ogg", .5), (t_twig - .1, K + "dig/wood1.ogg", .3), (t_leaf, K + "dig/grass2.ogg", .4), *[(t_chair + i * .21, K + f"step/wood{i % 4 + 1}.ogg", .4) for i in range(7)], *[(P[i][0] + .06, m + f"step{i % 5 + 1}.ogg", .35) for i in (3, 4, 5)],
               *[(t_teeth + x, K + "random/click.ogg", .22) for x in (0, .22, .44, .62, .8, .98)], *[(t_man - .1 + i * .36, K + f"step/grass{i % 4 + 1}.ogg", .22) for i in range(4)], *[(x, K + "dig/wood3.ogg", .3) for x in tr], *[(P[i][0] + .06, m + f"step{i % 5 + 1}.ogg", .3 + .05 * (i - 8)) for i in range(8, 13)], (pe[1] + .05, m + "attack2.ogg", .5)])


# ================================================================================================== T4 · EL MISMO HOMBRE A LOS DOS LADOS (p10_4-6)
def T4():
    T = Toma("T4"); W = _W("T4"); F = MU.T4G + 1; A = F + 5; O = T.camOjo; fin = T.L(T.t1); a, b, h = "p10_4", "p10_5", "p10_6"
    t_lean, t_mic, t_gur = W(a, "leaned"), W(a, "microphone"), W(a, "gurgled"); t_str, t_ros, t_vil, t_hmm, d_ald = W(b, "strange"), W(b, "Rosenfeld"), W(b, "villagers"), W(b, "hmm"), W(b, "too", fin=True) + .15
    t_zom, d_pue, t_cat, t_vi2, t_same, t_both, t_sid, t_hunt, t_him = W(h, "zombie"), W(h, "breaks"), W(h, "catches"), W(h, "villager"), W(h, "same"), W(h, "both"), W(h, "sides"), W(h, "hunting"), W(h, "himself")
    g1, g2, g3 = d_pue, d_pue + .5, d_pue + 1.0                       # los tres golpes de sfx/puerta
    HOM = "entity/player/wide/ari.png"; oro, ve = "#ffd873", "#9fe07a"
    c = [mapa("T4"), zona("T4", "«he leaned into a MICROPHONE» → cabaña en la nieve abierta como casa de muñecas: arriba el estudio, abajo la sala, a la izquierda el frío → principio 1", [], hondo=60),
         zona("T4b", "«BREAKS DOWN A DOOR» → la puerta tiembla a cada golpe y al tercero se va en astillas → principio 1", [], hondo=60, id="puerta", mueve=dict(x=sorted([[0, 0]] + [q for t in (g1, g2) for q in ([round(t - .01, 3), 0], [round(t + .03, 3), .09], [round(t + .1, 3), -.04], [round(t + .18, 3), 0])])), op=[[0, 1], [round(g3, 3), 1], [round(g3 + .001, 3), 0]])]
    c.append(dict(tipo="ambiente", niebla=dict(color="#e2b9a6", densidad=[[0, .0032], [fin, .0032]])))
    # --- arriba: Rosenfeld con gripe, inclinado sobre el micrófono
    MIC = [68.0, A, 59.6]; c.append(dict(tipo="microfono_mc", en=MIC, alto=1.12, hacia=180))
    B = [68.0, A + 1.42, 58.75]                                        # su boca
    c.append(dict(tipo="mob_mc", mob="player", id="daniel", tex=HOM, x=68.0, z=58.25, y=A, rumbo=0, agacha=[[0, 0], [t_lean - .15, 0], [t_lean + .35, .75], [t_ros - .2, .75], [t_ros + .2, .2], [t_vil - .5, .2], [t_vil - .2, .7], [fin, .7]], tiembla=[[0, 0], [t_gur - .05, 0], [t_gur + .05, 1.2], [t_gur + .9, 1.2], [t_gur + 1.1, 0]], mira=[dict(t0=t_str, t1=t_ros + .8, a="camara", max=.8)], ancla="daniel",
                  estrella="«he LEANED into a microphone, and GURGLED» → el compositor se dobla sobre el micrófono del tapanco y le sale el gruñido en anillos → principio 1"))
    # --- fuera: el zombi en la nieve; oye «su» voz, camina a la puerta y la tumba
    z0 = (57.4, 59.2); c.append(dict(tipo="mob_mc", mob="zombie", id="zom", y=F, zancada=.5, camina=[[0, 54.6, 58.7], [t_gur + .9, *z0], [d_ald + 1.6, *z0], [g1 - .25, 60.95, 57.9], [g3 + .1, 60.95, 57.9], [g3 + .32, 61.6, 58.5], [t_cat + .75, 64.1, 58.5], [t_same, 64.1, 58.5], [t_hunt + .1, 65.55, 58.5]], rumboK=[[0, 60], [t_gur + .9, 60], [t_str, 20], [d_ald + 1.5, 20], [d_ald + 1.8, 90], [g1 - .3, 90], [g1 - .1, 76], [g3 + .1, 76], [g3 + .3, 90], [t_him + .3, 90], [t_him + .65, 52]],
                  golpe=[q for t in (g1, g2, g3, t_cat + .55) for q in ([round(t - .28, 3), 0], [round(t + .02, 3), .55], [round(t + .24, 3), 1], [round(t + .245, 3), 0])], texEn=[[round(t_him, 3), HOM]], mira=[dict(t0=t_gur + .8, t1=t_ros, a=[68, A + 1, 58.5], max=.9), dict(t0=t_him + .3, t1=fin + 1, a="camara", max=1.0)], ancla="zombi",
                  estrella="«when a zombie BREAKS DOWN A DOOR and catches a villager» → tres golpes, la puerta cae y entra con los brazos por delante → principio 1"))
    # --- dentro: el aldeano junto a la chimenea
    c.append(dict(tipo="mob_mc", mob="villager", id="ald", y=F, camina=[[t_str - .3, 71.6, 57.0], [t_ros + 1.3, 67.6, 58.6], [g1 + .1, 67.6, 58.6], [g3, 66.9, 58.5], [g3 + .15, 66.9, 58.5], [t_cat + .9, 66.75, 58.5], [t_same + .3, 66.75, 58.5], [t_hunt + .1, 67.4, 58.5]], rumboK=[[0, -75], [t_ros + 1.2, -75], [t_ros + 1.6, 6], [g1 - .1, 6], [g1 + .2, -90], [fin, -90]], t0=round(t_str - .3, 3), op=[[0, 1], [t_him, 1], [t_him + .001, 0]], mira=[dict(t0=t_ros + 1.4, t1=d_ald + 1.8, a="camara", max=.7)],
                  grita=[[d_ald - .02, 0], [d_ald + .05, .45], [d_ald + .5, .45], [d_ald + .6, 0], [d_ald + .74, 0], [d_ald + .82, .45], [d_ald + 1.4, .45], [d_ald + 1.5, 0], [g3, 0], [g3 + .2, .7], [t_same, .7], [t_same + .4, .25]], tiembla=[[0, 0], [g1, 0], [g1 + .05, 1], [t_him, 1]], ancla="aldeano", vuelve="es el aldeano que nombra la voz", estrella="«also did the voice of the VILLAGERS» → el aldeano cruza su sala justo debajo del hombre que le pone la voz → principio 1"))
    # --- «he's hunting HIMSELF»: los dos se vuelven el mismo hombre
    c.append(dict(tipo="mob_mc", mob="player", id="el", tex=HOM, x=67.4, z=58.5, y=F, rumboK=[[t_him + .3, -90], [t_him + .65, -52]], mira=[dict(t0=t_him + .3, t1=fin + 1, a="camara", max=1.0)], t0=round(t_him, 3), nudillos=.0, ofrece=[[t_him, 0], [t_him + .25, .8]], tiembla=[[t_him, 1], [fin, .5]], ancla="mismo", vuelve="Rosenfeld, el de arriba", estrella="«he's hunting HIMSELF» → de un golpe de luz, cazador y presa tienen la misma cara: la del hombre del tapanco → principio 2"))
    # --- anillos: del micrófono al zombi (verde) y al aldeano (dorado); al final, el mismo color en los dos
    def on(t0, n, cada, dur, de, a_, r, col, **k): return [dict(t=round(t0 + i * cada, 3), dur=dur, de=list(de), a=list(a_), r=r, c=col, **k) for i in range(n)]
    ZB = [z0[0] + .2, F + 1.55, 58.8]; AB = [67.55, F + 1.5, 59.05]
    c.append(dict(tipo="anillos_voz", origen=B, items=on(t_gur, 6, .17, 1.35, [67.9, A + 1.12, 59.7], ZB, [.06, .45], [oro, ve], ruido=[.6, .3]) + on(t_ros + .75, 8, .22, 1.2, [68, A + 1.12, 59.7], AB, [.06, .42], [oro, oro], ruido=[.05, .05]), n=36, tam=.065, t0=round(t_gur, 3), semilla=71, vuelve="la voz se ve como anillo en todo el video",
                  estrella="«he GURGLED» → el gruñido baja del micrófono, sale por el muro y se mete en el zombi → principio 2"))
    c.append(dict(tipo="anillos_voz", origen=AB, items=on(d_ald, 3, .16, .7, [67.1, F + 1.28, 59.2], [64.9, F + 1.75, 60.0], [.07, .4], [oro, oro], ruido=[.05, .1]) + on(d_ald + .75, 4, .16, .8, [67.1, F + 1.28, 59.2], [64.9, F + 1.75, 60.0], [.07, .44], [oro, oro], ruido=[.05, .1]), n=34, tam=.05, t0=round(d_ald, 3), semilla=73, vuelve="la voz del aldeano", estrella="«that HMM is him too» → el «hmm» original sale de la nariz del aldeano en dos tandas de anillos → principio 1"))
    c.append(dict(tipo="anillos_voz", origen=[65.4, F + 1.6, 58.6], items=[q for i in range(5) for zx, ax in [(64.1 + 1.45 * suav((t_same + i * .42 - t_same) / (t_hunt + .1 - t_same)), 66.75 + .65 * suav((i * .42 - .3) / (t_hunt - .2 - t_same)))] for q in (*on(t_same + i * .42, 1, 1, .95, [zx + .4, F + 1.55, 58.7], [(zx + ax) / 2 + .2, F + 1.62, 58.7], [.08, .34], [oro, oro], ruido=[.1, .1]), *on(t_same + i * .42, 1, 1, .95, [ax - .35, F + 1.55, 58.7], [(zx + ax) / 2 + .26, F + 1.62, 58.7], [.08, .34], [oro, oro], ruido=[.1, .1]))], n=30, tam=.045, t0=round(t_same, 3), semilla=77, vuelve="la misma voz en las dos bocas", estrella="«the SAME MAN on both sides» → perfil simétrico, frío a la izquierda y fuego a la derecha: los dos sueltan el mismo anillo dorado y chocan en medio → principio 2"))
    c.append(dict(tipo="grietas_mc", en=[62.0 - .015, F + 1, 58.5], rumbo=-90, tam=[1, 2], etapas=[[g1, 3], [g2, 7], [g3, -1]]))
    # --- partículas: nieve que cae fuera, vaho del zombi, astillas, chispas de la chimenea
    em = [dict(en=[x, F + 6, z], t0=-6, t1=fin + 1, n=46, tex="generic_0", vida=5.5, vel=[.3, -1.5, .1], caos=.35, area=[8, 2, 7], tam=.12, op=.9) for x, z in ((52, 60), (46, 50))]
    em += [dict(en=[62.1, F + 1, 58.5], t0=round(t, 3), n=n, tex="generic", cuadros=8, alreves=True, vida=.8, vel=[v, .8, .3], caos=1.5, area=[.1, .8, .35], tam=.26, frena=2, color="#7a5330") for t, n, v in ((g1, 9, -.5), (g2, 12, -.5), (g3, 60, 2.2))]
    em += [dict(en=[68.5, F + .6, 54.6], t0=-2, t1=fin + 1, n=10, tex="flame", vida=1.1, vel=[0, 1.1, .1], caos=.4, area=[.25, .1, .2], tam=.2, suma=True)]
    em += [dict(en=[68.5, F + 14.5, 52.5], t0=-6, t1=fin + 1, n=16, tex="big_smoke", cuadros=12, vida=5, vel=[.6, 1.3, 0], caos=.25, area=[.3, .2, .3], tam=1.1, crece=1.0, color="#e9e3e0", op=.55)]
    em += [dict(en=[66.45, F + 1.1, 58.6], t0=round(t_him, 3), n=34, tex="generic", cuadros=8, alreves=True, vida=.6, vel=[0, .4, .5], caos=2.2, area=[1.3, .7, .3], tam=.32, frena=3, color="#fff3d0")]
    c.append(dict(tipo="motas_mc", em=em))
    for q, col, r, k in (([68.5, F + 1.3, 56.0], "#ff9a45", 9, [[0, 3.0], [fin, 3.0]]), ([65.5, F + 2.6, 57.6], "#ffc887", 9, [[0, 2.6], [fin, 2.6]]), ([71.0, F + 2.6, 57.6], "#ffc887", 8, [[0, 2.2], [fin, 2.2]]), ([68, A + 3.2, 59.6], "#ffd7a0", 9, [[0, 3.6], [fin, 3.0]]), ([58.5, F + 3, 63], "#a9c4ff", 12, [[0, .8], [fin, 1.6]]), ([60.6, F + 2.7, 59.6], "#ffd29a", 6, [[0, 1.6], [fin, 1.6]])):
        c.append(dict(tipo="luz_mc", en=q, color=col, radio=r, k=k, titila=.14 if col == "#ff9a45" else .03))
    c.append(dict(tipo="apagon_mc", k=[[0, 1]], sol=[[0, .76]], cielo=[[0, .94]]))     # la nieve se quemaba (255, 255, 250)
    cam = [O(0, (69.4, A + 1.75, 63.4), (68.1, A + 1.3, 58.4), 40), O(t_mic, (69.0, A + 1.6, 62.6), (68.0, A + 1.2, 58.6), 38), O(t_gur + .15, (68.4, A + 1.6, 63.2), (67.6, A + 1.1, 58.6), 41), O(t_gur + 1.35, (62.0, F + 4.4, 73.6), (62.8, F + 3.3, 58), 42), O(t_gur + 2.0, (63.0, F + 4.4, 71.2), (63.6, F + 3.5, 58), 41), O(t_ros + .3, (64.0, F + 4.2, 70.7), (64.4, F + 3.5, 58), 41), O(t_vil + .2, (67.4, F + 3.8, 69.2), (67.6, F + 3.55, 58), 41),
           O(t_hmm, (67.0, F + 1.9, 64.2), (67.2, F + 1.1, 58.6), 37), O(d_ald + 1.6, (66.8, F + 1.8, 63.6), (67.1, F + 1.0, 58.6), 36), O(t_zom - .1, (56.6, F + 2.0, 65.3), (61.0, F + 1.2, 58.5), 41), O(g2, (57.2, F + 1.7, 64.4), (61.3, F + 1.1, 58.4), 40), O(g3 + .15, (57.9, F + 1.7, 64.8), (62.0, F + 1.1, 58.5), 41),
           O(t_same - .1, (65.0, F + 1.75, 65.6), (65.3, F + 1.35, 58.5), 40), O(t_sid, (65.7, F + 1.6, 64.6), (65.72, F + 1.35, 58.5), 39), O(t_him - .1, (66.4, F + 1.55, 63.9), (66.42, F + 1.4, 58.5), 38), O(fin, (66.5, F + 1.6, 63.6), (66.45, F + 1.45, 58.5), 38)]
    T.escribe(c, cam, hora="dorada", suelo=F, smin=60, sol=[-55, 26, 42], desenfoque=[[0, 3], [t_gur + .3, 2], [t_gur + 1.3, 0], [t_vil, .5], [t_hmm, 3], [t_zom, 2], [fin, 3]], aire=dict(nubesY=70, nubes=.6, solTam=.01, solK=.85))
    eventos2d("T4", [(t_lean, "se dobla sobre el micrófono"), (g1, "primer golpe a la puerta"), (g2, "segundo golpe"), (g3, "la puerta se rompe")])
    cuadros("T4", [.05, t_lean + .4, t_mic + .2, t_gur + .2, t_gur + .7, t_gur + 1.35, t_str + .1, t_ros + .4, t_ros + 1.4, t_vil, t_hmm + .2, d_ald - .2, d_ald + .3, d_ald + 1.1, d_ald + 1.7, t_zom - .4, t_zom + .1, g1 + .02, g2 + .05, g3 - .05, g3 + .08, g3 + .3, t_cat + .5, t_vi2 + .2, t_same + .1, t_same + .9, t_sid + .2, t_hunt + .3, t_him - .05, t_him + .1, t_him + .5, fin - .1])
    m = K + "mob/zombie/"
    sfx("T4", [(.05, K + "block/campfire/crackle1.ogg", .25), (t_lean, K + "step/wood1.ogg", .3), *[(t_gur + .9 + i * .5, K + f"step/sand{i % 4 + 1}.ogg", .25) for i in range(2)], *[(t_ros - .8 + i * .38, K + f"step/wood{i % 4 + 1}.ogg", .22) for i in range(5)], *[(d_ald + 1.75 + i * .16, K + f"step/sand{i % 4 + 1}.ogg", .35) for i in range(int((g1 - .3 - d_ald - 1.75) / .16))],
               *[(g3 + .9 + i * .25, K + f"step/wood{i % 4 + 1}.ogg", .3) for i in range(2)], (t_him, K + "random/pop.ogg", .5), (t_same + .8, K + "block/campfire/crackle3.ogg", .3)])


# ================================================================================================== T2 · DISPAROS EN CÁMARA LENTA (p12_3-6)
def T2():
    T = Toma("T2"); W = _W("T2"); F = MU.T2G + 1; O = T.camOjo; fin = T.L(T.t1); a, b, h, j = "p12_3", "p12_4", "p12_5", "p12_6"
    t_dan, t_exp, t_int, t_gun, t_took, t_slow, t_down = W(a, "Daniel"), W(a, "explosions"), W(a, "internet"), W(a, "gunshots"), W(a, "took"), W(a, "slowed"), W(a, "down", fin=True)
    t_and, t_cre, t_goes = W(b, "And"), W(b, "creeper"), W(b, "goes"); BUM = W(b, "off", fin=True) + .2     # demo_explosion_lenta (3.1 s)
    t_even, t_fuse, t_tnt, t_play, t_half = W(h, "Even"), W(h, "fuse"), W(h, "T"), W(h, "played"), W(h, "half")
    t_jeb, t_adm, t_mon, t_wou, t_any, t_des, t_pla, t_bui, t_sur, t_fam = W(j, "Jeb"), W(j, "admitted"), W(j, "monster"), W(j, "wouldn't"), W(j, "anymore"), W(j, "destroys"), W(j, "players"), W(j, "build"), W(j, "survives"), W(j, "famous")
    DAN, V2 = "entity/player/wide/ari.png", R + "/voxel/"
    c = [mapa("T2"), zona("T2", "«Daniel Rosenfeld didn't have any EXPLOSIONS» → desierto a pleno sol: su campo de tiro con tres cañones de sonido → principio 1", [], hondo=60),
         zona("T2b", "«every time a creeper GOES OFF» → el muro de arenisca salta en cámara lenta, bloque por bloque → principio 1", [], hondo=60, id="muro", op=[[0, 1], [round(BUM, 3), 1], [round(BUM + .001, 3), 0]]),
         zona("T2c", "«it DESTROYS what players build» → la fachada de la casa vuela a velocidad normal y deja ver el cuarto → principio 1", [], hondo=60, id="fachada", op=[[0, 1], [round(t_pla, 3), 1], [round(t_pla + .001, 3), 0]])]
    c.append(dict(tipo="ambiente", niebla=dict(color="#e9d3ae", densidad=[[0, .0026], [fin, .0026]])))
    # --- 1 · Rosenfeld y los tres cañones
    c.append(dict(tipo="mob_mc", mob="player", id="daniel", tex=DAN, y=F, camina=[[-.6, 34.6, 60.2], [1.5, 37.6, 60.6], [t_slow + .3, 37.6, 60.6]], rumboK=[[0, 70], [1.4, 70], [1.7, 10], [t_int - .4, 10], [t_int, 90], [t_slow, 90]], ofrece=[[t_exp - .7, 0], [t_exp - .3, .55], [t_exp + .9, .55], [t_exp + 1.2, 0], [t_took - .2, 0], [t_took, .9], [t_down, .9]], mira=[dict(t0=1.4, t1=t_int - .4, a="camara", max=.8)], ancla="daniel",
                  estrella="«he didn't have any EXPLOSIONS» → el compositor llega a su campo de tiro y enseña las manos vacías → principio 1"))
    TIR = [(t_gun, 57.5), (t_gun + .3, 59.5), (t_gun + .55, 61.5), (t_took, 57.5), (t_took + .2, 59.5)]; LEN = t_slow      # el último disparo es el que se estira
    em = []
    for t, z in TIR:                                                 # disparo: fogonazo, bala de chispa y golpe en la diana, todo en 0.2 s
        em += [dict(en=[40.4, F + 1.5, z], t0=round(t, 3), n=3, tex="flash", vida=.12, vel=[3, 0, 0], caos=.3, area=[.1, .1, .1], tam=1.3, suma=True, color="#ffd27a"), dict(en=[40.4, F + 1.5, z], t0=round(t, 3), n=7, tex="big_smoke", cuadros=12, vida=.7, vel=[1.8, .5, 0], caos=.6, area=[.15, .15, .15], tam=.5, crece=1.2, frena=3),
               dict(en=[40.6, F + 1.5, z], t0=round(t, 3), n=4, tex="spark", cuadros=8, vida=.17, vel=[34, 0, 0], caos=.2, area=[.3, .03, .03], tam=.32, suma=True, color="#ffe08a"), dict(en=[45.9, F + 1.5, z], t0=round(t + .13, 3), n=9, tex="generic", cuadros=8, alreves=True, vida=.45, vel=[-2.4, 1, 0], caos=1.6, area=[.05, .3, .3], tam=.24, color="#f2d6c0")]
    em += [dict(en=[40.7, F + 1.5, 61.5], t0=round(LEN, 3), n=7, tex="big_smoke", cuadros=12, vida=2.0, vel=[1.9, .9, -.4], caos=1.1, area=[.2, .2, .2], tam=.7, crece=1.2, frena=1.0, color="#e9dcc4", op=.85), dict(en=[40.7, F + 1.5, 61.5], t0=round(LEN, 3), n=16, tex="spark", cuadros=8, vida=1.9, vel=[2.6, .5, 0], caos=1.6, area=[.1, .1, .1], tam=.3, suma=True, color="#ffd27a")]
    c.append(dict(tipo="anillos_voz", origen=[40.5, F + 1.5, 59.5], items=[dict(t=round(t, 3), dur=.3, de=[40.5, F + 1.5, z], a=[45.6, F + 1.5, z], r=[.12, .3], c=["#ff7a1e", "#ff9a2e"], ruido=[.05, .05]) for t, z in TIR] + [dict(t=round(LEN + i * .3, 3), dur=2.0, de=[40.6, F + 1.5, 61.5], a=[46.4, F + 1.9, 61.9], r=[.15, 1.35], c=["#ff9a2e", "#2fb84a"], ruido=[.05, .4]) for i in range(5)], n=38, tam=.06, t0=round(t_gun, 3), semilla=21, vuelve="el sonido se ve como anillo en todo el video",
                  estrella="«he took GUNSHOTS, and SLOWED them DOWN» → el mismo disparo: seco y apretado las primeras veces; estirado, gordo y verde la última → principio 2"))
    # --- 2 · el creeper y el muro, en cámara lenta
    X1, Y1, Z1 = MU.BOOM1
    c.append(dict(tipo="mob_mc", mob="creeper", id="cre1", y=F, camina=[[t_down - .6, 61.5, 65.5], [t_cre + .1, 57.6, 61.6]], rumboK=[[t_down, -35], [t_cre, -35], [t_goes, 0]], t1=round(BUM, 3), escala=1, blanco=[q for i in range(4) for q in ([round(t_goes - .3 + i * .36, 3), 0], [round(t_goes - .2 + i * .36, 3), .55], [round(t_goes - .1 + i * .36, 3), .55], [round(t_goes + i * .36, 3), 0])], tiembla=[[t_goes - .1, 0], [BUM, 2]], mira=[dict(t0=t_cre, t1=BUM, a="camara", max=.7)], ancla="creeper",
                  estrella="«every time a creeper GOES OFF» → se para junto al muro, parpadea en blanco y revienta → principio 1"))
    c.append(dict(tipo="escombro_mc", cajas=V2 + "T2b_cajas.json", centro=[X1, Y1 - .6, Z1], fuerza=9, arriba=5, ritmo=[[round(BUM, 3), 0], [round(BUM + .08, 3), .14], [round(BUM + 2.5, 3), .74], [round(BUM + 3.6, 3), 2.2], [round(BUM + 6, 3), 4.6]], suelo=F, t1=1e6, t0=round(BUM, 3), semilla=5, estrella="«the game SLOWS them down again» → cada bloque del muro flota y gira a un cuarto de velocidad → principio 1"))
    em += [dict(en=[X1, Y1 + .2, Z1], t0=round(BUM, 3), n=24, tex="explosion", cuadros=16, vida=2.5, vel=[0, .8, .2], caos=3.6, area=[.6, .5, .6], tam=1.5, crece=.8, frena=1.3, color="#e4d9c6"), dict(en=[X1, Y1, Z1], t0=round(BUM, 3), n=26, tex="big_smoke", cuadros=12, vida=3.0, vel=[0, .9, 0], caos=1.7, area=[1, .5, .8], tam=1.3, crece=.8, frena=.8, op=.8), dict(en=[X1, Y1, Z1], t0=round(BUM, 3), n=2, tex="flash", vida=.34, vel=[0, 0, 0], caos=.2, area=[.1, .1, .1], tam=5, suma=True, color="#ffdf9e"), dict(en=[X1, F + .3, Z1], t0=round(BUM + .1, 3), n=40, tex="generic", cuadros=8, alreves=True, vida=2.6, vel=[0, .5, 0], caos=3.4, area=[.8, .2, .8], tam=.5, frena=1.2, color="#e6cf98")]
    # --- 3 · el duelo: TNT y creeper unidos por una mecha
    XC, XT, ZD = 69.4, 75.6, 61.0; q1 = t_fuse; q2 = W(h, "speed", fin=True)
    des = lambda t0, t1, per: [q for i in range(int((t1 - t0) / per)) for q in ([round(t0 + i * per, 3), 0], [round(t0 + i * per + .02, 3), 1], [round(t0 + (i + .5) * per, 3), 1], [round(t0 + (i + .5) * per + .02, 3), 0])]  # noqa: E731
    c.append(dict(tipo="tnt_mc", en=[XT, F, ZD], blanco=des(q1, q2 + .6, .5), hincha=[[q1, 1], [q2 + .6, 1.06]], t0=0, rumbo=0, estrella="«it's the FUSE of a block of TNT» → la TNT se enciende y parpadea a su ritmo de siempre → principio 1"))
    c.append(dict(tipo="mob_mc", mob="creeper", id="cre2", x=XC, z=ZD, y=F, rumbo=90, t0=1.0, escala=1, blanco=[[a_, b_ * .6] for a_, b_ in des(t_play, q2 + .9, 1.0)], tiembla=[[t_play, 0], [t_play + .1, .8], [q2 + .6, .8]], mira=[dict(t0=t_even, t1=t_fuse - .2, a="camara", max=.7)], ancla="duelo", vuelve="el creeper es el tema de la sección",
                  estrella="«played at HALF SPEED» → el creeper parpadea con la misma mecha, a la mitad de ritmo que la TNT → principio 2"))
    c.append(dict(tipo="mecha_mc", camino=[[XT - .55, F, ZD], [74.2, F, ZD + .7], [72.8, F, ZD - .2], [71.4, F, ZD + .6], [XC + .35, F, ZD]], quema=[[q1, 0], [t_play, .5], [q2 + .5, .98], [q2 + .6, 1]], t0=round(q1, 3), estrella="«even the HISS is borrowed» → UNA mecha de pólvora: la chispa sale de la TNT y llega a los pies del creeper → principio 2"))
    # --- 4 · Jeb, el monstruo que ya no entraría y la casa
    XJ = 90.4; hiss = t_des - .15
    c.append(dict(tipo="mob_mc", mob="player", id="jeb", tex="entity/player/wide/noor.png", y=F, camina=[[t_jeb - 1.2, 94.0, 64.6], [t_jeb + .4, XJ, 63.6], [t_pla, XJ, 63.6], [t_pla + .5, 92.6, 64.2], [t_sur, 92.6, 64.2]], rumboK=[[0, -70], [t_jeb + .4, -70], [t_jeb + .7, -25], [t_mon - .2, -25], [t_mon + .1, -80], [fin, -80]], ofrece=[[t_mon - .2, 0], [t_mon + .1, .9], [t_wou + .4, .9], [t_any + .3, 0]], niega=[[t_wou, 0], [t_wou + .1, 1], [t_any + .3, 1], [t_any + .5, 0]], mira=[dict(t0=t_jeb + .4, t1=t_mon - .3, a="camara", max=.8)], ancla="jeb",
                  estrella="«JEB, who runs the game today, has admitted» → Jeb señala al creeper parado en la entrada de una casa → principio 1"))
    X2, Y2, Z2 = MU.BOOM2
    c.append(dict(tipo="mob_mc", mob="creeper", id="cre3", y=F, camina=[[t_half, 86.4, 66.0], [t_mon - .2, 87.4, 62.3]], rumboK=[[t_half, 160], [t_mon - .2, 160], [t_mon + .2, 25], [t_any + .3, 25], [t_des - .1, 180]], fantasma=[[0, 1], [t_wou - .1, 1], [t_wou + .15, .28], [t_any + .35, .28], [t_des - .1, 1]], t1=round(t_pla, 3), blanco=[[hiss, 0], [hiss + .08, .6], [hiss + .2, 0], [hiss + .3, .7], [t_pla, .7]], ancla="creeper3", vuelve="el creeper es el tema de la sección",
                  estrella="«probably wouldn't be ADDED anymore» → el creeper se queda transparente, como si lo borraran del juego → principio 2"))
    c.append(dict(tipo="escombro_mc", cajas=V2 + "T2c_cajas.json", centro=[X2, Y2 - .7, Z2 - 1.5], fuerza=11, arriba=7, ritmo=[[round(t_pla, 3), 0], [round(t_pla + 8, 3), 8]], suelo=F, t1=1e6, t0=round(t_pla, 3), semilla=9, vuelve="segunda explosión, a velocidad normal", estrella="«destroys what players BUILD» → tablones y vidrios de la casa por el aire → principio 1"))
    em += [dict(en=[X2, Y2, Z2 - 1], t0=round(t_pla, 3), n=24, tex="explosion", cuadros=16, vida=.75, vel=[0, 1.2, .6], caos=4.6, area=[1.2, .8, .8], tam=2.0, frena=3, color="#e4d9c6"), dict(en=[X2, Y2, Z2 - 1], t0=round(t_pla + .05, 3), n=26, tex="big_smoke", cuadros=12, vida=2.4, vel=[.5, 1.5, 0], caos=1.6, area=[1.6, .6, 1], tam=1.2, crece=.8, frena=.6, op=.75), dict(en=[X2, F + .4, 58], t0=round(t_pla + .4, 3), t1=fin + 1, n=8, tex="big_smoke", cuadros=12, vida=1.8, vel=[.3, 1.2, 0], caos=.3, area=[1.4, .2, .5], tam=.7, crece=.8, op=.6)]
    # --- 5 · solo vive porque es famoso: pedestal, público y cohetes
    c.append(dict(tipo="mob_mc", mob="creeper", id="famoso", x=105.5, z=58.5, y=F + 2, rumboK=[[t_bui, 0], [t_sur, -14], [t_fam, 14], [fin, -4]], escala=1.15, t0=1.5, mira=[dict(t0=t_sur, t1=fin + 1, a="camara", max=.6)], ancla="famoso", vuelve="el creeper es el tema de la sección",
                  estrella="«it only survives because it's FAMOUS» → en un pedestal de oro, con el público saltando y los cohetes encima → principio 2"))
    PUB = [("kai", 101.4, 62.9, 150), ("makena", 102.8, 64.3, 163), ("efe", 104.5, 64.9, 175), ("sunny", 107.4, 64.7, 190), ("steve", 109.4, 63.3, 208)]
    for i, (n, x, z, ru) in enumerate(PUB):
        s0 = t_sur + .12 * i
        c.append(dict(tipo="mob_mc", mob="player", id="pub" + str(i), tex=f"entity/player/wide/{n}.png", x=x, z=z, y=F, rumbo=ru, t0=round(t_bui - 1, 3), yk=[[t_bui, F]] + [q for k in range(9) for q in ([round(s0 + k * .42, 3), F], [round(s0 + k * .42 + .17, 3), F + .55], [round(s0 + k * .42 + .34, 3), F])], ofrece=[[s0 - .2, 0], [s0 + .1, 1]], vuelve="público del famoso"))
    for i, (x, y, z, t, k) in enumerate(((101.5, 18.4, 55, t_sur + .5, "#ff5a4a"), (109.4, 19.2, 55, t_fam, "#5ad1ff"), (105.4, 20.6, 54, t_fam + .45, "#7dff6a"), (102.4, 19.6, 54, t_fam + .85, "#ffd84a"))):
        em += [dict(en=[x, y, z], t0=round(t, 3), n=70, tex="spark", cuadros=8, vida=1.2, vel=[0, .1, 0], caos=4.6, area=[.1, .1, .1], tam=.42, suma=True, frena=2.0, color=k), dict(en=[x, y, z], t0=round(t, 3), n=2, tex="flash", vida=.25, vel=[0, 0, 0], caos=0, area=[.05, .05, .05], tam=3, suma=True, color=k)]
    em += [dict(en=[105.5 + dx, F + 3.0, 58.9], t0=round(t_sur, 3), t1=fin + 1, n=5, tex="glint", vida=.7, vel=[0, .2, 0], caos=.3, area=[.9, .8, .3], tam=.35, suma=True, color="#ffe9a0") for dx in (-1, 1)]
    c.append(dict(tipo="motas_mc", em=em))
    c.append(dict(tipo="apagon_mc", k=[[0, 1]], sol=[[0, .56], [t_exp + .3, .56], [t_int - .3, .46], [t_down, .46], [t_and + .9, .66], [t_bui + .3, .66], [t_sur, .56]], cielo=[[0, .95]]))     # la arena a pleno sol se quemaba (255, 255, 140)
    for q, col, r, k in (([40.8, F + 1.6, 60.6], "#ffe9cc", 6, [[t_gun - .02, 0], [t_gun, .5], [t_gun + .1, 0]] + [z_ for t, _ in TIR[1:] for z_ in ([t - .02, 0], [t, .5], [t + .1, 0])] + [[LEN - .02, 0], [LEN, .5], [LEN + .5, 0]]), ([X1, Y1 + .6, Z1 + 1.4], "#ffd9a0", 13, [[BUM - .02, 0], [BUM, 6], [BUM + 1.2, 0]]), ([X2, Y2 + .6, Z2 + 1], "#ffd9a0", 12, [[t_pla - .02, 0], [t_pla, 6], [t_pla + .4, 0]])):
        c.append(dict(tipo="luz_mc", en=q, color=col, radio=r, k=k, titila=0))
    cam = [O(0, (36.6, F + 2.6, 68.6), (38.4, F + 1.3, 59), 42), O(t_exp - .4, (38.6, F + 1.9, 66.2), (38.8, F + 1.1, 59.6), 42), O(t_int - .1, (40.8, F + 2.4, 69.8), (41.5, F + 1.0, 59.5), 42), O(t_took + .3, (41.0, F + 2.3, 69.4), (41.6, F + .7, 59.5), 42), O(t_slow + .1, (41.0, F + 2.3, 69.2), (41.6, F + .7, 59.5), 42), O(t_down + .1, (43.0, F + 2.2, 66.8), (43.3, F + .7, 60.2), 42),
           O(t_and + 1.35, (57.4, F + 2.6, 72.4), (57.8, F + 1.2, 60), 42), O(t_goes, (57.0, F + 1.5, 67.6), (57.5, F + 1.0, 60.4), 41), O(BUM - .02, (57.0, F + 1.5, 67.2), (57.5, F + .9, 60.4), 41), O(BUM + .2, (57.0, F + 2.0, 69.6), (57.5, F + 1.2, 60.2), 43), O(BUM + 2.3, (58.6, F + 2.6, 71.6), (57.9, F + 1.5, 60.2), 43),
           O(t_even + .9, (72.0, F + 1.9, 69.6), (72.6, F + .5, 61), 41), O(t_fuse + .3, (73.0, F + 1.6, 68.6), (72.8, F - .07, 61), 41), O(q2, (71.9, F + 1.5, 68.2), (72.3, F - .12, 61), 41), O(q2 + .25, (72.2, F + 1.6, 68.4), (72.5, F + .08, 61), 41),
           O(t_jeb + 1.0, (89.0, F + 2.5, 73.6), (88.8, F + 2.1, 60), 42), O(t_mon + .2, (88.8, F + 1.9, 69.4), (88.7, F + 1.5, 60.5), 41), O(t_any, (88.6, F + 1.8, 68.8), (88.5, F + 1.5, 60.5), 41), O(t_pla, (88.4, F + 2.1, 70.6), (88.4, F + 2.0, 60), 42), O(t_pla + .25, (88.4, F + 2.5, 73.6), (88.4, F + 2.4, 60), 43), O(t_bui + .5, (88.7, F + 2.5, 73.2), (88.5, F + 2.2, 60), 42),
           O(t_sur - .15, (103.6, F + 2.6, 72.6), (105.2, F + 3.0, 59), 43), O(fin, (106.4, F + 1.9, 70.6), (105.5, F + 3.2, 59), 43)]
    T.escribe(c, cam, hora="dia", suelo=F, smin=60, sol=[-38, 40, 34], desenfoque=[[0, 2], [t_and, 0], [t_and + 1.4, 1], [t_even, 0], [t_even + 1.2, 2], [t_jeb, 0], [t_jeb + 1, 1], [fin, 1]], aire=dict(nubesY=64, nubes=.5))
    eventos2d("T2", [(t_exp, "manos vacías"), (t_gun, "tres disparos"), (LEN, "el disparo se estira"), (BUM, "explosión en cámara lenta"), (t_fuse, "la mecha se enciende"), (t_wou, "el creeper se vuelve transparente"), (t_pla, "la casa vuela"), (t_fam, "cohetes")])
    cuadros("T2", [.1, t_dan, t_exp + .2, t_int, t_gun + .04, t_gun + .34, t_took + .05, t_slow + .1, t_slow + .8, t_down, t_and + .7, t_and + 1.4, t_cre, t_goes + .2, BUM - .1, BUM + .06, BUM + .4, BUM + 1.0, BUM + 1.8, BUM + 2.3, t_even + .6, t_even + 1.2, t_fuse + .1, t_tnt, t_play, t_half, q2, t_jeb + .5, t_jeb + 1.1, t_adm + .2, t_mon + .2, t_wou + .4, t_any, t_des, t_pla - .05, t_pla + .08, t_pla + .3, t_bui, t_bui + .5, t_sur - .4, t_sur, t_sur + .7, t_fam + .1, t_fam + .6, fin - .1])
    st = lambda t0, t1, n: [(t0 + i * .3, K + f"step/{n}{i % 4 + 1}.ogg", .22) for i in range(int((t1 - t0) / .3))]  # noqa: E731
    sfx("T2", [*st(.05, 1.5, "stone"), *[q for t, _ in TIR for q in ((t, K + "random/click.ogg", .3), (t, K + "random/explode4.ogg", .4))], (LEN, K + "random/explode2.ogg", .5), *st(t_down + .2, t_cre, "sand"), *st(t_jeb - .3, t_jeb + .4, "sand"), (t_wou, K + "random/pop.ogg", .4), (t_pla, K + "random/explode1.ogg", .8), (t_pla + .35, K + "dig/wood1.ogg", .4), (t_pla + .6, K + "dig/wood3.ogg", .35), (t_sur + .5, K + "random/explode3.ogg", .2), (t_fam, K + "random/explode3.ogg", .2), (t_fam + .05, K + "random/levelup.ogg", .35)])


# ================================================================================================== T9 · UN CONEJO LLAMADO TOAST (p5_1-4)
def T9():
    T = Toma("T9"); W = _W("T9"); F = MU.T9G + 1; O = T.camOjo; fin = T.L(T.t1); a, b, h, d = "p5_1", "p5_2", "p5_3", "p5_4"
    t_tag, t_wri, t_fur, t_chg, t_blk, t_whi, t_pat, t_no = W(a, "tag"), W(a, "write"), W(a, "fur"), W(a, "changes"), W(a, "Black"), W(a, "white"), W(a, "pattern"), W(a, "no")
    t_real, t_jun, t_her, t_gone, t_mis, t_week = W(b, "real"), W(b, "June"), W(b, "Her"), W(b, "gone"), W(b, "missing"), W(b, "week", fin=True)
    t_ask, t_put, t_rem, t_each, t_dev, t_ryan, t_did, t_it = W(h, "asked"), W(h, "put"), W(h, "remember"), W(h, "each"), W(h, "developer"), W(h, "Ryan"), W(h, "did"), W(h, "did") + .15
    t_last, t_bre, t_toa, t_bab, t_nev, t_eve, t_one, t_you = W(d, "last"), W(d, "breed"), W(d, "Toast"), W(d, "babies"), W(d, "never"), W(d, "every"), W(d, "one", n=2) if False else W(d, "get"), W(d, "name")
    C = "entity/rabbit/"; X, Z = 64.0, 63.0
    c = [mapa("T9"), zona("T9", "«put a name tag on any RABBIT» → claro de cerezos en flor con una cabaña rosa → principio 1", [], hondo=60)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#f3d9e4", densidad=[[0, .0042], [fin, .0042]])))
    em = [dict(en=[x, F + 6, z], t0=-6, t1=fin + 1, n=34, tex="cherry", cuadros=12, vida=6, vel=[.55, -1.15, .2], caos=.5, area=[8, 2, 6], tam=.2) for x, z in ((56, 58), (68, 60), (78, 56))]
    # --- 1 · el conejo café, la etiqueta y el cambio de pelo
    t_cae = t_wri + .1; t_poof = t_chg + .1
    c.append(dict(tipo="mob_mc", mob="rabbit", id="toast", tex=C + "brown.png", texEn=[[round(t_poof, 3), C + "toast.png"]], y=F, camina=[[-.3, 58.6, 62.4], [1.5, X, Z], [t_real + .2, X, Z], [t_real + 1.6, 61.7, 61.6], [t_her - .9, 61.7, 61.6], [t_mis + .75, 74.6, 60.2]], rumboK=[[0, 80], [1.35, 80], [1.6, 10], [t_blk - .1, 10], [t_no - .1, 370], [t_real, 370], [t_real + .2, 280], [t_real + 1.6, 280], [t_real + 1.9, 330], [t_her - 1.0, 330], [t_her - .85, 450]],
                  fantasma=[[0, 1], [t_mis + .1, 1], [t_mis + .7, 0]], t1=round(t_mis + .75, 3), mira=[dict(t0=1.6, t1=t_blk, a="camara", max=.6), dict(t0=t_real + 1.8, t1=t_her - 1, a=[60.4, F + 1.6, 61.6], max=.7)], sombraTam=.6, ancla="toast",
                  estrella="«write the word Toast, and its FUR CHANGES» → el conejo café recibe la etiqueta, se va en una nube y sale blanco y negro; gira para enseñar el dibujo → principio 1"))
    c.append(dict(tipo="objeto_mc", tex="name_tag", camino=[[t_tag - .1, X, F + 2.9, Z + .1], [t_wri, X, F + 1.15, Z + .15], [t_cae + .25, X, F + 1.05, Z + .15], [t_cae + .5, X, F + .55, Z + .1]], gira=110, tam=[[t_tag - .1, 0], [t_tag + .1, .55], [t_cae + .25, .55], [t_cae + .5, .1]], t0=round(t_tag - .1, 3), t1=round(t_cae + .5, 3), estrella="«put a NAME TAG on any rabbit» → la etiqueta del juego baja girando y se le mete en la cabeza → principio 1"))
    em += [dict(en=[X, F + .4, Z], t0=round(t_cae + .45, 3), n=16, tex="glint", vida=.6, vel=[0, .6, 0], caos=1.3, area=[.25, .2, .25], tam=.2, suma=True, color="#ffe9a0"), dict(en=[X, F + .35, Z + .1], t0=round(t_poof - .05, 3), n=30, tex="generic", cuadros=8, alreves=True, vida=.7, vel=[0, .5, .1], caos=1.6, area=[.35, .3, .3], tam=.34, frena=3)]
    # --- «no other rabbit has»: los cinco pelajes normales
    for i, (k, x0, z0, x1, z1, ru) in enumerate((("brown", 57.5, 61.0, 62.5, 61.7, 25), ("white", 70.6, 61.0, 65.6, 61.7, -25), ("gold", 58.0, 59.0, 63.3, 60.6, 10), ("black", 70.0, 59.0, 64.8, 60.6, -10), ("salt", 57.4, 64.4, 62.0, 63.2, 40))):
        t0 = t_no - .75 + .09 * i
        c.append(dict(tipo="mob_mc", mob="rabbit", id="otro" + str(i), tex=C + k + ".png", y=F, camina=[[t0, x0, z0], [t0 + 1.15, x1, z1], [t_real - .1, x1, z1], [t_real + 1.3, x1 + (-6 if x1 < X else 7), z1 - 3]], rumboK=[[t0, 90 if x1 > x0 else -90], [t0 + 1.05, 90 if x1 > x0 else -90], [t0 + 1.3, ru], [t_real - .1, ru], [t_real + .1, -110 if x1 < X else 110]], t0=round(t0, 3), t1=round(t_real + 1.3, 3), mira=[dict(t0=t0 + 1.2, t1=t_real, a=[X, F + .4, Z], max=.8)], vuelve="los pelajes normales del juego", **(dict(estrella="«a pattern NO OTHER RABBIT has» → llegan los otros cinco pelajes del juego y ninguno se le parece → principio 1") if i == 0 else {})))
    # --- 2 · el Toast de verdad: la chica, el conejo que se va, la etiqueta en el pasto
    c.append(dict(tipo="mob_mc", mob="player", id="ella", tex="entity/player/wide/alex.png", y=F, camina=[[t_no + .3, 58.2, 58.4], [t_jun - .1, 60.3, 61.2], [t_mis + .3, 60.3, 61.2], [t_ask - .1, 64.0, 61.0], [t_last - .5, 64.0, 61.0], [t_last + 1.3, 56.0, 60.0]], rumboK=[[t_jun - .2, 40], [t_jun + .2, 62], [t_mis, 62], [t_mis + .3, 90], [t_ask - .1, 90], [t_ask + .2, 20], [t_dev, 20], [t_ryan, 62], [t_it, 62], [t_it + .4, 24], [t_last - .6, 24], [t_last - .3, -82]], agacha=[[t_jun, 0], [t_jun + .4, .8], [t_her + .2, .8], [t_gone, 0], [t_each, 0], [t_each + .4, .7], [t_dev - .2, .7], [t_dev + .2, 0], [t_it + .5, 0]],
                  ofrece=[[t_jun + .2, 0], [t_jun + .6, .6], [t_her + .2, .6], [t_gone, 0], [t_ask, 0], [t_ask + .4, .7], [t_rem, .7], [t_rem + .3, 0]], mira=[dict(t0=t_jun, t1=t_gone, a=[61.7, F + .4, 61.6], max=.9), dict(t0=t_gone, t1=t_ask - .2, a=[74, F + .4, 60.5], max=.9), dict(t0=t_put, t1=t_dev, a=[66.0, F + .5, 62.8], max=.9)], t0=round(t_no + .3, 3), t1=round(t_last + 1.3, 3), zancada=.6, ancla="ella",
                  estrella="«her rabbit had GONE MISSING» → la chica acaricia a Toast; el conejo se va saltando y se borra al borde del claro; ella se queda buscando → principio 1"))
    c.append(dict(tipo="objeto_mc", tex="name_tag", camino=[[t_her + .175, 66.0, F + .5, 61.2], [t_her + .6, 66.7, F + .04, 63.4]], rumboK=[[0, 25]], ladeaK=[[t_her + .175, 0], [t_her + .6, 88]], tam=[[0, .6]], t0=round(t_her + .175, 3), t1=round(t_it, 3), vuelve="la misma etiqueta, tirada", estrella="«gone missing that WEEK» → en el pasto solo queda su etiqueta → principio 2"))
    c.append(dict(tipo="mob_mc", mob="rabbit", id="rec", tex=C + "toast.png", y=F, escala=1.0, fantasma=[[t_put, 0], [t_put + .3, .5], [t_it, .5], [t_it + .05, 1]], tinte=[[t_put, "#b9d6ff"], [t_it, "#b9d6ff"], [t_it + .05, "#ffffff"]], t0=round(t_put, 3), camina=[[t_put, 66.0, 62.8], [t_rem + .2, 66.0, 62.8], [t_rem + 1.1, 67.8, 61.6], [t_each + 1.0, 65.6, 60.4], [t_dev + .1, 65.2, 62.6], [t_dev + .5, 66.0, 62.8], [fin, 66.0, 62.8]], rumboK=[[t_put, 0], [t_rem + .2, 0], [t_rem + .4, 110], [t_rem + 1.1, 130], [t_rem + 1.5, 230], [t_each + 1.0, 260], [t_each + 1.3, 350], [t_dev + .1, 380], [t_dev + .5, 370], [t_bre, 370], [t_bre + .3, 292], [t_bab, 292], [t_bab + .3, 365], [fin, 365]],
                  mira=[dict(t0=t_did, t1=t_last, a="camara", max=.6), dict(t0=t_eve, t1=fin + 1, a="camara", max=.7)], ancla="recuerdo", vuelve="es Toast otra vez", estrella="«put him in the GAME, so she could remember him» → primero un recuerdo azul y transparente que salta alrededor de ella; en «DID IT» se vuelve sólido → principio 2"))
    c.append(dict(tipo="mob_mc", mob="player", id="ryan", tex="entity/player/wide/zuri.png", y=F, camina=[[t_dev - .5, 73.4, 60.4], [t_ryan + .5, 67.9, 61.9], [t_last - .5, 67.9, 61.9], [t_last + 1.2, 75.5, 60.0]], zancada=.5, rumboK=[[t_ryan + .4, -78], [t_ryan + .8, -40], [t_last - .6, -40], [t_last - .3, 100]], mira=[dict(t0=t_ryan + .5, t1=t_last - .6, a=[66, F + .4, 62.8], max=1.0)], agacha=[[t_ryan + .6, 0], [t_did - .1, .85], [t_it + .7, .85], [t_it + 1.1, 0]], ofrece=[[t_ryan + .5, 0], [t_did - .1, 1], [t_it + .5, 1], [t_it + .9, 0]], t0=round(t_dev - .5, 3), t1=round(t_last + 1.2, 3), ancla="ryan", estrella="«a developer, RYAN HOLTZ, did it» → entra por la senda, se agacha y toca al recuerdo → principio 1"))
    em += [dict(en=[66, F + .4, 62.8], t0=round(t_put, 3), t1=round(t_put + .8, 3), n=12, tex="glint", vida=.7, vel=[0, .7, 0], caos=.6, area=[.35, .3, .3], tam=.2, suma=True, color="#a9d0ff"), dict(en=[66, F + .35, 62.9], t0=round(t_it - .03, 3), n=36, tex="generic", cuadros=8, alreves=True, vida=.7, vel=[0, .6, .1], caos=1.9, area=[.35, .3, .3], tam=.34, frena=3), dict(en=[66, F + .9, 62.9], t0=round(t_it + .1, 3), t1=round(t_it + 1.1, 3), n=9, tex="heart", vida=1.1, vel=[0, .8, 0], caos=.7, area=[.4, .2, .3], tam=.26), dict(en=[64.3, F + 2.0, 61.4], t0=round(t_rem, 3), t1=round(t_each + 1, 3), n=5, tex="heart", vida=1.3, vel=[0, .6, 0], caos=.4, area=[.4, .15, .2], tam=.22)]
    # --- 3 · la cría: pareja blanca, corazones, cuatro crías de otro color
    c.append(dict(tipo="mob_mc", mob="rabbit", id="pareja", tex=C + "white.png", y=F, camina=[[t_last + .2, 60.6, 62.0], [t_bre - .05, 64.9, 62.8], [fin, 64.9, 62.8]], rumboK=[[t_bre - .15, 85], [t_bab, 72], [t_bab + .3, 5]], t0=round(t_last + .2, 3), vuelve="pelaje normal", estrella="«if you BREED Toast» → llega una coneja blanca, nariz con nariz, y suben los corazones → principio 1"))
    em += [dict(en=[65.45, F + .75, 62.9], t0=round(t_bre + .05, 3), t1=round(t_bab, 3), n=9, tex="heart", vida=1.0, vel=[0, .7, 0], caos=.5, area=[.45, .15, .2], tam=.24)]
    for i, (k, x, z, ru) in enumerate((("brown", 64.55, 63.75, -8), ("gold", 65.2, 63.95, 4), ("salt", 65.85, 63.95, -4), ("white", 66.5, 63.75, 10))):
        t0 = t_bab + .02 + .22 * i
        c.append(dict(tipo="mob_mc", mob="rabbit_baby", id="cria" + str(i), tex=C + k + ".png", y=F, camina=[[t0 + .2, 65.45, 63.3], [t0 + .75, x, z], [fin, x, z]], rumboK=[[t0, ru]], aparece=round(t0, 3), t0=round(t0, 3), escala=.8, mira=[dict(t0=t_nev - .2, t1=t_eve + .5, a="camara", max=.7)], vuelve="las crías", **(dict(estrella="«the BABIES never look like him» → una por una brincan cuatro crías: café, dorada, gris y blanca; ninguna con su dibujo → principio 1") if i == 0 else {})))
        em.append(dict(en=[65.45, F + .3, 63.3], t0=round(t0, 3), n=8, tex="generic", cuadros=8, alreves=True, vida=.45, vel=[0, .4, .1], caos=1, area=[.15, .15, .1], tam=.2, frena=3))
    # --- «in every world, you only get the ONE you name»: el claro lleno, uno solo con nombre
    import random as _r; Q = _r.Random(4); n = 0
    for x in (58.6, 60.7, 62.8, 67.6, 69.7, 71.8):
        for z in (58.4, 60.4, 64.9):
            x_, z_ = x + Q.uniform(-.5, .5), z + Q.uniform(-.5, .5); t0 = t_eve - .5 + n * .05; n += 1; r0 = Q.choice((-70, -30, 20, 60))
            c.append(dict(tipo="mob_mc", mob="rabbit", id="pra" + str(n), tex=C + ("brown", "white", "gold", "black", "salt")[n % 5] + ".png", y=F, camina=[[t0, x_ + (-2.2 if x < 65 else 2.2), z_ - .4], [t0 + 1.1, x_, z_], [t0 + 1.7, x_, z_], [t0 + 2.1, x_ + math.sin(math.radians(r0)) * .9, z_ + math.cos(math.radians(r0)) * .9]], rumboK=[[t0, 90 if x < 65 else -90], [t0 + 1.1, 90 if x < 65 else -90], [t0 + 1.4, r0]], t0=round(t0, 3), vuelve="los conejos comunes del mundo", **(dict(estrella="«in EVERY WORLD» → el claro se llena de conejos comunes → principio 1") if n == 1 else {})))
    c.append(dict(tipo="placa_mc", sigue="rec", texto="Toast", dy=.95, tam=[[t_you - .35, 0], [t_you - .12, .42], [t_you, .36]], t0=round(t_you - .35, 3), estrella="«the one YOU NAME» → el nombre flotante del juego aparece solo sobre él → principio 1"))
    c.append(dict(tipo="motas_mc", em=em)); c.append(dict(tipo="luz_mc", en=[66, F + 1.2, 63.6], color="#fff0c8", radio=5, k=[[0, 0], [t_you - .4, 0], [t_you, 3.2], [fin, 3.2]], titila=0))
    cam = [O(0, (60.9, F + .75, 65.7), (60.7, F + .5, 62.6), 38), O(1.45, (63.7, F + .75, 66.0), (63.8, F + .75, 62.9), 38), O(t_wri, (64.3, F + .75, 65.9), (64.0, F + .72, 62.9), 36), O(t_fur, (64.4, F + .65, 65.3), (64.0, F + .48, 63), 34), O(t_whi, (64.5, F + .7, 65.1), (64.0, F + .38, 63), 34), O(t_pat + .3, (64.2, F + .75, 65.2), (64.0, F + .4, 63), 34), O(t_no + .4, (63.6, F + 1.1, 66.8), (63.9, F + .4, 62.2), 38), O(t_real - .1, (63.7, F + 1.15, 66.9), (63.9, F + .5, 62.2), 38),
           O(t_jun + .2, (64.0, F + 1.9, 69.5), (64.1, F + 1.4, 60), 41), O(t_her, (64.1, F + 1.85, 69.3), (64.2, F + 1.4, 60), 41), O(t_gone, (64.8, F + 1.85, 69.4), (64.9, F + 1.4, 60), 41), O(t_week, (65.0, F + 1.5, 69.0), (64.2, F + 1.0, 61.5), 40), O(t_put, (66.4, F + 1.1, 67.4), (65.3, F + .95, 61.8), 39), O(t_each, (67.4, F + 1.7, 67.8), (65.6, F + .95, 61.5), 40), O(t_dev + .1, (67.0, F + 1.6, 68.4), (66.2, F + 1.05, 61.8), 41), O(t_did - .1, (66.5, F + 1.3, 67.2), (66.1, F + .9, 62.2), 39), O(t_it + .7, (66.3, F + 1.0, 66.4), (66.0, F + .7, 62.4), 38),
           O(t_last + .7, (65.6, F + .85, 66.3), (65.5, F + .5, 62.8), 37), O(t_bab, (65.4, F + .95, 66.6), (65.45, F + .4, 63.1), 37), O(t_nev + .6, (65.5, F + 1.9, 67.4), (65.5, F + .35, 63.4), 38), O(t_eve + 1.0, (65.6, F + 3.3, 71.0), (65.4, F + .7, 61.6), 41), O(fin, (65.8, F + 2.3, 68.4), (65.8, F + .75, 62.2), 39)]
    T.escribe(c, cam, hora="dia", suelo=F, smin=60, sol=[40, 36, 38], desenfoque=[[0, 3], [t_real, 3], [t_jun, 1], [t_week, 2], [t_last, 3], [t_eve, 2], [t_eve + 1, 0]], aire=dict(nubesY=66, nubes=.7))
    eventos2d("T9", [(t_poof, "cambia de pelo"), (t_pat, "gira y enseña el dibujo"), (t_real + .6, "los demás se van"), (t_gone, "el conejo se aleja"), (t_put, "aparece el recuerdo"), (t_it, "se vuelve sólido")])
    cuadros("T9", [.1, t_tag + .2, t_wri, t_cae + .3, t_fur, t_poof + .06, t_poof + .3, t_blk + .3, t_whi, t_pat, t_no + .1, t_no + .6, t_real + .4, t_real + 1.2, t_jun + .3, t_her - 1.5, t_her - .3, t_gone, t_mis + .4, t_week, t_ask + .2, t_put + .1, t_put + .6, t_rem + .7, t_each + .3, t_each + 1.0, t_dev, t_ryan, t_did - .1, t_it + .06, t_it + .5, t_last, t_last + .7, t_bre + .1, t_toa + .3, t_bab + .1, t_bab + .6, t_nev - .2, t_nev + .6, t_eve, t_eve + .6, t_eve + 1.1, t_you, fin - .1])
    hop = lambda t0, t1, v=.22: [(t0 + i * .33, K + f"mob/rabbit/hop{i % 4 + 1}.ogg", v) for i in range(int((t1 - t0) / .33))]  # noqa: E731
    sfx("T9", [*hop(.05, 1.4), (t_cae + .45, K + "random/orb.ogg", .25), (t_poof, K + "random/pop.ogg", .6), *hop(t_no - .7, t_no + .5), *hop(t_her - .9, t_mis + .4), (t_put, K + "random/orb.ogg", .2), *hop(t_rem + .3, t_dev, .12), *[(t_dev + i * .32, K + f"step/grass{i % 4 + 1}.ogg", .25) for i in range(4)], (t_it, K + "random/pop.ogg", .6), (t_it + .1, K + "random/levelup.ogg", .22), *hop(t_last + .3, t_bre), *[(t_bab + .02 + .22 * i, K + "random/pop.ogg", .4) for i in range(4)], *hop(t_eve - .4, t_eve + 1.2, .18), (t_you - .3, K + "random/orb.ogg", .3)])


# ================================================================================================== T6 · LA FLOR DEL GUARDIÁN (p8_3-5)
MUSGO = [dict(h="head", en=[0, 11.3, 2.2], tam=[8.6, 1.2, 9.6]), dict(h="head", en=[-3.4, 9.2, 7.3], tam=[2.6, 4, .8]), dict(h="body", en=[-6.6, 2.1, .4], tam=[6, 1.2, 10]), dict(h="body", en=[7.2, 2.1, -.2], tam=[4.6, 1.2, 9]), dict(h="body", en=[-5.2, -2.6, 6.1], tam=[7.4, 7, .8]), dict(h="body", en=[3.4, -6.4, 6.1], tam=[5, 4, .8]), dict(h="body", en=[-1.6, -12.4, 3.4], tam=[4, 5, .8]),
         dict(h="right_arm", en=[-11, 2.8, 0], tam=[4.8, 1.2, 6.8]), dict(h="right_arm", en=[-11.4, -8, 3.2], tam=[3.6, 8, .8]), dict(h="right_arm", en=[-13.2, -15, 0], tam=[.8, 9, 4.4]), dict(h="left_arm", en=[11, 2.8, 0], tam=[4.8, 1.2, 6.8]), dict(h="left_arm", en=[11, -13, 3.2], tam=[3.4, 11, .8]), dict(h="right_leg", en=[-.6, -3, 3.2], tam=[4.4, 5, .8]), dict(h="left_leg", en=[-.4, -9.4, 3.2], tam=[5, 5.4, .8]),
         dict(h="head", en=[1.6, 11.6, 2.0], tam=[7, 7, 1], tex="fern", tinte="#79b84f", cruz=1), dict(h="body", en=[-7, 2.5, .6], tam=[7, 8, 1], tex="short_grass", tinte="#79b84f", cruz=1), dict(h="left_arm", en=[11, 3.2, .4], tam=[7, 7, 1], tex="oxeye_daisy", cruz=1)]


def T6():
    T = Toma("T6"); W = _W("T6"); F = MU.T6G + 1; O = T.camOjo; fin = T.L(T.t1); a, b, h = "p8_3", "p8_4", "p8_5"
    t_cas, t_sky, t_giant, t_rob, t_cov, t_moss, t_last, t_emp, t_city = W(a, "Castle"), W(a, "Sky"), W(a, "giant"), W(a, "robot"), W(a, "covered"), W(a, "moss"), W(a, "last"), W(a, "empty"), W(a, "city")
    t_peo, t_long, t_gone, t_and, t_off, t_flo, t_left, t_gra, t_gf = W(b, "people"), W(b, "long"), W(b, "gone"), W(b, "And"), W(b, "offers"), W(b, "flower"), W(b, "left"), W(b, "grave"), W(b, "grave", fin=True)
    t_so, t_gol, t_han, t_fl2, t_lit, t_vil, t_rem, t_fl3, t_for = W(h, "So"), W(h, "golem"), W(h, "hands"), W(h, "flower"), W(h, "little"), W(h, "villager"), W(h, "remember"), W(h, "flower", n=2), W(h, "for")
    tc = round(t_so - .06, 3); TX, TZ = MU.T6TUMBA; G1, G2, S1 = (TX - 1.05, 59.9), (66.0, 60.6), 1.5      # tc: el corte a juego; G1 junto a la lápida, G2 en la aldea
    c = [mapa("T6"), zona("T6", "«a tribute to Castle in the Sky… an EMPTY CITY» → ciudad de piedra comida por el musgo, flotando sobre las nubes → principio 1", [], hondo=70, op=[[0, 1], [tc, 1], [tc + .001, 0]]),
         zona("T6b", "«So next time…» → corte a juego: el mismo gesto, ahora en una aldea llena de flores → principio 2", [], hondo=60, id="aldea", op=[[0, 0], [tc, 0], [tc + .001, 1]])]
    c.append(dict(tipo="ambiente", niebla=dict(color="#cfe2f2", densidad=[[0, .0026], [fin, .0026]])))
    # --- el guardián: gigante, cubierto de musgo; camina solo por la avenida y llega a la tumba
    gx = [[-1.5, 45.4, 59.0], [t_last + .2, 58.6, 59.0], [t_off - .45, *G1]]
    c.append(dict(tipo="mob_mc", mob="iron_golem", id="guard", y=F, escala=S1, camina=gx, rumboK=[[0, 78], [t_moss - .9, 78], [t_moss - .4, 58], [t_last, 62], [t_off - .8, 78], [t_off - .2, 60]], flor=[[0, 0], [t_off - .3, 0], [t_off + .4, 1], [tc, 1]], zancada=.75, sombraTam=1.9,
                  mira=[dict(t0=t_moss - .5, t1=t_last, a="camara", max=.7), dict(t0=t_flo + .4, t1=tc, a=[TX + .5, F + .4, TZ + 1.6], max=.8)], op=[[0, 1], [tc, 1], [tc + .001, 0]], ancla="guardian",
                  estrella="«a GIANT ROBOT covered in moss… the LAST GUARDIAN» → el gólem enorme y musgoso avanza solo entre los arcos y se detiene ante una tumba → principio 1"))
    c.append(dict(tipo="pegado_mc", sigue="guard", items=MUSGO, t0=0, estrella="«covered in MOSS» → placas de musgo y helechos del juego pegados a la cabeza, los hombros y los brazos → principio 1"))
    MANO = dict(hueso="right_arm", pos=[-11, -28.5, 3.4], rot=[46, 0, 0])
    c.append(dict(tipo="flor_mc", sigue="guard", **MANO, tam=.72, k=[[t_off - .1, 0], [t_off + .25, 1], [t_left + .1, 1], [t_left + .11, 0]], t0=round(t_off - .1, 3), estrella="«the robot OFFERS a FLOWER» → el brazo de hierro sube despacio con una amapola en la punta → principio 1"))
    r60 = math.radians(60); fwd, lad = 27.5 * math.sin(.8) / 16, 11 / 16; mano = lambda G, s: (G[0] + s * (fwd * math.sin(r60) - lad * math.cos(r60)), F + s * .78, G[1] + s * (fwd * math.cos(r60) + lad * math.sin(r60)))  # noqa: E731
    m1, m2 = mano(G1, S1), mano(G2, 1.0)
    c.append(dict(tipo="flor_mc", camino=[[t_left + .1, *m1], [t_left + .62, TX + .5, F + .5, TZ + 1.75]], ladea=[[t_left + .1, 0], [t_left + .62, -62]], tam=1.0, t0=round(t_left + .1, 3), t1=tc, vuelve="la misma amapola, ya suelta", estrella="«left on a GRAVE» → la amapola baja de la mano a la losa y se queda recostada → principio 1"))
    # --- la gente que protegía: fantasmas que se deshacen
    for i, (x, z, ru, mob) in enumerate(((59.4, 61.8, 30, "villager"), (61.6, 57.6, -20, "villager"), (64.6, 62.4, -35, "villager_baby"), (66.6, 58.0, 10, "villager"), (56.8, 58.0, 45, "villager"))):
        t0 = t_emp + .5 + .1 * i
        c.append(dict(tipo="mob_mc", mob=mob, id="gente" + str(i), x=x, z=z, rumbo=ru, yk=[[t0, F], [t_long + .1, F], [t_gone + .9, F + 2.2]], fantasma=[[t0, 0], [t0 + .5, .55], [t_long, .55], [t_gone + .55 + .05 * i, 0]], tinte="#bfe6ff", t0=round(t0, 3), t1=round(t_gone + .9, 3), sinSombra=True, mira=[dict(t0=t0 + .4, t1=t_long, a="guard", max=.9)], ancla="gente" if i == 0 else None, vuelve="la gente de la ciudad", **(dict(estrella="«THE PEOPLE it protected are LONG GONE» → alrededor del guardián aparecen vecinos transparentes, suben y se deshacen → principio 2") if i == 0 else {})))
    for q in c: q.pop("ancla", None) if q.get("ancla", 0) is None else None
    # --- la aldea: el gólem de siempre, la misma pose, y un niño
    c.append(dict(tipo="mob_mc", mob="iron_golem", id="golem", x=G2[0], z=G2[1], y=F, rumbo=60, flor=1, t0=tc, mira=[dict(t0=tc + .7, t1=fin + 1, a=[67.7, F + .8, 61.6], max=.8)], vuelve="el gólem de la aldea en la misma pose que el guardián", ancla="golem", estrella="«next time a GOLEM hands a flower» → misma pose y mismo encuadre: el guardián se volvió el gólem de la aldea → principio 2"))
    c.append(dict(tipo="flor_mc", sigue="golem", **MANO, tam=.72, k=[[tc, 1], [t_fl3 - .1, 1], [t_fl3 - .09, 0]], t0=tc, vuelve="la misma amapola"))
    nx, nz = 67.75, 61.75
    c.append(dict(tipo="mob_mc", mob="villager_baby", id="nene", y=F, camina=[[t_so + .5, 72.4, 63.0], [t_fl2 + .1, nx, nz], [fin, nx, nz]], rumboK=[[t_so, -78], [t_fl2, -78], [t_fl2 + .4, -62], [t_for - .4, -62], [t_for + .1, -18]], t0=round(t_so + .5, 3), sombraTam=1.0, mira=[dict(t0=t_fl2 + .2, t1=t_fl3 + .1, a=[m2[0], m2[1] + .5, m2[2]], max=.9), dict(t0=t_for - .3, t1=fin + 1, a="camara", max=.7)], ancla="nene",
                  estrella="«a little VILLAGER» → un aldeanito llega corriendo, mira la amapola y la recibe → principio 1"))
    c.append(dict(tipo="flor_mc", camino=[[t_fl3 - .1, *m2], [t_fl3 + .35, nx - .28, F + .34, nz + .24], [t_for - .4, nx - .28, F + .34, nz + .24], [t_for + .1, nx - .1, F + .34, nz + .36]], tam=.62, t0=round(t_fl3 - .1, 3), vuelve="la misma amapola, ahora del niño", estrella="«remember what that FLOWER was for» → la amapola pasa a las manos del niño → principio 1"))
    c.append(dict(tipo="pegado_mc", sigue="golem", items=MUSGO, cada=.02, k=[[t_rem - .1, 0], [t_rem + .15, 1.1], [t_rem + .3, 1], [fin, 1]], t0=round(t_rem - .1, 3), vuelve="el musgo del guardián", estrella="«REMEMBER» → al gólem de la aldea le brota el musgo del guardián: es él → principio 2"))
    em = [dict(en=[x, F + 5, z], t0=-6, t1=tc, n=18, tex="glint", vida=5, vel=[.5, .12, 0], caos=.35, area=[11, 4, 4], tam=.13, op=.8, color="#fff7c9") for x, z in ((54, 60), (72, 60))]
    em += [dict(en=[TX + .5, F + .6, TZ + 1.75], t0=round(t_left + .6, 3), n=10, tex="cherry", cuadros=12, vida=1.3, vel=[0, .5, 0], caos=.7, area=[.2, .1, .2], tam=.14, color="#ff6a5a")]
    em += [dict(en=[G2[0], F + 1.7, G2[1] + .5], t0=round(t_rem - .08, 3), n=26, tex="generic", cuadros=8, alreves=True, vida=.7, vel=[0, .3, .4], caos=1.5, area=[.8, 1.1, .3], tam=.24, frena=3, color="#7fb24a"), dict(en=[nx, F + 1.3, nz], t0=round(t_fl3 + .35, 3), t1=fin + 1, n=7, tex="heart", vida=1.1, vel=[0, .7, 0], caos=.5, area=[.35, .15, .2], tam=.22)]
    c.append(dict(tipo="motas_mc", em=em)); c.append(dict(tipo="apagon_mc", k=[[0, 1]], sol=[[0, .86], [fin, .86]]))
    E1 = lambda t, d, m, fv: O(t, (G1[0] + d[0], F + d[1], G1[1] + d[2]), (G1[0] + m[0], F + m[1], G1[1] + m[2]), fv)  # noqa: E731
    E2 = lambda t, d, m, fv: O(t, (G2[0] + d[0] / S1, F + d[1] / S1, G2[1] + d[2] / S1), (G2[0] + m[0] / S1, F + m[1] / S1, G2[1] + m[2] / S1), fv)  # noqa: E731
    fd, fm = (1.5, 2.7, 9.4), (.9, 1.95, .6)
    cam = [O(0, (40, F - 13, 108), (62, F - 3, 55), 46), O(t_sky, (47, F + 1, 103), (62.5, F - 1.5, 55), 46), O(t_giant - 1.7, (54.0, F + 7.5, 85), (59.6, F + 1.4, 56), 44), O(t_giant - .1, (53.6, F + 2.7, 71.8), (55.6, F + 1.7, 59.0), 42), O(t_rob + .4, (54.6, F + 2.4, 70.6), (56.6, F + 1.6, 59.0), 42), O(t_moss, (57.4, F + 2.9, 66.9), (57.3, F + 2.3, 59.2), 42), O(t_last - .1, (58.9, F + 2.9, 67.1), (58.7, F + 2.3, 59.2), 42),
           O(t_emp + .1, (64.6, F + 7.0, 84), (63.0, F + 3.6, 56), 42), O(t_long, (65.0, F + 3.4, 73.4), (64.4, F + 2.2, 58.5), 42), O(t_and, (67.6, F + 3.0, 71.4), (67.8, F + 2.1, 59.5), 41), E1(t_off + .5, (1.2, 2.5, 8.6), (.9, 1.9, .5), 40), E1(t_left, (1.8, 2.6, 8.9), (1.2, 1.75, .9), 40), E1(t_gra + .1, (2.1, 2.5, 8.7), (1.35, 1.6, 1.1), 39), E1(tc, fd, fm, 40), E2(tc + .004, fd, fm, 40),
           O(t_han, (67.6, F + 1.75, 67.4), (67.3, F + 1.25, 61), 40), O(t_vil, (68.0, F + 1.45, 66.4), (67.2, F + 1.2, 61.2), 40), O(t_rem + .3, (67.7, F + 1.5, 66.8), (67.0, F + 1.35, 61.0), 40), O(t_fl3 + .4, (67.6, F + 1.35, 66.5), (67.0, F + 1.25, 61.2), 40), O(fin, (67.7, F + 1.3, 66.2), (67.0, F + 1.25, 61.2), 40)]
    T.escribe(c, cam, hora="dia", suelo=F, smin=60, sol=[34, 44, 40], desenfoque=[[0, 0], [t_giant, .5], [t_moss, 2.5], [t_emp, .5], [t_and, 1.5], [t_left, 2.5], [tc, 2], [t_han, 2.5], [fin, 3]], aire=dict(nubesY=F - 9, nubes=1))
    eventos2d("T6", [(t_giant, "la cámara baja a la avenida"), (t_long + .1, "la gente sube y se borra"), (t_off, "el brazo sube con la flor"), (t_left + .1, "la flor cae a la losa"), (tc, "corte a juego: la aldea"), (t_rem, "le brota el musgo"), (t_fl3, "la flor pasa al niño")])
    cuadros("T6", [.05, t_cas, t_sky + .3, 3.4, t_giant - .5, t_rob + .1, t_cov, t_moss + .2, t_last, t_emp - .1, t_city, t_peo + .2, t_long + .2, t_gone, t_gone + .5, t_and + .3, t_off + .2, t_flo + .2, t_left, t_left + .4, t_gra + .1, tc - .05, tc + .05, t_gol + .2, t_fl2, t_vil + .2, t_rem + .1, t_rem + .5, t_fl3 + .1, t_fl3 + .4, t_for + .2, fin - .1])
    sfx("T6", [(.05, K + "ambient/cave/cave14.ogg", .15), *[(t_giant - .4 + i * .62, K + f"mob/irongolem/walk{i % 4 + 1}.ogg", .4 if t_giant < t_giant + i * .62 < t_last + 1 else .25) for i in range(int((t_off - .6 - t_giant) / .62))], (t_long + .1, K + "random/orb.ogg", .12), (t_left + .6, K + "dig/grass1.ogg", .4), (tc, K + "step/grass2.ogg", .3), *[(t_so + .6 + i * .24, K + f"step/grass{i % 4 + 1}.ogg", .22) for i in range(5)], (t_rem - .05, K + "dig/grass3.ogg", .45), (t_fl3 + .3, K + "random/pop.ogg", .4), (t_fl3 + .45, K + "mob/villager/yes2.ogg", .25)])


# ================================================================================================== T7 · LA SOMBRA DEL GHAST ES UN GATO (p7_0-3)
def _siluetas():
    """(ghast, [gato con la cola en 3 posturas]) en filas de «#», 46x42, para silueta_mc."""
    from PIL import Image, ImageDraw
    def filas(im): return ["".join("#" if im.getpixel((x, y)) else "." for x in range(46)) for y in range(42)]
    g = Image.new("1", (46, 42)); d = ImageDraw.Draw(g); d.rectangle((12, 3, 33, 24), fill=1)
    for i, (x, y1) in enumerate(((13, 33), (16, 38), (19, 31), (22, 36), (25, 40), (28, 32), (31, 37))): d.rectangle((x, 24, x + 1, y1), fill=1)
    G = []
    for k in range(3):                                               # sentado de frente: orejas en punta, cuerpo de pera, cola que se enrosca a la derecha
        q = Image.new("1", (46, 42)); d = ImageDraw.Draw(q); d.ellipse((12, 6, 30, 21), fill=1); d.polygon([(12, 12), (12, 0), (19, 7)], fill=1); d.polygon([(30, 12), (30, 0), (23, 7)], fill=1)
        d.ellipse((10, 17, 32, 41), fill=1); d.rectangle((13, 36, 29, 41), fill=1)
        d.line([(29, 39), (35, 38), (38, 33 - k), (37 + k, 27 - k), (40 + k, 22 - 2 * k)], fill=1, width=3); G.append(filas(q))
    return filas(g), G


def T7():
    T = Toma("T7"); W = _W("T7"); F = MU.T7G + 1; O = T.camOjo; fin = T.L(T.t1); a, b, h = "p7_1", "p7_2", "p7_3"
    t_out, t_net, t_sou, t_cry, d0 = W(a, "Out"), W(a, "Nether"), W(a, "sound"), W(a, "crying"), W(a, "crying", fin=True) + .3    # d0: arranca demo_ghast y suena SOLO ~2.5 s
    t_its, t_cat = W(b, "Rosenfeld's"), W(b, "cat"); t_he, t_c2, t_hab, t_wok, t_up, t_snd, t_hum, t_one, t_hap, t_mic, t_nxt, t_com = W(h, "said"), W(h, "cat"), W(h, "habit"), W(h, "woke"), W(h, "up"), W(h, "sounded"), W(h, "human"), W(h, "One"), W(h, "happened"), W(h, "microphone"), W(h, "next"), W(h, "complained")
    HOM = "entity/player/wide/ari.png"; GH = "entity/ghast/ghast_shooting.png"; GN = "entity/ghast/ghast.png"; ZM = MU.T7MURO + .04
    c = [mapa("T7"), zona("T7", "«Out in the NETHER» → salón de netherrack sobre un lago de lava, con un muro liso como pantalla; detrás de nosotros, un estudio en el risco → principio 1", [], hondo=70)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#6b2a1c", densidad=[[0, .0045], [fin, .0045]])))
    boca = [[0, GN], [round(d0, 3), GH], [round(d0 + 2.2, 3), GN], [round(t_snd, 3), GH], [round(t_hum + .25, 3), GN], [round(t_com, 3), GH], [round(fin + 1, 3), GN]]
    c.append(dict(tipo="mob_mc", mob="ghast", id="ghast", tex=GN, texEn=boca[1:], vuelo=[[-1, 52, 27.5, 54], [1.4, 56.5, 25.0, 57], [t_cry - .3, 62.0, 25.0, 61], [d0 + 1.2, 62.4, 25.6, 60.5], [t_cat, 61.4, 25.2, 60], [t_he + .4, 67.0, 22.0, 60], [t_hab + .3, 73.0, 18.1, 60], [t_up, 72.6, 18.0, 60.5], [t_one, 73.2, 18.3, 60], [t_mic, 72.8, 18.0, 60.4], [t_com + .1, 72.4, 18.1, 61], [fin + 1, 72.3, 18.2, 61.2]],
                  rumboK=[[0, 34], [t_cry - .3, 12], [d0, 6], [t_cat, 14], [t_hab, -14], [fin, -18]], cabeceo=0, banco=.05, ancla="ghast", estrella="«Out in the Nether, that sound is the GHAST» → baja flotando sobre la lava, llora de frente y grita justo con su sonido → principio 1"))
    c.append(dict(tipo="lagrimas_mc", sigue="ghast", hueso="body", ojo=[3.3, 1.2, 8.7], cae=1.9, t0=round(t_cry - .45, 3), t1=round(d0 + 2.3, 3), n=30, tam=.24, ancho=.95, color="#dff4ff", vuelve="el llanto del gancho, ahora del ghast", estrella="«like someone CRYING» → goterones que caen de los ojos cerrados a la lava → principio 1"))
    A, B = _siluetas(); SX, SY = 73.5, 28.5
    c.append(dict(tipo="silueta_mc", en=[SX, SY, ZM], px=.47, a=A, b=B, morfa=[[t_its + .25, 0], [t_cat + .12, 1]], ritmo=2.4, op=[[t_cry - .5, 0], [d0 + .3, .84], [t_he, .84], [t_he + .4, 0]], tam=[[t_cry - .5, .8], [d0 + 1.2, 1], [t_cat - .1, 1], [t_cat + .18, 1.1], [t_cat + .5, 1.04]], mueve=[[0, -5, 2], [d0 + 1, 0, 0], [t_cat, 0, 0]], t0=round(t_cry - .5, 3),
                  estrella="«It's Rosenfeld's CAT» → la sombra del ghast en el muro se deshace pixel por pixel y queda la de un gato que menea la cola → principio 2"))
    # --- el estudio: el gato dormido en la repisa, Rosenfeld lo despierta, el micrófono graba
    CX, CZ, A1 = 63.5, 84.25, F + 1.07; DOR = "/videos/mc_mobs_secretos/atlas/texturas/gato_dormido.png"
    ec = [[0, 1], [t_up - .12, 1], [t_up + .15, 0], [t_one - .3, 0], [t_one + .3, 1], [t_com - .2, 1], [t_com + .02, 0], [fin, 0]]
    c.append(dict(tipo="mob_mc", mob="cat", id="gato", tex=DOR, x=CX, z=CZ, y=A1, rumboK=[[0, 38], [t_up - .1, 38], [t_up + .25, 22], [t_one - .3, 22], [t_one + .3, 38], [t_com - .2, 38], [t_com + .1, 52]], texEn=[[round(t_up - .05, 3), "entity/cat/tabby.png"], [round(t_one + .2, 3), DOR], [round(t_com - .05, 3), "entity/cat/tabby.png"]], ovillo=ec, escala=1.35, tiembla=[[t_snd, 0], [t_snd + .05, .9], [t_hum + .2, .9], [t_hum + .4, 0], [t_com, 0], [t_com + .05, 1.1], [fin, 1.1]], mira=[dict(t0=t_up + .15, t1=t_one - .2, a="camara", max=.9), dict(t0=t_com, t1=fin + 1, a=[64.9, F + 2.0, 84.9], max=.9)], sombraTam=.8, ancla="gato",
                  estrella="«his cat had a strange HABIT» → un gato atigrado dormido en la repisa, con el ghast flotando detrás → principio 1"))
    c.append(dict(tipo="mob_mc", mob="player", id="daniel", tex=HOM, y=F, camina=[[t_c2 - .3, 57.9, 87.4], [t_wok - .15, 62.1, 85.45], [t_one + .1, 62.1, 85.45], [t_hap + .1, 62.15, 85.55]], rumboK=[[0, 72], [t_wok - .3, 72], [t_wok, 122], [t_one, 122], [t_one + .4, 90], [t_hap + .5, 42]], ofrece=[[t_wok - .25, 0], [t_wok + .05, .85], [t_up + .1, .85], [t_up + .35, 0]], mira=[dict(t0=t_snd, t1=t_one, a="camara", max=1.0), dict(t0=t_mic, t1=fin + 1, a="gato", max=.45, maxV=.18)], t0=round(t_c2 - .3, 3), zancada=.6, ancla="daniel",
                  estrella="«if you WOKE HIM UP» → Rosenfeld le pica el lomo y el gato se para de golpe → principio 1"))
    c.append(dict(tipo="microfono_mc", en=[65.15, A1, 84.62], alto=.42, hacia=-80, oscuro=True, foco=round(t_mic, 3), t0=round(t_one + .55, 3), estrella="«a MICROPHONE was next to him» → el micrófono de estudio queda junto a la repisa y se prende el foco rojo → principio 1"))
    c.append(dict(tipo="motas_mc", em=[dict(en=[62, 9.2, 62], t0=-4, t1=fin + 1, n=44, tex="lava", vida=1.7, vel=[0, 2.6, 0], caos=1.2, area=[17, .1, 11], tam=.3), dict(en=[64, 22, 60], t0=-6, t1=fin + 1, n=60, tex="generic_0", vida=5, vel=[.3, .5, .1], caos=.4, area=[18, 10, 14], tam=.14, color="#ff9a55", op=.9),
        dict(en=[65.0, A1 + .3, 84.7], t0=round(t_one + .55, 3), n=14, tex="generic", cuadros=8, alreves=True, vida=.5, vel=[0, .4, .2], caos=1.0, area=[.2, .7, .2], tam=.22, frena=3), dict(en=[CX, A1 + .9, CZ + .2], t0=round(t_he, 3), t1=round(t_up - .1, 3), n=3, tex="note", vida=1.4, vel=[.15, .45, 0], caos=.2, area=[.2, .05, .1], tam=.22, color="#8ed0ff")]))
    on = lambda t0, n, cada, dur, de, a_, r, col: [dict(t=round(t0 + i * cada, 3), dur=dur, de=list(de), a=list(a_), r=r, c=col, ruido=[.15, .4]) for i in range(n)]  # noqa: E731
    HG = [CX + .5, A1 + .62, CZ + .45]
    c.append(dict(tipo="anillos_voz", origen=HG, items=on(t_snd, 4, .26, 1.0, HG, [CX + 1.3, A1 + 1.5, CZ + .2], [.05, .3], ["#ffe3b0", "#ff8f6a"]) + on(t_com, 3, .3, .5, [64.3, A1 + .95, 84.8], [64.55, A1 + 1.25, 84.8], [.05, .26], ["#ffe3b0", "#ff5a4a"]), n=34, tam=.045, t0=round(t_snd, 3), semilla=71, vuelve="el sonido se ve como anillo en todo el video", estrella="«he SOUNDED HUMAN… when he COMPLAINED» → el maullido sale en anillos; la segunda vez se mete al micrófono → principio 2"))
    for q, col, r, k in (([60, 11, 62], "#ff8a3a", 52, [[0, 13], [fin, 13]]), ([72, 17, 53], "#ffb070", 48, [[0, 18], [t_cry - .5, 18], [d0 + .3, 30], [t_he, 30], [t_hab, 20], [fin, 20]]), ([54, 20, 52], "#ff9a50", 40, [[0, 16], [fin, 14]]), ([63, 27, 74], "#ffeee2", 30, [[0, 9], [t_he, 9], [t_hab, 0], [fin, 0]]), ([67.5, 20, 76], "#ffeee2", 22, [[t_he, 0], [t_hab, 5], [fin, 5]]), ([64.5, F + 3.3, 87.4], "#ffd9a0", 13, [[0, 0], [t_he - .4, 0], [t_c2, 5.0], [fin, 5.0]]), ([66.2, F + 1.7, 80.6], "#ff9a55", 8, [[t_c2, 0], [t_hab, 1.4], [fin, 1.4]]), ([65.3, F + 1.9, 85.9], "#ff3b2a", 3, [[t_mic - .05, 0], [t_mic + .05, 1.2], [fin, 1.2]])):
        c.append(dict(tipo="luz_mc", en=q, color=col, radio=r, k=k, titila=.05))
    cam = [O(0, (66.4, F + 10, 80.6), (58, F + 7, 56), 52), O(t_out, (65.6, F + 9.2, 80.0), (59.6, F + 9.0, 58), 50), O(t_cry - .1, (63.8, F + 8.8, 78.6), (62.0, F + 11.4, 60), 46), O(d0 - .05, (63.6, F + 8.8, 78.0), (62.0, F + 11.5, 60), 46), O(d0 + 1.5, (65.6, F + 9.8, 80.8), (66.8, F + 10, 50), 52), O(t_its, (66, F + 10, 81), (67.8, F + 11, 50), 51), O(t_cat + .4, (66.6, F + 10.2, 80.4), (69.0, F + 12.4, 48), 49),
           O(t_he + .15, (65.0, F + 3.2, 81.6), (67.2, F + 8.0, 58), 48), O(t_hab, (63.8, F + 2.2, 90.6), (63.9, F + 2.3, 80), 44), O(t_wok - .1, (63.7, F + 2.1, 90.2), (63.9, F + 2.2, 82), 42), O(t_up + .1, (63.4, F + 1.95, 88.9), (63.7, F + 2.0, 82), 39), O(t_snd - .1, (63.45, F + 1.95, 89.0), (63.75, F + 2.1, 82), 40), O(t_one, (63.7, F + 2.1, 90.3), (63.9, F + 2.25, 82), 42), O(t_mic, (63.9, F + 2.05, 89.9), (64.1, F + 2.15, 82), 41), O(t_com - .1, (63.95, F + 2.0, 89.6), (64.15, F + 2.15, 82), 41), O(fin, (63.8, F + 2.05, 90.4), (64.1, F + 2.45, 82), 43)]
    T.escribe(c, cam, hora="nether", suelo=F, smin=60, sol=[26, 60, 44], desenfoque=[[0, 1], [t_cry, 2], [d0 + 1.2, .5], [t_he, .5], [t_hab, 1.2], [fin, 1.2]], aire=dict(nubesY=90, nubes=0, rellenoK=1.7))
    eventos2d("T7", [(t_out, "el ghast baja"), (d0, "grita: sonido demo"), (t_its + .25, "la sombra se deshace"), (t_he, "la cámara entra al estudio"), (t_up, "el gato se para"), (t_one, "se vuelve a dormir"), (t_mic, "se prende el foco rojo")])
    cuadros("T7", [.1, 1.4, 2.6, t_out + .6, t_sou, t_cry, d0 - .1, d0 + .5, d0 + 1.2, d0 + 2.0, t_its, t_its + .5, t_cat - .05, t_cat + .3, t_he + .1, t_c2, t_hab - .1, t_hab + .5, t_wok - .2, t_up - .1, t_up + .25, t_snd + .2, t_hum + .1, t_one - .1, t_one + .5, t_hap, t_hap + .5, t_mic + .15, t_nxt + .4, t_com - .15, t_com + .15, t_com + .5, fin - .05])
    sfx("T7", [(.1, K + "liquid/lava.ogg", .3), (3.3, K + "liquid/lavapop.ogg", .3), (t_he + .2, K + "liquid/lavapop.ogg", .15), *[(t_c2 - .2 + i * .34, K + f"step/wood{i % 4 + 1}.ogg", .25) for i in range(6)], (t_hab, K + "mob/cat/purr1.ogg", .3), (t_up, K + "step/cloth1.ogg" if os.path.exists(os.path.join(MU.RAIZ, K + "step/cloth1.ogg")) else K + "step/wood3.ogg", .25), (t_snd + .02, K + "mob/cat/meow1.ogg", .35), (t_one + .5, K + "random/pop.ogg", .3), (t_mic, K + "random/click.ogg", .4), (t_com + .02, K + "mob/cat/meow4.ogg", .4), (t_com + .3, K + "mob/ghast/moan3.ogg", .4)])


# ================================================================================================== T3 · EL STRIDER QUE DABA LÁSTIMA (p11_1-4)
def T3():
    T = Toma("T3"); W = _W("T3"); F = MU.T3G + 1; O = T.camOjo; fin = T.L(T.t1); a, b, h, d = "p11_1", "p11_2", "p11_3", "p11_4"
    t_out, t_lava, t_pur, t_shi, t_sad, t_first, t_wor = W(a, "out"), W(a, "lava"), W(a, "purple"), W(a, "shiver"), W(a, "sad"), W(a, "first"), W(a, "worse")
    t_ear, t_str, t_dry, t_pul, t_leg, t_bod = W(b, "early"), W(b, "strider"), W(b, "dry"), W(b, "pulled"), W(b, "legs"), W(b, "body", fin=True)
    t_bou, t_hel, t_dam, t_unt, t_die = W(h, "bounced"), W(h, "helpless"), W(h, "damage"), W(h, "until"), W(h, "died"); t_dev, t_bra, t_cal, t_sd2, t_too, t_now, t_col = W(d, "developer"), W(d, "Brandon"), W(d, "called"), W(d, "sad"), W(d, "took"), W(d, "Now"), W(d, "cold")
    ROJ, FRI = "entity/strider/strider.png", "entity/strider/strider_cold.png"; LV = 10.75; X, Z = 64.0, 65.4
    c = [mapa("T3"), zona("T3", "«Take one out of LAVA» → bosque distorsionado azul verdoso a la orilla de un mar de lava → principio 1", [], hondo=60)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#7a3a2a", densidad=[[0, .0042], [fin, .0042]])))
    # --- el strider de hoy: sale, se pone morado, tiembla; vuelve a la lava; al final regresa
    t_v0 = t_now - 1.15
    c.append(dict(tipo="mob_mc", mob="strider", id="hoy", tex=ROJ, texEn=[[round(t_pur - .1, 3), FRI], [round(t_first + 1.55, 3), ROJ], [round(t_now + .55, 3), FRI]], camina=[[-.8, 60.6, 54.0], [t_pur - .35, X, Z], [t_first + .2, X, Z], [t_first + 1.9, 59.2, 56.4], [t_wor + 1.6, 52.0, 55.0], [t_wor + 2.0, 52.0, 55.0], [t_wor + 2.01, 81.0, 55.5], [t_die + .6, 81.0, 55.5], [t_cal, 72.0, 55.5], [t_v0, 71.2, 56.4], [t_now + .75, 68.2, 65.0], [fin, 68.2, 65.0]], yk=[[t_lava - .95, LV], [t_lava - .25, F], [t_first + .9, F], [t_first + 1.5, LV], [t_now - .3, LV], [t_now + .2, F]],
                  rumboK=[[0, 22], [t_pur - .4, 22], [t_pur, 6], [t_first, 6], [t_first + .5, 212], [t_wor + 1.6, 212], [t_wor + 2.2, -90], [t_cal, -90], [t_v0, -18], [t_now + .7, -18], [t_now + 1.0, -10]], op=[[0, 1], [t_wor + 1.9, 1], [t_wor + 1.91, 0], [t_die + .6, 0], [t_die + .61, 1]], tiembla=[[t_pur + .3, 0], [t_shi - .4, .7], [t_shi, 1.5], [t_first + .4, 1.5], [t_first + 1.5, 0], [t_now + .5, 0], [t_col - .2, 1.5], [fin, 1.5]], ancla="strider", zancada=1,
                  estrella="«it turns PURPLE and starts to SHIVER» → sale de la lava caminando, pierde el color y se queda temblando con cara triste → principio 1"))
    # --- la primera versión: rueda sin piernas
    import random as _r; Q = _r.Random(14); BJ = F - .92
    t0h = t_bod + .1; pts = [[t0h, 67.0, 65.6]]; yk = [[t_wor, LV], [t_ear, LV], [t_ear + .35, F], [t_pul + .25, F], [t_bod - .05, BJ]]; tum = [[t0h, 0]]; rk = [[t_first, -14], [t_dry, -14], [t_pul, -4], [t0h, -4]]; golpes = []; t = t0h; r_ = -4; k = 0
    while t < t_die - .25:
        du = min(Q.uniform(.44, .58), max(.3, t_die - .1 - t)); al = (.55, 1.0, .8, 1.25, .7, 1.05, .6, .35)[k % 8]; nx = min(69.4, max(61.6, pts[-1][1] + (Q.uniform(1.4, 2.6) * (1 if k % 3 == 1 else -1)))); nz = min(66.9, max(63.6, 65.4 + Q.uniform(-1.5, 1.4)))
        for i in range(1, 9): u = i / 8; yk.append([round(t + du * u, 3), round(BJ + al * 4 * u * (1 - u), 3)])
        r_ += Q.choice((-1, 1)) * Q.uniform(25, 60); pts.append([round(t + du, 3), nx, nz]); tum += [[round(t + du * .5, 3), 24 * (-1) ** k], [round(t + du, 3), 6 * (-1) ** k]]; rk.append([round(t + du, 3), r_]); t += du; k += 1; golpes.append(round(t, 3))
    muere = t_die + .08; ra = math.radians(r_); pts[-1][1:] = [64.0 + 1.38 * math.cos(ra), 65.2 - 1.38 * math.sin(ra)]; yk += [[muere, BJ], [muere + .35, F + .5]]; tum += [[muere, 0]]; px_, pz_ = 64.0, 65.2      # al morir gira sobre los pies: el cuerpo acaba en px_, pz_
    dan = [round(q, 3) for q in golpes if q > t_dam - .75][:4]
    c.append(dict(tipo="mob_mc", mob="strider", id="vieja", tex=ROJ, camina=[[t_wor, 74.0, 53.8], [t_ear - .5, 72.2, 57.0], [t_ear + .35, 70.4, 60.9], [t_dry + .3, 67.0, 65.6]] + pts, yk=yk, rumboK=rk, encoge=[[t_pul + .25, 0], [t_bod - .05, 1], [fin, 1]], tumba=tum, dano=dan, muere=round(muere, 3), t0=round(t_wor, 3), ancla="vieja", vuelve="es la versión vieja del mismo mob",
                  estrella="«it pulled its LEGS into its body and BOUNCED around, helpless» → las piernas se le meten al cuerpo, cae de panza y rebota sin control hasta que se muere → principio 1"))
    c.append(dict(tipo="placa_mc", sigue="vieja", texto="early build", dy=2.15, tam=[[t_ear - .15, 0], [t_ear + .1, .42], [t_ear + .3, .36], [t_dry, .36], [t_pul, .27]], op=[[t_ear, 1], [t_unt, 1], [t_die, 0]], t0=round(t_ear - .15, 3), t1=round(t_die, 3), vuelve="el nombre flotante del juego: convención del video", estrella="«An EARLY BUILD» → la etiqueta del juego sobre el strider viejo → principio 1"))
    # --- Brandon Pearce
    BX, BZ = px_ + (2.1 if px_ < 66 else -2.1), 65.7; mir = -80 if BX > px_ else 80
    c.append(dict(tipo="mob_mc", mob="player", id="brandon", tex="entity/player/wide/sunny.png", y=F, camina=[[t_die + .35, 74.4, 67.2], [t_bra + .1, BX, BZ], [fin, BX, BZ]], zancada=.6, rumboK=[[0, -88], [t_bra, -88], [t_bra + .35, -20], [t_cal - .2, -20], [t_cal + .1, mir * .8], [t_now + .3, mir * .8], [t_now + .7, 48]], agacha=[[t_cal, 0], [t_cal + .45, .8], [t_too - .35, .8], [t_too - .05, 0]], ofrece=[[t_too - .2, 0], [t_too, 1], [t_too + .55, 1], [t_too + .85, 0]], mira=[dict(t0=t_bra, t1=t_cal - .2, a="camara", max=.8), dict(t0=t_cal, t1=t_too + .5, a=[px_, F + .5, pz_], max=.9, maxV=.35), dict(t0=t_now + .4, t1=fin + 1, a="hoy", max=.3, maxV=.2)], t0=round(t_die + .35, 3), ancla="brandon",
                  estrella="«the developer, BRANDON PEARCE, called it kind of sad» → llega, se agacha junto a donde murió y lo ve → principio 1"))
    c.append(dict(tipo="mob_mc", mob="strider", id="recuerdo", tex=ROJ, x=px_, z=pz_, yk=[[0, BJ + .16]], rumbo=-mir * .28, encoge=1, tinteRGB=[1.35, 9, 10], blanco=[[0, .03]], macizo=True, tumba=[[0, 0], [t_cal, 0], [t_cal + .5, 6], [t_cal + 1.0, -6], [t_cal + 1.5, 6], [t_too, 0]], fantasma=[[t_bra + .5, 0], [t_cal, .84], [t_too + .02, .84], [t_too + .22, 0]], t0=round(t_bra + .5, 3), t1=round(t_too + .25, 3), sinSombra=True, vuelve="el recuerdo de la versión vieja", ancla="recuerdo", estrella="«and TOOK IT OUT» → el recuerdo transparente del strider roto se deshace de un manotazo → principio 2"))
    em = [dict(en=[x, 10.9, 50], t0=-4, t1=fin + 1, n=34, tex="lava", vida=1.6, vel=[0, 2.7, 0], caos=1.2, area=[14, .1, 10], tam=.26) for x in (54, 76)]
    em += [dict(en=[65, 18, 60], t0=-6, t1=fin + 1, n=70, tex="generic_0", vida=5.5, vel=[.2, -.35, .1], caos=.4, area=[14, 7, 10], tam=.13, color="#2fd0b8", op=.9)]
    em += [dict(en=[X, F + 1.0, Z + .2], t0=round(t_pur - .12, 3), n=26, tex="generic", cuadros=8, alreves=True, vida=.7, vel=[0, .7, .2], caos=1.3, area=[.6, .6, .5], tam=.3, frena=3, color="#d9c9e6"), dict(en=[X, F + 1.7, Z + .5], t0=round(t_shi - .3, 3), t1=round(t_first + .2, 3), n=9, tex="generic_0", vida=1.0, vel=[0, .5, .3], caos=.3, area=[.5, .1, .2], tam=.2, color="#e6f3ff")]
    em += [dict(en=[p_[1], F + .1, p_[2] + .3], t0=round(p_[0], 3), n=12, tex="generic", cuadros=8, alreves=True, vida=.5, vel=[0, .5, .2], caos=1.7, area=[.5, .05, .4], tam=.26, frena=3, color="#7fd6c8") for p_ in pts]
    em += [dict(en=[p_[1], F + 1.5, p_[2] + .5], t0=q, n=5, tex="heart", vida=.7, vel=[0, 1.2, .2], caos=1.0, area=[.5, .2, .2], tam=.42) for q in dan for p_ in [min(pts, key=lambda v: abs(v[0] - q))]]
    em += [dict(en=[px_, F + .6, pz_ + .2], t0=round(muere + .66, 3), n=34, tex="generic", cuadros=8, alreves=True, vida=1.0, vel=[0, .6, .1], caos=1.3, area=[.7, .4, .5], tam=.42, frena=2.4), dict(en=[px_, F + .6, pz_ + .2], t0=round(t_too + .05, 3), n=30, tex="generic", cuadros=8, alreves=True, vida=.8, vel=[0 if BX < px_ else -.8, .7, .1], caos=1.7, area=[.6, .4, .4], tam=.34, frena=2.6, color="#cfe6ff"), dict(en=[68.2, F + 1.0, 65.2], t0=round(t_now + .53, 3), n=20, tex="generic", cuadros=8, alreves=True, vida=.6, vel=[0, .7, .2], caos=1.2, area=[.6, .6, .5], tam=.28, frena=3, color="#d9c9e6")]
    c.append(dict(tipo="motas_mc", em=em))
    for q, col, r, k in (([64, 13, 57], "#ff8a3a", 26, 6), ([64.5, F + 4.5, 72.5], "#dff3ff", 15, 3.4), ([57.5, F + 5, 63], "#7ff0dc", 11, 2.2), ([74, F + 5, 64], "#7ff0dc", 11, 2.2)): c.append(dict(tipo="luz_mc", en=q, color=col, radio=r, k=[[0, k], [fin, k]], titila=.05))
    XM = (px_ + BX) / 2
    cam = [O(0, (66.6, F + 1.9, 72.4), (62.6, F + .7, 59), 42), O(t_pur - .1, (65.4, F + 1.35, 70.8), (64.0, F + .85, 65), 40), O(t_shi, (64.8, F + 1.2, 70.0), (64.0, F + .85, 65.4), 39), O(t_sad + .3, (64.2, F + 1.05, 69.0), (64.0, F + .95, 65.4), 38), O(t_first + .3, (64.4, F + 1.2, 69.8), (64.0, F + .9, 65.2), 40), O(t_wor - .1, (67.2, F + 1.7, 70.0), (67.4, F + .9, 60.0), 41), O(t_wor + .55, (68.6, F + 1.7, 67.5), (72.4, F + .6, 56), 36), O(t_ear + .2, (68.4, F + 1.6, 69.4), (70.8, F + .9, 60.4), 38),
           O(t_str, (66.7, F + 1.7, 71.8), (67.1, F + 1.15, 64.4), 41), O(t_leg, (66.6, F + 1.25, 70.4), (67.0, F + .9, 65.5), 40), O(t_bod + .1, (66.4, F + 1.1, 70.6), (66.8, F + .75, 65.5), 40), O(t_bou + .2, (65.6, F + 1.7, 73.2), (65.5, F + .95, 65), 42), O(t_unt, (65.4, F + 1.6, 73.0), (65.4, F + .85, 65), 42), O(t_die + .5, (px_ + .5, F + 1.6, 71.4), (px_ + .3, F + .7, 65.3), 41),
           O(t_bra, (XM + .2, F + 1.7, 72.4), (XM + .1, F + .75, 65.5), 41), O(t_cal + .6, (XM - .1, F + 1.35, 71.0), (XM, F + .5, 65.5), 40), O(t_too - .1, (XM, F + 1.5, 71.4), (XM, F + .6, 65.5), 40), O(t_now + .1, (66.2, F + 1.8, 73.4), (66.4, F + .8, 64), 41), O(t_col, (67.0, F + 1.35, 71.2), (67.1, F + .95, 65.2), 40), O(fin, (67.2, F + 1.2, 70.4), (67.2, F + .95, 65.2), 40)]
    T.escribe(c, cam, hora="nether", suelo=F, smin=60, sol=[-30, 56, 46], desenfoque=[[0, 1.5], [t_shi, 3], [t_first, 2], [t_wor, 1], [t_leg, 3], [t_bou, 1.5], [t_bra, 2], [t_cal, 2.5], [fin, 2.5]], aire=dict(nubesY=90, nubes=0, rellenoK=1.45))
    eventos2d("T3", [(t_pur, "se pone morado"), (t_first, "regresa a la lava"), (t_pul + .25, "se le meten las piernas"), *[(q, "rebota") for q in golpes[::2]], (t_die, "cae"), (t_too, "se deshace"), (t_now, "llega el de hoy")])
    cuadros("T3", [.05, t_out, t_lava + .2, t_pur - .15, t_pur + .15, t_shi, t_sad, t_first - .1, t_first + .8, t_wor, t_wor + .8, t_ear + .2, t_str + .1, t_dry + .2, t_pul + .3, t_leg + .2, t_bod - .3, t_bod + .2, *[(golpes[i] + (golpes[i - 1] if i else t0h)) / 2 for i in range(len(golpes))], *[q + .06 for q in dan], muere + .3, muere + .7, muere + 1.0, t_dev + .3, t_bra + .2, t_cal + .5, t_sd2, t_too, t_too + .15, t_now, t_now + .7, t_col + .1, fin - .05])
    m = K + "mob/strider/"
    sfx("T3", [(.05, K + "liquid/lava.ogg", .3), *[(.1 + i * .3, m + f"step_lava{i % 6 + 1}.ogg", .3) for i in range(3)], *[(1.0 + i * .3, m + f"step{i % 5 + 1}.ogg", .35) for i in range(2)], (t_sad, m + "idle3.ogg", .3), *[(t_first + .4 + i * .3, m + f"step{i % 5 + 1}.ogg", .28) for i in range(4)], (t_first + 1.8, m + "happy2.ogg", .25), (t_wor + .2, K + "liquid/lavapop.ogg", .3), (t_ear + .5, m + "idle1.ogg", .25), (t_leg, m + "retreat3.ogg", .4), (t_bod - .05, K + "dig/grass4.ogg", .4), *[(q, K + f"dig/grass{i % 4 + 1}.ogg", .4) for i, q in enumerate(golpes)], *[(q + .02, m + f"hurt{i % 4 + 1}.ogg", .4) for i, q in enumerate(dan)], (muere, m + "death2.ogg", .5), (muere + .66, K + "random/pop.ogg", .3), *[(t_die + .9 + i * .34, K + f"step/grass{i % 4 + 1}.ogg", .22) for i in range(5)], (t_too + .02, K + "random/pop.ogg", .45), *[(t_now - .1 + i * .28, m + f"step{i % 5 + 1}.ogg", .3) for i in range(3)], (t_col + .1, m + "retreat2.ogg", .35)])


# ================================================================================================== T5 · UNA GALLETA Y UN 3 CON 38 CIFRAS (p9_2-4)
def T5():
    T = Toma("T5"); W = _W("T5"); F = MU.T5G + 1; O = T.camOjo; fin = T.L(T.t1); a, b, h = "p9_2", "p9_3", "p9_4"
    t_ask, t_moj, t_cha, t_kid, t_try, t_real, t_pet = W(a, "asked"), W(a, "Mojang"), W(a, "change"), W(a, "kid"), W(a, "tried"), W(a, "real"), W(a, "pet")
    t_did, t_now, t_jav, t_coo, t_kil, t_par, t_ins, t_dmg, t_thr, t_fol, t_38, t_dig = W(b, "did"), W(b, "Now"), W(b, "Java"), W(b, "cookie"), W(b, "kills"), W(b, "parrot"), W(b, "instantly"), W(b, "damage"), W(b, "three"), W(b, "followed"), W(b, "thirty-eight"), W(b, "digits", fin=True)
    t_com, t_end, t_dra, t_200, t_hea = W(h, "compare"), W(h, "ender"), W(h, "dragon"), W(h, "two"), W(h, "health")
    NUM = str(int(3.4028234663852886e38)); assert len(NUM) == 39 and NUM[0] == "3"      # Float.MAX_VALUE de Java, exacto: un 3 y 38 cifras más
    c = [mapa("T5"), zona("T5", "«before a kid tried it on a real PET» → claro de selva a mediodía que se alarga hacia el horizonte → principio 1", [], hondo=60)]
    c.append(dict(tipo="ambiente", niebla=dict(color="#cfe8cf", densidad=[[0, .0026], [fin, .0026]])))
    # --- 1 · los jugadores que reclamaron y el niño con su mascota
    for i, (n, x, z, ru) in enumerate((("efe", 26.6, 73.4, 34), ("noor", 32.2, 74.6, -26), ("kai", 33.6, 76.2, -48))):
        c.append(dict(tipo="mob_mc", mob="player", id="pid" + str(i), tex=f"entity/player/wide/{n}.png", y=F, camina=[[-.5, x + (-1.2 if x < 29 else 1.2), z - .8], [t_ask, x, z], [t_did + .8, x, z], [t_now + .6, x - 3.5 if x < 29 else x - 1.5, z - 3.4]], rumboK=[[0, ru], [t_kid - .1, ru], [t_kid + .3, 55 if x < 29 else -60], [t_did + .6, 55 if x < 29 else -60], [t_now, -140]], ofrece=[[t_ask + .12 * i, 0], [t_ask + .25 + .12 * i, 1], [t_cha + .4, 1], [t_kid, 0]], niega=0, mira=[dict(t0=0, t1=t_kid - .2, a="camara", max=.8)], t1=round(t_now + .6, 3), zancada=.6,
                      ancla="jugadores" if i == 0 else "jugador" + str(i), vuelve="los que lo pidieron", **(dict(estrella="«Players ASKED Mojang to change it» → tres jugadores alzan la mano alrededor del loro → principio 1") if i == 0 else {})))
    c.append(dict(tipo="mob_mc", mob="parrot", id="casa", tex="entity/parrot/parrot_yellow_blue.png", x=29.5, z=75.5, y=F + 1.5, rumboK=[[0, 10], [t_kid, 10], [t_try, -58], [t_did, -58], [t_did + .5, 0]], escala=1.25, baila=[[0, .5], [t_kid, .5], [t_try, 0], [t_did + .4, 0], [t_now - .2, .6], [fin, .6]], mira=[dict(t0=t_try, t1=t_did + .2, a=[28.7, F + 1.4, 76.2], max=.9)], sombraTam=.4, ancla="mascota", estrella="«a real PET» → el loro de casa, en su percha, se inclina hacia la galleta → principio 1"))
    c.append(dict(tipo="mob_mc", mob="player", id="nino", tex="entity/player/wide/makena.png", escala=.66, y=F, camina=[[t_cha + .2, 23.4, 78.4], [t_try + .25, 28.35, 76.05], [t_did + .3, 28.35, 76.05], [t_now + .3, 24.4, 78.6]], rumboK=[[t_cha, 66], [t_try + .1, 66], [t_try + .4, 98], [t_did + .2, 98], [t_did + .5, -40]], ofrece=[[t_cha, .5], [t_try, .5], [t_try + .4, 1.3], [t_did, 1.3], [t_did + .35, .3]], t0=round(t_cha + .2, 3), t1=round(t_now + .9, 3), zancada=.7, ancla="nino", estrella="«a KID tried it» → un niño corre a darle una galleta a su loro; lo dejan a medio camino → principio 1"))
    GA = dict(hueso="right_arm", tex="cookie", pos=[-1, -11.5, 1.8], rot=[0, 90, 0], tam=.44)
    c.append(dict(tipo="item_mano", sigue="nino", **GA))
    # --- 2 · el loro silvestre, la galleta y el humo
    LX, LZ, t_eat = 36.5, 75.5, t_coo; t_mu = t_eat + .5
    c.append(dict(tipo="mob_mc", mob="player", id="mano", tex="entity/player/wide/steve.png", y=F, camina=[[t_did + .3, 43.0, 78.4], [t_jav + .1, 37.74, 76.12], [t_ins + .3, 37.74, 76.12], [t_dmg + .6, 40.6, 77.4]], rumboK=[[t_did, -72], [t_jav, -72], [t_jav + .3, -112], [t_ins + .2, -112], [t_dmg + .2, -112], [t_dmg + .5, -140]], ofrece=[[t_jav, 0], [t_jav + .45, 1.12], [t_eat + .3, 1.12], [t_eat + .7, .3], [t_ins, 0]], mira=[dict(t0=t_eat + .4, t1=t_dmg + .3, a=[LX, F + .9, LZ], max=.8)], t0=round(t_did + .3, 3), t1=round(t_thr + .3, 3), zancada=.6, ancla="mano", vuelve="nosotros, el jugador", estrella="«ONE COOKIE» → una mano le ofrece la galleta al loro del tocón → principio 1"))
    c.append(dict(tipo="item_mano", sigue="mano", **GA, muerde=[[t_eat + .02, 5], [t_eat + .26, 8.5]], lado=-6, t1=round(t_mu - .02, 3)))
    c.append(dict(tipo="mob_mc", mob="parrot", id="loro", tex="entity/parrot/parrot_red_blue.png", yk=[[t_mu + .12, F + 1.0], [t_mu + .8, F + 1.24]], camina=[[0, LX, LZ], [t_jav + .4, LX, LZ], [t_eat - .1, LX + .22, LZ + .1]], rumboK=[[0, 24], [t_jav + .2, 24], [t_jav + .6, 62]], escala=1.4, baila=[[0, .5], [t_now, .5], [t_jav + .5, 0]], pica=[[t_eat - .12, 0], [t_eat + .02, 1], [t_eat + .14, .2], [t_eat + .26, 1], [t_eat + .4, .1], [t_mu, 0]], dano=[round(t_mu, 3)], muere=round(t_mu + .12, 3), mira=[dict(t0=t_jav + .3, t1=t_eat - .1, a=[37.4, F + 1.4, 76.0], max=.8)], sombraTam=.45, ancla="loro",
                  estrella="«one cookie KILLS A PARROT INSTANTLY» → picotea la galleta, se pone rojo, cae de lado y se va en humo → principio 1"))
    for i in range(3): c.append(dict(tipo="objeto_mc", tex="feather", camino=[[t_mu + .95, LX + .1 * i, F + 1.7, LZ + .2], [t_mu + 1.6 + .2 * i, LX - .7 + .7 * i, F + 1.5, LZ + .7], [t_mu + 2.6 + .3 * i, LX - .3 + .35 * i, F + .06, LZ + 1.0 + .2 * i]], gira=70 + 30 * i, ladeaK=[[t_mu + .95, 20], [t_mu + 2.6 + .3 * i, 86]], tam=[[0, .42], [t_dmg + .2, .42], [t_dmg + .5, 0]], t1=round(t_dmg + .5, 3), t0=round(t_mu + .95, 3), **(dict(vuelve="objeto suelto del juego: aquí son plumas", estrella="«INSTANTLY» → en el tocón solo quedan tres plumas cayendo → principio 2") if i == 0 else dict(vuelve="las otras plumas"))))
    # --- 3 · el número: un 3 y 38 cifras hasta el horizonte
    NX, NZ, PX = 27.4, 64.5, .42; tn = [round(t_thr + .02, 3)] + [round(t_38 - .35 + (t_dig - .15 - t_38 + .35) * (i / 37) ** .82, 3) for i in range(38)]
    c.append(dict(tipo="cifras_mc", texto=NUM, en=[NX, F, NZ], paso=[2.55, -.03], px=PX, bloques=["redstone_block", "gold_block"], t=tn, cae=11, t0=round(tn[0] - .3, 3), estrella="«THREE, followed by THIRTY-EIGHT DIGITS» → cae un 3 rojo y detrás 38 cifras de oro, una por una, hasta perderse en el horizonte → principio 1"))
    # --- 4 · el dragón y su 200
    c.append(dict(tipo="mob_mc", mob="ender_dragon", id="dragon", vuelo=[[t_com - .9, 10, F + 21, 40], [t_end + .1, 27, F + 11.0, 62], [t_200, 33.6, F + 8.2, 70.0], [fin + 1, 34.6, F + 8.4, 70.4]], rumboK=[[t_com - .9, 62], [t_end, 58], [t_200, 24], [fin, 18]], aleteo=[[0, 1], [fin, 1]], escala=.9, cabeceo=.3, ojos=1, ojosDia=[[0, 1]], t0=round(t_com - .9, 3), ancla="dragon", estrella="«the ENDER DRAGON» → el jefe final entra volando y se queda aleteando sobre su propio número → principio 1"))
    t2 = [round(t_200 + .02, 3), round(t_200 + .2, 3), round(t_200 + .38, 3)]
    c.append(dict(tipo="cifras_mc", texto="200", en=[38.4, F, 77.2], paso=[2.55, 0], px=PX, bloques=["purpur_block"], t=t2, cae=9, t0=round(t2[0] - .3, 3), vuelve="mismo tamaño de cifra, para comparar", estrella="«has TWO HUNDRED health» → tres cifras moradas del mismo tamaño, delante de la fila que no se acaba → principio 2"))
    em = [dict(en=[LX + .55, F + 1.45, LZ + .4], t0=round(t_eat + .02, 3), t1=round(t_eat + .42, 3), n=10, tex="generic_0", vida=.4, vel=[0, .4, .2], caos=1.0, area=[.08, .05, .08], tam=.12, color="#a8662c"), dict(en=[LX - .1, F + 1.2, LZ + .15], t0=round(t_mu + .92, 3), n=34, tex="generic", cuadros=8, alreves=True, vida=1.0, vel=[0, .8, .1], caos=1.3, area=[.35, .3, .3], tam=.4, frena=2.4), dict(en=[LX - .1, F + 1.4, LZ + .15], t0=round(t_mu + .94, 3), n=14, tex="generic_0", vida=1.0, vel=[0, 1.0, .3], caos=1.8, area=[.2, .2, .2], tam=.2, color="#e2382a", frena=1.5)]
    em += [dict(en=[NX + 1.1 + 2.55 * i, F + .1, NZ + .6], t0=q, n=7 if i else 26, tex="generic", cuadros=8, alreves=True, vida=.6, vel=[0, .5, .3], caos=2.0 if i else 3.0, area=[1.0, .05, .3], tam=.4 if i else .55, frena=3, color="#e9dcb4") for i, q in enumerate(tn) if i < 14 or i % 2 == 0]
    em += [dict(en=[39.5 + 2.55 * i, F + .1, 77.9], t0=q, n=9, tex="generic", cuadros=8, alreves=True, vida=.6, vel=[0, .5, .3], caos=2.0, area=[1.0, .05, .3], tam=.36, frena=3, color="#e3cfe8") for i, q in enumerate(t2)]
    c.append(dict(tipo="motas_mc", em=em)); c.append(dict(tipo="apagon_mc", k=[[0, 1]], sol=[[0, .84], [fin, .84]]))
    cam = [O(0, (29.0, F + 1.9, 79.6), (29.5, F + 1.75, 75), 38), O(t_ask + .15, (28.2, F + 1.9, 83.4), (29.6, F + 1.25, 75), 41), O(t_cha, (28.8, F + 1.75, 82.6), (29.8, F + 1.2, 75.5), 40), O(t_try + .2, (28.9, F + 1.55, 81.2), (29.2, F + 1.15, 76), 38), O(t_pet, (28.7, F + 1.5, 80.4), (29.1, F + 1.15, 76), 37), O(t_did + .5, (31.6, F + 1.6, 81.8), (31.4, F + 1.1, 76), 40), O(t_jav + .1, (36.6, F + 1.75, 81.6), (37.1, F + 1.2, 75.8), 39), O(t_coo - .2, (37.0, F + 1.65, 79.9), (37.2, F + 1.35, 75.7), 37), O(t_kil + .1, (36.9, F + 1.6, 79.6), (37.0, F + 1.3, 75.6), 37), O(t_ins + .3, (36.6, F + 1.7, 81.0), (36.7, F + 1.2, 75.6), 38),
           O(t_dmg, (28.3, F + 2.1, 79.4), (29.1, F + 1.95, 74), 35), O(t_dmg + .6, (28.0, F + 2.3, 79.9), (28.9, F + 1.9, 74), 37), O(t_thr + .15, (27.0, F + 2.6, 81.6), (29.0, F + 1.8, 66), 38), O(t_38 + .3, (25.4, F + 6.5, 90.0), (41.0, F + 1.4, 65.5), 46), O(t_dig + .1, (22.6, F + 10.5, 97.0), (46.0, F + 1.0, 62.6), 47), O(t_com + .1, (22.8, F + 10.2, 96.6), (45.0, F + 1.6, 62.6), 47), O(t_dra + .2, (26.2, F + 13.6, 96.4), (36.8, F + 2.6, 68), 46), O(t_200, (27.2, F + 15, 95.4), (36.4, F + 2, 69), 45), O(t_hea, (27.6, F + 15, 94.8), (36.4, F + 2, 69), 45), O(fin, (28.0, F + 14.8, 94.2), (36.4, F + 2.1, 69), 45)]
    T.escribe(c, cam, hora="dia", suelo=F, smin=60, sol=[-34, 58, 40], desenfoque=[[0, 2], [t_try, 3], [t_jav, 2.5], [t_coo, 3], [t_ins, 2.5], [t_dmg + .4, .5], [t_38, 0], [fin, 0]], aire=dict(nubesY=70, nubes=.8))
    eventos2d("T5", [(t_ask, "alzan la mano"), (t_did + .3, "el niño se va"), (t_eat, "picotea"), (t_mu, "se pone rojo y cae"), (t_mu + .95, "humo y plumas"), (tn[0], "cae el 3"), (tn[1], "caen las 38 cifras"), (t2[0], "cae el 200")])
    cuadros("T5", [.1, t_ask + .4, t_cha + .3, t_kid + .2, t_try + .3, t_real + .1, t_pet + .3, t_did + .3, t_now, t_jav + .2, t_jav + .7, t_coo + .02, t_coo + .28, t_mu + .06, t_mu + .5, t_ins, t_ins + .3, t_dmg, t_dmg + .7, tn[0] - .12, tn[0] + .15, tn[4] + .02, tn[14], tn[26], tn[38] + .05, t_com + .2, t_end, t_dra, t_dra + .4, t2[0] + .05, t2[2] + .15, t_hea, fin - .05])
    st = lambda t0, t1: [(t0 + i * .3, K + f"step/grass{i % 4 + 1}.ogg", .22) for i in range(int((t1 - t0) / .3))]  # noqa: E731
    sfx("T5", [(.1, K + "mob/parrot/idle2.ogg", .3), *st(t_cha + .3, t_try + .2), *st(t_did + .4, t_jav), (t_real + .3, K + "mob/parrot/idle4.ogg", .3), (t_mu + .93, K + "random/pop.ogg", .35), (tn[0], K + "random/explode4.ogg", .4), (tn[0], K + "dig/stone1.ogg", .6), *[(q, K + f"dig/stone{i % 4 + 1}.ogg", .32 - .005 * i) for i, q in enumerate(tn[1:])], *[(t_com + i * .62, K + "mob/phantom/flap" + str(i % 4 + 1) + ".ogg", .35) for i in range(int((fin - t_com) / .62))], *[(q, K + f"dig/stone{i + 1}.ogg", .5) for i, q in enumerate(t2)]])


TOMAS = {"elenco": elenco, "T6": T6, "T7": T7, "T3": T3, "T5": T5, "T9": T9, "T2": T2, "T4": T4, "T8": T8, "T1": T1, "T13": T13, "T14": T14, "T11": T11, "T12": T12, "T10": T10}

if __name__ == "__main__":
    for t in [a for a in sys.argv[1:] if a in TOMAS] or [t for t in TOMAS if t != "elenco"]:
        TOMAS[t]()
