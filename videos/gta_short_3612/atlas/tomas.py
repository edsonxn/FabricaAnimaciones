# -*- coding: utf-8 -*-
"""Tomas 3D verticales del short 3612 (31-dic-2026, Gavilán). Tiempos atados a la voz: timeline.json + voz/palabras.json.
   python videos/gta_short_3612/atlas/tomas.py   → tomas/<n>.json, _lista.json, _ventanas.json, _eventos2d.json y render/<n>_sfx.json"""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(AQ); ZO = "/videos/gta_secretos_leonida/atlas/zonas/frampton/"; MD = "/videos/_kit_atlas3d/modelos_gta6/"; YO = "/videos/gta_short_3612/atlas/bunker.js"
nz = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); FR = {}; P = json.load(open(V + "/voz/palabras.json", encoding="utf8"))
for e in json.load(open(V + "/timeline.json", encoding="utf8"))["escenas"]:
    for f in e["frases"]:
        if f["key"] not in P: continue                    # frase en regeneración: estas tomas solo usan g_1, b_0 y b_3
        a = f.get("t0", f.get("t")); FR[f["key"]] = (a, a + P[f["key"]]["dur"], [(nz(w["w"]), a + w["s"]) for w in P[f["key"]]["words"]])
W = lambda k, p, n=0: [s for w, s in FR[k][2] if w == nz(p)][n]
ROSA, TURQ, AMB, ROJ = "#ff3fa4", "#2ff3e0", "#ffb03a", "#ff3b30"; TOMAS, LISTA, EV, SFX = {}, {}, {}, {}
cua = lambda t: round(t * 30) / 30
def toma(n, de, a, camara, capas, estrella, ev, sfx, **k):
    E = dict(ancho=1080, alto=1920, fps=30, de=0, a=round(a - de, 4), estrella=estrella, desenfoque=5, focoRango=.5, dofSano=True, topeBrillo=6, tonemap=True); E.update(k); E["camara"] = camara; E["capas"] = capas
    TOMAS[n] = E; LISTA[n] = [round(de, 4), round(a, 4)]; EV[n] = sorted([[round(t, 3), q] for t, q in ev]); SFX[n] = sfx
let = lambda t0, t1, texto, color, estilo, **k: dict(tipo="letrero3612", texto=texto, color=color, estilo=estilo, t0=round(t0, 3), t1=round(t1, 3), vuelve="cada rótulo lleva la palabra que dice la voz, con otra placa y otra entrada", **k)

