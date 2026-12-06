# ======================================================================= sil_3 · SILITHUS: los escorpiones Pilapiedra (desuello)
# Misma zona que sil_1 pero OTRA toma: cámara BAJA (incl 45-52) que ORBITA la arena abierta entre las colmenas (protagonistas:
# anillos rosas en las colmenas del mapa M), sin campamentos ni el recorrido alto de sil_1. Dirección por frase (★ = improvisado):
#  «escorpiones Pilapiedra» → brotan marcas ocre (los bichos) por la arena · «nivel 54 a 58» → letrero de nivel
#  «desollador… desuello 260» → ★ sello de oro con la cifra 260 estampado en el centro de la arena
#  «treinta y seis Escamas… veintisiete Cuero basto» → íconos del botín suben en dos pilas con su cifra · «nueve de oro» → ★ moneda + cifra
#  «La ruta se dibuja sola» → ★ la ruta dorada se traza SOLA y las huellas de escorpión la recorren (entre colmena y colmena)
#  «colmena y colmena» → ★ anillos rosa en las colmenas · «desollando todo lo que se mueva» → cada marca ocre pasa a oro al pasar la ruta
#  HUECO 1 («desuello 260») y HUECO 2 («desollando… tenazas») para clip real
#  «beta de Forever… una sola vez» → ★ el sello de «desollado» se estampa UNA vez; el segundo intento rebota en rojo y se apaga
#  «bolsas… vuelves al norte… vendes, reparas» → bolsas llenas, flecha de vuelo al Fuerte, sello oro, faroles
#  «lo que sigue está justo encima, en un cráter» → ★ la flecha sale hacia Un'Goro (arriba a la derecha) y su losa sube con GLOW verde
S0, S1 = 240.0, 305.0
HUECOS = {"sil_1": HUECOS["sil_1"]}


def LET(t0, t1, p, texto, sub=None, dy=3.0, px=30):
    c = dict(tipo="letrero", u=p[0], v=p[1], dy=dy, texto=texto, t0=t0, t1=t1, px=px)
    if sub:
        c["sub"] = sub
    return c


def VP(x, y):
    """píxel de la vista de losas (1280x720 del papel sur_kalimdor) → u, v del papel."""
    return [round(x / 1280, 4), round(y / 720, 4)]


losa3, POL3 = ZONA(SR, "silithus", [(S0 + .25, None)], puntos=[FUERTE])
w3 = W
tSi3, tEs3, tNiv3 = w3("sil_3_0", "Silithus"), w3("sil_3_0", "escorpiones"), w3("sil_3_0", "nivel")
tOch, tDel, tDsl, t260 = w3("sil_3_0", "ocho"), w3("sil_3_0", "desollador"), w3("sil_3_0", "desuello"), w3("sil_3_0", "doscientos")
tHor, tEsc, tVei, tCue = F("sil_3_1") + .25, w3("sil_3_1", "Escamas"), w3("sil_3_1", "veintisiete"), w3("sil_3_1", "Cuero")
tTre, tVen3, tNue = w3("sil_3_1", "treinta"), w3("sil_3_1", "Vendido"), w3("sil_3_1", "nueve")
tRu3, tEs2, tAr3, tCo3, tCo4 = (w3("sil_3_2", "ruta"), w3("sil_3_2", "escorpiones"), w3("sil_3_2", "arena"),
                                w3("sil_3_2", "colmena"), w3("sil_3_2", "colmena", 1))
tVu3, tDs3, tTen = w3("sil_3_2", "vuelta"), w3("sil_3_2", "desollando"), w3("sil_3_2", "tenazas")
tBe, tCr3, tUna, tSol, tPie, tBic, tAgr = (w3("sil_3_3", "beta"), w3("sil_3_3", "criatura"), w3("sil_3_3", "una"), w3("sil_3_3", "sola"),
                                           w3("sil_3_3", "pieles"), w3("sil_3_3", "bicho"), w3("sil_3_3", "agradece"))
tBol, tNor, tVd3, tRp3, tMp3 = (w3("sil_3_4", "bolsas"), w3("sil_3_4", "norte"), w3("sil_3_4", "vendes"), w3("sil_3_4", "reparas"),
                                w3("sil_3_4", "mapa"))
