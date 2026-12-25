# -*- coding: utf-8 -*-
"""Tomas Atlas de wow_oro_1_30 (Gavilán).   python -X utf8 videos/wow_oro_1_30/atlas/tomas.py  →  tomas/<Tn>.json + _lista.json + _eventos2d.json
Cada toma mide lo que pide reparto.py. Los segundos de cada palabra salen de timeline.json si trae palabras; si no, por letras dentro de la frase (pal())."""
import json, math, os, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8", errors="replace")      # 24-dic: una «→» en un ancla tumbó una tanda entera de cuadros
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
import reparto
from con_alfa import alfa
from tapa import despeja
V, WX = "/videos/wow_oro_1_30/atlas/", "/videos/_kit_atlas3d/wx/"
W, CR, NODO, SU = WX + "world/", WX + "creatures/", WX + "world/skillactivated/tradeskillnodes/", WX + "tileset/"
D = 100 * 2732 / 4096
mata = lambda n: alfa("world/skillactivated/tradeskillnodes/bush_" + n + ".glb")      # las hierbas del juego vienen sin recorte: salían cuadros negros
PRO = ["/nucleo/atlas3d/capas_pro.js", V + "capas_oro.js", V + "capas_oro2.js"]
FR, TOTAL, DE = reparto.frases(); SEG = reparto.segundos()


def _textos():
    import importlib.util, re
    s = importlib.util.spec_from_file_location("g", os.path.join(A, "..", "guion.py")); g = importlib.util.module_from_spec(s); s.loader.exec_module(g)
    return {f"{e['id']}_{k}": re.sub(r"\[.*?\]\s*", "", f) for e in g.ESCENAS for k, f in enumerate(e["frases"])}


TX = _textos()
nrm = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def _palabras():
    f = os.path.join(A, "..", "voz", "palabras.json")
    return json.load(open(f, encoding="utf-8")) if DE == "timeline.json" and os.path.exists(f) else {}


PAL = _palabras(); POR_LETRAS, PROVISIONAL = set(), {}
_lim = lambda s: "".join(c for c in nrm(s) if c.isalnum())


def pal(toma, frase, trozo, n=1):
    """segundo local (de la toma) en que la voz empieza a decir `trozo` (n = cuál aparición): voz/palabras.json; si la frase no está o no casa, por letras"""
    x, y = FR[frase]; q = PAL.get(frase)
    if q:
        if q.get("provisional"): PROVISIONAL.setdefault(toma, set()).add(frase)
        T, de = "", []
        for w in q["words"]:
            de += [w["s"]] * len(_lim(w["w"])); T += _lim(w["w"])
        k = -1
        for _ in range(n):
            k = T.find(_lim(trozo), k + 1)
            if k < 0: break
        if k >= 0: return round(x + de[k] - SEG[toma][0], 2)
        POR_LETRAS.add((toma, frase, trozo))
    T, k = nrm(TX[frase]), -1
    for _ in range(n):
        k = T.index(nrm(trozo), k + 1)
    return round(x + (y - x - .35) * k / len(T) - SEG[toma][0], 2)


def dura(toma): return round(SEG[toma][1] - SEG[toma][0], 2)


