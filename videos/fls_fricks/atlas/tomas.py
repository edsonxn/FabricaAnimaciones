# TOMAS ATLAS 3D de fls_fricks (Gavilán, 25-dic-2026): python tomas.py -> tomas/T*.json + tomas/_lista.json + tomas/_marcas.json
# Los tiempos salen de las PALABRAS de timeline.json; mientras no exista, se estiman con la duración real de cada wav de voz/cands.
import json, os, re, sys, wave
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(A); sys.path.insert(0, V); sys.path.insert(0, f"{V}/../../nucleo/atlas3d/albion")
import vestir                                              # v2 (26-dic): kit «vestir» del Ajolote encima de cada toma; mis arreglos van después, en fls_v2.js
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("’", "'").replace("'", ""))
PAL = {}                                                   # escena -> [(palabra, ini, fin)]
if os.path.exists(f"{V}/timeline.json"):
    TL = json.load(open(f"{V}/timeline.json", encoding="utf8")); FIRME = True; TOTAL = TL["total"]; ESC = {e["id"]: (e["t0"], e["t1"]) for e in TL["escenas"]}
    for e in TL["escenas"]: PAL[e["id"]] = [(w2, w["s"], w["e"]) for f in e["frases"] for w in f["words"] for w2 in norm(w["w"]).split()]
else:
    import guion; t = 0; FIRME = False; ESC = {}
    for e in guion.ESCENAS:
        t0 = t; t += e.get("pre", .4); L = []
        for i, f in enumerate(e["frases"]):
            w = wave.open(f"{V}/voz/cands/{e['id']}_{i}_s1.wav"); d = w.getnframes() / w.getframerate(); P = norm(re.sub(r"\[.*?\]", "", f)).split(); n = sum(len(p) + 2 for p in P); q = t + .1
            for p in P: k = (len(p) + 2) / n * (d - .35); L.append((p, q, q + k)); q += k
            t += d + .35
        PAL[e["id"]] = L; t += .8; ESC[e["id"]] = (t0, t)
    TOTAL = t
def en(esc, frase, fin=False, n=1):
    P = norm(frase).split(); L = PAL[esc]; k = 0
    for i in range(len(L) - len(P) + 1):
        if [x[0] for x in L[i:i + len(P)]] == P:
            k += 1
            if k == n: return L[i + len(P) - 1][2] if fin else L[i][1]
    raise SystemExit(f"no encuentro «{frase}» en {esc}")
# corte de beats.json más cercano (los clips de abajo cambian ahí): borde de toma pegado al corte = no asoma el clip (Tlacuache, 26-dic)
CORTES = sorted({x for b in json.load(open(f"{V}/beats.json", encoding="utf8")) for x in (b["t0"], b["t1"])}) if os.path.exists(f"{V}/beats.json") else []
def corte(t, tol=1.0):
    c = min(CORTES, key=lambda x: abs(x - t), default=t); return c if abs(c - t) <= tol else t
D = 66.7
def cam(t, x, y, z, dist, incl, giro=0, fov=40, **k): return dict(t=round(t, 3), u=x / 100 + .5, v=z / D + .5, y=y, dist=dist, incl=incl, giro=giro, fov=fov, **k)
def tray(keys, paso=.2):
    # claves gordas [(t, x, y, z, dist, incl, giro, fov)] -> muestras densas: distancia en logaritmo y suavizado monótono (para bajar del mundo al suelo sin tirones)
    import math
    T = [k[0] for k in keys]; Y = [[k[1], k[2], k[3], math.log(k[4]), k[5], k[6], k[7]] for k in keys]; n = len(T); M = []
    for j in range(7):
        d = [(Y[i + 1][j] - Y[i][j]) / (T[i + 1] - T[i]) for i in range(n - 1)]; m = [0.0] * n
        for i in range(1, n - 1): m[i] = 0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i])
        M.append(m)
    O = []; t = T[0]
    while t < T[-1] + paso * .5:
        q = min(t, T[-1]); i = max(k for k in range(n - 1) if T[k] <= q + 1e-9); h = T[i + 1] - T[i]; x = (q - T[i]) / h; a, b = x ** 3, x * x
        v = [(2 * a - 3 * b + 1) * Y[i][j] + (a - 2 * b + x) * h * M[j][i] + (-2 * a + 3 * b) * Y[i + 1][j] + (a - b) * h * M[j][i + 1] for j in range(7)]
        O.append(cam(q, v[0], v[1], v[2], math.exp(v[3]), v[4], v[5], v[6])); t += paso
    if O[-1]["t"] < T[-1] - .02: O.append(cam(T[-1], *Y[-1][:3], math.exp(Y[-1][3]), *Y[-1][4:]))
    return O
