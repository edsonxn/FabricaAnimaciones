# ======================================================================= cuna_1 · CUNA DEL INVIERNO: sables de escarcha y osos Dientepiedra (nivel 56-60, desuello 280+)
# Papel cuna_norte (la esquina noreste de Kalimdor, mapa M del continente) + losa de Cuna del Invierno. Dirección por frase (★ = improvisado de la voz):
#  «Volvemos a Kalimdor, arriba del todo… norte nevado… esquina noreste, justo encima de Frondavil» → la cámara DESCIENDE desde muy alto
#    sobre el borde norte del continente, con NIEVE cayendo en todo el papel; la losa de Cuna del Invierno sube con glow azul hielo;
#    letreros KALIMDOR / NORESTE y, arriba, FRONDAVIL con flecha hacia la losa («encima de»)
#  «Vista Eterna, pueblo goblin en medio de la nieve» → vuelo (flecha) hasta Vista Eterna, sello + faroles + nova
#  ★ «caminando por el túnel de los furbolgs desde Frondavil» → boca de cueva con gorros de nieve en el túnel de Frondavil y una fila de
#    zarpas de furbolg que baja por el valle hasta Vista Eterna (el túnel se enciende en azul)
#  HUECO 1 (Vista Eterna volando) · «Farmeo 7: sables de escarcha y osos Dientepiedra, 56-60» → sables y osos del juego salen del mapa; sellos 56-60
#  «desuello 280+» → tijera/cuero: lámina de cuero que se desuella · «Cuero de sable, ~21/h, ~30 cuero basto, ~9 de oro» → láminas + cifras
#  «osos… cuero de oso de guerra… ~7 de oro/h, sin medir en Forever» → mismas láminas con cifras más bajas; sello «SIN MEDIR»
#  ★ «vuelta larga por los valles nevados… desollando… vuelves al pueblo cada vez que se llenan las bolsas» → ruta que rodea Vista Eterna
#    mientras la cámara ORBITA una vuelta entera; en cada parada se desuella una pieza de cuero y la bolsa del pueblo va llenándose
CU0, CU1 = 735.0, 804.5
(CX0, CY0), (CX1, CY1) = RZM["zonas"]["cuna_invierno"]["rect"]
(PX0, PY0), (PX1, PY1) = RECTS["cuna_norte"]["rect"]


def MC(fu, fv):
    """fracción (x/100, y/100) del mapa M de Cuna del Invierno → u,v del papel cuna_norte."""
    x, y = CX0 + fu * (CX1 - CX0), CY0 + fv * (CY1 - CY0)
    return [round((x - PX0) / (PX1 - PX0), 4), round((y - PY0) / (PY1 - PY0), 4)]


c_vol, c_kal, c_arr, c_cuna, c_inv, c_nor, c_nev, c_con, c_esq, c_noreste, c_enc, c_fron = (
    W("cuna_1_0", "Volvemos"), W("cuna_1_0", "Kalimdor"), W("cuna_1_0", "arriba"), W("cuna_1_0", "Cuna"), W("cuna_1_0", "Invierno"),
    W("cuna_1_0", "norte"), W("cuna_1_0", "nevado"), W("cuna_1_0", "continente"), W("cuna_1_0", "esquina"), W("cuna_1_0", "noreste"),
    W("cuna_1_0", "encima"), W("cuna_1_0", "Frondavil"))
c_lle, c_vola, c_vista, c_pueb, c_gob, c_nie, c_cam, c_tun, c_fur, c_desde, c_caminar, c_miren, c_raro = (
    W("cuna_1_1", "llega"), W("cuna_1_1", "volando"), W("cuna_1_1", "Vista"), W("cuna_1_1", "pueblo"), W("cuna_1_1", "goblin"),
    W("cuna_1_1", "nieve"), W("cuna_1_1", "caminando"), W("cuna_1_1", "tunel"), W("cuna_1_1", "furbolgs"), W("cuna_1_1", "desde"),
    W("cuna_1_1", "caminar"), W("cuna_1_1", "miren"), W("cuna_1_1", "raro"))
c_farm, c_siete, c_sabl, c_esc, c_osos, c_dien, c_niv, c_56, c_60, c_desu, c_200, c_80 = (
    W("cuna_1_2", "Farmeo"), W("cuna_1_2", "siete"), W("cuna_1_2", "sables"), W("cuna_1_2", "escarcha"), W("cuna_1_2", "osos"),
    W("cuna_1_2", "Dientepiedra"), W("cuna_1_2", "nivel"), W("cuna_1_2", "cincuenta"), W("cuna_1_2", "sesenta"), W("cuna_1_2", "desuello"),
    W("cuna_1_2", "doscientos"), W("cuna_1_2", "ochenta"))