def p13a():
    """P13A «Ida y vuelta»: las vetas rompen el pergamino y el camino del enano se hunde a cada vuelta hasta ser zanja"""
    f, p = dura("P13A"), lambda *a: pal("P13A", *a)
    B = dict(vuelta=p("p13_2", "le das la vuelta"), dos=p("p13_2", "dos vetas"), bajas=p("p13_3", "bajas"), jerod=p("p13_3", "jerod"), otras=p("p13_3", "otras dos"), vuelves=p("p13_3", "cuando vuelves"),
             ya=p("p13_3", "ya estan otra vez"), puntos=p("p13_4", "dos puntos"), ida=p("p13_4", "ida y vuelta"), ida2=p("p13_4", "ida y vuelta", 2))
    MAPA = V + "mapas/elwynn_4k.jpg"
    via = [(.437, .778), (.446, .795), (.451, .812), (.462, .826), (.478, .840)]                     # de la colina al muelle, por el claro del mapa
    a1, a2, b1, b2 = (.392, .782), (.428, .764), (.474, .853), (.508, .848)                           # vetas
    # la zanja: máscara blanca por donde pisa; el relieve va en NEGATIVO y el enano baja con ella
    k = 4; im = Image.new("L", (1024 * k, 683 * k)); ImageDraw.Draw(im).line([(u * 1024 * k, v * 683 * k) for u, v in via], fill=255, width=int(13 * k), joint="curve")
    im.resize((1024, 683), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2)).convert("RGB").save(os.path.join(A, "mapas/elwynn_surco.png"))
    hondo = [[0, 0], [B["bajas"] + .4, 0], [B["jerod"], -.10], [B["vuelves"], -.10], [B["ya"] - .6, -.24], [B["ida"], -.30], [B["ida"] + .9, -.62], [B["ida2"] + .2, -.68], [B["ida2"] + 1.1, -1.05], [f, -1.05]]
    L = [dict(tipo="mapa", textura=MAPA, altura=V + "mapas/elwynn_surco.png", relieve=hondo, segs=760, falda=False, quema=.9, sat=.96)]
    L.append(dict(tipo="surco_tierra", ruta=[list(q) for q in via], ancho=1.9, tierra=SU + "elwynn/elwynndirtmud03.png", hasta=[[0, 0], [B["bajas"] + .2, 0], [B["jerod"] + .3, 1]], op=[[0, .7], [B["vuelves"], .7], [B["ya"], .95], [f, 1]]))
    # vetas: abomban el papel, lo rasgan y salen; picadas, se hunden y el papel queda herido
    def veta(q, brota, sem):                                    # brota = [(sale, se acaba)]; cada brote rasga el papel de nuevo (entre uno y otro la cámara está en el otro punto)
        for i, (sale, pica) in enumerate(brota):
            fin = pica + 1.1 if pica < f else f; t = dict(t0=round(sale - .8, 2), t1=round(fin, 2))
            L.append(dict(tipo="papel_roto", u=q[0], v=q[1], radio=1.0, picos=7, semilla=sem + 10 * i, mapa=MAPA, tierra=SU + "elwynn/elwynndirtmud02.png", ancla=f"hoyo{sem}",
                          tinte=[.80, .76, 1.5], abomba=[[0, 0], [sale - .36, 0], [sale - .06, .8], [sale + .1, 0]], vuelve="los cuatro brotes del circuito", abre=[[0, 0], [sale - .06, 0], [sale + .42, 1], [min(pica, f), 1], [min(pica, f) + .7, .42], [fin - .05, 0]] if pica < f else [[0, 0], [sale - .06, 0], [sale + .42, 1], [f, 1]], **{**t, "t0": round(sale - .38, 2)}))      # la herida se cierra del todo antes de apagarse
            L.append(dict(tipo="modelo", gltf=NODO + "copper_miningnode_01.glb", u=q[0], v=q[1], ancho=1.45, nivel=0, giro=sem * 67, dy=[[0, -2.2], [sale - .1, -2.2], [sale + .30, .16], [sale + .48, 0]] + ([[pica, 0], [pica + .4, -2.2]] if pica < f else [[f, 0]]), mancha=False,
                          ancla=f"veta{sem}", vuelve="las cuatro vetas de cobre del circuito", **t))
            L.append(dict(tipo="polvo", u=q[0], v=q[1], t0=sale, n=70, radio=1.4, color="#b59467"))
    Z_ = f + 9
    veta(a1, [(B["dos"], B["bajas"] - .45), (B["ya"], Z_)], 1); veta(a2, [(B["dos"] + .38, B["bajas"] + .15), (B["ya"] + .35, Z_)], 2)
    veta(b1, [(B["otras"], B["vuelves"] - .35), (B["puntos"] + .4, Z_)], 3); veta(b2, [(B["otras"] + .35, B["vuelves"] + .1), (B["puntos"] + .75, Z_)], 4)
    # la colina del dibujo, de pie: rocas y pinos del juego donde el mapa pinta la loma
    R_ = W + "azeroth/elwynn/passivedoodads/cliffrocks/elwynncliffrock0"
    for i, (u, v, an, g) in enumerate([(.403, .738, 4.6, 20), (.418, .746, 3.2, 140), (.390, .738, 3.0, 250)]): L.append(dict(tipo="modelo", gltf=R_ + f"{(1, 2, 2)[i]}.glb", u=u, v=v, ancho=an, giro=g, hunde=.25, mancha=False, t0=-1))
    T_ = "world/azeroth/elwynn/passivedoodads/trees/"
    L.append(dict(tipo="arboles", semilla=5, alto=3.2, crecer=[-2, -1], modelos=[alfa(T_ + "elwynntreecanopy01.glb"), alfa(T_ + "elwynntreecanopy03.glb"), alfa(T_ + "elwynntreemid01.glb")],
                  puntos=[[.372, .728, 3.4, 10], [.436, .722, 3.6, 80], [.450, .741, 3.1, 200], [.362, .752, 3.0, 300], [.352, .778, 3.3, 45], [.410, .706, 3.7, 150], [.468, .772, 2.9, 20], [.530, .822, 3.1, 260], [.548, .838, 3.4, 90], [.445, .905, 2.8, 170], [.520, .800, 3.2, 30], [.395, .700, 3.6, 220]]))
    # el Embarcadero de Jerod: muelle sobre el río, bote y barriles
    RR = W + "azeroth/redridge/passivedoodads/"
    L += [dict(tipo="modelo", gltf=W + "azeroth/elwynn/passivedoodads/smalldock/smalldock.glb", u=.4925, v=.892, ancho=3.2, giro=0, nivel=.7, mancha=False, t0=round(B["jerod"] - .1, 2), entra="sube"), dict(tipo="modelo", gltf=RR + "rowboat/rowboat01.glb", u=.505, v=.890, ancho=1.7, giro=[[0, 14], [f / 2, 19], [f, 12]], vuela=[.03, 1.6], mancha=False, t0=round(B["jerod"] - .1, 2), entra="sube"),
          dict(tipo="modelo", gltf=W + "azeroth/westfall/passivedoodads/barrel/westfallbarrel01.glb", u=.5145, v=.8715, alto=.62, giro=30, t0=round(B["jerod"] - .1, 2), entra="sube")]
    # el enano: rodea la colina, pica, baja, pica, vuelve; en «ida y vuelta» lo hace dos veces de un tirón
    H, J = (.437, .778), (.478, .840)
    vuelta = [(0, .372, .752), (.5, .374, .768), (B["vuelta"], .381, .785), (B["dos"] - .7, .400, .796), (B["dos"] - .1, .413, .788)]
    def tramo(t0, t1, ida=True):
        v = via if ida else via[::-1]; s = [0]
        for a, b in zip(v, v[1:]): s.append(s[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * D))
        return [(t0 + (t1 - t0) * x / s[-1], *q) for x, q in zip(s, v)]
    t2 = B["vuelves"] + .15; q4 = (f - B["ida"] - .25) / 4
    cam_ = vuelta + [(B["bajas"] - .1, .416, .784)] + tramo(B["bajas"] + .35, B["jerod"] + .35) + [(B["otras"] - .3, .490, .843), (t2, .4905, .8435)] + tramo(t2 + .4, B["ya"] - .15, False) + [(B["ya"] + .2, .420, .783), (B["ida"] - .35, .4205, .7835)]
    for i in range(4): cam_ += tramo(B["ida"] + i * q4 + .04, B["ida"] + (i + 1) * q4 - .04, i % 2 == 0)
    L.append(dict(tipo="modelo", gltf=CR + "o1_minero_humano.glb", camina=[[round(t, 3), round(u, 5), round(v, 5)] for t, u, v in cam_], alto=1.7, mancha=.85, ancla="enano", rumboSuave=.3,
                  anims=[[0, "Run", 1.1], [B["dos"] - .1, "Attack1H", 1.25], [B["bajas"] + .3, "Run", 1.4], [B["otras"] - .3, "Stand"], [B["otras"] + .3, "Attack1H", 1.25], [t2 + .35, "Run", 1.4], [B["ya"] + .2, "Attack1H", 1.25], [B["ida"], "Run", 2.2]]))
    L.append(dict(tipo="en_mano", gltf=CR + "o1_pico.glb", largo=1.05))
    L.append(dict(tipo="pro", muestras=24, sombraNubes=[[0, .28], [f, .18]], sol=[[0, [-46, 40, 26]], [f, [-52, 22, 30]]], viento=dict(dir=[.8, .3], fuerza=[[0, .05], [f, .08]], vel=1.0),
                  niebla=dict(densidad=[[0, .004], [f, .008]], base=0, alto=1.2, dia=1.0, color="#d9c39a", rayo="#ffd998", rayos=[[0, .2], [f, .5]], max=60, grumos=.6, g=.5),
                  lente=dict(obturador=.5, apertura=[[0, 6], [B["puntos"], 7], [f, 5]], foco=1.0, sol=.012), bloom=dict(k=.24, umbral=.80, abre=.8), ao=.5, aoRadio=.25,
                  color=dict(exposicion=1.03, contraste=1.06, sat=1.02, vineta=.26, grano=.010, sombras="#dce6f4", luces="#ffeccd")))
    cam = [dict(t=0, u=.415, v=.735, dist=24, incl=46, giro=-4), dict(t=B["vuelta"] + .2, u=.405, v=.770, dist=12.5, incl=30, giro=9), dict(t=B["bajas"], u=.412, v=.776, dist=10.5, incl=27, giro=14),
           dict(t=B["jerod"] + .5, u=.484, v=.856, dist=12.5, incl=32, giro=-4), dict(t=B["otras"] - .4, u=.489, v=.852, dist=11.5, incl=30, giro=-10), dict(t=B["vuelves"], u=.490, v=.852, dist=10, incl=27, giro=-16), dict(t=B["ya"], u=.415, v=.776, dist=12, incl=29, giro=6),
           dict(t=B["puntos"] + .7, u=.450, v=.812, dist=24, incl=48, giro=0), dict(t=f, u=.458, v=.816, dist=15, incl=29, giro=-12)]
    E = dict(estrella="«Ida y vuelta, ida y vuelta» → las vetas rompen el pergamino desde abajo y el camino del enano se hunde a cada vuelta hasta ser zanja → principio 2", _nota="P13A · n.º 13 cobre en Elwynn · frases p13_2 a p13_4", ancho=1920, alto=1080, fps=30, de=0, a=f,
             modulos=PRO, fondo="#1a130b", near=.05, far=600, desenfoque=6, sombra=dict(min=7), ambientacion=dict(sol=1.5, relleno=1.15, solTinte=.06), camara=cam, capas=L)
    return E, [[B["dos"], "papel que se rasga ×2 (SFX)"], [B["jerod"], "EMBARCADERO DE JEROD"], [B["otras"], "papel que se rasga ×2 (SFX)"], [B["ya"], "vuelven a salir (ancla veta1)"], [B["puntos"], "DOS PUNTOS (anclas veta1 y veta3)"], [B["ida"], "pasos a la carrera"]]


