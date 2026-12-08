# ======================================================================= peste_1 · TIERRAS DE LA PESTE DEL ESTE: llegar, la Capilla y Zul'Mashar (farmeo 10)
# Papel peste_norte (mapa M del norte de los Reinos del Este, plano) + losa de la Peste del Este con su mapa M (Stratholme,
# Zul'Mashar, Mano de Tyr…). Forma PROPIA: la cámara arranca SOBRE EL MAR del oeste mirando al este (giro −70: la tierra
# aparece al frente como desde el barco), la Peste «se enferma» al llegar (P7: el papel se desatura y la losa sube con
# glow verde y niebla verde, P6) y el único 3D grande es el DIORAMA de la zona (§3.3, con la textura de la losa: §3.3.2) al
# entrar a Zul'Mashar, con órbita en sentido CONTRARIO a cuna_1 (20 → −16) y centrada en el borde norte. Dirección por frase:
#  «cruzamos el mar» → ruta punteada por el mar desde el borde oeste; el papel pierde color al tocar tierra (P7)
#  «Tierras de la Peste del Este» → la losa sube con glow verde enfermizo y niebla verde (P6)
#  «esquina noreste» → sello en la esquina NE de la losa · «encima de las Tierras del Interior» → flecha que sube del
#    Interior (sello) a la Peste
#  «Desde Kalimdor… barco o zepelín de tu facción» → dos rutas por el mar: AZUL con el estandarte de la Alianza (al sur, hacia
#    Menethil) y ROJA con el de la Horda (a Tirisfal) · «vuelas hasta la Capilla» → dos vuelos con grifo y wyvern que caen en
#    la Capilla · «se vende y se repara» → moneda y martillo del juego
#  «Farmeo diez: el campamento de Zul'Mashar» → BRASA en Zul'Mashar, la losa se hunde y la zona sube en DIORAMA (niebla verde,
#    árboles secos) · «Mossflayer Shadowhunter… Cannibal» → los dos trols se despliegan de pie con su nombre · «ocho enemigos» →
#    seis más alrededor del poblado (8) y el diorama baja
#  «siete de cada diez sueltan tela rúnica» → diez marcas, siete se encienden + Tela rúnica · «casi tres de plata» → moneda +
#    flecha al vendedor de la Capilla
#  ★ «Ocho trols, una vuelta, y otra vez» → ocho cráneos en corro y la ruta de farmeo se dibuja DOS veces sobre el mismo bucle
#    (la segunda en oro, más rápida)
#  «no te acerques todavía a Tyr's Hand, al sureste» → sello rojo con columna en Tyr's Hand y flecha roja cortada ·
#    «fama de punto de oro» → halo dorado y monedas · «la fama no paga» → el halo se apaga a gris y las monedas caen
# Posiciones APROXIMADAS: Zul'Mashar, Capilla y Tyr's Hand medidas a ojo sobre los íconos del mapa M de la losa (Capilla sin
# rótulo en ese mapa); Tierras del Interior, Tirisfal y la costa de Menethil, a ojo sobre el papel.
P0, P1 = 952.5, 1015.0
(MX0, MY0), (MX1, MY1) = RZM["zonas"]["peste_este"]["rect"]
(NX0, NY0), (NX1, NY1) = RECTS["peste_norte"]["rect"]


def MP(fu, fv):
    """fracción del mapa M de la Peste del Este → u,v del papel peste_norte."""
    x, y = MX0 + fu * (MX1 - MX0), MY0 + fv * (MY1 - MY0)
    return [round((x - NX0) / (NX1 - NX0), 4), round((y - NY0) / (NY1 - NY0), 4)]


p_mar, p_pes, p_esq, p_nor, p_rei, p_enc, p_int = (
    W("peste_1_0", "mar"), W("peste_1_0", "Peste"), W("peste_1_0", "esquina"), W("peste_1_0", "noreste"), W("peste_1_0", "Reinos"),
    W("peste_1_0", "encima"), W("peste_1_0", "Interior"))
q_kal, q_bar, q_zep, q_rei, q_vue, q_cap, q_luz, q_ven, q_rep = (
    W("peste_1_1", "Kalimdor"), W("peste_1_1", "barco"), W("peste_1_1", "zepelin"), W("peste_1_1", "Reinos"), W("peste_1_1", "vuelas"),
    W("peste_1_1", "Capilla"), W("peste_1_1", "Luz"), W("peste_1_1", "vende"), W("peste_1_1", "repara"))