LISTA, MARCAS = {}, {}
def toma(n, de, a, modulo, marcas, camara, estrella, tipo=None, **k):
    m = {q: round(v - de, 3) for q, v in marcas.items()}; dur = round(a - de, 3); c = camara(m, dur); amb = dict(ao=.42, aoRadio=1.1, bruma=.0, tinte=[1, 1, 1], sat=.96, contraste=1.04, vineta=.32, sol=1.15, relleno=.62, solTinte=.05, tonemap=True); amb.update(k.pop("amb", {}))
    E = dict(ancho=1920, alto=1080, fps=30, de=round(1 / 30, 5), a=dur, estrella=estrella, modulos=[f"/nucleo/atlas3d/albion/{modulo}.js"], calidad="aaa", fondo="#0b0d14", desenfoque=7, focoRango=.16, bloom=.24, bloomRadio=15, bloomUmbral=.78, ambientacion=amb, obturador=dict(n=8, angulo=.5, sol=.012))
    E.update(k.pop("escena", {})); E["capas"] = [dict(tipo=tipo or "fls_" + n.lower(), m=m, estrella=True, **k.pop("capa", {}))] + k.pop("capas", []); E["camara"] = c; E.update(k)
    json.dump(E, open(f"{A}/tomas/{n}.json", "w", encoding="utf8"), ensure_ascii=False, indent=1); LISTA[n] = [round(de, 3), round(a, 3)]; MARCAS[n] = m
# ------------------------------------------------------------------ T1 · intro completa: la bóveda se vacía sola
i0 = ESC["intro"][0]
toma("T1", i0, ESC["intro"][1], "fls_t1", dict(plata=en("intro", "over a billion"), espada=en("intro", "nobody drew"), rompe=en("intro", "the thief didnt"), giro=en("intro", "break in", True) - .15, voto=en("intro", "the guild voted"), nota=en("intro", "they left a note") + .35, quita=en("intro", "permissions"), vacio=en("intro", "this is the story"), probo=en("intro", "what happened when"), todos=en("intro", "everyone else")),
     lambda m, d: [cam(0, .2, 2.1, -9.6, 11.4, 8, -3, 46), cam(m["espada"], .1, 2.0, -5.2, 10.6, 9, 2, 44), cam(m["rompe"] + .5, 0, 2.0, 4.6, 10.4, 12, 2, 40), cam(m["voto"] + .2, 0, 2.0, 10.6, 8.6, 11, -3, 40),
                   cam(m["nota"] - .5, 0, 1.9, 21.6, 7.0, 9, -2, 40), cam(m["nota"] + 1.3, 0, 1.95, 23.9, 3.9, 9, 1, 40), cam(m["quita"] + .7, 0, 1.95, 23.9, 3.35, 10, 0, 40),
                   cam(m["vacio"] - .1, 0, 1.9, 2.0, 11.0, 11, 0, 42), cam(m["vacio"] + .9, 0, 1.5, -7.0, 9.5, 13, 5, 42), cam(m["vacio"] + 2.7, -.1, 1.1, -7.2, 7.4, 15, -5, 42), cam(m["probo"] - .4, 0, 1.4, 11, 14, 24, -4, 42), cam(m["probo"] + 1.6, 0, 1.2, 14.2, 9.6, 24, -7, 42), cam(d, 0, 1.3, 14.3, 11.2, 29, -11, 42)],
     ["«billion silver» → la bóveda se vacía sola entre guardias quietos → sustracción", "«voted them in» → el pasillo aplaude a quien se lo lleva todo → ironía visual", "«left a note» → la nota vuela al atril → objeto protagonista", "«tested everyone else» → un cofre abierto y un corro alrededor → tentación"], sol=[-22, 46, 26], luz=.85)
