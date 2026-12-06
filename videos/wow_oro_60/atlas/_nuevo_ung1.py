# ======================================================================= ung_1 · CRÁTER DE UN'GORO: devilsaurios (desuello 270)
# Dirección por frase (★ = improvisado de la voz). Losa de Un'Goro con su mapa M, cámara que RODEA el volcán (no sube a vuelo de pájaro):
#  «al noreste de Silithus y al oeste de Tanaris» → la losa de Silithus asoma un momento y dos flechas fijan el cráter entre ambas
#  «selva hundida, volcán en medio» → árboles del bioma crecen fuera del volcán · ★ el volcán ARDE (luz naranja, nova, ceniza)
#  «fauna menos amable» → marcas de fauna brotan en el cráter · «devilsaurios… élites 54-56 que patrullan» → ★ 3 devilsaurios
#    (stand-in cría de dragón) recorren el círculo + letrero «ÉLITES 54 - 56» · «como si fuera suyo» → aro rojo de territorio
#  HUECO 1 (patrullando) · «Cuero de devilsaurio… treinta por hora… cinco de oro» → láminas de cuero + cifras
#  «ruta = círculo alrededor del volcán» → la ruta dorada se traza con el grunt (el jugador) siguiendo a los devilsaurios
#  «cuando uno cae, lo desuellas antes de que aparezca su primo» → un devilsaurio cae y suelta cuero · reaparece su primo
#  HUECO 2 (pelea y desuello) · «pegan como carretas / veinte por ciento extra» → ★ aro «+20 % DAÑO» rojo que late
#  «ángel de los espíritus» → luz azul que sube del suelo · «refugio del norte pegado a la pared de roca» → faroles, sello oro y
#    línea marrón de la pared · «un vuelo para salir» → flecha de vuelo y bolsa.
UN0, UN1 = 397.5, 470.0
UV = W
(UX0, UY0), (UX1, UY1) = RZM["zonas"]["ungoro"]["rect"]


def MU(fu, fv):
    x, y = UX0 + fu * (UX1 - UX0), UY0 + fv * (UY1 - UY0)
    return [round((x - SX0) / (SX1 - SX0), 4), round((y - SY0) / (SY1 - SY0), 4)]


tFa4, tCr4, tNE, tSi4, tOe, tTa = (UV("ung_1_0", "Farmeo"), UV("ung_1_0", "crater"), UV("ung_1_0", "noreste"), UV("ung_1_0", "Silithus"),
                                   UV("ung_1_0", "oeste"), UV("ung_1_0", "Tanaris"))
tSel, tVol, tFau = UV("ung_1_0", "selva"), UV("ung_1_0", "volcan"), UV("ung_1_0", "fauna")
tDev, tCin, tPat, tSuyo = UV("ung_1_1", "devilsaurios"), UV("ung_1_1", "cincuenta"), UV("ung_1_1", "patrullan"), UV("ung_1_1", "suyo")
tDs4, t270, tCue4, tTre4, tCin4 = (UV("ung_1_2", "desuello"), UV("ung_1_2", "doscientos"), UV("ung_1_2", "Cuero"),
                                   UV("ung_1_2", "treinta"), UV("ung_1_2", "cinco"))
tRu4, tCi4, tCam, tSig4, tCae, tDes4, tPri = (UV("ung_1_3", "ruta"), UV("ung_1_3", "circulo"), UV("ung_1_3", "caminan"),
                                              UV("ung_1_3", "sigues"), UV("ung_1_3", "cae"), UV("ung_1_3", "desuellas"),
                                              UV("ung_1_3", "primo"))
tNo4, tEli, tCar, tVei4, tAng = (UV("ung_1_4", "no"), UV("ung_1_4", "elites"), UV("ung_1_4", "carretas"), UV("ung_1_4", "veinte"),
                                 UV("ung_1_4", "angel"))
tRef, tNor4, tPar, tVue, tBol4 = (UV("ung_1_5", "refugio"), UV("ung_1_5", "norte"), UV("ung_1_5", "pared"), UV("ung_1_5", "vuelo"),
                                  UV("ung_1_5", "bolsas"))