def t1():                                              # g_1 · del estado entero a la puerta de la isla
    de, a = cua(FR["g_1"][0] - .2), cua(FR["b_0"][0] + .07); w = lambda p, n=0: round(W("g_1", p, n) - de, 3); fr, to, no, br, yo, bo, he, D = w("Frampton"), w("top"), w("No"), w("bridge"), w("You"), w("boat"), w("helicopter"), a - de; U, Q = .548, .50
    c = lambda t, u, v, dist, incl, giro=0., y=0., fov=40: dict(t=round(t, 3), u=u, v=v, dist=dist, incl=incl, giro=giro, y=y, fov=fov)
    cam = [c(0, -2.73, 10.6, 3900, 60), c(1.15, -2.4, 8.2, 3250, 58), c(to - .55, -1.0, 3.6, 1750, 55), c(to, .30, .86, 620, 50), c(to + .34, .46, .42, 112, 46), c(no - .08, .352, .575, 64, 37, 8), c(yo - .05, .362, .590, 55, 33, 12), c(bo - .05, .342, .580, 25, 33, 8, .4), c(bo + .39, .374, .612, 23, 31, 8, .4), c(he - .04, .540, .522, 14.5, 15, 11, 2.9), c(he + .60, .5435, .516, 12, 13, 11, 2.9), c(D, U - .001, Q, 5.0, 8, 9, 2.05)]
    ru = [[yo - .15, .262, .475], [bo, .335, .570], [he + .1, .428, .668]]; ev_ = [[U, Q + .02, 3.2], [.566, .548, 5], [.580, .585, 6], [.565, .62, 7], [.545, .66, 6], [.41, .88, 7], [.48, .73, 6], [.49, .80, 6], [.505, .66, 5]]
    capas = [dict(tipo="mapa", textura="/videos/gta_short_3612/atlas/tex/suelo_frampton.jpg", altura=ZO + "alt.png", relieve=10, segs=500, suavizar=2, orla=.4, falda=False, op=[[to - .02, 0], [to + .16, 1]]),
             dict(tipo="estado3612", crece=[-.75, .95], pulso=to - .75, pulsoFin=round(to - .12, 3), op=[[to + .10, 1], [to + .26, 0]], marOp=[[to - .02, 0], [to + .16, 1]], t0=0), dict(tipo="nubes3612", t0=round(to - .10, 3), t1=round(to + .40, 3), op=.15, n=36),
             dict(tipo="mar_gta", op=[[to + .4, 0], [no, .8]], escala=1.5, color="#9fc4ff"), dict(tipo="palmeras_gta", especie="cipres", caja=[.0, .0, .70, .98], n=2600, clase=[3], tam=[.8, 1.7], evita=ev_), dict(tipo="palmeras_gta", especie="cipres", caja=[.530, .450, .600, .487], n=90, clase=[2, 3], tam=[.9, 1.6], semilla=11), dict(tipo="palmeras_gta", caja=[.10, .02, .70, .98], n=300, clase=[2], tam=[1.2, 2.1], evita=ev_),
             dict(tipo="puente3612", de=[.262, .600], a=[.440, .545], t0=round(no - .42, 3), rompe=round(br - .02, 3), llega=.62, alto=1.6),
             dict(tipo="modelo", gltf=MD + "lancha.glb", u=ru[0][1], v=ru[0][2], escala=.36, giro=0, mancha=False, camina=ru, frente=-90, rumboSuave=1.2, dy=-.03, vuela=[.03, 3], sombraSol=False, t0=ru[0][0], t1=round(he - .16, 3)), dict(tipo="estela3612", ruta=ru, rumboSuave=1.2, largo=8, casco=[1.9, .7], dy=.07, t0=ru[0][0], t1=round(he - .16, 3)),
             dict(tipo="pasto3612", caja=[.47, .505, .64, .74], n=5200, tam=.30, evita=[[U, Q + .02, 1.9]], t0=0), dict(tipo="fachada3612", u=U, v=Q, esc=.42, dy=.07, lampara=[[he - .6, .5], [he + .5, 1], [D, 2.2]]), dict(tipo="heli3612", ruta=[[he - .8, .490, .575, 5.0], [he - .04, .5335, .5385, 3.75], [he + .30, .5405, .5335, 3.45], [he + .60, .5460, .5300, 3.55], [D + .2, .5590, .5235, 4.9]], mira=[U - .0022, Q + .008, 2.0], foco=[[he - .2, 0], [he + .12, 1]], esc=.21, t0=round(he - .8, 3)),
             dict(tipo="cielo_gta", hora=[[0, "atardecer"], [to, "noche"]], sol=[-.75, .12, -.65], bruma=[[0, 0], [1, 0]]),
             let(fr, to + .02, "FRAMPTON ISLANDS", ROSA, "losa", uvy=[.5, .5, 0], px=88, dx=-150, dy=230), let(no, yo + .12, "NO BRIDGE", ROJ, "cinta", fijo=[500, 520], px=150, giro=3), let(bo - .10, bo + .34, "BOAT", TURQ, "corte", sigue=ru, alza=1.0, px=92, dy=250), let(he - .10, he + .56, "HELICOPTER", AMB, "corte", fijo=[500, 250], px=104)]
    toma("t1_isla", de, a, cam, capas, "«No bridge» → un puente de alambre rojo sale de tierra firme, no llega y se cae al mar → principio 3", [(.05, "el estado sube en losa de norte a sur"), (fr, "letrero Frampton"), (to - .75, "pulsos en la punta norte"), (to, "nubes"), (no - .42, "puente"), (no, "letrero No bridge"), (br, "el puente se cae"), (bo, "lancha"), (he, "helicóptero y reflector")],
         [(0, "losa", .55), (fr, "letrero", .35), (to - .75, "pulso", .4), (to - .2, "picada", .6), (no - .42, "alambre", .35), (no, "golpe", .5), (br, "truena", .5), (br + .42, "agua", .45), (bo - .35, "lancha", .5), (bo, "letrero", .3), (he - .5, "helicoptero", .55), (he + .1, "foco", .4)],
         modulos=["/nucleo/atlas3d/gta6/leonida.js", "/nucleo/atlas3d/gta6/escenas.js", YO], gtaDir=ZO, gtaZona={q: json.load(open(f"{V}/../gta_secretos_leonida/atlas/zonas/frampton/datos.json"))[q] for q in ("u", "v", "ancho", "alto_v")}, near=.05, far=12000, sol=[-50, 38, 44], obturador=dict(n=6, angulo=.45), noche=.55, luz=1.25, bloom=.5, bloomUmbral=.8,
         ambientacion=dict(tinte=[.94, .96, 1.08], sat=1.08, contraste=1.10, vineta=.42, ao=.55, aoRadio=.5, bruma=0, sol=1.6, relleno=.62, solTinte=.1), anclas=dict(isla=[.52, .42, 5], puerta=[U, Q, .9]))