r_farm, r_camp, r_zul, r_pob, r_trol, r_nor, r_sha, r_can, r_niv, r_nue = (
    W("peste_1_2", "Farmeo"), W("peste_1_2", "campamento"), W("peste_1_2", "Zul"), W("peste_1_2", "poblado"), W("peste_1_2", "trol"),
    W("peste_1_2", "norte"), W("peste_1_2", "Shadowhunter"), W("peste_1_2", "Cannibal"), W("peste_1_2", "nivel"), W("peste_1_2", "nueve"))
s_och, s_sie, s_tel, s_run, s_mue, s_tre, s_pla, s_ven, s_och2, s_tro, s_vue, s_otr, s_vez = (
    W("peste_1_3", "ocho"), W("peste_1_3", "siete"), W("peste_1_3", "tela"), W("peste_1_3", "runica"), W("peste_1_3", "muerte"),
    W("peste_1_3", "tres"), W("peste_1_3", "plata"), W("peste_1_3", "vendedor"), W("peste_1_3", "ocho", 1), W("peste_1_3", "trols"),
    W("peste_1_3", "vuelta"), W("peste_1_3", "otra"), W("peste_1_3", "vez"))
u_acer, u_tyr, u_sur, u_fama, u_oro, u_fama2, u_paga = (
    W("peste_1_4", "acerques"), W("peste_1_4", "Tyr"), W("peste_1_4", "sureste"), W("peste_1_4", "fama"), W("peste_1_4", "oro"),
    W("peste_1_4", "fama", 1), W("peste_1_4", "paga"))

ZM0, CAP0, TYR0, NE0 = MP(.725, .14), MP(.815, .585), MP(.87, .80), MP(.80, .26)
VERDE_P, NIEBLA_P, AZUL_A, ROJO_H = "#9be06a", "#8fbf6a", "#5aa8ff", "#ff4a32"
t0D, tVD, t1D = r_camp, r_pob, s_och + .6                          # diorama: «campamento» → «poblado» → «ocho enemigos»
L_ = lambda t: round(t - P0, 3)                                     # para las claves que toma() no pasa a local
losaP, POLP = ZONA("peste_norte", "peste_este", [(p_pes - .1, t0D - 1.6), (t1D + 1.2, P1 - 1.6)], puntos=[ZM0, CAP0, TYR0, NE0])
ZM, CAP, TYR, NE = (adentro(POLP, p) for p in (ZM0, CAP0, TYR0, NE0))
losaP[0].update(brillo=VERDE_P, brilloAncho=2.6, tinte="#b4d68a", tinteK=.22, gris=.18)
INT, TIR, MENE = [.655, .64], [.375, .41], [.40, .955]              # Tierras del Interior, Tirisfal, costa de Menethil (a ojo)
MAR_O = [.06, .58]

pp = [PAPEL("peste_norte", gris=[[P0, .28], [t0D - .7, .28], [t0D - .3, 0], [t1D + 1.3, 0], [t1D + 2.1, .28]],
            sat=[[P0, 1], [p_mar, 1], [p_pes + .4, .6], [t0D - .7, .6], [t0D - .3, 1], [t1D + 1.3, 1], [t1D + 2.1, .6], [P1 - 1.6, .6], [P1, .85]])]
pp += losaP
# «cruzamos el mar» → ruta punteada por el mar del oeste hasta la costa de Tirisfal
RUTA_M = [MAR_O, [.16, .52], [.27, .46], [.33, .44]]
pp += [dict(tipo="ruta", ruta=RUTA_M, t0=P0 + .3, dur=p_pes - P0 - .2, color="#e9f4ff", borde="#1c2a3a", ancho=.26, guion=.7, hueco=.5, dy=.12,
            op=[[P0 + .2, 1], [p_rei, 1], [p_rei + .8, 0]]),
       LET(P0 + .4, p_pes - .3, [.17, .52], "CRUZAMOS EL MAR", sub="de Kalimdor a los Reinos del Este", dy=3.6, px=28)]