G_ = WX + "world/generic/"
def pro(f, sol, **k):
    """el «revelado» de todas las tomas; cada una cambia hora, niebla y lente"""
    n = dict(densidad=[[0, .004], [f, .007]], base=0, alto=1.2, dia=1.0, color="#d9c39a", rayo="#ffd998", rayos=[[0, .2], [f, .4]], max=60, grumos=.6, g=.5); n.update(k.pop("niebla", {}))
    c = dict(exposicion=1.03, contraste=1.06, sat=1.03, vineta=.26, grano=.010, sombras="#dce6f4", luces="#ffeccd"); c.update(k.pop("color", {}))
    return dict(tipo="pro", muestras=24, sombraNubes=k.pop("nubes", .2), sol=sol, viento=dict(dir=[.8, .3], fuerza=k.pop("viento", .06), vel=1.0), niebla=n, lente=k.pop("lente", dict(obturador=.5, apertura=6, foco=1.0, sol=.012)),
                bloom=k.pop("bloom", dict(k=.24, umbral=.80, abre=.8)), ao=.5, aoRadio=.25, color=c)
def toma(f, estrella, nota, cam, L, **k):
    return {**dict(estrella=estrella, _nota=nota, ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=PRO, fondo="#1a130b", near=.05, far=600, desenfoque=6, sombra=dict(min=7), ambientacion=dict(sol=1.5, relleno=1.15, solTinte=.06), mide_dy=True, camara=cam, capas=L), **k}
def rocas(*q): return dict(tipo="arboles", semilla=3, medida="mayor", alto=1, modelos=[f"{ROC_M}{i}.glb" for i in (1, 3)], puntos=[[u, v, a, g] for u, v, a, g in q])        # sin la 02: trae pinturas tauren y parece una lona
class Senda:
    """camino de puntos (u, v) medido en unidades: pt(s, l) = punto a s unidades del inicio y l al lado"""
    def __init__(self, q):
        self.q, self.L = q, [0.]
        for a, b in zip(q, q[1:]): self.L.append(self.L[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * D))
        self.largo = self.L[-1]
    def pt(self, s, l=0):
        s = max(0, min(self.largo, s)); i = next((k for k in range(len(self.L) - 1) if s <= self.L[k + 1]), len(self.L) - 2); w = (s - self.L[i]) / (self.L[i + 1] - self.L[i]); a, b = self.q[i], self.q[i + 1]
        dx, dz = (b[0] - a[0]) * 100, (b[1] - a[1]) * D; n = math.hypot(dx, dz); return round(a[0] + (b[0] - a[0]) * w - dz / n * l / 100, 5), round(a[1] + (b[1] - a[1]) * w + dx / n * l / D, 5)
def mod(gltf, u, v, **k): return dict(tipo="modelo", gltf=gltf, u=u, v=v, **k)


