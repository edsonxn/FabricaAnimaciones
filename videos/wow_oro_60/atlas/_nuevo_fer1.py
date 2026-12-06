# ======================================================================= fer_1 · FERALAS: La Masacre (Eldre'Thalas), brujos 55-57
# Papel oeste_kalimdor (costa oeste con mar rayado) + losa de Feralas con su mapa M. Dirección por frase (★ = improvisado de la voz):
#  «Feralas está en la costa oeste de Kalimdor, al norte de Silithus y sur de Desolace» → la cámara ENTRA DESDE EL MAR (bajo, de oeste a
#    este), olas de luz azul besan la costa y la losa de Feralas sube; letreros DESOLACE (norte) y flecha al sur hacia Silithus
#  «bosque húmedo, árboles enormes» → el bosque del bioma crece en la losa + bruma húmeda · «en medio de todo, La Masacre» → onda dorada
#  «las ruinas de la antigua ciudad élfica, partida en tres alas» → ★ un aro dorado se PARTE en tres arcos de color (Este, Oeste, Norte),
#    cada uno con su letrero y su farol · «cada ala… llenarte o vaciarte la bolsa» → monedas y bolsa vacía latiendo
#  «Farmeo 5: La Masacre Este para brujos» → la cámara baja al ala Este, el aro Este brilla en púrpura de brujo
#  HUECO 1 (brujo limpiando) · «sátiros e imps» → sátiros e imps del juego se despliegan del mapa en el ala Este
#  «17 telas viles y 200+ runicas por hora, ~27 de oro» → láminas de tela cayendo en pilas con su cifra + monedas
#  «no convierte al brujo en la mejor clase… caso de clase… no medido» → ★ la cifra «27» se tacha y queda «SIN MEDIR EN FOREVER»
#  «vuelas al puesto de tu facción en Feralas» → dos vuelos: Mojache (Horda, rojo) y Plumaluna (Alianza, azul) · «caminas hasta las ruinas»
#    → las dos rutas se trazan hacia La Masacre y el grunt camina la de la Horda · HUECO 2 (entrada a las ruinas)
#  «tope de cinco mazmorras por hora» → cinco sellos en fila «5 / h» · «cada reinicio cuenta» → La Masacre late; la cámara sale al papel.
FR0, FR1 = 502.5, 572.0
(FX0, FY0), (FX1, FY1) = RZM["zonas"]["feralas"]["rect"]
(OX0, OY0), (OX1, OY1) = RECTS["oeste_kalimdor"]["rect"]


def MF(fu, fv):
    """fracción (x/100, y/100) del mapa M de Feralas → u,v del papel oeste_kalimdor."""
    x, y = FX0 + fu * (FX1 - FX0), FY0 + fv * (FY1 - FY0)
    return [round((x - OX0) / (OX1 - OX0), 4), round((y - OY0) / (OY1 - OY0), 4)]


f_fer, f_cos, f_oes, f_kal = (W("fer_1_0", "Feralas"), W("fer_1_0", "costa"), W("fer_1_0", "oeste"), W("fer_1_0", "Kalimdor"))
f_nor, f_sil, f_sur, f_des = W("fer_1_0", "norte"), W("fer_1_0", "Silithus"), W("fer_1_0", "sur"), W("fer_1_0", "Desolace")
f_bos, f_arb, f_eno, f_mas = W("fer_1_0", "bosque"), W("fer_1_0", "arboles"), W("fer_1_0", "enormes"), W("fer_1_0", "masacre")
f_ruin, f_eld, f_tres, f_este, f_oeste, f_norte, f_bols = (W("fer_1_1", "ruinas"), W("fer_1_1", "Eldre'Thalas"), W("fer_1_1", "tres"),
                                                          W("fer_1_1", "este"), W("fer_1_1", "oeste"), W("fer_1_1", "norte"), W("fer_1_1", "bolsa"))