# «Tierras de la Peste del Este» → (la losa sube con glow verde) + niebla verde sobre la losa (P6) + luz verdosa
pp += [dict(tipo="niebla", n=44, poligono=POLP, color=NIEBLA_P, tam=6, alto=1.4, deriva=[.0025, .001], semilla=77,
            op=[[p_pes, 0], [p_pes + 1.6, .3], [t0D - 1.6, .3], [t0D, .34], [t1D + 1.0, .34], [t1D + 2.0, .26], [P1 - 1.8, .26], [P1 - .6, 0]]),
       dict(tipo="luz", color="#b6ff8a", xyz=xyz(MP(.5, .45), 7.0), dist=40, decae=1.2, intensidad=[[P0, 0], [p_pes + .3, 0], [p_pes + 1.5, 10], [P1 - 1.6, 10], [P1, 0]])]
# «esquina noreste» → sello en la esquina NE · «encima de las Tierras del Interior» → sello en el Interior y flecha que sube
pp += [dict(tipo="sello", u=NE[0], v=NE[1], radio=2.2, color=VERDE_P, t0=p_esq - .05, dur=.6, gira=3, semilla=301,
            op=[[p_esq - .1, 0], [p_esq, 1], [q_kal, 1], [q_kal + .6, 0]]),
       LET(p_nor - .1, p_enc - .2, NE, "ESQUINA NORESTE", sub="de los Reinos del Este", dy=4.2, px=26),
       dict(tipo="sello", u=INT[0], v=INT[1], radio=3.0, color="#e9d29a", t0=p_enc - .05, dur=.6, gira=-3, semilla=302,
            op=[[p_enc - .1, 0], [p_enc, 1], [q_bar, 1], [q_bar + .6, 0]]),
       flecha(INT, MP(.42, .9), p_enc + .1, VERDE_P, dur=1.0, ancho=1.1, arco=2.2, curva=.05, op=[[q_bar, 1], [q_bar + .6, 0]]),
       LET(p_int - .2, q_bar - .2, INT, "TIERRAS DEL INTERIOR", sub="la Peste queda encima", dy=3.8, px=26)]