def g1():
    """G1 «La balanza de Azeroth»: el caballo del nivel 40 se baja del plato; quince cosas que todos dejan tiradas levantan a los dos novatos sobre Kalimdor"""
    f, p = dura("G1"), lambda *a: pal("G1", *a)
    ning, n40, hoy, quin, luga, nive, paga = p("gancho_2", "ninguno"), p("gancho_2", "nivel cuarenta"), p("gancho_3", "hoy"), p("gancho_3", "quince"), p("gancho_3", "lugar"), p("gancho_3", "el nivel"), p("gancho_3", "cuanto paga")
    BL, BH, BC, BR, V0 = 26., 18.4, 11., 5.2, .5; UI, UD = .5 - BL / 100, .5 + BL / 100
    # el ángulo de la viga: − = los novatos abajo. Cada cosa que cae la mueve un escalón con su rebote
    caen = [quin + .1 + (nive - .1 - quin - .1) * (i / 14) ** .9 for i in range(15)]
    ang = [[0, -7], [.55, -7], [.95, -11], [1.2, -10.2], [1.55, -10.4], [1.95, -14.6], [2.3, -13.6], [2.7, -14], [n40 + .55, -14], [n40 + .9, -13.2], [n40 + 1.4, -14], [caen[0] + .4, -14]]
    for i, t in enumerate(caen):
        a, b = -14 + 28 * i / 14.6, -14 + 28 * (i + 1) / 14.6; s = min(.22, (caen[i + 1] - t) * .5 if i < 14 else .22)
        if ang[-1][0] < t + .40: ang.append([t + .40, a])
        ang.append([t + .40 + s, b + .5]); 
    ang += [[f, 13.6]]; ang = [[round(a, 3), round(b, 3)] for a, b in ang]
    ys = lambda s: [[t, round(BH - s * BL * math.sin(math.radians(a)) - BC, 3)] for t, a in ang]      # altura del plato (−1 novatos, +1 lo que cae)
    yi, yd = ys(-1), ys(1)
    L = [dict(tipo="mapa", textura=V + "mapas/mundo_4k.jpg", relieve=0, quema=.7, sat=1.0),
         dict(tipo="balanza", u=.5, v=V0, brazo=BL, alto=BH, cadena=BC, plato=BR, ang=ang),
         mod(CR + "o1_tauren_nv1.glb", UI - .016, V0 + .012, alto=4.6, dy=yi, giro=-52, t0=.18, entra="cae", ancla="tauren", mancha=False, anims=[[0, "Fall"], [.55, "JumpEnd", 1, False], [1.25, "Stand"], [ning, "EmoteNo", 1, False], [ning + 2, "EmoteTalk"], [hoy, "EmotePoint", 1, False], [hoy + 1.6, "EmoteTalkExclamation"], [quin + .3, "EmoteCheer", 1, False], [quin + 2.4, "EmotePoint", 1, False], [luga, "EmoteApplaud"], [nive + .6, "EmoteDance"]]),
         mod(CR + "o1_minero_humano.glb", UI + .024, V0 + .020, alto=3.2, dy=yi, giro=-20, t0=1.15, entra="cae", ancla="enano", mancha=False, anims=[[0, "Fall"], [1.52, "JumpEnd", 1, False], [2.2, "Stand"], [ning + .5, "EmoteLaugh", 1, False], [ning + 2.6, "EmoteTalkQuestion"], [hoy + .4, "EmoteYes", 1, False], [hoy + 2.2, "EmoteCheer"], [quin + .8, "EmoteApplaud"], [nive + .4, "EmoteDance"]]),
         dict(tipo="polvo", u=UI, v=V0, t0=1.9, n=110, radio=.056, tam=2.6, color="#c9b083")]
    # la montura del nivel 40: encabritada en su plato, salta y se va al galope: no hizo falta
    salta = n40 + .5; yh = yd[0][1]
    baja = [[t, y] for t, y in yd if t < salta] + [[salta, yd[8][1]], [salta + .28, yd[8][1] + 1.3], [salta + .95, .05], [f, .05]]
    L += [mod(WX + "creatures/o1_caballo_cafe.glb", 0, 0, alto=5.4, dy=baja, mancha=False, ancla="caballo", rumboSuave=.4, t1=round(hoy + 1.8, 2), camina=[[0, UD - .012, V0 + .002], [salta, UD - .004, V0 + .012], [salta + .95, UD - .012, V0 + .15], [hoy + 1.8, UD + .10, V0 + .30]], anims=[[0, "Stand"], [ning + 1.2, "MountSpecial", 1, False], [salta, "JumpStart", 1, False], [salta + .3, "Jump"], [salta + .95, "Run", 1.2]]),
          dict(tipo="polvo", u=UD - .012, v=V0 + .15, t0=salta + .95, n=60, radio=.03, tam=2.0, color="#c9b083"),
          dict(tipo="ruta", ruta=[[.235, .545], [.30, .525], [.315, .585], [.42, .70], [.56, .73], [.69, .70], [.745, .645], [.78, .57], [.80, .50], [.795, .44]], t0=round(hoy + .3, 2), dur=round(quin - hoy + .5, 2), ancho=.42, guion=1.5, hueco=.8)]
    GN = G_ + "human/passivedoodads/"
    cosas = [(mata("peacebloom01"), 2.3), (GN + "meat/bloodymeat01.glb", 2.2), (NODO + "copper_miningnode_01.glb", 2.9), (CR + "o1_conejo.glb", 1.7), (GN + "meat/bloodymeat02.glb", 2.1), (CR + "o1_pez_torcido.glb", 2.4), (GN + "scrolls/scrolla02.glb", 1.8), (GN + "sacks/plaguedgrainsack01.glb", 2.3),
             (CR + "o1_cria_carmesi.glb", 3.3), (GN + "scrolls/scrollb03.glb", 1.8), (NODO + "tin_miningnode_01.glb", 2.9), (GN + "cloth/clothboltgreen.glb", .85), (mata("swiftthistle01"), 2.5), (G_ + "passivedoodads/metalbars/metalbarstack01copper.glb", 2.3), (G_ + "passivedoodads/crate01/crate01.glb", 2.4)]
    sitio = [(-3.0, 1.6, 0), (3.0, 1.2, 0), (0, -2.6, 0), (.2, 3.0, 0), (-1.0, -3.6, 0), (3.2, -1.6, 0), (-1.4, .3, 0), (1.5, .1, 0), (-1.9, 3.2, 0), (1.95, 3.3, 0), (2.4, -3.4, 0), (1.5, 1.6, .3), (.1, -.7, 1.0), (.3, .9, 1.0), (-2.2, -2.4, .7)]
    for i, ((g, a), (x, z, y)) in enumerate(zip(cosas, sitio)):
        if "miningnode" in g: y -= 1.15                 # la mena trae su parte enterrada: se hunde en la tierra del plato
        L.append(mod(g, round(UD + x / 100, 5), round(V0 + z / D, 5), ancho=a, giro=-60 if i == 8 else 90 if i == 11 else (i * 67) % 360, **(dict(tumba=88) if i == 11 else {}),      # la cría (cosa9) a la vista y de 3/4, no detrás de la mena
                      dy=[[t, round(q + y, 3)] for t, q in yd if t >= caen[i] - .6] or yd, t0=round(caen[i], 2), t1=round(nive + 2.0, 2), entra="cae", mancha=False, ancla=f"cosa{i + 1}", vuelve="presentación: los quince puestos antes de contarlos"))
    L.append(pro(f, [[0, [-60, 46, 34]], [f, [-44, 40, 52]]], nubes=.12, color=dict(exposicion=1.28, vineta=.18), niebla=dict(densidad=.0016, alto=3, color="#cfd6d8"), lente=dict(obturador=.5, apertura=[[0, 4], [quin, 7], [f, 6]], foco=1.0, sol=.012)))
    cam = [dict(t=0, u=.47, v=V0, sobre=7.5, dist=86, incl=28, giro=14), dict(t=1.7, u=UI + .012, v=V0, sobre=3.4, dist=25, incl=27, giro=20), dict(t=ning + .3, u=UI + .02, v=V0, sobre=3.0, dist=22, incl=26, giro=10), dict(t=n40 - .4, u=UD - .01, v=V0 + .01, sobre=14.4, dist=29, incl=26, giro=-14),
           dict(t=n40 + 1.5, u=UD - .02, v=V0 + .05, sobre=8, dist=44, incl=30, giro=-6), dict(t=hoy + 1.2, u=.5, v=.52, sobre=5, dist=90, incl=36, giro=0), dict(t=quin, u=.51, v=.51, sobre=7, dist=84, incl=33, giro=4), dict(t=quin + 1.4, u=UD - .045, v=V0, sobre=8.2, dist=44, incl=29, giro=13), dict(t=luga + .3, u=UD - .018, v=V0, sobre=4.6, dist=32, incl=31, giro=8),
           dict(t=nive + .3, u=.505, v=.5, sobre=9.0, dist=80, incl=27, giro=4), dict(t=f, u=UI + .012, v=V0, sobre=14.4, dist=25, incl=26, giro=-18)]
    return toma(f, "«Quince maneras de ganar oro» → la montura del 40 se baja de la balanza de Azeroth y quince cosas tiradas levantan a los dos novatos sobre Kalimdor → principio 3", "G1 · gancho · frases gancho_2 y gancho_3", cam, L), \
        [[.45, "cae el tauren (golpe de metal)"], [1.4, "cae el enano"], [1.95, "el plato toca Kalimdor (golpe grave)"], [salta, "el caballo salta y se va (relincho + galope)"], [hoy, "se dibuja la ruta"]] + [[round(t + .42, 2), f"cae la cosa {i + 1} (golpe en el plato)"] for i, t in enumerate(caen)]


MULG = V + "mapas/mulgore_4k.jpg"
ARB_M = [alfa("world/kalimdor/mulgore/passivedoodads/trees/mullgoretree01.glb"), alfa("world/kalimdor/mulgore/passivedoodads/trees/mullgoretree02.glb")]
ROC_M = W + "kalimdor/mulgore/passivedoodads/rocks/mullgorerock0"