tSig, tEnc, tCra, tDin = w3("sil_3_4", "sigue"), w3("sil_3_4", "encima"), w3("sil_3_4", "crater"), w3("sil_3_4", "dinosaurios")

# colmenas = manchas rosas de la losa (leídas en la vista de losas 1280x720); ARENA = el centro abierto
HIV = {"O": VP(495, 550), "N": VP(625, 405), "E": VP(665, 495), "S": VP(705, 640)}
HIV = {k: adentro(POL3, p) for k, p in HIV.items()}
CIR3 = [VP(548, 462), VP(715, 475), VP(745, 555), VP(640, 690), VP(540, 668), VP(525, 560)]        # vuelta larga entre colmena y colmena
CIR3 = [adentro(POL3, p) for p in CIR3]
VUE3 = CIR3 + [CIR3[0]]
ARENA = adentro(POL3, VP(615, 565))
LAR = [0.0]
for a_, b_ in zip(VUE3, VUE3[1:]):
    LAR.append(LAR[-1] + math.hypot((b_[0] - a_[0]) * 100, (b_[1] - a_[1]) * D_S))
RR0, RRD = tRu3 + .15, (tTen + .6) - (tRu3 + .15)
# marcas ocre = escorpiones: 2 por tramo de la vuelta; tp = cuándo pasa la ruta por ahí
ESC3 = []
for i in range(len(CIR3)):
    a_, b_ = VUE3[i], VUE3[i + 1]
    for f in (.35, .75):
        p = [round(a_[0] + (b_[0] - a_[0]) * f, 4), round(a_[1] + (b_[1] - a_[1]) * f, 4)]
        ESC3.append((adentro(POL3, p), RR0 + RRD * (LAR[i] + (LAR[i + 1] - LAR[i]) * f) / LAR[-1]))

OCRE, ROSA = "#d98a3a", "#ff6fb2"
losa3[0].update(brillo="#ffcf6a", brilloAncho=2.4,
                brilloK=[[S0 + .25, 1], [tSig - .3, 1], [tCra + 1.5, .45], [S1, .45]])
c3 = [PAPEL(SR)] + losa3
# «escorpiones Pilapiedra»: marcas ocre brotan una a una; «nivel»: letrero
for i, (p, tp) in enumerate(ESC3):
    t = tEs3 + .05 + i * .17
    c3 += [dict(tipo="sello", u=p[0], v=p[1], radio=.8, color=OCRE, t0=t, dur=.5, gira=3, semilla=100 + i,
                op=[[t - .05, 0], [t, 1], [tp, 1], [tp + .3, 0]]),
           polvo(t, .4, u=p[0], v=p[1], radio=.008, n=10, trozos=0, tam=.6, vel=.5, sube=.4, color="#e6c98e", semilla=130 + i)]
c3.append(LET(tNiv3 - .1, tDel + .4, ARENA, "NIVEL 54 - 58", sub="escorpiones Pilapiedra", dy=3.4))
c3.append(dict(tipo="nova", u=ARENA[0], v=ARENA[1], radio=7, t0=tOch - .1, t1=tOch + .9, cada=2.0, color=OCRE, intensidad=14))
# ★ «desuello de 260»: sello oro con su cifra se estampa en el centro de la arena
c3 += [dict(tipo="sello", u=ARENA[0], v=ARENA[1], radio=2.4, color=ORO, t0=tDsl - .1, dur=.7, gira=-3, semilla=9,
            estrella="«desuello de doscientos sesenta» → sello de oro con la cifra 260 estampado en la arena",
            op=[[tDsl - .15, 0], [tDsl - .1, 1], [tHor + .3, 1], [tHor + 1.0, 0]]),
       LET(t260 - .1, tHor + .3, ARENA, "DESUELLO 260+", dy=3.6, px=34),
       dict(tipo="nova", u=ARENA[0], v=ARENA[1], radio=4, t0=t260 - .05, t1=t260 + .9, cada=2.0, color=ORO, intensidad=18)]