m3 = lambda t, x, y, z, dist, incl, giro=0., fov=40: dict(t=round(t, 3), u=round(.5 + x / 100, 5), v=round(.5 + z / DD, 5), dist=dist, incl=incl, giro=giro, y=y, fov=fov); DD = 66.7
AMBI = dict(tinte=[1.0, 1.0, .96], sat=1.10, contraste=1.08, vineta=.45, ao=.75, aoRadio=.45, bruma=0, sol=1, relleno=1, solTinte=0)
CALVO = dict(gltf="calvo", x=3.3, z=-3.2, giro=-32)
def t2():                                              # b_0 · la linterna se cae por el pozo y termina alumbrando el cuerpo
    de, a = cua(FR["b_0"][0] - .2), cua(FR["b_0"][1] + .2); w = lambda p, n=0: round(W("b_0", p, n) - de, 3); la, dr, st, dk, bt, cu, D = w("ladder"), w("drops"), w("straight"), w("dark"), w("bottom"), w("body"), a - de; s0 = dr - .02; tc = s0 + 1.876
    cam = [m3(0, 0, 1.55, 0, 6.6, 8, 9), m3(la - .55, 0, .80, -.5, 5.3, 25, 4), m3(la - .02, 0, .62, -.6, 4.9, 27, 2), m3(dr + .06, 0, -.9, -.8, 8.6, 10, 0), m3(s0 + .75, 0, -3.2, -1, 9.8, 7, -3), m3(s0 + 1.35, 0, -8.6, -1, 10.2, 5, -4), m3(s0 + 1.75, .1, -13.4, -1, 10.6, 5, -3), m3(tc + .25, .6, -15.35, -1.2, 11.4, 7, 0), m3(bt + .35, 1.7, -15.75, -1.8, 10.6, 10, 4), m3(cu, 3.2, -16.95, -3.0, 5.5, 19, 8), m3(D, 3.3, -17.05, -3.1, 4.6, 23, 11)]
    capas = [dict(tipo="bunker3612", modo="corte", t0=0, abre=[.10, la - .35], disuelve=[dr - .14, dr + .34], negro=[[0, 1], [dr - .12, 1], [dr + .22, 0]], cae=[s0, tc], onda=[2.2, -2.4, round(tc + .3, 3)], lampara=[[0, 1], [dr, 1], [dr + .5, .5]], luna=[[0, 1], [dr - .14, 1], [dr + .26, 0]],
                  apunta=[[0, 2.0, -17.3, -5.4], [tc + .5, 1.8, -17.0, -5.6], [bt + .1, 2.3, -17.3, -4.6], [cu - .12, 3.45, -17.25, -3.15], [cu + .12, 3.25, -17.28, -3.2], [D, 3.28, -17.28, -3.2]], haz=[[0, .75], [s0, 1], [bt, 1.1], [cu + .2, .75]], bulbo=[[0, .02], [tc, .05], [bt - .1, .05], [bt, .5], [bt + .06, .1], [bt + .14, .55], [bt + .22, .2], [bt + .3, .5], [D, .6]],
                  fondo=[[0, .15], [tc, .5], [D, .8]], claridad=[[la, 0], [dr, .5]], relleno=[[0, .22], [dr - .14, .30], [dr + .26, .92], [tc, .86], [bt + .3, .62], [D, .40]], cuerpos=[dict(CALVO, color="#dfe8ff")])]
    toma("t2_pozo", de, a, cam, capas, "«drops straight into the dark» → la linterna se cae por el pozo en corte, a caída libre, y su haz se queda en el cuerpo → principio 8", [(.1, "se abre la puerta"), (la - .55, "se ve la boca del pozo"), (dr - .14, "el corte se abre recto"), (s0, "cae la linterna"), (tc, "rebota abajo"), (bt, "prende el foco"), (cu, "el haz llega al cuerpo")],
         [(.05, "puerta", .6), (dr - .14, "disuelve", .4), (s0, "caida", .55), (s0 + .85, "metal", .28), (s0 + 1.4, "metal", .34), (tc, "golpe", .6), (tc + .3, "agua", .45), (tc + .2, "goteo", .4), (bt, "foco", .4), (cu, "revela", .6)],
         modulos=[YO], near=.08, far=900, obturador=dict(n=6, angulo=[[0, .5], [dr, .5], [s0 + .5, .22], [tc, .22], [tc + .4, .5]]), sol=[-34, 46, 52], noche=0, luz=1, bloom=.55, bloomUmbral=.85, desenfoque=4, focoRango=.8, ambientacion=AMBI, fondo="#04050c", anclasXYZ=None)