# ------------------------------------------------------------------ T2a · «a game about losing things»: del mapa real al camino, y lo pierde todo
CIELO = lambda ar, ab, den: dict(tipo="ambiente", cielo=dict(arriba=ar, abajo=ab, op=1), niebla=dict(color=ab, densidad=den))
w0 = ESC["world"][0]; S2 = 40; CZ = (103.0, 61.0)
def gm(x, z): return -(x - CZ[0]) * S2, -(z - CZ[1]) * S2   # el mapa va girado 180°: norte arriba con giro 45
def t2a(m, d):
    a = gm(108, 92); b = gm(104, 66); T = m["mata"]
    return tray([(0, a[0], 0, a[1], 15500, 58, 45, 38), (1.6, a[0], 0, a[1], 12800, 55, 41, 38), (max(T - 1.9, 3.4), b[0] * .12, 0, b[1] * .12, 620, 33, 24, 38), (T - .75, -3.5, 1.2, 1.4, 22, 15, 14, 40), (T + .3, -.3, 1.1, 1.8, 10.5, 12, -4, 40),
                 (m["carga"], .9, .9, 2.6, 10.5, 17, -14, 40), (m["espada"], -.2, 1.0, 1.7, 8.8, 13, -4, 40), (m["armor"], .1, 1.0, 1.9, 9.2, 13, 10, 40), (m["caballo"] + .3, 2.2, 1.3, 1.2, 10.5, 11, 4, 41), (d, 5.2, 1.5, 1.6, 14.5, 9, -8, 42)], .15)
toma("T2a", w0, en("world", "you rode in on", True) + .75, "fls_t2", dict(out=en("world", "out here"), mata=en("world", "kills you") + .15, ropa=en("world", "you were wearing"), carga=en("world", "everything you were carrying") + .3, espada=en("world", "your sword"), armor=en("world", "your armor"), caballo=en("world", "the horse")), t2a,
     ["«losing things» → el mapa real de las Outlands se abre desde arriba → escala", "«whoever kills you» → dos bandidos saltan de entre la carga abandonada y lo tumban del caballo → anticipación y golpe", "«Your sword. Your armor. The horse» → cada cosa cambia de dueño en su palabra → sustracción"],
     capa=dict(centro=CZ, S=S2, zonas=[["z_" + k, k] for k in ("2344", "0347", "3340", "1358", "4318", "4300", "1012", "0008")]), capas=[CIELO("#5f86a8", "#d7c3a0", [[0, .000004], [3.2, .00001], [4.7, .00014], [5.5, .0007], [6.5, .0022], [20, .0022]])], sol=[-46, 52, 34], luz=1.15, escena=dict(near=.1, far=60000, nearAuto=True, desenfoque=5), amb=dict(sol=1.35, relleno=.6, sat=1.02))