# puntos (fracciones del mapa M de Un'Goro; volcán = centro del cráter, refugio = norte pegado a la pared)
VOLC0 = MU(.508, .484)
REFU0 = MU(.514, .185)
losaU, POLU = ZONA(SR, "ungoro", [(tFa4 - .5, None)], puntos=[VOLC0, REFU0])
VOLC, REFU = adentro(POLU, VOLC0), adentro(POLU, REFU0)
CIRC = [adentro(POLU, off(VOLC, 10.5 * math.cos(a), 10.5 * math.sin(a))) for a in [i * 2 * math.pi / 10 for i in range(10)]]
CIRC_C = CIRC + [CIRC[0]]
losaU[0].update(brillo="#8be05a", brilloAncho=2.6)
# losa de Silithus: asoma en «noreste de Silithus» y se baja en «Tanaris»
losaS4, POLS4 = ZONA(SR, "silithus", [(tNE - .2, tOe - .1)])
TAN = [.93, .60]
SILI = [.53, .72]
VERDE = "#9be06a"
OCRE4 = "#d98a3a"
FAU = [adentro(POLU, off(VOLC, 16 * math.cos(a), 14 * math.sin(a))) for a in [.5, 1.6, 2.7, 3.7, 4.8, 5.6]]

c4 = [PAPEL(SR)] + losaS4 + losaU
# «noreste de Silithus, oeste de Tanaris»: flechas Silithus → cráter → Tanaris
c4 += [flecha(SILI, off(VOLC, -9, 4), tNE - .1, "#ffd27a", dur=1.3, ancho=1.1, arco=4.0, curva=.1, op=[[tOe + .4, 1], [tOe + 1.0, 0]]),
       flecha(off(VOLC, 9, 4), TAN, tOe - .05, "#ffd27a", dur=1.3, ancho=1.1, arco=4.0, curva=-.1, op=[[tTa + .8, 1], [tTa + 1.5, 0]]),
       dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=11, t0=tCr4 - .1, t1=tCr4 + 1.0, cada=2.0, color=VERDE, intensidad=16)]
# «selva hundida»: árboles del bioma fuera del volcán y del refugio
c4.append(dict(tipo="arboles", poligono=POLU, huecos=[[[round(VOLC[0] + 5 * math.cos(a) / 100, 4), round(VOLC[1] + 5 * math.sin(a) / D_S, 4)]
                                                        for a in [i * math.pi / 6 for i in range(12)]],
                                                       [[round(REFU[0] + 3 * math.cos(a) / 100, 4), round(REFU[1] + 3 * math.sin(a) / D_S, 4)]
                                                        for a in [i * math.pi / 6 for i in range(12)]]],
               n=90, tam=.6, semilla=23, color="#4f8a3a", crecer=[tSel - .1, tSel + 1.6], op=[[tSel - .2, 0], [tSel, 1], [tDev + .3, 1], [tDev + 1.2, 0]]))
# ★ «volcán en medio»: el volcán arde
c4 += [dict(tipo="luz", color="#ff7a2a", xyz=xyz(VOLC, 3.6), dist=12, decae=1.4,
            intensidad=[[tVol - .2, 0], [tVol + .5, 26], [tPat, 26], [tPat + .8, 10], [UN1 - 4, 10], [UN1 - 1, 0]]),
       dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=3.6, t0=tVol - .05, t1=tVol + 1.4, cada=1.0, color="#ff6a2a", intensidad=26,
            estrella="«un volcán en medio» → el volcán ARDE: luz naranja, onda y ceniza que sube del centro del cráter"),
       polvo(tVol, 1.4, u=VOLC[0], v=VOLC[1], radio=.012, n=40, trozos=10, tam=1.2, vel=1.0, sube=1.5, color="#3a2a22", semilla=33)]
# «fauna menos amable»: marcas ocre en el cráter
for i, p in enumerate(FAU):
    t = tFau + .05 + i * .13
    c4 += [dict(tipo="sello", u=p[0], v=p[1], radio=.9, color=OCRE4, t0=t, dur=.5, gira=3, semilla=300 + i,
                op=[[t - .05, 0], [t, 1], [tDev + .4, 1], [tDev + 1.0, 0]]),
           polvo(t, .4, u=p[0], v=p[1], radio=.008, n=8, trozos=0, tam=.6, vel=.5, sube=.4, color="#c9b27a", semilla=330 + i)]
# ★ «devilsaurios… patrullan»: 3 devilsaurios (stand-in: cría de dragón negra) recorren el círculo + letrero
DEVS = []
for k in range(3):
    ruta = [[tDev + .3, *CIRC_C[(k * 3) % 10]]]
    for j in range(1, 8):
        ruta.append([tDev + .3 + j * ((tCi4 + 5.5 - (tDev + .3)) / 7), *CIRC_C[(k * 3 + j) % 10]])
    DEVS.append(dict(tipo="modelo", gltf=CRIA, u=ruta[0][1], v=ruta[0][2], alto=2.4, anim="Fly", t0=tDev + .3 + k * .25, t1=ruta[-1][0],
                     dy=3.2 + k * .5, entra="escala", camina=ruta, mancha=False,
                     **({"estrella": "«devilsaurios… patrullan» → 3 élites (stand-in cría de dragón negra) recorren el círculo del volcán"} if k == 0 else {})))