# «Desde Kalimdor… barco o zepelín de tu facción» → dos rutas por el mar con el estandarte de cada facción
RUTA_A = [[.03, .80], [.14, .86], [.28, .93], MENE]
RUTA_H = [[.03, .30], [.15, .30], [.27, .36], TIR]
pp += [LET(q_kal - .1, q_bar - .2, [.07, .55], "DESDE KALIMDOR", dy=3.4, px=28),
       dict(tipo="ruta", ruta=RUTA_A, t0=q_bar - .1, dur=1.6, color=AZUL_A, borde="#0c1a30", ancho=.3, guion=.8, hueco=.5, dy=.12,
            op=[[q_bar - .1, 1], [q_vue + 1.4, 1], [q_vue + 2.0, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_bannerpvp_02"), u=RUTA_A[1][0], v=RUTA_A[1][1], ancho=2.8, giro=-6, t0=q_bar - .1, dur=.5,
            alto=2.6, dy=.2, borde=AZUL_A, op=[[q_bar - .15, 0], [q_bar, 1], [q_vue + 1.2, 1], [q_vue + 1.8, 0]]),
       LET(q_bar - .05, q_vue - .1, RUTA_A[1], "BARCO", sub="Alianza", dy=4.6, px=26),
       dict(tipo="ruta", ruta=RUTA_H, t0=q_zep - .1, dur=1.6, color=ROJO_H, borde="#300c0a", ancho=.3, guion=.8, hueco=.5, dy=.12,
            op=[[q_zep - .1, 1], [q_vue + 1.4, 1], [q_vue + 2.0, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_bannerpvp_01"), u=RUTA_H[1][0], v=RUTA_H[1][1], ancho=2.8, giro=6, t0=q_zep - .1, dur=.5,
            alto=2.6, dy=.2, borde=ROJO_H, op=[[q_zep - .15, 0], [q_zep, 1], [q_vue + 1.2, 1], [q_vue + 1.8, 0]]),
       LET(q_zep - .05, q_vue - .1, RUTA_H[1], "ZEPELÍN", sub="Horda", dy=4.6, px=26),
       dict(tipo="nova", u=MENE[0], v=MENE[1], radio=2.6, t0=q_rei - .1, t1=q_rei + 1.0, cada=2.0, color=AZUL_A, intensidad=18),
       dict(tipo="nova", u=TIR[0], v=TIR[1], radio=2.6, t0=q_rei, t1=q_rei + 1.1, cada=2.0, color=ROJO_H, intensidad=18)]
# «luego vuelas hasta la Capilla de la Esperanza de la Luz» → dos vuelos (grifo y wyvern) que caen en la Capilla
V_A, V_H = [(MENE[0] + CAP[0]) / 2 - .02, (MENE[1] + CAP[1]) / 2 + .04], [(TIR[0] + CAP[0]) / 2, (TIR[1] + CAP[1]) / 2 - .06]
pp += [flecha(MENE, CAP, q_vue - .1, AZUL_A, dur=1.4, ancho=.5, arco=4.0, curva=-.08, op=[[q_ven, 1], [q_ven + .6, 0]]),
       flecha(TIR, CAP, q_vue + .1, ROJO_H, dur=1.4, ancho=.5, arco=4.0, curva=.08, op=[[q_ven, 1], [q_ven + .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("ability_mount_gryphon_01"), u=V_A[0], v=V_A[1], ancho=1.8, giro=-8, t0=q_vue, dur=.5,
            alto=3.2, dy=.2, borde=AZUL_A, op=[[q_vue - .05, 0], [q_vue + .1, 1], [q_luz, 1], [q_luz + .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("ability_mount_wyvern_01"), u=V_H[0], v=V_H[1], ancho=1.8, giro=8, t0=q_vue + .2, dur=.5,
            alto=3.2, dy=.2, borde=ROJO_H, op=[[q_vue + .15, 0], [q_vue + .3, 1], [q_luz, 1], [q_luz + .6, 0]]),
       dict(tipo="sello", u=CAP[0], v=CAP[1], radio=2.0, color="#ffe9a0", t0=q_cap - .05, dur=.6, gira=2, haz=5, semilla=311,
            op=[[q_cap - .1, 0], [q_cap, 1], [r_farm + .4, 1], [r_farm + 1.0, 0]]),
       dict(tipo="nova", u=CAP[0], v=CAP[1], radio=3.4, t0=q_cap, t1=q_luz + 1.0, cada=1.4, color="#ffe9a0", intensidad=22),
       LET(q_cap - .1, r_farm - .2, CAP, "CAPILLA DE LA ESPERANZA", sub="de la Luz", dy=5.2, px=26)]
# «donde se vende y se repara» → moneda y martillo del juego junto a la Capilla
VEN, REP = off(CAP, -3.2, 2.6), off(CAP, 3.0, 2.8)
pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_03"), u=VEN[0], v=VEN[1], ancho=1.7, giro=-6, t0=q_ven - .1, dur=.5,
            alto=2.4, dy=.2, borde="#c9a24a", op=[[q_ven - .15, 0], [q_ven, 1], [r_farm + .4, 1], [r_farm + 1.0, 0]]),
       LET(q_ven - .05, r_farm - .2, VEN, "VENDER", dy=3.8, px=24),
       dict(tipo="lamina", imagen=icono_grande("trade_blacksmithing"), u=REP[0], v=REP[1], ancho=1.7, giro=6, t0=q_rep - .1, dur=.5,
            alto=2.4, dy=.2, borde="#c9a24a", op=[[q_rep - .15, 0], [q_rep, 1], [r_farm + .4, 1], [r_farm + 1.0, 0]]),
       LET(q_rep - .05, r_farm - .2, REP, "REPARAR", dy=3.8, px=24)]
# «Farmeo diez: el campamento de Zul'Mashar» → BRASA en Zul'Mashar; la losa se hunde y la zona sube en DIORAMA (§3.3.2)
pp += [dict(tipo="brasa", u=ZM[0], v=ZM[1], dy=.9, tam=2.4, luz=28,
            int=[[L_(r_farm), 0], [L_(r_farm + .5), .15], [L_(t0D - .6), .5], [L_(t0D), 1.6], [L_(t0D + 1.0), .7], [L_(t0D + 2.4), .2], [L_(tVD + 1.0), 0]]),
       dict(tipo="ambiente",
            niebla=dict(color="#6f9a5a", densidad=[[L_(t0D - .5), 0], [L_(t0D + 1.5), .011], [L_(t1D + .3), .011], [L_(t1D + 1.2), 0]]),
            relleno=dict(arriba="#a8e080", abajo="#1a2410", int=[[L_(t0D - .5), 0], [L_(t0D + 1.5), .35], [L_(t1D + .3), .35], [L_(t1D + 1.2), 0]])),
       dict(tipo="diorama", caja=[.5843, .2363, .8262, .5230], poligono=POLP, textura=f"{R}/atlas/papel/peste_norte_losas.jpg",
            altura=f"{R}/atlas/papel/peste_dio_alt.png", pintura=f"{R}/atlas/papel/peste_dio_pin.png", aguaMapa=f"{R}/atlas/papel/peste_dio_agua.png",
            alto=2.8, zocalo=.6, estratos=1.6, roca="#5e4638", agua="#4f6a3a", sueloSuave=True, tinte="#cfe0b0",
            arboles=dict(n=360, tam=.38, semilla=23, coniferas=.25, color="#4a3d36", color2="#665a36"),
            relieve=[[t0D, 0], [t0D + .5, .35], [t0D + 1.5, .55], [tVD + .5, 1], [t1D + .3, 1], [t1D + 1.0, 0]],
            pinturaK=[[t0D, 0], [t0D + 1.5, .2], [tVD + .5, 1], [t1D + .3, 1], [t1D + .9, 0]],
            op=[[t0D - .45, 0], [t0D - .4, 1], [t1D + 1.1, 1], [t1D + 1.15, 0]]),
       polvo(t0D, 1.4, area=[.5843, .2363, .8262, .5230], areaPol=POLP, n=90, trozos=30, tam=2.0, vel=1.8, sube=1.8, color="#b8c8a0", semilla=17)]
pp += [LET(r_pob - .1, r_sha - .3, off(ZM, 0, -1.0), "POBLADO TROL", sub="al norte de la zona", dy=4.6, px=28)]
# «Mossflayer Shadowhunter y Mossflayer Cannibal» → los dos trols de pie, cada uno en su sitio · «ocho enemigos» → seis más
RC = off(ZM, -1.5, 2.2)                                             # centro del corro (el borde norte de la losa corta al este)
TROLS = [(adentro(POLP, off(RC, -2.0, -.4)), "trol_sombra", r_sha - .1), (adentro(POLP, off(RC, 2.0, -.2)), "trol_canibal", r_can - .1)]
ANILLO = [adentro(POLP, off(RC, 4.0 * math.cos(a), 2.3 * math.sin(a))) for a in [math.radians(x) for x in (200, 250, 300, 340, 20, 140)]]
for k, p in enumerate(ANILLO):
    TROLS.append((p, "trol_sombra" if k % 2 else "trol_canibal", s_och - .1 + k * .12))
for k, (p, img, t) in enumerate(TROLS):
    pp += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/{img}.png", u=p[0], v=p[1], alto=2.6 if k < 2 else 2.0, t0=t, t1=t1D + 1.0,
                elev=[[t, 0], [t + .45, 1], [t1D + .2, 1], [t1D + .8, 0]], op=[[t, 1], [t1D + .5, 1], [t1D + .9, 0]], dy=.03, semilla=900 + k)]
pp += [LET(r_sha - .05, r_niv - .2, TROLS[0][0], "MOSSFLAYER SHADOWHUNTER", dy=3.8, px=24),
       LET(r_can - .05, r_niv + 1.4, TROLS[1][0], "MOSSFLAYER CANNIBAL", dy=3.8, px=24),
       LET(r_niv - .1, s_och - .2, off(RC, 0, 3.4), "NIVEL 57-59", dy=2.6, px=30),
       LET(s_och - .05, t1D + .5, off(RC, 0, 3.4), "8 ENEMIGOS", dy=2.6, px=30)]
# «siete de cada diez sueltan tela rúnica» → diez marcas, siete se encienden + la Tela rúnica del juego
MARC = [off(ZM, -4.5 + k, 5.6) for k in range(10)]
for k, p in enumerate(MARC):
    t = s_sie + .05 + k * .1
    pp += [dict(tipo="sello", u=p[0], v=p[1], radio=.42, color="#c08aff" if k < 7 else "#7a7a7a", t0=t, dur=.4, gira=2, semilla=320 + k,
                op=[[t - .05, 0], [t, 1 if k < 7 else .45], [s_ven, 1 if k < 7 else .45], [s_ven + .6, 0]])]
RUNA = adentro(POLP, off(ZM, 2.0, 8.6))
pp += [LET(s_sie - .05, s_mue - .2, off(ZM, 0, 5.6), "7 DE CADA 10", dy=2.2, px=28),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_purplefire_01"), u=RUNA[0], v=RUNA[1], ancho=1.9, giro=6, t0=s_tel - .1, dur=.5,
            alto=2.6, dy=.2, borde="#c08aff", op=[[s_tel - .15, 0], [s_tel, 1], [s_ven + .4, 1], [s_ven + 1.0, 0]])]
# «cada muerte deja casi tres de plata con el vendedor» → moneda de plata y flecha al vendedor de la Capilla
PLATA = adentro(POLP, off(ZM, -5.0, 8.6))
pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_03"), u=PLATA[0], v=PLATA[1], ancho=1.8, giro=-6, t0=s_tre - .1, dur=.5,
            alto=2.6, dy=.2, borde="#c9c9d0", op=[[s_tre - .15, 0], [s_tre, 1], [s_och2, 1], [s_och2 + .6, 0]]),
       LET(s_pla - .1, s_och2 - .2, PLATA, "~3 DE PLATA", sub="por muerte", dy=4.0, px=28),
       flecha(ZM, CAP, s_ven - .1, "#e0e0ea", dur=1.1, ancho=.9, arco=3.0, curva=.1, op=[[s_och2, 1], [s_och2 + .6, 0]]),
       dict(tipo="nova", u=CAP[0], v=CAP[1], radio=3.0, t0=s_ven + .8, t1=s_ven + 1.8, cada=2.0, color="#e0e0ea", intensidad=18)]
# ★ «Ocho trols, una vuelta, y otra vez» → ocho cráneos en corro y la ruta de farmeo se dibuja DOS veces sobre el mismo bucle
CORRO = [adentro(POLP, off(RC, 3.6 * math.cos(a), 2.2 * math.sin(a) + .2)) for a in [math.radians(-90 + 45 * k) for k in range(8)]]
for k, p in enumerate(CORRO):
    t = s_och2 + k * .06
    pp += [dict(tipo="sello", u=p[0], v=p[1], radio=.6, color=ROJO, t0=t, dur=.4, gira=-2, semilla=340 + k,
                op=[[t - .05, 0], [t, 1], [u_acer, 1], [u_acer + .6, 0]])]
pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_bone_humanskull_01"), u=RC[0], v=RC[1], ancho=1.6, giro=0,
            t0=s_tro - .1, dur=.4, alto=2.2, dy=.2, borde=ROJO, op=[[s_tro - .15, 0], [s_tro, 1], [u_acer, 1], [u_acer + .6, 0]]),
       LET(s_tro - .05, s_vue - .2, RC, "8 TROLS", dy=3.8, px=30)]