# «treinta y seis Escamas… veintisiete Cuero basto»: dos pilas de íconos suben junto a la arena
PIL_E, PIL_C = off(ARENA, -5.5, -1.5), off(ARENA, 5.5, -1.5)
c3.append(LET(tTre - .05, tVen3 + .2, PIL_E, "x 36 / h", sub="Escamas pesadas de escórpido", dy=4.4))
c3.append(LET(tVei - .05, tVen3 + .2, PIL_C, "x 27 / h", sub="Cuero basto", dy=4.4))
for j in range(4):
    c3 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_monsterscales_09"), u=PIL_E[0], v=PIL_E[1], ancho=1.7, giro=j * 7 - 10,
                t0=tEsc - .2 + j * .22, dur=.5, alto=1.1 + j * .55, dy=.2, borde="#c9a24a", op=[[tVen3 + .2, 1], [tVen3 + .9, 0]]),
           polvo(tEsc - .2 + j * .22, .3, u=PIL_E[0], v=PIL_E[1], radio=.008, n=8, trozos=0, tam=.5, vel=.5, sube=.4, semilla=150 + j)]
    c3 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_05"), u=PIL_C[0], v=PIL_C[1], ancho=1.7, giro=-j * 6 + 8,
                t0=tCue - .25 + j * .22, dur=.5, alto=1.1 + j * .55, dy=.2, borde="#c9a24a", op=[[tVen3 + .2, 1], [tVen3 + .9, 0]]),
           polvo(tCue - .25 + j * .22, .3, u=PIL_C[0], v=PIL_C[1], radio=.008, n=8, trozos=0, tam=.5, vel=.5, sube=.4, semilla=160 + j)]
# «Vendido todo… nueve de oro»: línea dorada de las pilas al Fuerte y una moneda con su cifra
c3 += [dict(tipo="ruta", ruta=[PIL_E, off(PIL_E, 2, -10), off(FUERTE, -1.4, 1.6)], t0=tVen3 - .05, dur=1.0, color=ORO, borde="#3a2508",
            ancho=.3, guion=.9, hueco=.45, dy=.1, op=[[tNue + .3, 1], [tNue + 1.0, 0]]),
       dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=3, t0=tVen3 + .9, t1=tVen3 + 1.9, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=FUERTE[0], v=FUERTE[1], ancho=2.0, giro=0, t0=tNue - .4, dur=.6, alto=4,
            dy=.25, borde="#c9a24a", estrella="«nueve de oro la hora» → una moneda del juego cae sobre el Fuerte con su cifra",
            op=[[tRu3 - .1, 1], [tRu3 + .6, 0]]),
       LET(tNue - .1, tRu3 + .3, FUERTE, "~9 de oro / h", sub="estimación, juego original", dy=6.2, px=28)]
# ★ «La ruta se dibuja sola»: la vuelta se traza y las huellas de escorpión la recorren
c3 += [dict(tipo="ruta", ruta=VUE3, t0=RR0, dur=RRD, color=ORO, borde="#3a2508", ancho=.34, guion=1.0, hueco=.55, dy=.12,
            estrella="«La ruta se dibuja sola» → la vuelta dorada se traza SOLA mientras huellas de escorpión la recorren",
            op=[[tRu3 - .1, 1], [tBe - .2, 1], [tBe + .6, 0]]),
       dict(tipo="huellas", ruta=VUE3, t0=tEs2 - .1, dur=round(tTen - tEs2 + .3, 3), tam=.55, paso=.6, lado=.2, color="#3a2412",
            fresca=.5, dy=.08, op=[[tBe - .2, 1], [tBe + .5, 0]])]
# «arena abierta entre colmena y colmena»: bruma de arena; anillo rosa + luz en cada colmena (las protagonistas)
c3.append(dict(tipo="niebla", n=34, poligono=POL3, color="#e9d29a", tam=9, alto=1.0, deriva=[.006, .0015], semilla=61,
               op=[[tAr3 - .2, 0], [tAr3 + .7, .3], [tBe - .5, .3], [tBe + .6, 0]]))