f_cada, f_llen = W("fer_1_1", "cada"), W("fer_1_1", "llenarte")
f_farm, f_mas2, f_este2, f_bru, f_orig = (W("fer_1_2", "Farmeo"), W("fer_1_2", "Masacre"), W("fer_1_2", "Este"), W("fer_1_2", "brujos"),
                                          W("fer_1_2", "original"))
f_55, f_limp, f_sat, f_imp = W("fer_1_2", "cincuenta"), W("fer_1_2", "limpiaba"), W("fer_1_2", "satiros"), W("fer_1_2", "imps")
f_17, f_viles, f_200, f_run, f_hora, f_27, f_oro, f_vend = (W("fer_1_3", "diecisiete"), W("fer_1_3", "viles"), W("fer_1_3", "doscientos"),
                                                            W("fer_1_3", "runicas"), W("fer_1_3", "hora"), W("fer_1_3", "veintisiete"),
                                                            W("fer_1_3", "oro"), W("fer_1_3", "vendes"))
f_27b, f_mej, f_caso, f_area, f_for, f_med = (W("fer_1_4", "veintisiete"), W("fer_1_4", "mejor"), W("fer_1_4", "caso"), W("fer_1_4", "area"),
                                              W("fer_1_4", "Forever"), W("fer_1_4", "medido"))
f_vue, f_pue, f_fac, f_fer2, f_cam, f_rui2, f_cin, f_maz, f_rei = (W("fer_1_5", "vuelas"), W("fer_1_5", "puesto"), W("fer_1_5", "faccion"),
                                                                  W("fer_1_5", "Feralas"), W("fer_1_5", "caminas"), W("fer_1_5", "ruinas"),
                                                                  W("fer_1_5", "cinco"), W("fer_1_5", "mazmorras"), W("fer_1_5", "reinicio"))

MASA0, MOJA0, PLUM0 = MF(.620, .333), MF(.752, .438), MF(.311, .446)
losaF, POLF = ZONA("oeste_kalimdor", "feralas", [(f_fer - .4, None)], puntos=[MASA0, MOJA0, PLUM0])
MASA, MOJA, PLUM = (adentro(POLF, p) for p in (MASA0, MOJA0, PLUM0))
losaF[0].update(brillo="#7fe0a0", brilloAncho=2.4)
ALA_E, ALA_O, ALA_N = off(MASA, 4.2, 1.2), off(MASA, -4.2, 1.2), off(MASA, 0, -4.4)
COSTA = [.17, .62]                                       # costa oeste de Feralas (papel)
MAR = [.05, .62]
VERDE_F, AZUL_F, MORADO_F = "#7fe0a0", "#6ab8ff", "#b46aff"

cf = [PAPEL("oeste_kalimdor")] + losaF
# «costa oeste de Kalimdor»: olas de luz azul que llegan a la costa desde el mar (la cámara entra por ahí)
for i in range(3):
    t = f_cos - .4 + i * .55
    cf += [dict(tipo="nova", u=MAR[0] + .05 * i, v=MAR[1] + .06 * (i - 1), radio=9 + 2 * i, t0=t, t1=t + 1.8, cada=2.0, color=AZUL_F, intensidad=12)]
cf += [LET(f_cos - .1, f_oes + 1.6, COSTA, "COSTA OESTE", sub="Kalimdor", dy=6.0, px=30),
       dict(tipo="luz", color="#9ad0ff", xyz=xyz(COSTA, 3.0), dist=22, decae=1.2,
            intensidad=[[f_fer - .4, 0], [f_cos + .2, 16], [f_sil, 16], [f_sil + 1.0, 0]])]
# «norte de Silithus, sur de Desolace»: letrero arriba (Desolace) y flecha que baja a Silithus
DESO, SILI_F = [.42, .22], [.46, .985]
cf += [LET(f_des - .3, f_bos - .3, DESO, "DESOLACE", sub="al norte", dy=4.6, px=26),
       flecha(MASA, off(SILI_F, 0, -1.0), f_sil - .3, "#ffd27a", dur=1.3, ancho=1.0, arco=3.0, curva=.1, op=[[f_bos - .1, 1], [f_bos + .6, 0]]),
       LET(f_sil - .2, f_bos - .3, off(SILI_F, 0, -2.5), "SILITHUS", sub="al sur", dy=4.2, px=26)]