BUCLE = CORRO + [CORRO[0]]
pp += [dict(tipo="ruta", ruta=BUCLE, t0=s_vue - .1, dur=s_otr - s_vue, color="#f4e6c0", borde="#3a2410", ancho=.22, guion=.55, hueco=.4, dy=.12,
            estrella=True, op=[[s_vue - .1, 1], [u_acer + .2, 1], [u_acer + .8, 0]]),
       LET(s_vue - .05, s_otr - .1, off(RC, 0, 4.2), "UNA VUELTA", dy=3.4, px=26),
       dict(tipo="ruta", ruta=BUCLE, t0=s_otr - .05, dur=.9, color=ORO, borde="#3a2508", ancho=.3, guion=1.0, hueco=.4, dy=.16,
            estrella=True, op=[[s_otr - .05, 1], [u_acer + .2, 1], [u_acer + .8, 0]]),
       LET(s_otr - .05, u_acer - .1, off(RC, 0, 4.2), "Y OTRA VEZ", dy=3.4, px=28),
       dict(tipo="nova", u=RC[0], v=RC[1], radio=4.4, t0=s_vez + .2, t1=s_vez + 1.0, cada=2.0, color=ORO, intensidad=20)]
# «no te acerques todavía a Tyr's Hand, al sureste» → sello rojo con columna y flecha roja cortada desde Zul'Mashar
pp += [dict(tipo="sello", u=TYR[0], v=TYR[1], radio=2.4, color=ROJO, t0=u_tyr - .05, dur=.6, gira=-3, haz=4, semilla=351,
            op=[[u_tyr - .1, 0], [u_tyr, 1], [u_fama - .1, 1], [u_fama + .3, 0]]),
       LET(u_tyr - .1, u_fama2 - .2, TYR, "TYR'S HAND", sub="al sureste", dy=5.2, px=28),
       flecha(ZM, off(TYR, -2.0, -3.0), u_sur - .1, ROJO, dur=1.0, ancho=1.0, arco=2.4, curva=-.1, op=[[u_fama, 1], [u_fama + .6, 0]]),
       dict(tipo="nova", u=TYR[0], v=TYR[1], radio=3.4, t0=u_acer, t1=u_sur + 1.0, cada=1.2, color=ROJO, intensidad=22)]