# ------------------------------------------------------------------ T2b · Queen: los escondites brotan en el mapa y uno se abre
b0 = en("world", "in january") - .15
toma("T2b", b0, ESC["world"][1], "fls_t2", dict(queen=en("world", "an update called"), bases=en("world", "build their own"), medio=en("world", "in the middle"), hideouts=en("world", "hideouts"), banco=en("world", "with a bank"), muros=en("world", "walls keep"), enem=en("world", "enemies out"), blando=en("world", "but the bank"), alguien=en("world", "somebody has"), abre=en("world", "to open it")),
     lambda m, d: tray([(0, -14, 0, -86, 640, 57, 46, 40), (m["queen"], -13, 0, -80, 500, 52, 40, 40), (m["bases"], -12, 0, -72, 310, 43, 30, 40), (m["medio"] + .3, -6, 2, -34, 190, 34, 26, 40), (m["hideouts"] + .2, 0, 7, 0, 66, 25, 22, 40), (m["banco"] + .8, -3, 5, 0, 48, 47, 8, 40), (m["muros"] + .3, 0, 4.2, 13, 34, 25, 14, 40), (m["enem"] + .5, 0, 3.2, 15, 21, 20, 18, 40), (m["blando"] + .15, 0, 3.4, 14.4, 20, 24, 16, 40),
                             (m["blando"] + .8, 0, 3.0, 0, 25, 64, 16, 42), (m["blando"] + 1.7, 0, 3.0, -1.4, 15.5, 62, 7, 44), (m["alguien"] - .1, 0, 3.3, -2.0, 10.6, 24, 4, 52), (m["abre"] - .3, .3, 3.3, -2.4, 9.6, 21, -6, 52), (d, .3, 3.4, -2.9, 9.2, 21, -2, 52)], .15),
     ["«build their own bases» → un escondite por bioma brota en su zona real → escala por repetición", "«Hideouts, with a bank inside» → las fases de obra originales y el techo que se levanta → corte de maqueta", "«Walls keep your enemies out» → seis asaltantes golpean el portón y no pasan → obstáculo", "«who gets to open it» → el maestro recorre cuatro manos y le da la llave a una → elección"],
     capa=dict(centro=CZ, S=2), capas=[CIELO("#5f86a8", "#d7c3a0", [[0, .0002], [5, .0008], [9, .003], [22, .003]])], sol=[-46, 52, 34], luz=1.15, escena=dict(near=.1, far=6000, nearAuto=True, desenfoque=5), amb=dict(sol=1.3, relleno=.62, sat=1.02))
# ------------------------------------------------------------------ T3a · el gremio amable, el voto y la cerradura de aplausos · T3b · el elegido sube
f0 = corte(en("fricks", "it was nice"))
f1 = corte(ESC["fricks"][1])
toma("T3a", f0, f1, "fls_t3", dict(nice=en("fricks", "it was nice"), camino=en("fricks", "which road"), matan=en("fricks", "get them killed"), clap=en("fricks", "alliance called clap") + .55, voto=en("fricks", "an internal vote"), convence=en("fricks", "convince enough"), circulo=en("fricks", "youre in the"), dentro=en("fricks", "inner circle"), lindo=en("fricks", "which is a lovely"), aplauso=en("fricks", "a security system"), palmas=en("fricks", "on applause"), fin=f1),
     lambda m, d: tray([(0, -25.2, 1.5, .3, 12.5, 13, -16, 40), (m["camino"], -26.4, 1.5, -1.2, 11.5, 13, -2, 40), (m["matan"] + .3, -28.2, 1.5, -4.6, 9.6, 13, -34, 40), (m["matan"] + 1.5, -25.0, 1.6, -2.0, 14.5, 13, -16, 40), (m["clap"] + .5, 1.0, 3.4, -3.5, 22, 9, -9, 40), (m["voto"] + .8, 4.0, 2.2, -1.0, 18.6, 17, -4, 40),
                              (m["convence"] + .8, 4.2, 1.6, .2, 14.0, 24, 4, 40), (m["dentro"] + .3, 4.0, 1.1, .1, 13.0, 35, 12, 40), (m["lindo"] + 1.1, 4.0, 1.7, -1.6, 14.5, 17, 3, 40), (m["palmas"], 4.0, 2.2, -3.6, 18.2, 15, -2, 40), (d - 1.1, 4.0, 2.2, -5.0, 15.5, 14, -2, 40), (d, 4.0, 2.4, -9.5, 13.0, 11, 0, 40)], .15),
     ["«It was nice» → el oficial recibe a los novatos con la mano en alto y ellos le contestan → saludo", "«which road would get them killed» → un novato toma el camino malo y un oficial lo regresa → rescate", "«an alliance called CLAP» → las telas se desenrollan → revelación", "«Convince enough people» → las papeletas vuelan a la urna → acumulación", "«the inner circle» → el aro se cierra alrededor del elegido → objeto literal", "«runs on applause» → un candado cae con cada palmada y la reja sube → broma visual"],
     capas=[CIELO("#7d95a8", "#e3cda6", [[0, .0035]])], sol=[-34, 44, 36], luz=1.1, amb=dict(sol=1.3, relleno=.62, sat=1.02))