c4 += DEVS
c4.append(LET(tCin - .1, tSuyo + .3, VOLC, "ELITES 54 - 56", sub="devilsaurios", dy=7.6, px=30))
c4.append(dict(tipo="sello", u=VOLC[0], v=VOLC[1], radio=10.5, color=ROJO, t0=tSuyo - .15, dur=.7, gira=2, semilla=71,
               op=[[tSuyo - .2, 0], [tSuyo - .15, 1], [tDs4, 1], [tDs4 + .7, 0]]))
# «Cuero de devilsaurio… treinta por hora… cinco de oro»
PIL4 = off(VOLC, 0, 14)
c4 += [dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=10.5, t0=tDs4, t1=tDs4 + 1.0, cada=2.0, color=ORO, intensidad=14),
       LET(t270 - .1, tCue4 + .5, off(VOLC, 0, -2), "DESUELLO 270+", dy=7.0, px=32)]
for j in range(4):
    c4 += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=PIL4[0], v=PIL4[1], ancho=1.8, giro=j * 7 - 10,
                t0=tCue4 - .15 + j * .22, dur=.5, alto=1.1 + j * .55, dy=.2, borde="#c9a24a", op=[[tCin4 + .9, 1], [tCin4 + 1.6, 0]]),
           polvo(tCue4 - .15 + j * .22, .3, u=PIL4[0], v=PIL4[1], radio=.008, n=8, trozos=0, tam=.5, vel=.5, sube=.4, semilla=360 + j)]
c4 += [LET(tTre4 - .05, tCin4 + 1.3, PIL4, "x 30 / h", sub="Cuero de devilsaurio", dy=5.0),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=off(PIL4, 6, 0)[0], v=off(PIL4, 6, 0)[1], ancho=2.0, giro=0,
            t0=tCin4 - .3, dur=.6, alto=2.2, dy=.25, borde="#c9a24a", op=[[tRu4 - .1, 1], [tRu4 + .6, 0]]),
       LET(tCin4 - .1, tRu4 + .3, off(PIL4, 6, 0), "~5 de oro / h", sub="estimación, juego original", dy=5.6, px=28)]
# «la ruta es un círculo grande alrededor del volcán»: la ruta dorada se traza SOLA y el grunt (tú) la recorre tras los devilsaurios
RT0, RT1 = tRu4 + .1, tDes4 + 1.0
ruta_j = [[RT0 + i * (RT1 - RT0) / 10, *CIRC_C[i]] for i in range(11)]
c4 += [dict(tipo="ruta", ruta=CIRC_C, t0=RT0, dur=RT1 - RT0, color=ORO, borde="#3a2508", ancho=.36, guion=1.0, hueco=.55, dy=.12,
            op=[[tRu4 - .1, 1], [tPri + 1.2, 1], [tNo4 + .3, 0]]),
       dict(tipo="huellas", ruta=CIRC_C, t0=tCam - .1, dur=round(tDes4 - tCam + 1.2, 3), tam=.7, paso=.7, lado=.2, color="#3a2412",
            fresca=.5, dy=.08, op=[[tPri + 1.0, 1], [tNo4 + .3, 0]]),
       dict(tipo="modelo", gltf=GRUNT, u=ruta_j[0][1], v=ruta_j[0][2], alto=1.5, anim="Run", t0=tSig4 - .3, t1=ruta_j[-1][0],
            entra="escala", camina=[[max(tSig4 - .3, a), u, v] if i else [tSig4 - .3, u, v] for i, (a, u, v) in enumerate(ruta_j)],
            estrella="«tú los sigues» → el jugador (modelo del juego) recorre el círculo detrás de los devilsaurios")]