def p15a():
    """P15A «Nadie le pega»: ocho zancudos en dos filas le buscan pleito; él pasa por en medio y se van sentando de aburridos"""
    f, p = dura("P15A"), lambda *a: pal("P15A", *a)
    regla, diez, dif, sub = p("p15_1", "una regla"), p("p15_1", "diez de oro"), p("p15_1", "lo dificil"), p("p15_1", "fue no subir")
    ocho, nivel, nop, hier, pico, por = p("p15_2", "ocho zancudos"), p("p15_2", "ya eres"), p("p15_2", "asi que no"), p("p15_2", "recogio"), p("p15_2", "pico cobre"), p("p15_2", "por todo")
    # el camino del mapa: de Pezuña de Sangre a la Mesa de la Nube Roja
    cam_ = [(.4955, .640), (.470, .664), (.440, .675), (.425, .684), (.412, .704), (.385, .722), (.364, .741)]
    lon = [0.]
    for a, b in zip(cam_, cam_[1:]): lon.append(lon[-1] + math.hypot((b[0] - a[0]) * 100, (b[1] - a[1]) * D))
    def en(s):
        s = max(0, min(lon[-1], s)); i = next((k for k in range(len(lon) - 1) if s <= lon[k + 1]), len(lon) - 2); q = (s - lon[i]) / (lon[i + 1] - lon[i]); a, b = cam_[i], cam_[i + 1]
        dx, dz = (b[0] - a[0]) * 100, (b[1] - a[1]) * D; n = math.hypot(dx, dz); return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, dx / n, dz / n
    pt = lambda s, l=0: (round(en(s)[0] - en(s)[3] * l / 100, 5), round(en(s)[1] + en(s)[2] * l / D, 5))      # l = a la izquierda/derecha del camino
    fila0, paso = 5.0, 1.3; fin = fila0 + 3 * paso
    paseo = [(0, .4), (dif - .3, fila0 - 1.7), (nop + .2, fila0 - 1.68), (hier + .1, fin + 1.1), (hier + .9, fin + 1.12), (pico - .1, fin + 3.4), (por - .1, fin + 3.42), (f, fin + 6.2)]
    L = [dict(tipo="mapa", textura=MULG, relieve=0, quema=.9, sat=.98)]
    def cuando(s):
        for (a, x), (b, y) in zip(paseo, paseo[1:]):
            if x <= s <= y and y > x: return a + (b - a) * (s - x) / (y - x)
        return f
    L.append(mod(CR + "o1_tauren_nv1.glb", 0, 0, alto=1.75, mancha=.95, ancla="tauren", camina=[[round(t, 2), *pt(s)] for t, s in paseo],
                 anims=[[0, "Walk", 1.15], [dif - .3, "Stand"], [sub, "EmoteNo", 1, False], [ocho, "Stand"], [nop + .2, "Walk", 1.2], [hier + .1, "Loot", 1, False], [hier + .9, "Walk", 1.3], [pico - .1, "Attack1H", 1.2], [por - .1, "Run", 1.0]]))
    L.append(dict(tipo="en_mano", gltf=CR + "o1_pico6.glb", largo=.95, ve=[[pico - .3, 0], [pico - .1, 1]]))
    # los ocho: llegan corriendo de los dos lados de dos en dos, brincan en ola con «ocho» y se sientan cuando él ya pasó
    for i in range(8):
        k, lado = i // 2, 1 if i % 2 else -1; s0 = fila0 + k * paso; ll = regla + .9 + (diez + .4 - regla) * i / 7; ps = cuando(s0) + .30; gr = [pt(s0 - .02, lado * 5.5), pt(s0, lado * 1.45)]; cerca = pt(s0, 1)[1] > pt(s0, -1)[1]
        if (lado > 0) == cerca: ps = cuando(s0) - .75            # la valla de enfrente se sienta un pelito antes: así se le ve pasar a él
        L.append(mod(CR + "o1_zancudo.glb", 0, 0, alto=1.72, mancha=.8, t0=round(ll - 1.0, 2), ancla=f"zancudo{i + 1}", vuelve="los ocho zancudos son un solo grupo", camina=[[round(ll - 1.0, 2), *gr[0]], [round(ll, 2), *gr[1]], [f, round(gr[1][0] - lado * 1e-4 * en(s0)[3] * -1, 6), round(gr[1][1] - lado * 1e-4 * en(s0)[2], 6)]],
                     anims=[[0, "Run", 1.1], [ll, "Stand"], [dif + .1 * i, "AttackUnarmed", 1, False], [dif + 1.1 + .1 * i, "Stand"], [ocho + .13 * i, "MountSpecial", 1.25, False], [ocho + 1.5 + .13 * i, "Stand"], [round(ps, 2), "SitGroundDown", 1, False], [round(ps + .9, 2), "SitGround"]]))
        q = pt(s0, lado * 1.0); L.append(dict(tipo="polvo", u=q[0], v=q[1], t0=round(dif + .35 + .1 * i, 2), n=14, radio=.005, tam=.55, color="#c9b27a"))      # el picotazo al aire levanta tierra
    # lo que sí hace: hierba y cobre
    hb = pt(fin + 1.75, .45); vt = pt(fin + 4.55, .35)
    L += [mod(mata("silverleaf01"), *hb, alto=.72, dy=[[0, 0], [hier + .65, 0], [hier + 1.0, -1.1]], mancha=False, ancla="hojaplata", t0=round(nop + .3, 2), entra="crece"), dict(tipo="polvo", u=hb[0], v=hb[1], t0=round(hier + .6, 2), n=26, radio=.006, tam=.7, color="#8fae5c"),
          mod(NODO + "copper_miningnode_01.glb", *vt, ancho=1.7, nivel=0, giro=40, mancha=False, ancla="cobre", t0=round(hier + .5, 2), entra="sube", vuelve="el cobre que la voz nombra aquí"), dict(tipo="polvo", u=vt[0], v=vt[1], t0=round(pico + .35, 2), n=24, radio=.007, tam=.7, color="#c08a55")]
    # «por todo Mulgore»: brota todo lo que se puede recoger
    r = np.random.default_rng(15); pts = []
    while len(pts) < 46:
        u, v = r.uniform(.37, .60), r.uniform(.34, .86)
        if not (.43 < u < .56 and .47 < v < .57) and not (.425 < u < .505 and .69 < v < .81) and min(math.hypot((u - en(s)[0]) * 100, (v - en(s)[1]) * D) for s in np.linspace(0, lon[-1], 20)) > 2.2: pts.append([round(float(u), 4), round(float(v), 4), round(float(r.uniform(.9, 1.5)), 2), int(r.integers(360))])
    L.append(dict(tipo="arboles", modelos=[mata("silverleaf01"), mata("peacebloom01"), mata("thornroot01")], alto=1.2, puntos=pts, crecer=[round(por - .3, 2), round(f - .3, 2)], semilla=4))
    L.append(dict(tipo="arboles", semilla=5, alto=3.6, crecer=[-2, -1], modelos=ARB_M, puntos=[[.458, .620, 3.4, 10], [.392, .628, 3.8, 80], [.440, .598, 3.3, 200], [.405, .655, 3.5, 300], [.388, .694, 3.2, 45], [.350, .700, 3.6, 150], [.475, .705, 3.0, 20], [.418, .640, 3.0, 260], [.345, .765, 3.4, 90], [.41, .745, 2.9, 170]]))
    L.append(rocas((.428, .628, 1.7, 20), (.486, .600, 1.4, 130), (.372, .668, 1.9, 220), (.340, .800, 1.7, 80)))
    L.append(pro(f, [[0, [-50, 30, 34]], [f, [-42, 42, 40]]], nubes=[[0, .32], [f, .18]], viento=[[0, .10], [f, .06]], niebla=dict(color="#e2dcb8", densidad=.006)))
    C = lambda t, s, dist, incl, giro, l=0, **k: dict(t=round(t, 2), u=pt(s, l)[0], v=pt(s, l)[1], dist=dist, incl=incl, giro=giro, **k)
    cam = [C(0, 2.0, 13.5, 32, 26, sobre=.8), C(regla + .5, 3.9, 12, 28, 14, sobre=.8), C(dif + .2, fila0 + .7, 10.4, 27, -4, sobre=.8), C(ocho + .4, fila0 + 1.2, 9.4, 26, -22, sobre=.8), C(hier, fin + .4, 9.6, 27, -12, sobre=.7), C(pico + .5, fin + 3.1, 9.8, 30, 8, sobre=.6), dict(t=f, u=.455, v=.640, dist=56, incl=52, giro=0)]
    return toma(f, "«Ocho zancudos ya eres nivel dos. Así que no peleó» → los ocho le hacen valla y le buscan pleito; él pasa por en medio y se van sentando de aburridos → principio 7", "P15A · n.º 15 Liquen · frases p15_1 y p15_2", cam, L), \
        [[regla, "llegan los zancudos (pasos)"], [dif, "ocho picotazos al aire, en ola (golpe seco)"], [ocho, "graznan en ola, uno por uno (8)"], [nop + .4, "se sientan al pasar él"], [hier + .6, "arranca la hierba"], [pico + .3, "pico en el cobre"], [por, "brota todo Mulgore"]]