# «fama de punto de oro» → halo dorado y monedas sobre Tyr's Hand · «la fama no paga» → el halo se apaga a gris
M1, M2, M3 = off(TYR, -2.6, -2.2), off(TYR, 0, -3.4), off(TYR, 2.6, -2.2)
pp += [dict(tipo="sello", u=TYR[0], v=TYR[1], radio=3.0, color=ORO, t0=u_fama - .05, dur=.6, gira=2, haz=6, semilla=352,
            op=[[u_fama - .1, 0], [u_fama, 1], [u_paga - .1, 1], [u_paga + .5, 0]]),
       dict(tipo="sello", u=TYR[0], v=TYR[1], radio=3.0, color="#8a8a8a", t0=u_paga - .1, dur=.5, gira=.5, semilla=353,
            op=[[u_paga - .15, 0], [u_paga + .4, .9], [P1 - 1.6, .9], [P1 - .9, 0]]),
       LET(u_fama - .05, u_fama2 - .2, off(TYR, -2.0, 3.0), "FAMA DE PUNTO DE ORO", dy=3.0, px=26)]
for k, (p, t) in enumerate([(M1, u_oro - .1), (M2, u_oro + .1), (M3, u_oro + .3)]):
    pp += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_01"), u=p[0], v=p[1], ancho=1.5, giro=-8 + 8 * k, t0=t, dur=.5,
                alto=2.6, dy=.2, borde="#c9a24a", op=[[t - .05, 0], [t + .1, 1], [u_paga - .1, 1], [u_paga + .5, 0]])]