c0 = en("climb", "they joined") - .15; c1 = ESC["climb"][1]
toma("T3b", c0, c1, "fls_t3", dict(eventos=en("climb", "they joined"), util=en("climb", "made themselves useful"), ayuda=en("climb", "as helpful"), voto=en("climb", "then came the vote"), gano=en("climb", "they won"), sosp=en("climb", "some players suspected"), compra=en("climb", "been bought"), ladron=en("climb", "the thief had"), peor=en("climb", "because its worse")),
     lambda m, d: tray([(0, -4.5, 1.7, -.6, 11.5, 10, -10, 40), (m["eventos"] + 1.6, -1.6, 1.6, -.6, 10.5, 10, -2, 40), (m["util"] + 1.35, 8.2, 1.7, 0, 11.5, 9, 0, 40), (m["util"] + 3.0, 16.4, 1.6, -.4, 11.0, 11, 5, 40), (m["ayuda"] + .4, 17.6, 1.6, -.4, 11.0, 11, 7, 40), (m["voto"] + .1, 25.6, 1.8, -.2, 12.5, 11, 1, 40), (m["gano"] + .1, 35.0, 1.9, -1.4, 13.2, 15, -7, 40),
                              (m["sosp"] + .4, 33.4, 1.5, 2.2, 12.8, 13, -22, 40), (m["compra"] + .3, 32.9, 1.4, 3.4, 10.6, 13, -34, 40), (m["ladron"] + .8, 35.0, 2.4, -1.8, 10.5, 7, -10, 38), (d, 35.0, 2.6, -2.5, 6.4, 5, 6, 36)], .15),
     ["«joined the events» → torneo del gremio contra muñecos → acción compartida", "«made themselves useful» → carga la caja y el novato lo saluda → gesto", "«And they won» → sube al pedestal entre aplausos → ascenso", "«the votes had been bought» → la misma votación por la espalda, plata moneda por moneda → punto de vista contrario"],
     capas=[CIELO("#26304a", "#6a5a58", [[0, .006]])], sol=[-26, 40, 30], luz=.95, amb=dict(sol=1.15, relleno=.66))
# ------------------------------------------------------------------ T4a · nadie asalta la puerta: un oficial saca carretas · T4b · quinientos de pies a cabeza
n0 = ESC["night"][0]; n1 = corte(en("night", "what officers do", True) + .45)
def viajes(d):
    # tres viajes de adentro hacia fuera, cada uno más cargado; entre viaje y viaje vuelve por el lado oscuro (fuera de cuadro, detrás de la cámara)
    return [[0, .4, -9], [.55, .3, -6], [4.9, -.6, 11.5], [d, -5.0, 34]]