# «bosque húmedo, árboles enormes»: el bioma crece en la losa (sin tapar La Masacre) + bruma húmeda
HUE = [[round(MASA[0] + 5.6 * math.cos(a) / 100, 4), round(MASA[1] + 5.6 * math.sin(a) / D_S, 4)] for a in [i * math.pi / 6 for i in range(12)]]
cf += [dict(tipo="arboles", poligono=POLF, huecos=[HUE], n=130, tam=.75, semilla=31, color="#2f7a3a", crecer=[f_bos - .1, f_eno + 1.0],
            op=[[f_bos - .2, 0], [f_bos, 1], [f_este - .4, 1], [f_este + .8, .55], [FR1 - 3, .55], [FR1 - 1, 0]]),
       dict(tipo="niebla", n=22, poligono=POLF, color="#bfe4d0", tam=10, alto=2.0, deriva=[.0015, -.001], semilla=9,
            op=[[f_bos, 0], [f_arb, .4], [f_este - .6, .4], [f_este + .6, 0]]),
       polvo(f_bos, 1.4, poligono=POLF, n=50, trozos=0, tam=1.6, vel=.8, sube=.5, color="#cfe8d4", semilla=211)]
# «en medio de todo, La Masacre»: onda dorada + sello
cf += [dict(tipo="nova", u=MASA[0], v=MASA[1], radio=9, t0=f_mas - .1, t1=f_mas + 1.3, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="sello", u=MASA[0], v=MASA[1], radio=6.4, color=ORO, t0=f_mas - .1, dur=.7, gira=3, semilla=17,
            op=[[f_mas - .15, 0], [f_mas - .1, 1], [f_tres + .5, 1], [f_tres + 1.1, 0]]),
       LET(f_mas, f_ruin + 2.0, MASA, "LA MASACRE", sub="Eldre'Thalas", dy=7.0, px=32)]
# ★ «partida en tres alas»: el aro se PARTE en tres arcos (E morado, O verde, N azul) con su letrero y farol
cf.append(dict(tipo="sello", u=MASA[0], v=MASA[1], radio=6.4, color=ORO, t0=f_tres - .15, dur=.5, gira=-2, semilla=18,
               estrella=True,
               op=[[f_tres - .2, 0], [f_tres - .15, 1], [f_este - .1, 1], [f_este + .3, 0]]))
for ala, col, t, nom, sem in ((ALA_E, MORADO_F, f_este, "ALA ESTE", 41), (ALA_O, VERDE_F, f_oeste, "ALA OESTE", 42), (ALA_N, AZUL_F, f_norte, "ALA NORTE", 43)):
    cf += [dict(tipo="sello", u=ala[0], v=ala[1], radio=2.5, color=col, t0=t - .1, dur=.6, gira=3, semilla=sem,
                op=[[t - .15, 0], [t - .1, 1], [FR1 - 4, 1], [FR1 - 2, 0]]),
           dict(tipo="nova", u=ala[0], v=ala[1], radio=4.0, t0=t - .05, t1=t + 1.2, cada=2.0, color=col, intensidad=18),
           dict(tipo="modelo", gltf=CANDELABRO, u=ala[0], v=ala[1], alto=2.2, t0=t, t1=FR1 - 3, dy=0, entra="escala", mancha=False),
           LET(t - .05, t + 1.9, ala, nom, dy=4.6, px=26)]