pp += [polvo(u_paga, .8, u=TYR[0], v=TYR[1], radio=.02, n=30, trozos=8, tam=.8, vel=.8, sube=.5, color="#9a9a9a", semilla=361)]

# cámara: ARRANCA SOBRE EL MAR del oeste mirando al este (giro −70, como desde la cubierta), gira hacia el norte mientras la
# Peste enferma, abre a todo el norte para las dos rutas de facción, sigue el vuelo a la Capilla, baja a la brasa y orbita el
# diorama en sentido NEGATIVO (20 → −16), vuelve al mapa, recorre el corro de trols y termina cayendo al sureste, en Tyr's Hand
MIDZ = MP(.5, .5)
camp = [dict(t=P0, u=.12, v=.54, dist=34, incl=46, giro=-72),
        dict(t=p_mar + .4, u=.20, v=.50, dist=36, incl=46, giro=-66),
        dict(t=p_pes + .6, u=.42, v=.42, dist=56, incl=52, giro=-46),                       # la tierra aparece; la Peste sube
        dict(t=p_nor + .2, u=MIDZ[0], v=MIDZ[1], dist=50, incl=52, giro=-30),
        dict(t=p_enc + .3, u=(MIDZ[0] + INT[0]) / 2, v=(MIDZ[1] + INT[1]) / 2 + .02, dist=50, incl=54, giro=-22),
        dict(t=q_kal + .3, u=.36, v=.58, dist=70, incl=58, giro=-18),                        # abre: las dos rutas de facción
        dict(t=q_zep + .8, u=.30, v=.60, dist=74, incl=58, giro=-14),
        dict(t=q_vue + .6, u=.56, v=.56, dist=64, incl=56, giro=-10),                        # el vuelo cruza
        dict(t=q_cap + .4, u=CAP[0], v=CAP[1] + .03, dist=34, incl=52, giro=-6),
        dict(t=q_rep + .4, u=CAP[0], v=CAP[1] + .02, dist=30, incl=50, giro=-2),
        dict(t=r_farm + .5, u=ZM[0], v=ZM[1] + .04, dist=34, incl=56, giro=20),            # a la brasa
        dict(t=t0D, u=ZM[0], v=ZM[1] + .05, dist=33, incl=54, giro=18),
        dict(t=t0D + 1.5, u=RC[0], v=RC[1], dist=28, incl=44, giro=-4),             # diorama: incl < 45 con relieve > .5
        dict(t=tVD + .5, u=RC[0], v=RC[1] - .01, dist=25, incl=40, giro=-12),
        dict(t=r_can + .4, u=RC[0], v=RC[1] - .01, dist=24, incl=40, giro=-14),
        dict(t=t1D + .3, u=RC[0], v=RC[1], dist=25, incl=40, giro=-16),
        dict(t=t1D + 1.0, u=ZM[0], v=ZM[1] + .05, dist=30, incl=66, giro=4),               # vuelta rápida al mapa
        dict(t=s_tel + .3, u=ZM[0], v=ZM[1] + .07, dist=34, incl=60, giro=6),
        dict(t=s_pla + .3, u=ZM[0] - .01, v=ZM[1] + .06, dist=34, incl=58, giro=8),
        dict(t=s_tro + .3, u=RC[0], v=RC[1] + .01, dist=28, incl=56, giro=10),             # el corro de trols
        dict(t=s_vez + .4, u=RC[0], v=RC[1] + .01, dist=27, incl=58, giro=12),
        dict(t=u_tyr + .3, u=(ZM[0] + TYR[0]) / 2, v=(ZM[1] + TYR[1]) / 2 + .03, dist=44, incl=54, giro=18),
        dict(t=u_fama + .3, u=TYR[0], v=TYR[1] + .03, dist=30, incl=50, giro=22),          # cae al sureste
        dict(t=u_paga + .4, u=TYR[0], v=TYR[1] + .02, dist=28, incl=50, giro=24),
        dict(t=P1 - 1.4, u=MIDZ[0], v=MIDZ[1] + .02, dist=50, incl=56, giro=16),             # sale al papel
        dict(t=P1, u=.60, v=.50, dist=60, incl=58, giro=12)]