def p15b():
    """P15B «Tres pesan lo mismo»: 299 hierbas hacen un cerro y el prado se hunde; tres líquenes, a un lado, lo hunden igual. Luego, el liquen sale entre las raíces de la Raíz de tierra"""
    f, p = dura("P15B"), lambda *a: pal("P15B", *a)
    tres, tres2, dier, lomis, otras, nueve = p("p15_4", "tres liquenes"), p("p15_4", "tres.", 1), p("p15_4", "y le dieron"), p("p15_4", "lo mismo"), p("p15_4", "las otras"), p("p15_4", "nueve hierbas")
    liq, nuevo, sorp, reco, raiz, adel = p("p15_5", "liquen"), p("p15_5", "nuevo"), p("p15_5", "sorpresa"), p("p15_5", "recoger"), p("p15_5", "raiz de tierra"), p("p15_5", "en adelante")
    a, b, c_ = (.462, .372), (.492, .400), (.545, .375)                        # líquenes · cerro de hierbas · Raíz de tierra: prado liso al norte del lago
    b = (.4925, .366)
    k = 4; im = Image.new("L", (1024 * k, 683 * k)); d = ImageDraw.Draw(im)
    for (u, v), r in ((a, 1.55), (b, 1.75)): x, y, w = u * 1024 * k, v * 683 * k, r * 10.24 * k; d.ellipse([x - w, y - w, x + w, y + w], fill=255)
    im.resize((1024, 683), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)).convert("RGB").save(os.path.join(A, "mapas/mulgore_pozos.png"))
    L = [dict(tipo="mapa", textura=MULG, altura=V + "mapas/mulgore_pozos.png", relieve=[[0, 0], [lomis - .1, 0], [lomis + .5, -.85], [lomis + .8, -.72], [otras + .6, -.95], [nueve + .4, -1.35], [f, -1.35]], segs=760, falda=False, quema=.9, sat=.98)]
    for i, (dx, dz, al, t) in enumerate([(-.62, .30, .95, tres), (.60, .42, 1.0, tres + .42), (.05, -.52, 1.12, tres2)]):
        L.append(dict(tipo="liquen", u=round(a[0] + dx / 100, 5), v=round(a[1] + dz / D, 5), alto=al, semilla=5 + i, giro=i * 70, abre=[[0, 0], [t - .1, 0], [t + .75, 1], [f, 1]], brillo=[[0, .1], [t, .1], [t + .4, .9], [t + 1.4, .22], [liq, .22], [liq + .6, .55], [f, .25]], ancla=f"liquen{i + 1}", vuelve="los tres líquenes que nombra la voz"))
        L.append(dict(tipo="polvo", u=round(a[0] + dx / 100, 5), v=round(a[1] + dz / D, 5), t0=round(t, 2), n=16, radio=.004, tam=.45, sube=1.6, color="#9be0cf"))
    L.append(dict(tipo="monton", gltfs=[mata(n) for n in ("silverleaf01", "peacebloom01", "thornroot01")], n=299, u=b[0], v=b[1], radio=1.75, cerro=1.9, alto=.62, t0=round(dier - .5, 2), t1=round(nueve + .1, 2), ancla="cerro"))
    # el tauren los encuentra; luego arranca tres matas: la primera sale pelona, la segunda también, y en la Raíz de tierra viene el liquen
    jala = raiz + .15; sale = p("p15_5", "sale"); m1, m2 = (.5290, .3790), (.5365, .3765); j1 = nuevo + 1.95; j2 = max(sorp + .30, j1 + 1.55)
    dy = [[0, 0], [jala - .5, 0], [jala - .3, .08], [jala - .15, .03], [jala, .16], [jala + .45, 1.35], [f, 1.42]]; e0 = round(nuevo + .9, 2)
    for n, (q, tj, nom) in enumerate([(m1, j1, "silverleaf01"), (m2, j2, "peacebloom01")]):
        yy = [[0, 0], [tj - .25, 0], [tj, .1], [tj + .22, 1.0], [tj + .42, 1.0], [tj + .7, 0]]
        L += [mod(mata(nom), *q, alto=.8, dy=yy, mancha=False, t0=e0, t1=round(tj + .7, 2), entra="crece", ancla=f"mata{n + 1}", vuelve="las hierbas que va arrancando"), dict(tipo="raicillas", u=q[0], v=q[1], dy=[[t, y - .04] for t, y in yy][:-1] + [[tj + .66, 0]], t0=e0, largo=.7, n=11, semilla=20 + n), dict(tipo="polvo", u=q[0], v=q[1], t0=round(tj, 2), n=26, radio=.005, tam=.6, color="#8a6a45")]
    L += [mod(mata("thornroot01"), *c_, alto=.95, dy=dy, mancha=False, t0=e0, entra="crece", ancla="raiz", vuelve="la Raíz de tierra que nombra la voz"), dict(tipo="raicillas", u=c_[0], v=c_[1], dy=[[t, y + .10 * min(1, y)] for t, y in dy], t0=e0, largo=1.05, n=20),
          dict(tipo="polvo", u=c_[0], v=c_[1], t0=round(jala, 2), n=60, radio=.007, tam=.9, color="#8a6a45"),
          dict(tipo="liquen", u=round(c_[0] - .0022, 5), v=round(c_[1] + .0070, 5), t0=round(jala, 2), alto=.62, semilla=12, dy=[[t, max(0, y - .62)] for t, y in dy], abre=[[0, 0], [jala + .3, 0], [jala + 1.0, 1], [f, 1]], brillo=[[0, .2], [jala + .3, .3], [jala + .7, 1.5], [f, .5]], ancla="liquen_raiz"),
          dict(tipo="polvo", u=a[0], v=a[1], t0=round(liq + .5, 2), n=40, radio=.008, tam=.35, sube=2.2, vida=2.6, color="#a9efe0")]
    pa = lambda q: (round(q[0] + .0078, 5), round(q[1] - .0062, 5))                      # se para detrás de la mata, un poco a la derecha
    pc = (round(c_[0] + .0112, 5), round(c_[1] - .0050, 5))                               # en la última, más a la derecha: que la raíz no le tape la cara
    L.append(mod(CR + "o1_tauren_nv1.glb", 0, 0, alto=1.75, mancha=1.0, ancla="tauren", rumboSuave=.3, vuelve="el mismo tauren del puesto", camina=[[0, .4475, .352], [1.3, .4530, .3528], [1.35, .4531, .3529], [nuevo + .05, .4533, .3531], [nuevo + .75, .4925, .3300], [nuevo + 1.55, *pa(m1)], [j1 + .5, *pa(m1)], [j2 - .5, *pa(m2)], [j2 + .5, *pa(m2)], [jala - .55, *pc], [f, round(pc[0] - .0001, 5), round(pc[1] + .0002, 5)]],
              anims=[[0, "Run", 1], [1.3, "EmoteTalkExclamation"], [tres2, "EmoteCheer", 1, False], [dier + .2, "EmoteNo", 1, False], [lomis, "EmoteTalkQuestion"], [nueve, "EmoteLaugh", 1, False], [liq, "EmotePoint", 1, False], [nuevo + .1, "Run", 1.1], [j1 - .5, "Loot", 1.3, False], [j1 + .5, "Walk", 1.3], [j2 - .5, "Loot", 1.3, False], [j2 + .5, "Run", 1], [jala - .5, "Loot", 1.2, False], [jala + .8, "EmoteCheer", 1, False]]))
    # «en adelante»: la fila de hierbas que siguen
    for i, (n, al) in enumerate([("swiftthistle01", .9), ("bruiseweed01", 1.0), ("steelbloom01", 1.05), ("liferoot01", 1.1), ("goldthorn01", 1.15)]):
        L.append(mod(mata(n), round(c_[0] + (-.030, -.018, -.007, .027, .040)[i], 5), round(c_[1] - .030 - .004 * (i % 2), 5), alto=al, giro=i * 50, t0=round(adel - .25 + .13 * i, 2), entra="crece", mancha=.7, ancla=f"sigue{i + 1}"))
    L.append(dict(tipo="arboles", semilla=5, alto=3.6, crecer=[-2, -1], modelos=ARB_M, puntos=[[.440, .330, 3.5, 10], [.478, .312, 3.9, 80], [.515, .322, 3.4, 200], [.575, .318, 3.6, 300], [.430, .400, 3.2, 45], [.592, .392, 3.3, 150], [.535, .288, 3.8, 20], [.455, .285, 4.0, 260]]))
    L.append(rocas((.447, .392, 1.5, 20), (.518, .342, 1.9, 130), (.566, .402, 1.6, 220)))
    L.append(pro(f, [[0, [44, 24, -20]], [f, [52, 34, -26]]], nubes=.12, viento=.09, niebla=dict(color="#e6e6bd", densidad=.010, rayos=[[0, .5], [f, .35]]), bloom=dict(k=.34, umbral=.76, abre=.9)))
    cam = [dict(t=0, u=a[0] + .008, v=a[1] - .006, sobre=.6, dist=7.6, incl=28, giro=16), dict(t=tres2 + .4, u=a[0] + .011, v=a[1] - .004, sobre=.6, dist=6.4, incl=26, giro=6), dict(t=lomis, u=.4935, v=.366, sobre=.6, dist=11.5, incl=30, giro=-4),
           dict(t=nueve + .6, u=.4925, v=.366, sobre=.4, dist=11.2, incl=33, giro=-10), dict(t=liq + .9, u=a[0] - .002, v=a[1] - .001, sobre=.8, dist=6.3, incl=33, giro=18), dict(t=nuevo + 1.6, u=m1[0] + .002, v=m1[1], sobre=.6, dist=8.2, incl=27, giro=12), dict(t=j2, u=m2[0], v=m2[1], sobre=.6, dist=6.6, incl=26, giro=5),
           dict(t=jala + .9, u=c_[0] - .001, v=c_[1], sobre=.9, dist=5.4, incl=26, giro=-4), dict(t=f, u=c_[0] - .002, v=c_[1] - .012, sobre=.7, dist=8.2, incl=29, giro=-14)]
    return toma(f, "«Tres. Y le dieron casi lo mismo que las otras doscientas noventa y nueve» → el prado se hunde igual bajo tres líquenes que bajo un cerro de 299 hierbas → principio 2", "P15B · n.º 15 Liquen · frases p15_4 y p15_5", cam, L), \
        [[tres, "se abre el liquen 1"], [round(tres + .42, 2), "liquen 2"], [tres2, "liquen 3 (el más grande)"], [round(dier - .5, 2), "llueven las 299 hierbas"], [lomis, "el prado se hunde"], [round(nueve - .2, 2), "caen las últimas hierbas y el prado cede otra vez"], [round(liq + .5, 2), "el liquen suelta esporas (brillo)"], [round(jala, 2), "la raíz sale de la tierra"], [round(jala + .5, 2), "se abre el liquen entre las raíces"], [adel, "brotan las siguientes hierbas"]]