# «llenarte o vaciarte la bolsa»: monedas que brotan y una bolsa que late
cf += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=ALA_E[0], v=ALA_E[1], ancho=1.8, giro=0, t0=f_llen - .1, dur=.5,
            alto=3.6, dy=.2, borde="#c9a24a", op=[[f_llen - .15, 0], [f_llen, 1], [f_farm - .1, 1], [f_farm + .4, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=ALA_O[0], v=ALA_O[1], ancho=2.0, giro=-6, t0=f_bols - .5, dur=.5,
            alto=3.6, dy=.2, borde="#c9a24a", op=[[f_bols - .55, 0], [f_bols - .5, 1], [f_farm - .1, 1], [f_farm + .4, 0]]),
       polvo(f_llen, .6, u=ALA_E[0], v=ALA_E[1], radio=.008, n=14, trozos=0, tam=.6, vel=.6, sube=.5, color=ORO, semilla=221)]
# «Farmeo 5: La Masacre Este para brujos»: el ala Este late en púrpura de brujo
cf += [dict(tipo="luz", color=MORADO_F, xyz=xyz(ALA_E, 3.0), dist=12, decae=1.3,
            intensidad=[[f_este2 - .2, 0], [f_este2 + .4, 22], [f_orig, 22], [f_limp + 3.2, 12], [f_cin - .5, 12], [f_cin + .3, 0]]),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=5.0, t0=f_este2, t1=f_bru + 1.6, cada=1.0, color=MORADO_F, intensidad=22),
       LET(f_bru - .1, f_55 - .1, ALA_E, "BRUJO", sub="La Masacre Este", dy=6.6, px=30),
       LET(f_orig, f_55 - .1, off(ALA_E, 0, 3), "JUEGO ORIGINAL", dy=5.0, px=24),
       LET(f_55 - .05, f_limp + 1.2, ALA_E, "NIVEL 55 - 57", sub="limpia sátiros e imps", dy=6.6, px=30),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=3.0, t0=f_orig + .2, t1=f_orig + 1.0, cada=2.0, color=MORADO_F, intensidad=26),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=3.0, t0=f_limp, t1=f_limp + 1.0, cada=2.0, color=MORADO_F, intensidad=26)]
# ★ «satiros e imps»: sátiros e imps del juego se despliegan del mapa en el ala Este
PSAT = [off(ALA_E, -2.4, 1.6), off(ALA_E, 2.2, 2.0), off(ALA_E, 0.6, -2.4)]
PIMP = [off(ALA_E, 3.6, -.4), off(ALA_E, -3.6, -1.2)]
for k, p in enumerate(PSAT):
    t = f_sat + .05 + k * .18
    cf.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/satiro.png", u=p[0], v=p[1], alto=3.4, t0=t, t1=f_cin - .2,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [f_cin - .8, 1], [f_cin - .2, 0]], dy=.03, semilla=600 + k,
                   **({"estrella": True} if k == 0 else {})))
for k, p in enumerate(PIMP):
    t = f_imp + .05 + k * .18
    cf.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/imp.png", u=p[0], v=p[1], alto=2.6, t0=t, t1=f_cin - .2,
                   elev=[[t, 0], [t + .55, 1]], sale=[[0, 0]], op=[[t, 1], [f_cin - .8, 1], [f_cin - .2, 0]], dy=.03, semilla=620 + k))
cf.append(polvo(f_sat, .7, u=ALA_E[0], v=ALA_E[1], radio=.012, n=30, trozos=8, tam=1.0, vel=1.0, sube=.8, color="#6a2a8a", semilla=231))
# «17 telas viles, 200+ rúnicas, ~27 de oro»: láminas de tela cayendo en dos pilas + monedas
PIL_V, PIL_R = off(ALA_E, -2.2, 6.4), off(ALA_E, 2.4, 6.4)
for j in range(4):
    cf += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_felcloth_ebon"), u=PIL_V[0], v=PIL_V[1], ancho=1.7, giro=j * 6 - 9,
                t0=f_17 - .1 + j * .2, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#8a5acc", op=[[f_run + .2, 1], [f_run + .9, 0]]),
           polvo(f_17 - .1 + j * .2, .3, u=PIL_V[0], v=PIL_V[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#b490e0", semilla=240 + j)]
    cf += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_purplefire_01"), u=PIL_R[0], v=PIL_R[1], ancho=1.7, giro=j * 6 - 9,
                t0=f_200 - .1 + j * .12, dur=.5, alto=1.0 + j * .5, dy=.2, borde="#c9a24a", op=[[f_oro + .8, 1], [f_oro + 1.4, 0]]),
           polvo(f_200 - .1 + j * .12, .3, u=PIL_R[0], v=PIL_R[1], radio=.007, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color="#e0b0a0", semilla=250 + j)]