# «cuando uno cae, lo desuellas antes de que aparezca su primo»: el 2.º devilsaurio cae (ceniza roja), suelta cuero; reaparece
CAIDA = CIRC[3]
c4 += [dict(tipo="nova", u=CAIDA[0], v=CAIDA[1], radio=2.6, t0=tCae - .05, t1=tCae + .8, cada=2.0, color=ROJO, intensidad=22),
       polvo(tCae, .8, u=CAIDA[0], v=CAIDA[1], radio=.01, n=30, trozos=8, tam=1.0, vel=1.0, sube=.8, color="#7a1a10", semilla=47),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=CAIDA[0], v=CAIDA[1], ancho=1.6, giro=-8, t0=tDes4 - .1, dur=.5,
            alto=2.6, dy=.2, borde="#c9a24a", op=[[tPri - .1, 1], [tPri + .5, 0]]),
       dict(tipo="sello", u=CAIDA[0], v=CAIDA[1], radio=1.6, color=ORO, t0=tDes4, dur=.5, gira=-4, semilla=88,
            op=[[tDes4 - .05, 0], [tDes4, 1], [tPri + .3, 1], [tPri + 1.0, 0]]),
       dict(tipo="modelo", gltf=CRIA, u=CAIDA[0], v=CAIDA[1], alto=2.4, anim="Fly", t0=tPri, t1=tNo4 + .3, dy=3.2, entra="escala",
            mancha=False, op=[[tPri + .9, 1], [tNo4 + .3, 0]])]
# ★ «pegan como carretas / veinte por ciento extra»: aro rojo que late con «+20 % DAÑO»
c4 += [dict(tipo="sello", u=VOLC[0], v=VOLC[1], radio=10.5, color=ROJO, t0=tEli - .1, dur=.6, gira=-3, semilla=91,
            estrella="«veinte por ciento extra de daño» → el aro de los élites late en rojo con «+20 % DAÑO» sobre el cráter",
            op=[[tEli - .15, 0], [tEli - .1, 1], [tAng + .2, 1], [tAng + .8, 0]]),
       dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=10.5, t0=tCar, t1=tAng + .2, cada=.8, color=ROJO, intensidad=24),
       LET(tVei4 - .1, tAng + .3, VOLC, "+20 % DAÑO", sub="mundo exterior, ajuste 1-dic", dy=7.4, px=34),
       # «ángel de los espíritus»: luz azul que sube del suelo
       dict(tipo="luz", color="#7fc8ff", xyz=xyz(off(VOLC, 7, 6), 2.8), dist=10, decae=1.4,
            intensidad=[[tAng - .2, 0], [tAng + .3, 22], [tRef - .2, 22], [tRef + .3, 0]]),
       dict(tipo="nova", u=off(VOLC, 7, 6)[0], v=off(VOLC, 7, 6)[1], radio=3.0, t0=tAng, t1=tAng + 1.1, cada=2.0, color="#7fc8ff", intensidad=20)]