for i, (k, tt) in enumerate((("O", tCo3), ("N", tCo3 + .3), ("S", tCo4), ("E", tCo4 + .3))):
    p = HIV[k]
    s_ = dict(tipo="sello", u=p[0], v=p[1], radio=2.9, color=ROSA, t0=tt - .05, dur=.7, gira=5, semilla=210 + i,
              op=[[tt - .1, 0], [tt - .05, 1], [tBe - .2, 1], [tBe + .6, 0]])
    if i == 0:
        s_["estrella"] = "«entre colmena y colmena» → anillo rosa en cada colmena: la ruta pasa por la arena que queda entre ellas"
    c3 += [s_,
           dict(tipo="nova", u=p[0], v=p[1], radio=4.2, t0=tt, t1=tt + 1.0, cada=2.0, color=ROSA, intensidad=18),
           dict(tipo="luz", color="#ff5fa8", xyz=xyz(p, 3.4), dist=9, decae=1.4,
                intensidad=[[tt - .1, 0], [tt + .5, 16], [tBe - .1, 16], [tBe + .6, 0]])]
# «desollando todo lo que se mueva»: cada marca ocre pasa a oro cuando la ruta la alcanza
for i, (p, tp) in enumerate(ESC3):
    c3 += [dict(tipo="sello", u=p[0], v=p[1], radio=.8, color=ORO, t0=tp, dur=.4, gira=-3, semilla=170 + i,
                op=[[tp - .05, 0], [tp, 1], [tBe + 1.0, 1], [tBe + 1.6, 0]]),
           dict(tipo="nova", u=p[0], v=p[1], radio=1.6, t0=tp, t1=tp + .6, cada=2.0, color=ORO, intensidad=12)]
# ★ «cada criatura se desuella una sola vez»: UN escorpión en el centro; el sello «desollado» se estampa una vez;
# «ni sacas dos pieles» → segundo intento rojo que rebota y se apaga; «ni el bicho te lo agradece» → onda gris
BICHO = ARENA
c3 += [dict(tipo="sello", u=BICHO[0], v=BICHO[1], radio=1.7, color=OCRE, t0=tCr3 - .1, dur=.6, gira=2, semilla=240,
            op=[[tCr3 - .15, 0], [tCr3 - .1, 1], [tAgr + .6, 1], [tAgr + 1.2, 0]]),
       LET(tBe - .05, tCr3 + .6, BICHO, "BETA DE FOREVER", sub="cada criatura, una vez", dy=4.2),
       dict(tipo="sello", u=BICHO[0], v=BICHO[1], radio=1.3, color=ORO, t0=tUna - .1, dur=.7, gira=-6, semilla=241,
            estrella="«una sola vez» → el sello de «desollado» se estampa UNA vez; el segundo intento rebota en rojo y se apaga",
            op=[[tUna - .15, 0], [tUna - .1, 1], [tAgr + .6, 1], [tAgr + 1.2, 0]]),
       dict(tipo="nova", u=BICHO[0], v=BICHO[1], radio=3, t0=tUna, t1=tUna + .9, cada=2.0, color=ORO, intensidad=18),
       LET(tSol - .2, tPie + .2, BICHO, "1 SOLA VEZ", dy=3.0, px=30),
       dict(tipo="sello", u=BICHO[0], v=BICHO[1], radio=1.9, color=ROJO, t0=tPie - .1, dur=.5, gira=9, semilla=242,
            op=[[tPie - .15, 0], [tPie - .1, 1], [tBic + .3, 1], [tBic + .8, 0]]),
       dict(tipo="nova", u=BICHO[0], v=BICHO[1], radio=3.4, t0=tPie, t1=tBic + .6, cada=1.0, color=ROJO, intensidad=22),
       dict(tipo="nova", u=BICHO[0], v=BICHO[1], radio=4.5, t0=tAgr - .1, t1=tAgr + 1.0, cada=2.0, color="#9aa0a8", intensidad=12)]