cf += [LET(f_17 - .1, f_200 + .4, PIL_V, "x 17 / h", sub="Tela vil", dy=5.6, px=28),
       LET(f_200 - .05, f_oro + 1.0, PIL_R, "200+ / h", sub="Tela rúnica", dy=5.6, px=28),
       dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=off(ALA_E, 0, 10)[0], v=off(ALA_E, 0, 10)[1], ancho=2.0, giro=0,
            t0=f_27 - .1, dur=.6, alto=2.4, dy=.25, borde="#c9a24a", op=[[f_27b + 1.6, 1], [f_27b + 2.2, 0]]),
       LET(f_27 - .1, f_27b + 1.6, off(ALA_E, 0, 10), "~27 de oro / h", sub="estimación, juego original", dy=5.8, px=28)]
cf += [dict(tipo="nova", u=PIL_R[0], v=PIL_R[1], radio=3.0, t0=f_oro - .1, t1=f_oro + .9, cada=2.0, color=ORO, intensidad=22),
       flecha(PIL_R, off(ALA_E, 0, 10), f_vend - .1, "#ffd27a", dur=1.2, ancho=1.0, arco=3.0, curva=.1, op=[[f_27b + .3, 1], [f_27b + 1.0, 0]]),
       dict(tipo="sello", u=off(ALA_E, 0, 10)[0], v=off(ALA_E, 0, 10)[1], radio=1.8, color=ROJO, t0=f_27b - .1, dur=.5, gira=3, semilla=62,
            op=[[f_27b - .15, 0], [f_27b - .1, 1], [f_27b + 1.2, 1], [f_27b + 1.8, 0]]),
       LET(f_27b + 1.3, f_mej + .9, ALA_E, "¿LA MEJOR CLASE?", dy=7.2, px=28),
       dict(tipo="nova", u=ALA_E[0], v=ALA_E[1], radio=4.0, t0=f_27b + 1.5, t1=f_27b + 2.3, cada=2.0, color=ROJO, intensidad=20)]
# ★ «no convierte al brujo en la mejor clase… no medido en Forever»: el sello dorado se tacha en rojo y queda «SIN MEDIR»
cf += [dict(tipo="sello", u=ALA_E[0], v=ALA_E[1], radio=3.6, color=ROJO, t0=f_mej - .1, dur=.6, gira=-3, semilla=61,
            estrella=True,
            op=[[f_mej - .15, 0], [f_mej - .1, 1], [f_vue - .6, 1], [f_vue + .2, 0]]),
       LET(f_caso - .1, f_for - .1, ALA_E, "CASO DE CLASE", sub="cualquier clase con daño de área", dy=7.2, px=28),
       LET(f_for, f_vue - .2, ALA_E, "SIN MEDIR EN FOREVER", dy=7.2, px=28)]
