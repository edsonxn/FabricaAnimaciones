# ======================================================================= tue_1 · LA MISIÓN DE PIX XIZZIX: Feralas → Baldíos → Trinquete → barco → Bahía del Botín
# Papel mundo_sur (Kalimdor + mar + Reinos del Este, sur) y TRES losas (Feralas, Baldíos, Vega de Tuercespina): es el ALEJAMIENTO LARGO
# de la serie (la cámara cruza el mar), sin el orbitar de las otras tomas. Dirección por frase (★ = improvisado de la voz):
#  «misión semanal de La Masacre… empieza al otro lado del mar» → la cámara arranca sobre Feralas (La Masacre late) y SE ALEJA hasta
#    ver Kalimdor + mar + Reinos del Este; ★ olas de luz azul recorren el mar entre los dos continentes
#  «Pix Xizzix, Bahía del Botín, extremo sur de la Vega de Tuercespina» → la losa de Tuercespina sube en el otro continente; Pix (npc
#    real 121329) se despliega del mapa con su letrero «PIX XIZZIX» · «puerto goblin» → faroles en la bahía
#  «la ruta: Feralas → Baldíos → Trinquete → barco → Bahía» → la ruta dorada se TRAZA tramo por tramo con la voz (vuelo, camino, mar);
#    ★ el barco = un marinero del juego navega la ruta de mar dejando una estela de olas
#  «hablas con Pix, aceptas, vuelves por el mismo camino» → la misión (pergamino) se estampa; la ruta de regreso en azul
#  «logística goblin» → sello goblin (engranaje) · «limpiar las tres alas de La Masacre en grupo de cinco» → la cámara salta a Feralas:
#    tres sellos (E/O/N) y cinco sellos de grupo
#  «Bolsa Undermine… pepita, gema, collar, anillo» → la bolsa del juego se abre y suelta sus 4 objetos (íconos reales) uno por uno
#  «todo se vende, una vez por semana» → monedas y un calendario de 7 puntos que se enciende uno · ★ «el reinicio semanal se la lleva» →
#    el pergamino de Pix se rompe en ceniza roja y Pix se da la vuelta sin despedirse.
TU0, TU1 = 617.0, 689.0
MS = "mundo_sur"
(MSX0, MSY0), (MSX1, MSY1) = RECTS[MS]["rect"]


def PM(zona, fu, fv):
    """fracción (x/100, y/100) del mapa M de la zona → u,v del papel mundo_sur."""
    (a, b), (c, d) = RZM["zonas"][zona]["rect"]
    x, y = a + fu * (c - a), b + fv * (d - b)
    return [round((x - MSX0) / (MSX1 - MSX0), 4), round((y - MSY0) / (MSY1 - MSY0), 4)]


u_far, u_far2, u_for, u_mis, u_sem, u_mas, u_cur, u_emp, u_fer, u_otro, u_mar = (
    W("tue_1_0", "Farmeo"), W("tue_1_0", "nuevo"), W("tue_1_0", "Forever"), W("tue_1_0", "mision"), W("tue_1_0", "semanal"),
    W("tue_1_0", "masacre"), W("tue_1_0", "curioso"), W("tue_1_0", "empieza"), W("tue_1_0", "Feralas"), W("tue_1_0", "otro"),
    W("tue_1_0", "mar"))
u_pix, u_bah, u_bot, u_pue, u_gob, u_ext, u_veg, u_tue, u_rei, u_est = (
    W("tue_1_1", "Pix"), W("tue_1_1", "bahia"), W("tue_1_1", "Botin"), W("tue_1_1", "puerto"), W("tue_1_1", "goblin"),
    W("tue_1_1", "extremo"), W("tue_1_1", "Vega"), W("tue_1_1", "Tuercespina"), W("tue_1_1", "reinos"), W("tue_1_1", "este"))