EST_P = ["«Ocho trols, una vuelta, y otra vez» → ocho cráneos en corro alrededor de Zul'Mashar y la ruta de farmeo se dibuja DOS veces sobre el mismo bucle (la segunda en oro y más rápida) → principio 2 (la frase se vuelve gesto)",
         "«cruzamos el mar» → la cámara arranca SOBRE EL MAR del oeste mirando al este, como desde la cubierta, y el papel pierde color al tocar la Peste (P7) → principio 1"]
toma("peste_1", P0, P1, pp, camp, sol=[-30, 58, 40], desenfoque=[[P0, 7], [t0D + 1.5, 9], [t1D + .3, 9], [t1D + 1.0, 7], [P1, 7]],
     focoRango=.2, estrella=EST_P,
     anclas=dict(zul_mashar=[*ZM, 2.0], capilla=[*CAP, 2.0], tyrs_hand=[*TYR, 2.0], interior=[*INT, 1.0], tirisfal=[*TIR, 1.0]))
HUECOS["peste_1"] = [[round(q_zep + .1, 2), round(q_vue + .2, 2), "barco o zepelín de facción cruzando a los Reinos del Este (viaje real)"],
                     [round(t1D + 1.1, 2), round(s_och2 - .2, 2), "trols Mossflayer en Zul'Mashar: farmear y soltar tela rúnica"],
                     [round(u_fama - .2, 2), round(u_fama2 - .4, 2), "Tyr's Hand en la Peste del Este (la ciudad escarlata)"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