d_sab, d_cue, d_21, d_hor, d_ori, d_30, d_cb, d_bas, d_ven, d_9, d_oro = (
    W("cuna_1_3", "sables"), W("cuna_1_3", "Cuero"), W("cuna_1_3", "veintiuno"), W("cuna_1_3", "hora"), W("cuna_1_3", "original"),
    W("cuna_1_3", "treintena"), W("cuna_1_3", "Cuero", 1), W("cuna_1_3", "basto"), W("cuna_1_3", "Vendido"), W("cuna_1_3", "nueve"),
    W("cuna_1_3", "oro"))
e_osos, e_cue, e_gue, e_bas, e_alg, e_7, e_oro, e_hor, e_med, e_for = (
    W("cuna_1_4", "osos"), W("cuna_1_4", "Cuero"), W("cuna_1_4", "guerra"), W("cuna_1_4", "basto"), W("cuna_1_4", "Algo"),
    W("cuna_1_4", "siete"), W("cuna_1_4", "oro"), W("cuna_1_4", "hora"), W("cuna_1_4", "medir"), W("cuna_1_4", "Forever"))
g_ruta, g_vuelta, g_larga, g_valles, g_nev, g_alr, g_vista, g_desol, g_vuelves, g_pueblo, g_bolsas, g_llen = (
    W("cuna_1_5", "ruta"), W("cuna_1_5", "vuelta"), W("cuna_1_5", "larga"), W("cuna_1_5", "valles"), W("cuna_1_5", "nevados"),
    W("cuna_1_5", "alrededor"), W("cuna_1_5", "Vista"), W("cuna_1_5", "desollando"), W("cuna_1_5", "vuelves"), W("cuna_1_5", "pueblo"),
    W("cuna_1_5", "bolsas"), W("cuna_1_5", "llenan"))

VE0, EF0, TU0_, SAB0, OSO0 = MC(.612, .382), MC(.512, .271), MC(.685, .061), MC(.40, .36), MC(.66, .60)
losaC, POLC = ZONA("cuna_norte", "cuna_invierno", [(c_cuna - .4, None)], puntos=[VE0, EF0, TU0_, SAB0, OSO0])
VE, EF, TUN, SAB, OSO = (adentro(POLC, p) for p in (VE0, EF0, TU0_, SAB0, OSO0))
losaC[0].update(brillo="#9fd8ff", brilloAncho=2.4)
HIELO, AZUL_C, CUERO = "#bfe6ff", "#6ab8ff", "#c98a4a"
FRON = [TUN[0] + .02, 0.03]                                  # Frondavil queda fuera (al norte) de la losa: solo letrero
TURUTA = [TUN, adentro(POLC, off(TUN, -3.2, 5.5)), adentro(POLC, off(VE, 3.0, -9.0)), adentro(POLC, off(VE, 1.2, -3.0)), VE]
AREA = [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]]

cc = [PAPEL("cuna_norte")] + losaC
# NIEVE: copos sobre todo el papel desde el primer segundo (nieve en el norte) y más densa sobre la losa
cc += [dict(tipo="nieve", poligono=AREA, n=380, tam=.7, alto=12, vel=2.2, deriva=.6, color="#ffffff", t0=CU0, t1=CU1 - .8, opMax=.8, semilla=33),
       dict(tipo="nieve", poligono=POLC, n=420, tam=.55, alto=9, vel=2.0, deriva=.5, color="#ffffff", t0=c_cuna - .2, t1=CU1 - .8, opMax=.9, semilla=34)]
# «Volvemos a Kalimdor, arriba del todo»: letrero del continente + nova azul en el borde norte
cc += [LET(c_vol + .1, c_arr + 1.2, [.5, .62], "KALIMDOR", sub="arriba del todo", dy=6.0, px=34),
       dict(tipo="nova", u=.5, v=.14, radio=14, t0=c_arr, t1=c_arr + 1.6, cada=2.0, color=HIELO, intensidad=12),
       dict(tipo="luz", color="#aad8ff", xyz=xyz([.5, .35], 6.0), dist=40, decae=1.1,
            intensidad=[[CU0, 0], [c_kal + .2, 14], [c_noreste + 1.5, 14], [c_enc + .5, 6]])]