toma("T4a", n0, n1, "fls_t4", dict(vacia=en("night", "stores start going empty"), puerta=en("night", "storms the gate"), alarma=en("night", "sounds an alarm"), oficial=en("night", "an officer is"), hacen=en("night", "thats what officers do"), fin=n1),
     lambda m, d: tray([(0, .2, 1.9, -15.5, 8.2, 11, -15, 52), (m["vacia"] - .5, .2, 1.9, -15.5, 7.8, 13, -3, 52), (m["vacia"] + 1.5, .1, 1.9, -15.3, 7.9, 12, 10, 52), (m["puerta"] - .2, 0, 1.7, -4.5, 14.5, 9, 3, 46), (m["puerta"] + .8, 0, 1.6, 2.6, 14.5, 9, -6, 42), (m["alarma"] + .35, 6.3, 2.5, 2.6, 9.8, 6, 6, 38), (m["alarma"] + 1.0, 6.4, 2.6, 2.6, 9.0, 6, 4, 38),
                              (m["oficial"] + 1.0, .1, 1.6, 2.6, 12.5, 11, -4, 40), (m["hacen"], -.3, 1.6, 6.6, 11.8, 11, -14, 40), (d, -1.0, 1.5, 10.0, 12.4, 13, -20, 42)], .15),
     ["«start going empty» → dentro de la bóveda: los estantes quedan pelados uno por uno y las armas brincan a la carreta → sustracción", "«Nobody storms the gate. Nobody sounds an alarm» → los guardias descansan y la campana de alarma cuelga quieta → ironía por ausencia", "«An officer is moving guild property» → la carreta sale cargada → objeto en marcha"],
     capa=dict(ruta=[[0, 0, 0]], saludos=[], vueltas=[]), capas=[CIELO("#0b1430", "#3a4a78", [[0, .004]])], sol=[30, 44, 26], luz=.42, fondo="#0a1024", amb=dict(sol=.8, relleno=.75, tinte=[.93, .97, 1.08], sat=1.0))
def arregla_t4a():
    f = f"{A}/tomas/T4a.json"; E = json.load(open(f, encoding="utf8")); C = E["capas"][0]; m = C["m"]; d = E["a"]; o = m["oficial"]; C["m"]["fin"] = d
    C["ruta"] = [[m["puerta"] - .75, .3, -13.6], [o + .2, .2, -2.8], [o + 2.6, -.2, 4.2], [d + .4, -1.8, 13.5]]; C["saludos"] = [o + 1.4]; C["vueltas"] = [m["vacia"] + .5, m["vacia"] + 1.5]; C["gestos"] = [dict(t=o + 2.2, c="emote_wave_01", f=.3)]
    json.dump(E, open(f, "w", encoding="utf8"), ensure_ascii=False, indent=1)
arregla_t4a()
q0 = en("night", "to picture that") - .1
toma("T4b", q0, corte(ESC["night"][1]), "fls_t4", dict(botas=en("night", "a solid set") + .1, peto=en("night", "of gear"), casco=en("night", "to lend"), espada=en("night", "newer player"), dos=en("night", "about two million"), mil=en("night", "a billion is"), quin=en("night", "five hundred of them"), viste=en("night", "five hundred beginners"), celebra=en("night", "head to toe") + .1),
     lambda m, d: [cam(0, 0, 1.35, 0, 6.6, 7, 14, 38), cam(m["espada"] + .4, 0, 1.4, 0, 5.4, 6, -8, 38), cam(m["mil"] - .1, 0, 1.5, 0, 6.2, 8, -14, 38), cam(m["quin"] + .5, 0, 1.0, -14, 33, 21, -10, 40), cam(m["viste"] + .6, 0, .6, -22, 50, 27, -2, 40), cam(d, 0, .8, -24, 56, 24, 9, 40)],
     ["«a solid set of gear» → botas, peto, casco y espada visten a UN novato → ensamblar", "«five hundred of them» → quinientos, 25 x 20, contados → escala por repetición", "«dressed from head to toe» → la ola los viste fila por fila → propagación"],
     capas=[CIELO("#0b1430", "#40507c", [[0, .0035]])], sol=[34, 46, 40], luz=.8, fondo="#0a1024", amb=dict(sol=1.0, relleno=.8, sat=1.0))
# ------------------------------------------------------------------ T5a · cae el mamut · T5b · la misma noche dos veces · T6 · los cofres prestados · R · la llave
a0 = en("theories", "in that one") - .1
toma("T5a", a0, corte(en("theories", "expensive one", True) + .35), "fls_t5", dict(cae=en("theories", "lost a mammoth") + .1, guerra=en("theories", "a war mount"), caro=en("theories", "painfully expensive")),
     lambda m, d: tray([(0, -1.6, 3.6, 0, 22, 8, -12, 40), (m["cae"], -1.8, 3.5, 0, 17.5, 7, 2, 40), (m["cae"] + 1.7, -.6, 2.2, .6, 16.0, 9, 13, 40), (m["caro"] + .4, .8, 2.4, 1.0, 16.5, 11, 24, 40), (d, 2.4, 3.2, 1.0, 18.5, 12, 33, 40)], .15),
     ["«lost a mammoth in battle» → siete soldados tiran al mamut de guerra → colapso a escala", "«painfully expensive» → el mamut se deshace en plata que se lleva el viento → sustracción"],
     capas=[CIELO("#4a4f66", "#d08a58", [[0, .006]])], sol=[-52, 24, 22], luz=1.1, amb=dict(sol=1.35, relleno=.6, sat=1.04))