# «vuelas al puesto de tu facción en Feralas, caminas hasta las ruinas»: Mojache (Horda) y Plumaluna (Alianza)
cf += [dict(tipo="sello", u=MOJA[0], v=MOJA[1], radio=1.9, color=ROJO, t0=f_pue - .1, dur=.6, gira=3, semilla=71,
            op=[[f_pue - .15, 0], [f_pue - .1, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="sello", u=PLUM[0], v=PLUM[1], radio=1.9, color=AZUL_F, t0=f_pue - .1, dur=.6, gira=-3, semilla=72,
            op=[[f_pue - .15, 0], [f_pue - .1, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="nova", u=MOJA[0], v=MOJA[1], radio=3.4, t0=f_fac - .1, t1=f_fac + 1.1, cada=2.0, color=ROJO, intensidad=16),
       dict(tipo="nova", u=PLUM[0], v=PLUM[1], radio=3.4, t0=f_fac - .1, t1=f_fac + 1.1, cada=2.0, color=AZUL_F, intensidad=16),
       flecha([.02, .45], PLUM, f_vue - .1, "#bfe4ff", dur=1.3, ancho=1.0, arco=4.0, curva=.1, op=[[f_cam + .4, 1], [f_cam + 1.0, 0]]),
       flecha([.98, .55], MOJA, f_vue - .1, "#ffb0a0", dur=1.3, ancho=1.0, arco=4.0, curva=-.1, op=[[f_cam + .4, 1], [f_cam + 1.0, 0]]),
       LET(f_pue, f_fer2 + 1.2, MOJA, "MOJACHE", sub="Horda", dy=4.4, px=24),
       LET(f_pue, f_fer2 + 1.2, PLUM, "PLUMALUNA", sub="Alianza", dy=4.4, px=24)]
RU_H = [MOJA, adentro(POLF, off(MOJA, -3, -3.5)), adentro(POLF, off(MASA, 5.5, 5)), ALA_E]
RU_A = [PLUM, adentro(POLF, off(PLUM, 3.5, -3)), adentro(POLF, off(MASA, -5.5, 5)), ALA_O]
CAM_T = f_cam - .05
cf += [dict(tipo="ruta", ruta=RU_H, t0=CAM_T, dur=2.4, color=ROJO, borde="#3a0a08", ancho=.34, guion=1.0, hueco=.55, dy=.12,
            op=[[CAM_T - .05, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="ruta", ruta=RU_A, t0=CAM_T, dur=2.4, color=AZUL_F, borde="#0a1a3a", ancho=.34, guion=1.0, hueco=.55, dy=.12,
            op=[[CAM_T - .05, 1], [FR1 - 3, 1], [FR1 - 1.4, 0]]),
       dict(tipo="huellas", ruta=RU_H, t0=CAM_T + .2, dur=2.6, tam=.7, paso=.7, lado=.2, color="#3a2412", fresca=.5, dy=.08,
            op=[[CAM_T, 1], [f_cin - .2, 1], [f_cin + .6, 0]]),
       dict(tipo="modelo", gltf=GRUNT, u=RU_H[0][0], v=RU_H[0][1], alto=1.5, anim="Run", t0=CAM_T, t1=CAM_T + 2.6, entra="escala",
            camina=[[CAM_T + i * 2.4 / 3, u, v] for i, (u, v) in enumerate(RU_H)])]
# «tope de cinco mazmorras por hora»: cinco sellos en fila «5 / h» + «cada reinicio cuenta»
FILA = [off(MASA, -6 + 3 * i, 9.5) for i in range(5)]
for i, p in enumerate(FILA):
    t = f_cin + i * .22
    cf += [dict(tipo="sello", u=p[0], v=p[1], radio=1.05, color=ORO, t0=t, dur=.5, gira=3, semilla=700 + i,
                op=[[t - .05, 0], [t, 1], [FR1 - 1.8, 1], [FR1 - .6, 0]]),
           polvo(t, .35, u=p[0], v=p[1], radio=.006, n=8, trozos=0, tam=.5, vel=.5, sube=.4, color=ORO, semilla=720 + i)]
cf += [LET(f_cin - .1, f_rei + .2, off(MASA, 0, 9.5), "TOPE: 5 MAZMORRAS / HORA", dy=4.6, px=26),
       dict(tipo="nova", u=MASA[0], v=MASA[1], radio=7.0, t0=f_rei, t1=FR1 - 1.2, cada=.9, color=ORO, intensidad=20)]

tFin = FR1
camf = [dict(t=FR0, u=.02, v=.60, dist=46, incl=62, giro=84),                                    # EN EL MAR, mirando al este
        dict(t=f_cos + .4, u=.10, v=.60, dist=38, incl=58, giro=92),                            # entra por la costa
        dict(t=f_kal + .6, u=.20, v=.56, dist=44, incl=56, giro=100),
        dict(t=f_des + 1.0, u=.34, v=.46, dist=52, incl=58, giro=112),                          # sube a ver Silithus / Desolace
        dict(t=f_bos + .8, u=.40, v=.55, dist=36, incl=52, giro=130),                           # bosque
        dict(t=f_mas + .6, u=MASA[0] - .04, v=MASA[1] + .04, dist=26, incl=50, giro=150),      # La Masacre
        dict(t=f_tres + .3, u=MASA[0], v=MASA[1] + .01, dist=22, incl=52, giro=168),            # tres alas
        dict(t=f_llen + .2, u=MASA[0] - .01, v=MASA[1] + .02, dist=24, incl=48, giro=190),
        dict(t=f_este2 + .5, u=ALA_E[0], v=ALA_E[1] + .02, dist=18, incl=44, giro=214),         # ala Este
        dict(t=f_sat + .5, u=ALA_E[0] + .005, v=ALA_E[1] + .03, dist=16, incl=42, giro=236),
        dict(t=f_17 + .4, u=off(ALA_E, 0, 3.5)[0], v=off(ALA_E, 0, 3.5)[1], dist=20, incl=48, giro=252),   # las pilas
        dict(t=f_27 + .5, u=off(ALA_E, 0, 5)[0], v=off(ALA_E, 0, 5)[1], dist=24, incl=52, giro=268),
        dict(t=f_mej + .5, u=ALA_E[0], v=ALA_E[1] + .02, dist=20, incl=48, giro=282),
        dict(t=f_pue + .3, u=MASA[0] + .02, v=MASA[1] + .04, dist=40, incl=56, giro=292),       # los dos puestos
        dict(t=f_cam + .7, u=MASA[0] + .02, v=MASA[1] + .06, dist=34, incl=54, giro=302),
        dict(t=f_cin + .4, u=MASA[0], v=MASA[1] + .06, dist=24, incl=48, giro=316),
        dict(t=f_rei + .4, u=MASA[0], v=MASA[1] + .04, dist=26, incl=50, giro=328),
        dict(t=FR1 - 2.4, u=.52, v=.50, dist=54, incl=58, giro=338),
        dict(t=FR1, u=.50, v=.56, dist=66, incl=60, giro=344)]                                    # sale al papel
EST_F = ["«partida en tres alas» → el aro de La Masacre se parte en tres sellos de color: Este, Oeste y Norte, cada uno con su farol → principio 2 (el sustantivo se vuelve objeto)",
         "«sátiros e imps» → 3 sátiros y 2 imps del juego (Wildspawn) se despliegan del mapa en el ala Este → principio 2",
         "«no lo ha medido nadie» → el aro del brujo se tacha en rojo y el letrero pasa a «SIN MEDIR EN FOREVER» → principio 7"]
toma("fer_1", FR0, FR1, cf, camf, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST_F,
     anclas=dict(feralas=[*MASA, 4.0], masacre=[*MASA, 2.0], mojache=[*MOJA, 1.0], plumaluna=[*PLUM, 1.0], ala_este=[*ALA_E, 1.5]))
HUECOS["fer_1"] = [[round(f_limp - .2, 2), round(f_limp + 3.4, 2), "brujo limpiando sátiros e imps con daño de área en La Masacre Este (Eldre'Thalas)"],
                   [round(f_rui2 + .1, 2), round(f_rui2 + 3.6, 2), "grupo entrando a las ruinas de Eldre'Thalas (La Masacre), Feralas"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