# «bolsas»: bolsa llena; «vuelves al norte»: flecha de vuelo al Fuerte; «vendes»: sello oro; «reparas»: faroles
c3 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=ARENA[0], v=ARENA[1], ancho=2.6, giro=0, t0=tBol - .2, dur=.6, alto=4,
            dy=.25, borde="#c9a24a", op=[[tNor + .3, 1], [tNor + 1.0, 0]]),
       LET(tBol, tNor + .3, ARENA, "BOLSAS LLENAS", dy=7.0, px=28),
       flecha(ARENA, off(FUERTE, -.5, 1.6), tNor - .1, "#bfe4ff", dur=1.5, ancho=1.1, arco=4.5, curva=.12, op=[[tVd3 + .4, 1], [tVd3 + 1.1, 0]]),
       dict(tipo="nova", u=FUERTE[0], v=FUERTE[1], radio=2.2, t0=tNor + .3, t1=tNor + 1.2, cada=2.0, color="#bfe4ff", intensidad=14),
       dict(tipo="sello", u=FUERTE[0], v=FUERTE[1], radio=1.7, color=ORO, t0=tVd3 - .05, dur=.6, gira=-4, semilla=5,
            op=[[tVd3 - .1, 0], [tVd3 - .05, 1], [tMp3 + 1.0, 1], [tMp3 + 1.6, 0]]),
       dict(tipo="luces", ruta=ANILLO, paso=1.2, t0=tRp3 - .1, dur=1.3, tam=.9, op=[[tRp3 - .2, 1], [S1, 1]])]
# ★ «lo que sigue está justo encima, en un cráter»: flecha del Fuerte a Un'Goro (arriba a la derecha) y su losa sube con glow verde
losaU3, POLU3 = ZONA(SR, "ungoro", [(tCra - .3, None)])
losaU3[0].update(brillo="#8be05a", brilloAncho=2.6)
c3 += [flecha(off(FUERTE, 1.2, -.6), CRATER, tSig - .1, "#9be06a", dur=1.8, ancho=1.4, arco=5.5, curva=-.1,
              estrella="«justo encima, en un cráter» → una flecha verde sale del Fuerte hacia Un'Goro (arriba a la derecha) y su losa sube con glow",
              op=[[tCra + 1.4, 1], [tCra + 2.2, 0]]),
       dict(tipo="nova", u=CRATER[0], v=CRATER[1], radio=7, t0=tEnc - .1, t1=tEnc + 1.0, cada=2.0, color="#9be06a", intensidad=16)] + losaU3
c3.append(dict(tipo="huellas", ruta=[off(CRATER, -2, 6), off(CRATER, 0, 2), off(CRATER, 2.4, -2), off(CRATER, 0, -5)], t0=tDin - .2,
               dur=round(S1 - tDin - .5, 3), tam=1.1, paso=.9, lado=.4, color="#1d2a10", fresca=.5, dy=.08))
c3.append(polvo(tAr3, 1.0, area=[.36, .60, .60, .92], areaPol=POL3, n=50, trozos=0, tam=1.5, vel=1.0, sube=.4, color="#e6c98e", semilla=71))