u_rut, u_fe3, u_vue, u_bal, u_baj, u_pu3, u_tri, u_tom, u_bar, u_cru, u_mar3, u_bah3, u_bot3 = (
    W("tue_1_2", "ruta"), W("tue_1_2", "Feralas"), W("tue_1_2", "vuelas"), W("tue_1_2", "Baldios"), W("tue_1_2", "bajas"),
    W("tue_1_2", "puerto"), W("tue_1_2", "Trinquete"), W("tue_1_2", "tomas"), W("tue_1_2", "barco"), W("tue_1_2", "cruza"),
    W("tue_1_2", "mar"), W("tue_1_2", "bahia"), W("tue_1_2", "Botin"))
u_hab, u_pix4, u_ace, u_mis4, u_vuel, u_mism, u_via, u_reg, u_bien, u_log = (
    W("tue_1_3", "hablas"), W("tue_1_3", "Pix"), W("tue_1_3", "aceptas"), W("tue_1_3", "mision"), W("tue_1_3", "vuelves"),
    W("tue_1_3", "mismo"), W("tue_1_3", "viaje"), W("tue_1_3", "regreso"), W("tue_1_3", "bienvenido"), W("tue_1_3", "logistica"))
u_tar, u_lim, u_alas, u_mas5, u_gru, u_cin = (W("tue_1_4", "tarea"), W("tue_1_4", "limpiar"), W("tue_1_4", "alas"),
                                              W("tue_1_4", "masacre"), W("tue_1_4", "grupo"), W("tue_1_4", "cinco"))
u_rec, u_bol, u_und, u_pep, u_gem, u_col, u_ani = (W("tue_1_5", "recompensa"), W("tue_1_5", "bolsa"), W("tue_1_5", "undermine"),
                                                   W("tue_1_5", "pepita"), W("tue_1_5", "gema"), W("tue_1_5", "collar"),
                                                   W("tue_1_5", "anillo"))
u_ven, u_cif, u_oro6, u_vez, u_sem6, u_sin, u_nor = (W("tue_1_6", "vende"), W("tue_1_6", "cifra"), W("tue_1_6", "oro"),
                                                     W("tue_1_6", "vez"), W("tue_1_6", "semana"), W("tue_1_6", "quitarle"),
                                                     W("tue_1_6", "normal"))
u_avi, u_mis7, u_ter, u_bor, u_rei7, u_ace7, u_dej, u_rei8, u_lle, u_pix7, u_des = (
    W("tue_1_7", "aviso"), W("tue_1_7", "misiones"), W("tue_1_7", "termines"), W("tue_1_7", "borran"), W("tue_1_7", "reinicio"),
    W("tue_1_7", "aceptas"), W("tue_1_7", "dejas"), W("tue_1_7", "reinicio", 1), W("tue_1_7", "lleva"), W("tue_1_7", "Pix", 1),
    W("tue_1_7", "despide"))

MASA_T, MOJA_T = PM("feralas", .620, .333), PM("feralas", .752, .438)
CRUCE0, TRINQ0, BOTIN0 = PM("baldios", .521, .306), PM("baldios", .622, .379), PM("tuercespina", .272, .756)
losaTF, POLTF = ZONA(MS, "feralas", [(u_far - .3, None)], puntos=[MASA_T, MOJA_T])
losaTB, POLTB = ZONA(MS, "baldios", [(u_bal - .6, u_bar + .5)], puntos=[CRUCE0, TRINQ0])
losaTT, POLTT = ZONA(MS, "tuercespina", [(u_pix - .6, None)], puntos=[BOTIN0])
MASA_T, MOJA_T = adentro(POLTF, MASA_T), adentro(POLTF, MOJA_T)
CRUCE, TRINQ, BOTIN = adentro(POLTB, CRUCE0), adentro(POLTB, TRINQ0), adentro(POLTT, BOTIN0)
losaTF[0].update(brillo="#7fe0a0", brilloAncho=2.4)
losaTB[0].update(brillo="#e0c070", brilloAncho=2.4)
losaTT[0].update(brillo="#ffb04a", brilloAncho=2.4)
AZ_T, OR_T = "#6ab8ff", ORO
# ruta de mar: Trinquete → alta mar → Bahía del Botín (por el mar entre los continentes)
MAR_R = [TRINQ, [.31, .34], [.40, .48], [.52, .60], [.64, .72], [.74, .80], [.79, .85], BOTIN]
PIX_P = off(BOTIN, -1.0, -3.0)