# «Cuna del Invierno, el norte nevado»: sello helado en el centro de la losa + letrero
CEN = MC(.50, .50)
cc += [dict(tipo="sello", u=CEN[0], v=CEN[1], radio=12, color=HIELO, t0=c_cuna - .1, dur=.8, gira=2, semilla=81,
            op=[[c_cuna - .15, 0], [c_cuna - .1, 1], [c_nor + .6, 1], [c_nor + 1.3, 0]]),
       dict(tipo="nova", u=CEN[0], v=CEN[1], radio=16, t0=c_cuna, t1=c_inv + 1.2, cada=2.0, color=AZUL_C, intensidad=16),
       LET(c_cuna - .1, c_nev + 1.2, CEN, "CUNA DEL INVIERNO", sub="Winterspring", dy=8.0, px=34)]
# «esquina noreste del continente»: flecha del continente a la esquina + letrero
NE = [.90, .06]
cc += [flecha([.52, .55], NE, c_esq - .1, "#bfe4ff", dur=1.4, ancho=1.0, arco=4.0, curva=.1, op=[[c_noreste + .8, 1], [c_noreste + 1.6, 0]]),
       LET(c_esq + .1, c_enc - .2, NE, "ESQUINA NORESTE", dy=4.4, px=26)]
# «justo encima de Frondavil»: letrero al norte de la losa + flecha hacia el túnel
cc += [LET(c_enc - .1, c_vista - .4 + 1.5, FRON, "FRONDAVIL", sub="justo debajo", dy=3.6, px=28),
       flecha(FRON, TUN, c_enc + .1, "#ffd27a", dur=1.1, ancho=1.0, arco=2.0, curva=.1, op=[[c_fron + 1.0, 1], [c_fron + 1.6, 0]]),
       dict(tipo="nova", u=FRON[0], v=FRON[1] + .01, radio=4.0, t0=c_fron - .1, t1=c_fron + 1.2, cada=2.0, color=HIELO, intensidad=18)]
# «Se llega volando a Vista Eterna, pueblo goblin»: flecha de vuelo del borde a Vista Eterna + sello + faroles + nova
cc += [flecha([.30, .10], VE, c_lle - .1, "#fff0b0", dur=1.6, ancho=1.2, arco=6.0, curva=-.12, op=[[c_vista + 1.0, 1], [c_vista + 1.8, 0]]),
       dict(tipo="sello", u=VE[0], v=VE[1], radio=2.6, color=ORO, t0=c_vista - .1, dur=.6, gira=3, semilla=91,
            op=[[c_vista - .15, 0], [c_vista - .1, 1], [CU1 - 8, 1], [CU1 - 6, 0]]),
       dict(tipo="nova", u=VE[0], v=VE[1], radio=4.6, t0=c_vista, t1=c_pueb + .8, cada=2.0, color=ORO, intensidad=20),
       dict(tipo="modelo", gltf=CANDELABRO, u=off(VE, -2.0, 1.4)[0], v=off(VE, -2.0, 1.4)[1], alto=1.8, t0=c_pueb, t1=CU1 - 4, dy=0,
            entra="escala", mancha=False),
       dict(tipo="modelo", gltf=CANDELABRO, u=off(VE, 2.0, 1.4)[0], v=off(VE, 2.0, 1.4)[1], alto=1.8, t0=c_gob, t1=CU1 - 4, dy=0,
            entra="escala", mancha=False),
       LET(c_vista - .1, c_nie + 1.4, VE, "VISTA ETERNA", sub="pueblo goblin", dy=5.6, px=30),
       polvo(c_gob, 1.2, u=VE[0], v=VE[1], radio=.01, n=24, trozos=0, tam=.9, vel=.6, sube=.6, color="#ffffff", semilla=261)]