cam3 = [dict(t=S0, u=.56, v=.50, dist=66, incl=58, giro=-22),
        dict(t=tSi3 + .8, u=.48, v=.74, dist=46, incl=52, giro=-32),
        dict(t=tEs3 + .5, u=ARENA[0], v=ARENA[1] + .02, dist=36, incl=48, giro=-44),               # bajo, entre las marcas ocre
        dict(t=tNiv3 + .6, u=ARENA[0] - .01, v=ARENA[1] + .03, dist=32, incl=47, giro=-58),
        dict(t=tDel + .2, u=ARENA[0], v=ARENA[1], dist=26, incl=46, giro=-70),
        dict(t=tDsl + .6, u=ARENA[0], v=ARENA[1], dist=24, incl=47, giro=-82),                     # el sello 260
        dict(t=tHor + .4, u=ARENA[0] + .01, v=ARENA[1] + .01, dist=30, incl=48, giro=-60),
        dict(t=tEsc + .3, u=ARENA[0], v=ARENA[1] - .01, dist=26, incl=46, giro=-40),               # las pilas de botín
        dict(t=tVei + .4, u=ARENA[0], v=ARENA[1] - .02, dist=28, incl=47, giro=-24),
        dict(t=tVen3 + .5, u=.52, v=.66, dist=34, incl=50, giro=-10),
        dict(t=tNue + .4, u=.51, v=.65, dist=32, incl=50, giro=0),                                 # moneda sobre el Fuerte
        dict(t=tRu3 + .3, u=.50, v=.73, dist=46, incl=50, giro=12),                                # la ruta se traza
        dict(t=tEs2 + .4, u=.49, v=.74, dist=44, incl=48, giro=36),
        dict(t=tAr3 + .3, u=.49, v=.74, dist=42, incl=47, giro=62),                                # arena abierta
        dict(t=tCo3 + .5, u=.48, v=.73, dist=40, incl=46, giro=88),                                # colmenas protagonistas
        dict(t=tVu3 + .4, u=.49, v=.74, dist=44, incl=47, giro=130),
        dict(t=tDs3 + .4, u=.49, v=.75, dist=42, incl=48, giro=170),
        dict(t=tTen + .3, u=.49, v=.74, dist=40, incl=48, giro=205),
        dict(t=tBe + .4, u=BICHO[0], v=BICHO[1] + .01, dist=26, incl=46, giro=225),                # el bicho solo, en primer plano
        dict(t=tUna + .3, u=BICHO[0], v=BICHO[1], dist=22, incl=45, giro=240),
        dict(t=tPie + .3, u=BICHO[0], v=BICHO[1], dist=22, incl=46, giro=255),
        dict(t=tAgr + .4, u=BICHO[0] + .01, v=BICHO[1] - .02, dist=28, incl=50, giro=268),
        dict(t=tBol + .5, u=.50, v=.68, dist=34, incl=52, giro=280),
        dict(t=tNor + .6, u=FUERTE[0], v=FUERTE[1] + .03, dist=28, incl=52, giro=300, sobre=1.0),
        dict(t=tRp3 + .4, u=FUERTE[0] + .004, v=FUERTE[1] + .01, dist=20, incl=48, giro=312, sobre=1.2),
        dict(t=tMp3 + .3, u=.58, v=.56, dist=50, incl=57, giro=325),                               # sube a mirar el mapa
        dict(t=tSig + .6, u=.65, v=.52, dist=58, incl=60, giro=338),
        dict(t=tCra + .6, u=.68, v=.48, dist=52, incl=58, giro=344),                               # el cráter sube
        dict(t=S1, u=.60, v=.55, dist=68, incl=60, giro=352)]                                      # sale al papel: mapa original opaco
EST3 = ["«desuello de doscientos sesenta» → sello de oro con la cifra 260 estampado en la arena → principio 1",
        "«nueve de oro la hora» → una moneda del juego cae sobre el Fuerte con su cifra → principio 4",
        "«La ruta se dibuja sola» → la vuelta dorada se traza SOLA mientras huellas de escorpión la recorren → principio 2",
        "«entre colmena y colmena» → anillo rosa en cada colmena: la ruta pasa por la arena que queda entre ellas → principio 1",
        "«una sola vez» → el sello de «desollado» se estampa UNA vez; el segundo intento rebota en rojo y se apaga → principio 7",
        "«justo encima, en un cráter» → una flecha verde sale del Fuerte hacia Un'Goro (arriba a la derecha) y su losa sube con glow → principio 3"]
toma("sil_3", S0, S1, c3, cam3, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST3,
     anclas=dict(arena=[*ARENA, 2.0], colmena_o=[*HIV["O"], 2.0], colmena_n=[*HIV["N"], 2.0], colmena_s=[*HIV["S"], 2.0],
                 fuerte=[*FUERTE, 3.0], pila_escamas=[*PIL_E, 2.0], pila_cuero=[*PIL_C, 2.0], bicho=[*BICHO, 1.5], ungoro=[*CRATER, .5]))
HUECOS["sil_3"] = [[round(tDsl - .6, 2), round(tHor + .1, 2), "desollando escorpiones Pilapiedra (Silithus)"],
                   [round(tDs3 - .8, 2), round(tTen + 1.2, 2), "farmeo de escorpiones: desollar todo lo que se mueva (Silithus)"]]
# ===SIGUE===