ct = [PAPEL(MS)] + losaTF + losaTB + losaTT
# «empieza al otro lado del mar»: La Masacre late en Feralas; ★ olas de luz azul cruzan el mar de un continente al otro
ct += [dict(tipo="nova", u=MASA_T[0], v=MASA_T[1], radio=4.0, t0=u_mas - .1, t1=u_mas + 1.4, cada=1.2, color=OR_T, intensidad=18),
       dict(tipo="sello", u=MASA_T[0], v=MASA_T[1], radio=2.6, color=OR_T, t0=u_mas - .1, dur=.6, gira=3, semilla=17,
            op=[[u_mas - .15, 0], [u_mas - .1, 1], [u_bah + .4, 1], [u_bah + 1.1, 0]]),
       LET(u_mas, u_fer + 1.6, MASA_T, "LA MASACRE", sub="Feralas", dy=5.2, px=28),
       LET(u_emp, u_otro + .4, off(MASA_T, 8, 4), "EMPIEZA AQUI", dy=4.6, px=26)]
for i in range(5):
    t = u_otro - .2 + i * .5
    p = [round(.26 + .09 * i, 3), round(.34 + .09 * i, 3)]
    ct.append(dict(tipo="nova", u=p[0], v=p[1], radio=6.5, t0=t, t1=t + 1.4, cada=2.0, color=AZ_T, intensidad=14,
                   **({"estrella": True} if i == 0 else {})))
ct.append(LET(u_mar - .2, u_pix - .5, [.50, .56], "EL MAR", sub="al otro lado: Reinos del Este", dy=5.0, px=26))
# «Pix Xizzix, Bahía del Botín… extremo sur de la Vega de Tuercespina»: Pix se despliega del mapa; faroles del puerto
ct += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/pix.png", u=PIX_P[0], v=PIX_P[1], alto=3.6, t0=u_pix, t1=u_dej + 3.0,
            elev=[[u_pix, 0], [u_pix + .55, 1]], sale=[[0, 0]], op=[[u_pix, 1], [u_des + .6, 1], [u_des + 1.3, 0]], dy=.03, semilla=800),
       LET(u_pix - .05, u_bah + 1.8, PIX_P, "PIX XIZZIX", sub="Bahía del Botín", dy=6.0, px=28),
       dict(tipo="sello", u=BOTIN[0], v=BOTIN[1], radio=1.5, color=OR_T, t0=u_bah - .1, dur=.6, gira=-4, semilla=12,
            op=[[u_bah - .15, 0], [u_bah - .1, 1], [TU1 - 3, 1], [TU1 - 1.4, 0]]),
       dict(tipo="nova", u=BOTIN[0], v=BOTIN[1], radio=3.2, t0=u_bah, t1=u_bah + 1.2, cada=2.0, color=OR_T, intensidad=18),
       dict(tipo="luces", ruta=[off(BOTIN, 2.4 * math.cos(a), 1.8 * math.sin(a)) for a in [i * math.pi / 6 for i in range(13)]], paso=1.0,
            t0=u_pue - .1, dur=1.3, tam=.8, op=[[u_pue - .2, 1], [u_rut - .3, 1], [u_rut + .4, 0]]),
       LET(u_ext, u_tue + 1.4, off(BOTIN, 0, 5.2), "VEGA DE TUERCESPINA", sub="extremo sur", dy=4.0, px=24),
       LET(u_rei, u_est + 1.2, [.80, .70], "REINOS DEL ESTE", dy=5.0, px=26)]