# ★ «caminando por el túnel de los furbolgs desde Frondavil»: boca de cueva con nieve + zarpas de furbolg hasta el pueblo
cc += [dict(tipo="cueva", t0=c_tun - .4, color="#8fd0ff", op=[[c_miren + .6, 1], [c_raro + .8, 0]],
            boca=dict(u=TUN[0], v=TUN[1], dt=0, dur=.7, ancho=1.3, giro=170, roca="#5f6b7c", semilla=7), estrella=True),
       dict(tipo="zarpas", ruta=TURUTA, t0=c_fur - .1, dur=3.6, tam=.9, paso=1.0, color="#1a1a22", op=[[c_fur - .15, 1], [c_raro + 3.0, 1], [c_raro + 3.8, 0]]),
       LET(c_tun - .2, c_desde + 1.0, TUN, "TÚNEL DE LOS FURBOLGS", dy=5.2, px=26),
       LET(c_caminar - .1, c_raro + 1.0, off(TURUTA[2], 0, 0), "¿CAMINAR? SÍ, GRACIAS", dy=4.0, px=24),
       dict(tipo="nova", u=TUN[0], v=TUN[1], radio=3.2, t0=c_fur, t1=c_fur + 1.0, cada=2.0, color="#8fd0ff", intensidad=22)]
# «Farmeo número siete: sables de escarcha y osos Dientepiedra, nivel 56 a 60»
cc += [LET(c_farm - .1, c_sabl - .1, CEN, "FARMEO 7", sub="Cuna del Invierno", dy=8.0, px=34),
       dict(tipo="nova", u=SAB[0], v=SAB[1], radio=5.0, t0=c_sabl - .1, t1=c_sabl + 1.4, cada=2.0, color=AZUL_C, intensidad=20),
       LET(c_sabl - .1, c_osos - .2, SAB, "SABLES DE ESCARCHA", dy=5.0, px=26),
       dict(tipo="nova", u=OSO[0], v=OSO[1], radio=5.0, t0=c_osos - .1, t1=c_osos + 1.4, cada=2.0, color=ROJO, intensidad=18),
       LET(c_osos - .1, c_niv + .6, OSO, "OSOS DIENTEPIEDRA", dy=5.0, px=26),
       dict(tipo="sello", u=SAB[0], v=SAB[1], radio=2.6, color=AZUL_C, t0=c_niv - .1, dur=.6, gira=3, semilla=101,
            op=[[c_niv - .15, 0], [c_niv - .1, 1], [c_desu - .2, 1], [c_desu + .4, 0]]),
       dict(tipo="sello", u=OSO[0], v=OSO[1], radio=2.6, color=ROJO, t0=c_niv - .1, dur=.6, gira=-3, semilla=102,
            op=[[c_niv - .15, 0], [c_niv - .1, 1], [c_desu - .2, 1], [c_desu + .4, 0]]),
       LET(c_niv, c_desu - .2, off(SAB, 0, 4.5), "NIVEL 56 - 60", dy=6.0, px=30),
       dict(tipo="nova", u=OSO[0], v=OSO[1], radio=3.0, t0=c_60 - .3, t1=c_60 + .7, cada=2.0, color=ORO, intensidad=22)]
# los animales del juego (stand-in: sable de escarcha ×2, Ice Claw Bear ×2): salen del mapa
PSAB = [SAB, off(SAB, 3.0, 2.2), off(SAB, -2.6, 2.6)]
POSO = [OSO, off(OSO, -3.2, 2.0)]
for k, p in enumerate(PSAB):
    t = c_sabl + .1 + k * .2
    cc.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/{'sable' if k % 2 == 0 else 'sable2'}.png", u=p[0], v=p[1], alto=3.4, t0=t, t1=CU1 - 10,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [CU1 - 12, 1], [CU1 - 10, 0]], dy=.03, semilla=800 + k))
for k, p in enumerate(POSO):
    t = c_osos + .1 + k * .2
    cc.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/oso.png", u=p[0], v=p[1], alto=3.6, t0=t, t1=CU1 - 10,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [CU1 - 12, 1], [CU1 - 10, 0]], dy=.03, semilla=820 + k))
# «desuello de doscientos ochenta en adelante»: lámina de cuero que se desuella (crece) + cifra
DES = off(SAB, 0, -4.2)
cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=DES[0], v=DES[1], ancho=2.0, giro=-6, t0=c_desu - .1, dur=.5,
            alto=3.4, dy=.2, borde="#c9a24a", op=[[c_desu - .15, 0], [c_desu, 1], [d_sab - .2, 1], [d_sab + .4, 0]]),
       LET(c_200 - .1, d_sab - .2, DES, "DESUELLO 280+", dy=6.4, px=30),
       dict(tipo="nova", u=DES[0], v=DES[1], radio=3.0, t0=c_200, t1=c_80 + .8, cada=2.0, color=CUERO, intensidad=20)]