b5 = en("theories", "a spy who") - .1
toma("T5b", b5, corte(ESC["theories"][1]), "fls_t5", dict(momento=en("theories", "perfect moment"), rencor=en("theories", "or a sore loser"), permisos=en("theories", "right permissions"), nunca=en("theories", "never settled"), igual=en("theories", "it makes no"), vacio=en("theories", "exactly as empty")),
     lambda m, d: tray([(0, -6.6, 2.3, -2.6, 12.6, 11, -7, 40), (m["momento"] + .3, -5.6, 2.1, -2.4, 11.0, 11, -3, 40), (m["rencor"] + .35, 6.6, 2.1, -1.4, 12.0, 11, 5, 40), (m["permisos"] + .5, 5.7, 2.1, -2.2, 11.0, 11, 2, 40), (m["nunca"] + .2, 0, 2.0, -2.4, 17.8, 14, 0, 42), (m["igual"] + .3, 0, 1.9, -2.6, 16.6, 16, 0, 42), (m["vacio"] - .2, 0, 1.4, -3.2, 10.5, 30, 0, 38), (d, 0, 1.15, -3.5, 5.6, 47, 0, 38)], .15),
     ["«A spy who waited» → cuenta los días en la pared y abre con calma → tiempo hecho visible", "«Or a sore loser» → el mismo gesto con rabia: patea la silla → contraste", "«it makes no difference» → el muro se hunde y los dos cofres se vuelven uno → fusión", "«exactly as empty» → la cámara cae dentro del cofre vacío → vacío"],
     capas=[CIELO("#0d1120", "#1e2233", [[0, .004]])], sol=[10, 46, 34], luz=.5, fondo="#0a0d18", amb=dict(sol=.8, relleno=.55, sat=1.05))
s0 = corte(en("test", "an albion youtuber") - .1)
toma("T6", s0, en("test", "bring it back", True) + 1.6, "fls_t5", dict(duerme=en("test", "his own viewers"), llena=en("test", "filled its chests"), trato=en("test", "the deal"), toma=en("test", "take a set"), usa=en("test", "use it"), trae=en("test", "bring it back")),
     lambda m, d: tray([(0, 1.5, 1.7, .4, 20.0, 18, -9, 40), (m["llena"] - .3, 2.2, 1.6, -.2, 20.4, 20, -3, 40), (m["llena"] + 2.0, 2.7, 1.5, -.2, 20.4, 23, 3, 40), (m["toma"] + .4, 1.6, 1.4, .6, 17.0, 21, 7, 40), (m["usa"] + .4, .8, 1.6, 1.6, 17.0, 17, 3, 40), (d, 1.4, 1.5, .8, 12.0, 11, -4, 40)], .15),
     ["«filled its chests with gear» → el equipo vuela HACIA los cofres → acumulación (al revés que T1)", "«Take a set» → catorce novatos tocan un cofre y salen armados → transformación", "«Bring it back» → el patio vacío, el anfitrión con las manos abiertas y una mata seca → chiste por ausencia"],
     capas=[CIELO("#6f9cc0", "#dfe0bd", [[0, .0035]])], sol=[-30, 50, 38], luz=1.15, amb=dict(sol=1.3, relleno=.66, sat=1.03))