# «la ruta»: tramo por tramo con la voz. Vuelo Feralas → Baldíos · camino → Trinquete · barco → Bahía
T_V, T_C, T_B = u_vue - .1, u_baj - .1, u_tom - .1
ct += [flecha(MOJA_T, CRUCE, T_V, "#ffd27a", dur=1.4, ancho=1.1, arco=5.0, curva=.1, op=[[u_baj + .4, 1], [u_baj + 1.2, 0]]),
       dict(tipo="sello", u=CRUCE[0], v=CRUCE[1], radio=1.5, color=OR_T, t0=u_bal - .1, dur=.5, gira=3, semilla=21,
            op=[[u_bal - .15, 0], [u_bal - .1, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       LET(u_bal, u_pu3 + .4, CRUCE, "BALDIOS", sub="El Cruce", dy=4.4, px=24),
       dict(tipo="ruta", ruta=[CRUCE, adentro(POLTB, off(CRUCE, 1.6, 1.4)), TRINQ], t0=T_C, dur=1.0, color=OR_T, borde="#3a2508", ancho=.30,
            guion=1.0, hueco=.55, dy=.12, op=[[T_C - .05, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       dict(tipo="sello", u=TRINQ[0], v=TRINQ[1], radio=1.5, color=OR_T, t0=u_tri - .1, dur=.5, gira=-3, semilla=22,
            op=[[u_tri - .15, 0], [u_tri - .1, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       LET(u_pu3, u_bar + 1.0, TRINQ, "TRINQUETE", sub="puerto", dy=4.4, px=24),
       dict(tipo="ruta", ruta=MAR_R, t0=T_B, dur=u_bah3 - T_B + .9, color="#8ad0ff", borde="#0a2a4a", ancho=.34, guion=1.0, hueco=.6, dy=.12,
            op=[[T_B - .05, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       dict(tipo="huellas", ruta=MAR_R, t0=T_B + .1, dur=round(u_bah3 - T_B + .9, 3), tam=.9, paso=.9, lado=0, color="#e8f4ff", fresca=.8, dy=.1,
            op=[[T_B, 1], [u_vuel + 1.0, 1], [u_vuel + 1.8, 0]]),
       LET(u_tom, u_bar + 1.8, [.48, .55], "BARCO", sub="Trinquete → Bahía del Botín", dy=5.0, px=26)]
# ★ el barco: un marinero del juego salta de ola en ola por la ruta de mar (cada parada dura lo que tarda la voz en cruzarla)
NM = len(MAR_R)
for i, (a_, b_) in enumerate(MAR_R):
    ta = T_B + .3 + i * (u_bah3 + .6 - T_B - .3) / (NM - 1)
    tb = ta + (u_bah3 + .6 - T_B - .3) / (NM - 1) + .15
    ct.append(dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/marinero.png", u=a_, v=b_, alto=3.0, t0=ta, t1=tb,
                   elev=[[ta, 0], [ta + .35, 1]], sale=[[0, 0]], op=[[ta, 1], [tb - .2, 1], [tb, 0]], dy=.03, semilla=801 + i,
                   **({"estrella": True} if i == 0 else {})))
    ct.append(dict(tipo="nova", u=a_, v=b_, radio=2.6, t0=ta, t1=ta + .9, cada=2.0, color="#8ad0ff", intensidad=14))
# «hablas con Pix, aceptas la misión»: pergamino que se estampa · «vuelves por el mismo camino»: ruta de regreso en azul
PERG = off(PIX_P, 3.4, 0)
ct += [dict(tipo="nova", u=PIX_P[0], v=PIX_P[1], radio=2.6, t0=u_hab, t1=u_hab + 1.0, cada=2.0, color=OR_T, intensidad=16),
       dict(tipo="lamina", imagen=icono_grande("inv_scroll_03"), u=PERG[0], v=PERG[1], ancho=2.0, giro=-6, t0=u_ace - .1, dur=.5, alto=3.4,
            dy=.2, borde="#c9a24a", op=[[u_ace - .15, 0], [u_ace - .1, 1], [u_bol - .3, 1], [u_bol + .3, 0]]),
       LET(u_ace, u_mis4 + 1.2, PERG, "MISION ACEPTADA", dy=5.6, px=26),
       dict(tipo="ruta", ruta=list(reversed(MAR_R)), t0=u_vuel - .1, dur=2.4, color="#6ab8ff", borde="#0a1a3a", ancho=.30, guion=1.0, hueco=.55,
            dy=.1, op=[[u_vuel - .15, 1], [u_alas, 1], [u_alas + .6, 0]]),
       flecha(BOTIN, TRINQ, u_mism, "#bfe4ff", dur=1.6, ancho=1.0, arco=6.0, curva=.1, op=[[u_via + 1.0, 1], [u_via + 1.8, 0]]),
       LET(u_via, u_reg + 1.2, [.52, .60], "VIAJE DE VUELTA", dy=4.6, px=24),
       dict(tipo="sello", u=BOTIN[0], v=BOTIN[1], radio=3.2, color="#6ad06a", t0=u_log - .05, dur=.7, gira=-3, semilla=33,
            op=[[u_log - .1, 0], [u_log - .05, 1], [u_tar + .2, 1], [u_tar + .9, 0]]),
       LET(u_log, u_tar + .6, BOTIN, "LOGISTICA GOBLIN", dy=6.4, px=28)]
# «limpiar las tres alas de La Masacre en grupo de cinco»: tres sellos (E/O/N) + cinco sellos de grupo
ALAS_T = [off(MASA_T, 1.8, .5), off(MASA_T, -1.8, .5), off(MASA_T, 0, -1.8)]
for i, (p, col) in enumerate(zip(ALAS_T, ("#b46aff", "#7fe0a0", "#6ab8ff"))):
    t = u_alas - .1 + i * .3
    ct += [dict(tipo="sello", u=p[0], v=p[1], radio=1.2, color=col, t0=t, dur=.5, gira=3, semilla=40 + i,
                op=[[t - .05, 0], [t, 1], [u_rec - .2, 1], [u_rec + .5, 0]]),
           dict(tipo="nova", u=p[0], v=p[1], radio=2.0, t0=t, t1=t + 1.0, cada=2.0, color=col, intensidad=18)]
for i in range(5):
    p = off(MASA_T, -3.6 + 1.8 * i, 4.2)
    t = u_gru - .1 + i * .08
    ct.append(dict(tipo="sello", u=p[0], v=p[1], radio=.55, color=OR_T, t0=t, dur=.4, gira=3, semilla=50 + i,
                   op=[[t - .05, 0], [t, 1], [u_rec - .2, 1], [u_rec + .5, 0]]))
ct.append(LET(u_lim, u_cin + 1.0, MASA_T, "3 ALAS · GRUPO DE 5", sub="La Masacre", dy=5.4, px=26))
# «Bolsa Undermine… pepita, gema, collar, anillo»: la bolsa del juego suelta sus 4 objetos uno por uno
BOLSA = off(BOTIN, -1.0, -6.5)
OBJ = [("inv_ore_gold_01", "PEPITA DE ORO", u_pep, "#e0b84a"), ("inv_misc_gem_crystal_01", "GEMA DE CUARZO", u_gem, "#bfe4ff"),
       ("inv_jewelry_necklace_04", "COLLAR DE PLATA", u_col, "#d0d8e0"), ("inv_jewelry_ring_03", "ANILLO DE ORO", u_ani, "#e0b84a")]
ct += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bag_10"), u=BOLSA[0], v=BOLSA[1], ancho=2.6, giro=0, t0=u_bol - .2, dur=.6, alto=3.8,
            dy=.25, borde="#c9a24a", op=[[u_bol - .25, 0], [u_bol - .2, 1], [u_ven + 2.6, 1], [u_ven + 3.2, 0]]),
       LET(u_bol - .1, u_und + 1.6, BOLSA, "BOLSA UNDERMINE", dy=7.2, px=28),
       dict(tipo="nova", u=BOLSA[0], v=BOLSA[1], radio=3.0, t0=u_und, t1=u_und + 1.2, cada=2.0, color=OR_T, intensidad=20)]
for i, (ico, nom, t, col) in enumerate(OBJ):
    p = off(BOLSA, -4.2 + 2.8 * i, 3.0)
    ct += [dict(tipo="lamina", imagen=icono_grande(ico), u=p[0], v=p[1], ancho=1.7, giro=i * 5 - 8, t0=t - .1, dur=.5, alto=2.8 + (i % 2) * .6,
                dy=.2, borde=col, op=[[t - .15, 0], [t - .1, 1], [u_ven + 2.6, 1], [u_ven + 3.2, 0]]),
           polvo(t - .1, .4, u=p[0], v=p[1], radio=.007, n=10, trozos=0, tam=.5, vel=.5, sube=.4, color=col, semilla=860 + i),
           LET(t - .05, t + 1.5, p, nom, dy=5.0 + (i % 2) * .8, px=22)]
# «todo se vende… una vez por semana»: monedas y calendario de 7 puntos que se encienden uno a uno
CAL = off(BOLSA, 0, 7.0)
ct.append(dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=CAL[0], v=CAL[1], ancho=2.0, giro=0, t0=u_ven - .1, dur=.5, alto=2.6,
               dy=.25, borde="#c9a24a", op=[[u_ven - .15, 0], [u_ven - .1, 1], [u_avi - .3, 1], [u_avi + .3, 0]]))
for i in range(7):
    p = off(CAL, -4.5 + 1.5 * i, 2.4)
    t = u_oro6 + i * .17
    col = ROJO if i == 6 else OR_T
    ct.append(dict(tipo="sello", u=p[0], v=p[1], radio=.5, color=col, t0=t, dur=.35, gira=3, semilla=900 + i,
                   op=[[t - .05, 0], [t, 1], [u_avi - .3, 1], [u_avi + .3, 0]]))
ct += [LET(u_cif, u_sin + .8, CAL, "1 VEZ POR SEMANA", sub="sin cifra fija", dy=5.6, px=26),
       LET(u_sin, u_nor + 1.0, off(CAL, 0, 5), "SIN QUITARLE NADA AL FARMEO", dy=4.2, px=22)]
# ★ «el reinicio semanal se la lleva… Pix ni se despide»: el pergamino de Pix se rompe en ceniza roja y Pix se desvanece
PERG2 = off(PIX_P, 3.4, 1.0)
ct += [dict(tipo="lamina", imagen=icono_grande("inv_scroll_03"), u=PERG2[0], v=PERG2[1], ancho=2.0, giro=-6, t0=u_mis7 - .1, dur=.5, alto=3.2,
            dy=.2, borde="#c9a24a", op=[[u_mis7 - .15, 0], [u_mis7 - .1, 1], [u_rei8 + 1.0, 1], [u_rei8 + 1.6, 0]]),
       LET(u_ter, u_bor + 1.2, PERG2, "SIN TERMINAR", dy=5.6, px=26),
       dict(tipo="nova", u=PERG2[0], v=PERG2[1], radio=3.4, t0=u_rei7, t1=u_rei7 + 1.2, cada=.9, color=ROJO, intensidad=24,
            estrella=True),
       dict(tipo="sello", u=BOTIN[0], v=BOTIN[1], radio=4.2, color=ROJO, t0=u_rei7 - .1, dur=.6, gira=-3, semilla=95,
            op=[[u_rei7 - .15, 0], [u_rei7 - .1, 1], [u_lle + 1.2, 1], [u_lle + 1.8, 0]]),
       LET(u_rei7 - .05, u_ace7 + .6, BOTIN, "REINICIO SEMANAL", dy=7.0, px=30),
       polvo(u_lle - .3, 1.3, u=PERG2[0], v=PERG2[1], radio=.012, n=50, trozos=12, tam=1.2, vel=1.2, sube=1.0, color="#7a1a10", semilla=91),
       LET(u_lle, u_des + .6, off(PERG2, 0, 3), "SE LA LLEVA", dy=5.0, px=26)]

camt = [dict(t=TU0, u=MASA_T[0] + .02, v=MASA_T[1] - .01, dist=30, incl=56, giro=270),                 # sobre Feralas
        dict(t=u_mas + .5, u=MASA_T[0] + .03, v=MASA_T[1], dist=26, incl=50, giro=262),
        dict(t=u_emp + .3, u=MASA_T[0] + .08, v=MASA_T[1] + .02, dist=34, incl=54, giro=256),
        dict(t=u_mar + .8, u=.44, v=.56, dist=60, incl=66, giro=248),                                  # alejamiento: se ven los dos continentes
        dict(t=u_pix + .6, u=.64, v=.68, dist=50, incl=62, giro=240),
        dict(t=u_bah + .7, u=BOTIN[0] - .02, v=BOTIN[1] - .03, dist=26, incl=50, giro=232),            # Pix en la bahía
        dict(t=u_ext + .5, u=BOTIN[0] - .04, v=BOTIN[1] - .06, dist=34, incl=52, giro=228),
        dict(t=u_est + .8, u=.54, v=.58, dist=62, incl=68, giro=222),                                  # todo el sur: Kalimdor y Reinos del Este
        dict(t=u_rut + .3, u=.26, v=.42, dist=62, incl=56, giro=214),                                   # arranca la ruta
        dict(t=u_vue + .6, u=.22, v=.36, dist=44, incl=54, giro=206),                                   # vuelo a Baldíos
        dict(t=u_pu3 + .4, u=TRINQ[0] + .04, v=TRINQ[1] + .04, dist=40, incl=54, giro=198),
        dict(t=u_bar + .6, u=.46, v=.54, dist=54, incl=62, giro=190),                                   # barco cruzando el mar
        dict(t=u_bah3 + .6, u=.66, v=.72, dist=44, incl=54, giro=182),
        dict(t=u_hab + .5, u=BOTIN[0] - .02, v=BOTIN[1] - .04, dist=22, incl=48, giro=174),            # hablas con Pix
        dict(t=u_vuel + .8, u=.54, v=.58, dist=58, incl=66, giro=166),
        dict(t=u_log + .4, u=.42, v=.52, dist=60, incl=66, giro=160),
        dict(t=u_tar + .6, u=MASA_T[0] + .03, v=MASA_T[1] + .02, dist=30, incl=52, giro=152),          # salto a Feralas
        dict(t=u_alas + .5, u=MASA_T[0] + .01, v=MASA_T[1] + .03, dist=22, incl=50, giro=146),
        dict(t=u_rec + .5, u=BOLSA[0] + .03, v=BOLSA[1] - .02, dist=62, incl=56, giro=138),            # viaja de vuelta a la bahía
        dict(t=u_und + .5, u=BOLSA[0], v=BOLSA[1] - .01, dist=22, incl=50, giro=130),                  # la bolsa
        dict(t=u_col + .3, u=BOLSA[0] + .01, v=BOLSA[1], dist=20, incl=48, giro=124),
        dict(t=u_ven + .6, u=CAL[0], v=CAL[1], dist=24, incl=50, giro=118),
        dict(t=u_vez + .5, u=CAL[0], v=CAL[1] - .01, dist=22, incl=48, giro=112),
        dict(t=u_avi + .6, u=PERG2[0], v=PERG2[1] + .01, dist=20, incl=46, giro=106),              # el aviso
        dict(t=u_rei7 + .5, u=BOTIN[0], v=BOTIN[1] - .02, dist=24, incl=48, giro=100),
        dict(t=u_lle + .5, u=PERG2[0], v=PERG2[1], dist=22, incl=48, giro=96),
        dict(t=TU1 - 2.6, u=.50, v=.56, dist=58, incl=64, giro=92),
        dict(t=TU1, u=.50, v=.56, dist=60, incl=66, giro=90)]                                          # sale al papel
EST_T = ["«al otro lado del mar» → olas de luz azul cruzan el mar de Kalimdor a los Reinos del Este mientras la cámara se aleja → principio 2",
         "«tomas el barco» → un marinero del juego navega la ruta de mar dejando estela de olas, de Trinquete a Bahía del Botín → principio 2",
         "«el reinicio se la lleva» → el pergamino de Pix se rompe en ceniza roja bajo un aro de «REINICIO SEMANAL» → principio 7"]
toma("tue_1", TU0, TU1, ct, camt, sol=[-35, 72, 25], desenfoque=8, focoRango=.2, estrella=EST_T,
     anclas=dict(masacre=[*MASA_T, 1.0], pix=[*PIX_P, 1.5], botin=[*BOTIN, 1.5], trinquete=[*TRINQ, 1.0], bolsa=[*BOLSA, 1.5]))
HUECOS["tue_1"] = [[round(u_hab - .2, 2), round(u_hab + 3.6, 2), "hablar con Pix Xizzix en Bahía del Botín y aceptar la misión semanal"],
                   [round(u_bar + .1, 2), round(u_bar + 3.9, 2), "el barco de Trinquete a Bahía del Botín cruzando el mar"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