# «refugio del norte, pegado a la pared de roca»: faroles + sello oro + línea de pared ★ + flecha de vuelo + bolsa
PARED = [off(REFU, -7, -1.6), off(REFU, -3, -2.2), off(REFU, 0, -2.4), off(REFU, 3, -2.2), off(REFU, 7, -1.6)]
c4 += [dict(tipo="sello", u=REFU[0], v=REFU[1], radio=1.9, color=ORO, t0=tRef - .05, dur=.6, gira=-4, semilla=12,
            op=[[tRef - .1, 0], [tRef - .05, 1], [UN1 - 2, 1], [UN1 - .6, 0]]),
       dict(tipo="nova", u=REFU[0], v=REFU[1], radio=3.0, t0=tRef, t1=tRef + 1.1, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="luces", ruta=[off(REFU, 2.8 * math.cos(a), 2.2 * math.sin(a)) for a in [i * math.pi / 6 for i in range(13)]], paso=1.2,
            t0=tNor4 - .1, dur=1.3, tam=.9, op=[[tNor4 - .2, 1], [UN1, 1]]),
       dict(tipo="ruta", ruta=PARED, t0=tPar - .1, dur=1.0, color="#8a5a2a", borde="#2a1608", ancho=.5, guion=3.0, hueco=0, dy=.1,
            estrella="«pegado a la pared de roca» → una línea marrón dibuja la pared de roca justo detrás del refugio",
            op=[[tPar - .15, 0], [tPar, 1], [UN1 - 2, 1], [UN1 - .6, 0]]),
       flecha(REFU, off(REFU, 9, -5), tVue - .1, "#bfe4ff", dur=1.3, ancho=1.1, arco=4.0, curva=.1, op=[[UN1 - 1.6, 1], [UN1 - .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=off(REFU, -5, 2)[0], v=off(REFU, -5, 2)[1], ancho=2.2, giro=0,
            t0=tBol4 - .2, dur=.6, alto=3.6, dy=.25, borde="#c9a24a", op=[[UN1 - 1.6, 1], [UN1 - .6, 0]])]
c4.append(polvo(tSel, 1.0, poligono=POLU, n=40, trozos=0, tam=1.5, vel=1.0, sube=.4, color="#c9d6a0", semilla=81))

cam4 = [dict(t=UN0, u=.70, v=.50, dist=66, incl=58, giro=18),
        dict(t=tFa4 + .6, u=.68, v=.46, dist=50, incl=54, giro=26),
        dict(t=tNE + .4, u=.62, v=.52, dist=56, incl=56, giro=34),                             # entre Silithus y el cráter
        dict(t=tTa + .4, u=.72, v=.52, dist=56, incl=56, giro=44),
        dict(t=tSel + .5, u=VOLC[0], v=VOLC[1] + .02, dist=36, incl=50, giro=70),
        dict(t=tVol + .5, u=VOLC[0], v=VOLC[1] + .01, dist=26, incl=48, giro=96),                # el volcán arde
        dict(t=tFau + .5, u=VOLC[0] - .01, v=VOLC[1] + .03, dist=34, incl=50, giro=130),
        dict(t=tDev + .5, u=VOLC[0], v=VOLC[1] + .03, dist=34, incl=50, giro=165),
        dict(t=tPat + .4, u=VOLC[0] + .01, v=VOLC[1] + .02, dist=30, incl=48, giro=200),         # patrullando
        dict(t=tSuyo + .4, u=VOLC[0], v=VOLC[1], dist=36, incl=52, giro=235),
        dict(t=tDs4 + .6, u=VOLC[0], v=VOLC[1] + .02, dist=32, incl=50, giro=255),
        dict(t=tCue4 + .5, u=PIL4[0], v=PIL4[1], dist=26, incl=48, giro=275),                  # las pilas de cuero
        dict(t=tCin4 + .5, u=PIL4[0] + .02, v=PIL4[1] - .02, dist=30, incl=50, giro=292),
        dict(t=tRu4 + .5, u=VOLC[0], v=VOLC[1], dist=36, incl=52, giro=310),                   # la ruta se traza
        dict(t=tCam + .5, u=VOLC[0], v=VOLC[1], dist=34, incl=50, giro=345),
        dict(t=tCae + .3, u=CAIDA[0], v=CAIDA[1], dist=22, incl=46, giro=380),                  # cae un devilsaurio
        dict(t=tDes4 + .3, u=CAIDA[0], v=CAIDA[1], dist=20, incl=46, giro=400),
        dict(t=tPri + .4, u=CAIDA[0] - .01, v=CAIDA[1], dist=26, incl=48, giro=420),
        dict(t=tNo4 + .5, u=VOLC[0], v=VOLC[1], dist=36, incl=50, giro=445),
        dict(t=tCar + .3, u=VOLC[0], v=VOLC[1] + .01, dist=30, incl=48, giro=470),
        dict(t=tAng + .5, u=VOLC[0] + .02, v=VOLC[1] + .03, dist=28, incl=48, giro=490),
        dict(t=tRef + .6, u=REFU[0], v=REFU[1] + .03, dist=24, incl=48, giro=515),               # al refugio del norte
        dict(t=tPar + .4, u=REFU[0], v=REFU[1] + .01, dist=20, incl=46, giro=530),
        dict(t=tBol4 + .4, u=REFU[0], v=REFU[1] + .03, dist=28, incl=52, giro=545),
        dict(t=UN1 - 2.4, u=.66, v=.46, dist=56, incl=58, giro=556),
        dict(t=UN1, u=.62, v=.52, dist=68, incl=60, giro=562)]                                 # sale al papel: mapa original opaco
EST4 = ["«un volcán en medio» → el volcán ARDE: luz naranja, onda y ceniza que sube del centro del cráter → principio 1",
        "«devilsaurios… patrullan» → 3 élites (stand-in cría de dragón negra) recorren el círculo del volcán → principio 2",
        "«tú los sigues» → el jugador (modelo del juego) recorre el círculo detrás de los devilsaurios → principio 2",
        "«veinte por ciento extra de daño» → el aro de los élites late en rojo con «+20 % DAÑO» sobre el cráter → principio 7",
        "«pegado a la pared de roca» → una línea marrón dibuja la pared de roca justo detrás del refugio → principio 3"]
toma("ung_1", UN0, UN1, c4, cam4, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST4,
     anclas=dict(volcan=[*VOLC, 2.0], refugio=[*REFU, 2.0], cuero=[*PIL4, 2.0], crater=[*VOLC, 6.0], silithus=[*SILI, 1.0],
                 tanaris=[*TAN, 1.0], devilsaurio=[*CAIDA, 1.5]))
HUECOS["ung_1"] = [[round(tPat - .4, 2), round(tSuyo + .5, 2), "devilsaurios élite patrullando el cráter de Un'Goro"],
                   [round(tCae + .1, 2), round(tPri + .5, 2), "pelea y desuello de un devilsaurio (Un'Goro)"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