def p15c():
    """P15C «El cobre escribe»: un día entero de sombras por una moneda; luego la mena se funde y el metal corre por el camino hasta llenar las letras de Cima del Trueno"""
    f, p = dura("P15C"), lambda *a: pal("P15C", *a)
    uno, puede, creado, barras, n244, tresm, fund, venta, oficio = p("p15_7", "alrededor"), p("p15_7", "pero se puede"), p("p15_7", "recien creado"), p("p15_8", "las barras de cobre"), p("p15_8", "doscientas"), p("p15_8", "tres y medio"), p("p15_8", "fundir"), p("p15_8", "antes de vender"), p("p15_8", "ya es un oficio")
    ta, cal, muro = (.4150, .4430), (.3955, .4430), (.4090, .4235)                 # junto al camino a Cima del Trueno
    via = [(.3975, .4365), (.4003, .420), (.4008, .395), (.4000, .365), (.3960, .345), (.3860, .328), (.3745, .315), (.3690, .300), (.3735, .288), (.3800, .279)]
    caja = [.32324, .24488, .4668, .28697]
    L = [dict(tipo="mapa", textura=MULG, relieve=0, quema=.9, sat=.98)]
    L.append(mod(CR + "o1_tauren_nv1.glb", *ta, alto=1.8, giro=-62, mancha=.95, ancla="tauren", vuelve="el mismo tauren del puesto", anims=[[0, "SitGround"], [puede - .2, "SitGroundUp", 1, False], [puede + .9, "EmoteTalkExclamation"], [creado - .2, "EmoteLaugh", 1, False], [barras + .2, "EmotePoint", 1, False], [n244 + .4, "EmoteCheer", 1, False], [tresm + .1, "EmoteTalk"], [fund - .1, "EmoteWork"], [venta + .6, "EmotePoint", 1, False], [oficio, "EmoteCheer", 1, False]]))
    # «recién creado»: otros dos nivel 1 llegan a hacer lo mismo
    for n, (q0, q1, ll, an) in enumerate([((.4556, .4656), (.4230, .4455), puede + .9, 1.8), ((.4520, .4300), (.4305, .4400), creado + 1.9, 1.5)]):      # an = segundos que trota hasta su sitio
        L.append(mod(CR + ("o1_orco_nv1.glb", "o1_trol_nv1.glb")[n], 0, 0, alto=(1.55, 1.7)[n], mancha=.85, t0=round(ll - an, 2), t1=round(fund + 1.2, 2), ancla=f"nuevo{n + 1}", camina=[[round(ll - an, 2), *q0], [round(ll, 2), *q1], [round(tresm + 1, 2), round(q1[0] - .0002, 5), round(q1[1] - .0001, 5)]],
                     anims=[[0, "Run", 1], [ll, "EmoteWave", 1, False], [barras + .3 * n, "EmoteTalkExclamation"], [n244 + .5, "EmoteCheer", 1, False], [tresm + .2, "EmoteTalk"], [fund, "EmoteApplaud"]]))
    L.append(dict(tipo="moneda", u=ta[0] - .0060, v=ta[1] + .0105, t0=round(uno + .35, 2), t1=round(barras + .6, 2), radio=.36, ancla="moneda"))
    L.append(dict(tipo="lingotes", gltf=G_ + "passivedoodads/metalbars/metalbars01copper.glb", n=244, u=muro[0], v=muro[1], giro=14, largo=.42, fila=13, fondo=3, t0=round(barras, 2), t1=round(n244 + 1.6, 2), ancla="muro"))
    L.append(mod(W + "azeroth/burningsteppes/passivedoodads/smeltingcauldron/smeltingcauldron.glb", *cal, ancho=2.3, giro=30, mancha=1.5, t0=round(tresm - .7, 2), entra="sube", ancla="crisol"))
    L.append(dict(tipo="polvo", u=cal[0], v=cal[1], t0=round(tresm - .6, 2), n=50, radio=.014, tam=1.0, color="#b59467"))
    r = np.random.default_rng(3); de = [[round(cal[0] + math.cos(a) * q / 100, 5), round(cal[1] + math.sin(a) * q / D, 5)] for a, q in zip(np.linspace(1.05, 3.0, 13), r.uniform(1.9, 2.8, 13))]
    L.append(dict(tipo="al_caldero", gltf=NODO + "copper_miningnode_01.glb", de=de, a=[cal[0], cal[1], 1.5], alto=.62, sale=round(tresm + .4, 2), t0=round(fund - .1, 2), paso=.085, vuelo=.62, arco=1.7, vuelve="tus menas: el cobre que recogió antes"))
    L.append(dict(tipo="metal_ruta", ruta=[list(q) for q in via], ancho=.62, hasta=[[fund + .75, 0], [venta + .3, .34], [oficio + .15, 1]], enfria=3.2, luz=20, luzFin=[[oficio, 20], [f, 10]]))
    L.append(dict(tipo="letras_metal", mascara=V + "mapas/liston_mulgore.png", caja=caja, llena=[[oficio - .05, 0], [f - .55, 1]], frio=[[f - .6, 0], [f, .12]], ancla="cima"))
    L.append(dict(tipo="luz", xyz=[(cal[0] - .5) * 100, 2.0, (cal[1] - .5) * D], color="#ff8a30", dist=11, intensidad=[[0, 0], [tresm, 0], [fund, 7], [f, 8]]))
    L.append(dict(tipo="arboles", semilla=5, alto=3.6, crecer=[-2, -1], modelos=ARB_M, puntos=[[.432, .420, 3.5, 10], [.446, .458, 3.9, 80], [.380, .425, 3.4, 200], [.424, .385, 3.2, 45], [.380, .380, 3.6, 150], [.422, .345, 3.3, 20], [.452, .400, 3.8, 260], [.365, .360, 3.4, 100]]))
    L.append(rocas((.436, .402, 1.4, 20), (.372, .440, 1.6, 130)))
    # el día entero: el sol da la vuelta completa mientras él ni se mueve
    d1 = uno + .2; sol = [[0, [60, 8, 10]], [d1 * .25, [42, 34, 34]], [d1 * .5, [2, 52, 40]], [d1 * .75, [-42, 32, 32]], [d1, [-60, 10, 12]], [d1 + .7, [-50, 26, 34]], [tresm, [-54, 18, 30]], [fund + .4, [-58, 9, 26]], [f, [-58, 8, 26]]]
    L.append(pro(f, sol, nubes=[[0, .5], [d1, .4], [d1 + 1, .15]], viento=.06, niebla=dict(color="#e8c089", densidad=[[0, .005], [fund, .012], [f, .010]], rayos=[[0, .25], [fund, .5]]), bloom=dict(k=.26, umbral=.84, abre=.9), color=dict(exposicion=[[0, 1.02], [tresm, 1.02], [fund + .6, .90], [f, .92]], luces="#ffe2bd")))
    cam = [dict(t=0, u=ta[0] - .002, v=ta[1], sobre=.7, dist=8.6, incl=31, giro=-8), dict(t=uno + 1.2, u=ta[0] - .003, v=ta[1], sobre=.6, dist=7.0, incl=28, giro=-3), dict(t=creado + .3, u=ta[0] + .004, v=ta[1], sobre=.8, dist=8.0, incl=26, giro=9), dict(t=n244 + .8, u=.4215, v=.434, sobre=.7, dist=11.0, incl=27, giro=17),
           dict(t=fund + .2, u=.4045, v=.4385, sobre=.9, dist=9.6, incl=28, giro=-6), dict(t=venta + .3, u=.4005, v=.404, dist=12.5, incl=32, giro=-14), dict(t=oficio + .2, u=.386, v=.305, dist=16, incl=39, giro=-8), dict(t=f, u=.394, v=.270, dist=18, incl=50, giro=3)]
    return toma(f, "«Fundir tus menas antes de venderlas ya es un oficio» → el cobre fundido corre por el camino del mapa y llena letra por letra el listón de Cima del Trueno → principio 2", "P15C · n.º 15 Liquen · frases p15_7 y p15_8", cam, L), \
        [[0, "pasa un día entero (grillos → día)"], [round(uno + .77, 2), "cae UNA moneda"], [barras, "se levanta el muro de barras"], [round(tresm - .7, 2), "sale el crisol"], [fund, "las menas saltan al crisol"], [round(fund + .75, 2), "corre el metal"], [oficio, "se llenan las letras"]]


TOMAS = [("G1", g1), ("P15A", p15a), ("P15B", p15b), ("P15C", p15c), ("P13A", p13a)]
OTROS = [m for m in ("t14", "t13", "t12", "t11", "t10", "t9", "t8", "t7") if os.path.exists(os.path.join(A, m + ".py"))]                     # los demás puestos, un archivo cada uno (cada uno trae su lista TOMAS)


def main():
    os.makedirs(os.path.join(A, "tomas"), exist_ok=True); lista, ev = {}, {"_tiempos": "local", "_duraciones": DE}
    import importlib, entradas
    for n, fn in TOMAS + [x for m in OTROS for x in importlib.import_module(m).TOMAS]:
        X, ev[n] = fn(); print(n); despeja(X); entradas.corrige(X); lista[n] = [round(SEG[n][0], 2), round(SEG[n][0] + X["a"], 2)]
        json.dump(X, open(os.path.join(A, "tomas", n + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(n, len(X["capas"]), "capas", X["a"], "s · en el video", lista[n], ev[n])
    json.dump(lista, open(os.path.join(A, "tomas/_lista.json"), "w", encoding="utf-8"), indent=1); json.dump(ev, open(os.path.join(A, "tomas/_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__": main()