def t3():                                              # b_3 · los tres cuerpos, desde el lado de la escalera
    de, a = cua(FR["b_3"][0] - .2), cua(FR["b_3"][1] + .3); w = lambda p, n=0: round(W("b_3", p, n) - de, 3); tr, ba, no, do, me, yo, D = w("three"), w("bald"), w("nobody"), w("Doctor"), w("Merle"), w("you"), a - de
    me_, tu = dict(gltf="merle", x=.95, z=-4.25, giro=104), dict(gltf="tu", x=-1.25, z=-4.3, giro=250)
    cam = [m3(0, 3.2, -15.9, -3.7, 11.0, 24, -84), m3(1.2, 2.6, -16.3, -3.7, 10.0, 29, -88), m3(tr - .12, .62, -17.0, -3.95, 10.4, 40, -91), m3(3.3, .72, -17.0, -3.95, 10.2, 40, -91), m3(ba + .25, 3.5, -17.1, -3.3, 5.1, 36, -86), m3(do - .3, 3.5, -17.1, -3.28, 4.6, 38, -84), m3(do + .32, 1.05, -17.1, -4.42, 6.5, 43, -91), m3(yo - .35, .9, -17.1, -4.42, 6.4, 45, -93), m3(yo + .12, -1.15, -17.1, -4.35, 5.9, 49, -98), m3(D, -1.35, -17.1, -4.12, 4.5, 50, -101)]
    capas = [dict(tipo="bunker3612", modo="sala", t0=0, vuelve="la voz regresa al mismo búnker («So go back to the bunker»): misma sala vista desde la escalera, con tres cuerpos", cae=[-9, -8], apunta=[[0, 3.3, -17.3, -3.2]], haz=[[0, .8], [tr - .14, .8], [tr - .12, 0]], luna=0,
                  bulbo=[[0, .5], [.9, .5], [.95, .1], [1.02, .55], [tr - .22, .5], [tr - .16, .02], [tr - .02, .02], [tr, 1.1], [tr + .06, .25], [tr + .13, 1.0], [ba, .75], [yo - .1, .7], [yo + .2, .85]], fondo=[[0, 1], [D, .8]], claridad=.8, relleno=[[0, .30], [tr - .1, .12], [tr, .42]],
                  cuerpos=[dict(CALVO, color=AMB, enc=ba, apaga=do - .5, resto=0, luz=1.7), dict(me_, color=TURQ, enc=do, apaga=yo - .1, sale=round(tr - .1, 3)), dict(tu, color=ROSA, enc=yo, luz=4, tinte=.5, sale=round(tr - .1, 3))]),
             let(no, do - .06, "UNKNOWN", AMB, "corte", xyz=[3.3, -17.1, -3.2], px=130, dy=330), let(do, yo - .06, "DR. MERLE", TURQ, "losa", xyz=[.95, -17.1, -4.25], px=130, dx=50, dy=-385, piso=400), let(yo, D + .4, "YOU", ROSA, "cinta", xyz=[-1.2, -17.1, -4.3], px=190, dx=-190, dy=-450, piso=370, giro=-3)]
    toma("t3_tres", de, a, cam, capas, "«And you» → el foco falla y al volver hay tres; el último se enciende en rosa y tiñe el agua → principio 6", [(.95, "el foco parpadea"), (tr, "aparecen tres"), (ba, "se enciende el calvo"), (no, "letrero Unknown"), (do, "se enciende Merle"), (yo, "se enciende You")],
         [(0, "goteo", .4), (.95, "foco", .3), (tr - .16, "apaga", .45), (tr, "revela", .6), (ba, "neon", .4), (no, "letrero", .35), (do, "neon", .4), (yo, "golpe", .65), (yo + .02, "neon", .5)],
         modulos=[YO], near=.08, far=200, sol=[-34, 46, 52], noche=0, luz=1, bloom=.6, bloomUmbral=.85, desenfoque=5, focoRango=.6, ambientacion=dict(AMBI, sat=1.12), fondo="#04050c")
if __name__ == "__main__":
    t1(); t2(); t3(); J = lambda f, o: json.dump(o, open(f"{AQ}/{f}", "w", encoding="utf8"), ensure_ascii=False, indent=1); [os.makedirs(f"{AQ}/{d}", exist_ok=True) for d in ("tomas", "render", "sfx")]
    for n, E in TOMAS.items(): E.pop("anclasXYZ", None); J(f"tomas/{n}.json", E)
    J("tomas/_lista.json", LISTA); J("tomas/_ventanas.json", {}); J("tomas/_eventos2d.json", {"_tiempos": "local", **EV})
    for n, L in SFX.items(): J(f"render/{n}_sfx.json", [[round(t, 3), os.path.join(AQ, "sfx", s + ".mp3"), v] for t, s, v in sorted(L)])
    [print(f"  {n:10s} {x:7.3f} → {y:7.3f}  {y - x:5.2f} s") for n, (x, y) in LISTA.items()]