# «Cuero de sable de escarcha ~21/h + una treintena de cuero basto, vendido ~9 de oro»
L_SAB, L_BAS = off(SAB, -3.4, 6.4), off(SAB, 3.4, 6.4)
for j in range(4):
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_05"), u=L_SAB[0], v=L_SAB[1], ancho=1.7, giro=j * 6 - 9,
                t0=d_cue - .1 + j * .2, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#8ac0ff", op=[[d_ven - .2, 1], [d_ven + .5, 0]]),
           polvo(d_cue - .1 + j * .2, .3, u=L_SAB[0], v=L_SAB[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#cfe8ff", semilla=270 + j)]
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_03"), u=L_BAS[0], v=L_BAS[1], ancho=1.7, giro=j * 6 - 9,
                t0=d_cb - .1 + j * .12, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#c9a24a", op=[[d_ven - .2, 1], [d_ven + .5, 0]]),
           polvo(d_cb - .1 + j * .12, .3, u=L_BAS[0], v=L_BAS[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#e0c8a0", semilla=280 + j)]
GAN = off(SAB, 0, 11)
cc += [LET(d_cue - .1, d_21 + 1.2, L_SAB, "CUERO DE SABLE", sub="de escarcha", dy=5.6, px=26),
       LET(d_21 - .05, d_ori + 1.0, L_SAB, "~21 / h", sub="juego original", dy=6.8, px=30),
       LET(d_30 - .1, d_ven - .1, L_BAS, "~30 CUERO BASTO", dy=5.6, px=26),
       flecha(L_BAS, GAN, d_ven - .1, "#ffd27a", dur=1.2, ancho=1.0, arco=3.0, curva=.1, op=[[d_9 + 1.0, 1], [d_9 + 1.6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=GAN[0], v=GAN[1], ancho=2.0, giro=0, t0=d_9 - .1, dur=.6, alto=2.4, dy=.25,
            borde="#c9a24a", op=[[d_oro + 1.4, 1], [d_oro + 2.0, 0]]),
       LET(d_9 - .1, d_oro + 1.4, GAN, "~9 de oro", sub="vendido", dy=5.8, px=30),
       dict(tipo="nova", u=GAN[0], v=GAN[1], radio=3.0, t0=d_oro - .1, t1=d_oro + .9, cada=2.0, color=ORO, intensidad=22)]
# «Los osos dan cuero de oso de guerra y bastante cuero basto. ~7 de oro la hora, sin medir en Forever»
G_OSO, G_ORO = off(OSO, -3.4, 6.4), off(OSO, 3.4, 6.4)
for j in range(3):
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08"), u=G_OSO[0], v=G_OSO[1], ancho=1.7, giro=j * 6 - 9,
                t0=e_cue - .1 + j * .2, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#c98a4a", op=[[e_alg - .2, 1], [e_alg + .5, 0]]),
           polvo(e_cue - .1 + j * .2, .3, u=G_OSO[0], v=G_OSO[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#e0b890", semilla=290 + j)]
cc += [LET(e_cue - .1, e_bas + 1.0, G_OSO, "CUERO DE OSO", sub="de guerra", dy=5.6, px=26),
       LET(e_bas - .1, e_alg + .2, G_ORO, "+ CUERO BASTO", dy=5.6, px=26),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_01"), u=G_ORO[0], v=G_ORO[1], ancho=1.8, giro=0, t0=e_7 - .1, dur=.6, alto=2.2, dy=.25,
            borde="#c9a24a", op=[[e_hor + 1.0, 1], [e_hor + 1.6, 0]]),
       LET(e_7 - .1, e_hor + 1.0, G_ORO, "~7 de oro / h", sub="estimación", dy=6.6, px=30),
       dict(tipo="sello", u=OSO[0], v=OSO[1], radio=3.4, color=ROJO, t0=e_med - .1, dur=.6, gira=-3, semilla=111,
            op=[[e_med - .15, 0], [e_med - .1, 1], [g_ruta - .6, 1], [g_ruta + .2, 0]]),
       LET(e_med - .1, g_ruta - .3, OSO, "SIN MEDIR EN FOREVER", dy=7.0, px=28),
       dict(tipo="nova", u=OSO[0], v=OSO[1], radio=4.0, t0=e_med + .3, t1=e_med + 1.2, cada=2.0, color=ROJO, intensidad=22)]
# ★ «una vuelta larga por los valles nevados alrededor de Vista Eterna, desollando… vuelves al pueblo cada vez que se llenan las bolsas»
VUE = [VE, off(VE, 7, -6), off(VE, -1, -11), off(VE, -9, -9), off(VE, -9, -1), off(VE, -3, 8), off(VE, 1, 18), off(VE, 2, 8), VE]
T_V = g_vuelta - .1
DUR_V = g_vuelves - g_vuelta + .1
cc += [dict(tipo="ruta", ruta=VUE, t0=T_V, dur=DUR_V, color="#7fd0ff", borde="#0a2038", ancho=.36, guion=1.0, hueco=.55, dy=.12, estrella=True,
            op=[[T_V - .05, 1], [CU1 - 3, 1], [CU1 - 1.4, 0]]),
       dict(tipo="huellas", ruta=VUE, t0=T_V + .2, dur=DUR_V, tam=.7, paso=.7, lado=.2, color="#3a2f26", fresca=.5, dy=.08,
            op=[[T_V, 1], [CU1 - 3, 1], [CU1 - 2, 0]]),
       dict(tipo="modelo", gltf=GRUNT, u=VUE[0][0], v=VUE[0][1], alto=1.5, anim="Run", t0=T_V, t1=T_V + DUR_V + .3, entra="escala",
            camina=[[T_V + i * DUR_V / (len(VUE) - 1), u, v] for i, (u, v) in enumerate(VUE)]),
       LET(g_ruta - .1, g_valles + .6, VE, "LA RUTA", sub="vuelta larga", dy=7.0, px=30),
       LET(g_valles - .1, g_alr + .6, VUE[4], "VALLES NEVADOS", dy=4.6, px=26)]
PARAD = [VUE[2], VUE[4], VUE[6]]
tpar = [g_desol - .2, g_desol + 1.5, g_desol + 3.1]
for k, (p, t) in enumerate(zip(PARAD, tpar)):
    cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_leatherscrap_08" if k % 2 else "inv_misc_leatherscrap_05"), u=p[0], v=p[1], ancho=1.6, giro=k * 8 - 8,
                t0=t, dur=.5, alto=2.4, dy=.2, borde="#c9a24a", op=[[t + 1.2, 1], [t + 1.8, 0]]),
           dict(tipo="nova", u=p[0], v=p[1], radio=2.6, t0=t, t1=t + .9, cada=2.0, color=CUERO, intensidad=22),
           polvo(t, .4, u=p[0], v=p[1], radio=.007, n=10, trozos=0, tam=.5, vel=.5, sube=.4, color="#f0d8b0", semilla=300 + k)]
cc += [LET(g_desol - .1, g_vuelves - .2, PARAD[0], "DESOLLANDO", dy=4.4, px=26)]
# el pueblo recibe: bolsa que va llenándose (3 láminas crecientes) + letrero
BOL = off(VE, 0, -4.2)
cc += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=BOL[0], v=BOL[1], ancho=1.6 + .5 * j, giro=-4 + 4 * j, t0=t, dur=.5,
            alto=2.6 + .6 * j, dy=.22, borde="#c9a24a", **({"estrella": True} if j == 2 else {}), op=[[t + 1.3, 1], [t + 1.8, 0]] if j < 2 else [[CU1 - 3, 1], [CU1 - 1.4, 0]])
       for j, t in enumerate((g_desol + .3, g_desol + 1.9, g_bolsas - .4))]
cc += [LET(g_vuelves - .1, g_bolsas + 1.2, VE, "VUELVES AL PUEBLO", dy=6.0, px=28),
       LET(g_bolsas - .1, CU1 - 1.0, BOL, "BOLSAS LLENAS", sub="y a repetir", dy=5.0, px=26),
       dict(tipo="nova", u=VE[0], v=VE[1], radio=5.0, t0=g_vuelves, t1=CU1 - 1.6, cada=1.1, color=ORO, intensidad=20)]

tFin = CU1
camc = [dict(t=CU0, u=.52, v=.82, dist=72, incl=64, giro=8),                                     # desde muy alto, sobre el sur del papel
        dict(t=c_kal + .3, u=.50, v=.62, dist=66, incl=62, giro=14),
        dict(t=c_arr + .8, u=.50, v=.40, dist=56, incl=60, giro=22),                              # sube hacia el norte
        dict(t=c_cuna + .6, u=CEN[0], v=CEN[1], dist=44, incl=56, giro=34),                       # Cuna del Invierno
        dict(t=c_nev + .5, u=CEN[0] + .04, v=CEN[1] - .06, dist=40, incl=54, giro=44),
        dict(t=c_esq + .5, u=.74, v=.20, dist=38, incl=52, giro=58),                              # esquina noreste
        dict(t=c_fron + .4, u=TUN[0], v=TUN[1] + .03, dist=28, incl=50, giro=24),                 # sobre Frondavil
        dict(t=c_lle + .6, u=.54, v=.22, dist=30, incl=48, giro=-6),                              # vuelo
        dict(t=c_vista + .8, u=VE[0], v=VE[1] + .03, dist=20, incl=44, giro=-24),                 # Vista Eterna
        dict(t=c_nie + .6, u=VE[0] - .01, v=VE[1] + .02, dist=18, incl=42, giro=-40),
        dict(t=c_tun + .5, u=TUN[0] - .01, v=TUN[1] + .05, dist=22, incl=46, giro=-18),            # túnel
        dict(t=c_fur + 1.4, u=TURUTA[2][0], v=TURUTA[2][1], dist=24, incl=48, giro=10),            # zarpas
        dict(t=c_raro + .8, u=VE[0], v=VE[1] - .02, dist=22, incl=46, giro=30),
        dict(t=c_farm + .5, u=SAB[0] + .06, v=SAB[1] + .05, dist=38, incl=54, giro=52),            # farmeo
        dict(t=c_sabl + .6, u=SAB[0], v=SAB[1] + .02, dist=18, incl=44, giro=74),
        dict(t=c_osos + .6, u=OSO[0] - .02, v=OSO[1] - .01, dist=22, incl=48, giro=98),
        dict(t=c_desu + .6, u=DES[0], v=DES[1] + .03, dist=20, incl=46, giro=122),
        dict(t=d_cue + .8, u=SAB[0], v=SAB[1] + .07, dist=22, incl=48, giro=146),
        dict(t=d_9 + .6, u=GAN[0], v=GAN[1], dist=24, incl=50, giro=166),
        dict(t=e_cue + .8, u=OSO[0], v=OSO[1] + .06, dist=24, incl=50, giro=190),
        dict(t=e_med + .6, u=OSO[0], v=OSO[1], dist=26, incl=52, giro=206),
        dict(t=g_ruta + .2, u=VE[0] - .03, v=VE[1] + .06, dist=34, incl=56, giro=224),             # empieza la ORBITA completa alrededor de la ruta
        dict(t=g_valles + .6, u=VE[0] - .04, v=VE[1] + .06, dist=32, incl=54, giro=262),
        dict(t=g_desol + 1.0, u=VE[0] - .04, v=VE[1] + .06, dist=30, incl=52, giro=312),
        dict(t=g_desol + 2.6, u=VE[0] - .04, v=VE[1] + .06, dist=30, incl=52, giro=360),
        dict(t=g_vuelves + .6, u=VE[0], v=VE[1] + .02, dist=24, incl=48, giro=396),
        dict(t=CU1 - 2.0, u=.52, v=.46, dist=44, incl=56, giro=410),
        dict(t=CU1, u=.50, v=.50, dist=58, incl=60, giro=418)]
EST_C = ["«el túnel de los furbolgs desde Frondavil» → una boca de cueva con gorros de nieve brota en el túnel y una fila de zarpas de furbolg baja por el valle hasta Vista Eterna → principio 2 (el sustantivo se vuelve objeto)",
         "«una vuelta larga por los valles nevados» → la ruta rodea Vista Eterna y la cámara ORBITA una vuelta entera siguiendo al jugador, que desuella una pieza de cuero en cada parada → principio 4",
         "«vuelves al pueblo cada vez que se llenan las bolsas» → la bolsa de Vista Eterna crece en tres láminas, una por viaje → principio 7"]
toma("cuna_1", CU0, CU1, cc, camc, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST_C,
     anclas=dict(cuna=[*CEN, 4.0], vista_eterna=[*VE, 2.0], tunel=[*TUN, 1.5], sables=[*SAB, 1.5], osos=[*OSO, 1.5]))
HUECOS["cuna_1"] = [[round(c_vista - .1, 2), round(c_vista + 3.5, 2), "volar a Vista Eterna (pueblo goblin) en Cuna del Invierno, nieve cayendo"],
                    [round(c_sabl - .3, 2), round(c_sabl + 3.7, 2), "jugador desollando sables de escarcha en Cuna del Invierno"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