r0 = en("lesson", "in albion the deadliest") - .15
toma("R", r0, en("lesson", "is trust", True) + 1.15, "fls_t5", dict(mortal=en("lesson", "deadliest weapon"), confianza=en("lesson", "trust")),
     lambda m, d: tray([(0, 0, 3.4, -.6, 11.2, 3, -9, 40), (m["confianza"], 0, 3.4, -.6, 9.9, 3, -2, 40), (d, 0, 3.45, -.6, 4.9, 3, 3, 40)], .15),
     ["«the deadliest weapon is trust» → doce armas forman un sol; en «trust» caen y queda la llave → el objeto pequeño gana"],
     capas=[CIELO("#0b0d16", "#191a24", [[0, .004]])], sol=[14, 40, 40], luz=.35, fondo="#08090f", amb=dict(sol=.7, relleno=.45, sat=1.05))
# ajustes propios sobre la receta del Ajolote (sin tocar su archivo): nombres que ya no caben se van antes de cortarse; CLAP entera; el tablero de T5b con aire
def nombre(toma, zona, **k): z = next(q for q in vestir.MAPA[toma]["zonas"] if q[0] == zona); base = vestir.MAPA[toma]; z[:] = [z[0], k.get("lado", z[1]), z[2] if len(z) > 2 else 0, z[3] if len(z) > 3 else k.get("a", base["desde"]), k["b"]]
ZN = {v["n"].upper(): k for k, v in json.load(open(f"{A}/../../_atlas_albion/modelos/glb/zonas_mundo.json", encoding="utf8")).items()}
nombre("T2a", ZN["THUNDERROCK ASCENT"], b=2.65); [nombre("T2a", ZN[q], b=b) for q, b in (("ARTHUR'S REST", 2.2), ("MERLYN'S REST", 2.2), ("MORGANA'S REST", 2.35), ("DEATHWISP BOG", 3.0), ("DARKBOUGH SNAG", 3.0), ("ICEBURN FIRTH", 3.1))]; nombre("T2b", ZN["DARKBOUGH SNAG"], b=6.3); nombre("T2b", ZN["SUNFANG WASTELAND"], b=4.6)
vestir.MAPA["T2a"]["zonas"] = [q for q in vestir.MAPA["T2a"]["zonas"] if q[0] != ZN["MERLYN'S REST"]]   # se encimaba con SUNFANG WASTELAND al arrancar
vestir.MAPA["T2b"]["region"] = []   # THE OUTLANDS quedaba debajo del letrero JANUARY 2020; ya se leyó en T2a
vestir.CAM["T3a"][-1] = (15.6, 99, 1.3, dict(dist=.96, incl=-1, giro=-1)); vestir.CAM["T5b"] = [(1.0, 6.0, .8, dict(dist=.90, incl=-2)), (2.7, 3.7, .5, dict(x=1.2))]
_c = vestir.CAM["T4a"][0]; vestir.CAM["T4a"][0] = (*_c[:3], dict(dist=.80, incl=-3, y=-.3))   # los pies del que jala, dentro de cuadro
V2 = {"T4a": dict(suelta=MARCAS["T4a"]["oficial"] + 2.1)}
for n in LISTA:                                            # vestir + arreglos: lo último que se hace con cada JSON
    f = f"{A}/tomas/{n}.json"; E = vestir.viste(json.load(open(f, encoding="utf8")), n); E["elenco"].pop("novE", None); E["modulos"].append("/nucleo/atlas3d/albion/fls_v2.js"); E["capas"].append(dict(tipo="fls_v2", toma=n, m=MARCAS[n], **V2.get(n, {})))
    json.dump(E, open(f, "w", encoding="utf8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    json.dump(LISTA, open(f"{A}/tomas/_lista.json", "w"), indent=1); json.dump(MARCAS, open(f"{A}/tomas/_marcas.json", "w"), indent=1)
    s = sum(b - a for a, b in LISTA.values()); print("FIRME" if FIRME else "ESTIMADO", f"total {TOTAL:.1f} · Atlas {s:.1f} s = {s / TOTAL * 100:.0f} %"); [print(k, v, MARCAS[k]) for k, v in LISTA.items()]
