# ======================================================================= cuna_3 · CUNA DEL INVIERNO: furbolgs Winterfall (farmeo 8) y la Tela lunar de Vista Eterna (farmeo 9)
# Papel cuna_norte + losa de Cuna del Invierno, como cuna_1, pero con OTRA forma: cámara BAJA y LATERAL que viaja en travelling de
# oeste a este (sin descenso desde lo alto ni órbita), nieve SOLO sobre la losa, y la acción en los poblados furbolgs y dentro de
# Vista Eterna. Dirección por frase (★ = improvisado de la voz):
#  «la misma nieve» → copos solo sobre la losa · «furbolgs Winterfall» → un chamán Winterfall se despliega de pie en cada uno de los
#    3 poblados (Frostfire al oeste, campamento al sur del lago, poblado Winterfall junto a Vista Eterna; posiciones APROXIMADAS a
#    los íconos del mapa M: Frostfire Springs / Winterfall Post / Winterfall Village según las guías clásicas)
#  «Sueltan Firewater y E'ko» → brillo de botín en el poblado + láminas con los íconos del juego (inv_potion_92, inv_stone_01)
#  «grupos de banda las buscan» → fila de peones que marcha hacia el poblado Winterfall
#  [853,1-865,6 lo tapa el MG FURBOLG de efectos.py: debajo sigue la subasta y el «mira el precio» en un tooltip del juego]
#  «poblados repartidos» → se encienden los 3 · ★ «ruta de uno a otro y volver a Vista Eterna… como un cartero con garrote» → la ruta
#    se traza como reparto de correo: en cada poblado cae un SOBRE lacrado con su destinatario, al llegar a Vista Eterna se lacra el
#    envío y en «garrote» cae un mazo del juego que lo sella de un golpe
#  «Farmeo 9… sin salir del pueblo» → la cámara entra a Vista Eterna · «Qia o Evie Whirlbrew» → las dos goblins se despliegan de pie
#    (cada una en su sitio) · «patrón de Tela lunar… Costura 230» → tooltip del juego + lámina de la Tela lunar
#  [890,7-902,5 lo tapa el MG LUNAR: debajo, 2 Telas viles → 1 Tela lunar, cuatro marcas de día y «sin confirmar»] → sale al papel
Q0, Q1 = 840.0, 905.0
a_farm, a_misma, a_nieve, a_furb, a_wint, a_suel, a_fw, a_eko, a_grup, a_banda, a_busc = (
    W("cuna_3_0", "Farmeo"), W("cuna_3_0", "misma"), W("cuna_3_0", "nieve"), W("cuna_3_0", "furbolgs"), W("cuna_3_0", "Winterfall"),
    W("cuna_3_0", "Sueltan"), W("cuna_3_0", "Firewater"), W("cuna_3_0", "E'ko"), W("cuna_3_0", "grupos"), W("cuna_3_0", "banda"),
    W("cuna_3_0", "buscar"))
b_sub, b_fw, b_oro, b_eko, b_med, b_bandas, b_mira, b_precio, b_vender = (
    W("cuna_3_1", "subasta"), W("cuna_3_1", "Firewater"), W("cuna_3_1", "oro"), W("cuna_3_1", "E'ko"), W("cuna_3_1", "medio"),
    W("cuna_3_1", "bandas"), W("cuna_3_1", "mira"), W("cuna_3_1", "precio"), W("cuna_3_1", "vender"))
c_pob, c_rep, c_ruta, c_uno, c_otro, c_volv, c_vista, c_vend, c_cart, c_garr = (
    W("cuna_3_2", "poblados"), W("cuna_3_2", "repartidos"), W("cuna_3_2", "ruta"), W("cuna_3_2", "uno"), W("cuna_3_2", "otro"),
    W("cuna_3_2", "volver"), W("cuna_3_2", "Vista"), W("cuna_3_2", "vender"), W("cuna_3_2", "cartero"), W("cuna_3_2", "garrote"))
d_farm, d_salir, d_pueb, d_prof, d_vista, d_qia, d_evie, d_vend, d_patr, d_tela, d_costu, d_230 = (
    W("cuna_3_3", "Farmeo"), W("cuna_3_3", "salir"), W("cuna_3_3", "pueblo"), W("cuna_3_3", "profesiones"), W("cuna_3_3", "Vista"),
    W("cuna_3_3", "Qia"), W("cuna_3_3", "Evie"), W("cuna_3_3", "venden"), W("cuna_3_3", "patron"), W("cuna_3_3", "Tela"),
    W("cuna_3_3", "Costura"), W("cuna_3_3", "doscientos"))
e_telas, e_viles, e_tela, e_esp, e_cuat, e_dias, e_orig, e_forv, e_conf = (
    W("cuna_3_4", "Telas"), W("cuna_3_4", "viles"), W("cuna_3_4", "Tela"), W("cuna_3_4", "espera"), W("cuna_3_4", "cuatro"),
    W("cuna_3_4", "dias"), W("cuna_3_4", "original"), W("cuna_3_4", "Forever"), W("cuna_3_4", "confirmada"))

# poblados furbolgs (APROXIMADOS a los íconos de cabañas del mapa M) y Vista Eterna (la misma que cuna_1)
PO0, PS0, PW0, VE30 = MC(.312, .362), MC(.566, .445), MC(.700, .372), MC(.612, .382)
losaQ, POLQ = ZONA("cuna_norte", "cuna_invierno", [(Q0 + .3, Q1 - 1.6)], puntos=[PO0, PS0, PW0, VE30])
PO, PS, PW, VE3 = (adentro(POLQ, p) for p in (PO0, PS0, PW0, VE30))
losaQ[0].update(brillo="#9fd8ff", brilloAncho=2.4)
HIELO, LUNA, VERDE_F = "#bfe6ff", "#d8ccff", "#9fe07a"
POBS = [("FROSTFIRE", PO), ("CAMPAMENTO", PS), ("POBLADO WINTERFALL", PW)]

qq = [PAPEL("cuna_norte")] + losaQ
# «la misma nieve» (esta vez solo cae sobre la losa: la cámara baja la ve de lado, en vez de la cortina de cuna_1)
qq += [dict(tipo="nieve", poligono=POLQ, n=520, tam=.5, alto=7, vel=1.6, deriva=.9, color="#ffffff", t0=a_misma - .2, t1=Q1 - 1.8, opMax=.85, semilla=61),
       LET(a_farm - .1, a_furb - .3, off(PO, 6, -4), "CUNA DEL INVIERNO", sub="la misma nieve", dy=4.0, px=30),
       dict(tipo="luz", color="#aad8ff", xyz=xyz(PS, 6.0), dist=44, decae=1.1, intensidad=[[Q0, 0], [a_nieve, 12], [Q1 - 2, 12], [Q1, 4]])]
# «furbolgs Winterfall»: un chamán de pie en cada poblado (uno tras otro, de oeste a este) + onda
for k, (nom, p) in enumerate(POBS):
    t = a_furb + k * .3
    qq += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/shaman.png", u=p[0], v=p[1], alto=3.0, t0=t, t1=d_salir + .1,
                elev=[[t, 0], [t + .55, 1], [d_farm + .6, 1], [d_salir, 0]], sale=[[t, 0], [t + .7, .6]], hunde=.18, op=[[t, 1], [d_farm + .8, 1], [d_salir, 0]], dy=.03, semilla=840 + k),
           dict(tipo="nova", u=p[0], v=p[1], radio=3.2, t0=t, t1=t + 1.0, cada=2.0, color=HIELO, intensidad=20)]
qq += [LET(a_wint - .1, a_suel + 1.0, off(PW, 0, 0), "FURBOLGS WINTERFALL", dy=6.2, px=30)]
# «Sueltan Firewater y E'ko»: brillo de botín en el poblado Winterfall y las dos láminas con su nombre
BOT = off(PW, -2.4, 2.2)
L_FW, L_EKO = off(PW, -3.6, -3.0), off(PW, 3.0, -3.4)
qq += [dict(tipo="botin_t2c", u=BOT[0], v=BOT[1], t0=a_suel - .1, t1=b_sub, tam=.4, motas=12, semilla=88),
       dict(tipo="lamina", imagen=icono_grande("inv_potion_92"), u=L_FW[0], v=L_FW[1], ancho=1.9, giro=-6, t0=a_fw - .1, dur=.5,
            alto=3.0, dy=.2, borde="#c9a24a", op=[[a_fw - .15, 0], [a_fw, 1], [b_oro + .4, 1], [b_oro + 1.0, 0]]),
       LET(a_fw - .1, a_eko - .2, L_FW, "FIREWATER", sub="Winterfall", dy=5.4, px=26),
       dict(tipo="lamina", imagen=icono_grande("inv_stone_01"), u=L_EKO[0], v=L_EKO[1], ancho=1.9, giro=6, t0=a_eko - .1, dur=.5,
            alto=3.0, dy=.2, borde="#c9a24a", op=[[a_eko - .15, 0], [a_eko, 1], [b_med + .4, 1], [b_med + 1.0, 0]]),
       LET(a_eko - .1, a_grup + .2, L_EKO, "E'KO", sub="Winterfall", dy=5.4, px=26)]
# «grupos de banda las buscan»: fila de peones que marcha por el camino hasta el poblado Winterfall
CAM_B = [off(VE3, -3.0, 6.0), off(VE3, 1.0, 4.0), off(PW, -2.0, 3.0), off(PW, -.6, 1.2)]
qq += [dict(tipo="peones", ruta=CAM_B, n=5, sep=1.1, alto=1.3, t0=a_grup - .1, marcha=[[a_grup - Q0, 0], [b_sub + 1.2 - Q0, 1]],
            op=[[a_grup - .1, 1], [b_bandas + 1.0, 1], [b_bandas + 1.6, 0]]),
       LET(a_banda - .1, b_sub - .3, CAM_B[1], "GRUPOS DE BANDA", sub="las buscan", dy=4.6, px=26)]
# [bajo el MG FURBOLG] «en la subasta… menos de 1 oro… E'ko, menos de medio… mira el precio antes de vender»
SUB = off(VE3, 0, -3.6)
qq += [dict(tipo="lamina", imagen=icono_grande("inv_misc_coin_02"), u=SUB[0], v=SUB[1], ancho=2.0, giro=0, t0=b_sub - .1, dur=.6, alto=2.6, dy=.25,
            borde="#c9a24a", op=[[b_sub - .15, 0], [b_sub, 1], [b_vender + .6, 1], [b_vender + 1.2, 0]]),
       LET(b_sub - .1, b_oro - .2, SUB, "SUBASTA", dy=5.4, px=28),
       LET(b_oro - .1, b_eko - .2, L_FW, "< 1 ORO", sub="Firewater", dy=5.6, px=30),
       LET(b_eko - .1, b_bandas - .2, L_EKO, "< ½ ORO", sub="E'ko", dy=5.6, px=30),
       dict(tipo="nova", u=CAM_B[2][0], v=CAM_B[2][1], radio=3.0, t0=b_bandas - .1, t1=b_bandas + 1.0, cada=2.0, color=ORO, intensidad=18),
       dict(tipo="tooltip", u=SUB[0], v=SUB[1], dy=2.8, alto=2.6, titulo="Winterfall Firewater",
            lineas=[["Precio en subasta: varía", "#ffffff"], ["Míralo antes de vender", "#ffd100"]], tacha=-1,
            t0=b_mira - .1, t=b_vender, t1=c_pob - .2),
       dict(tipo="nova", u=SUB[0], v=SUB[1], radio=3.0, t0=b_vender - .1, t1=b_vender + .9, cada=2.0, color=ORO, intensidad=22)]
# «Los poblados están repartidos por la zona»: se encienden los tres con su letrero
for k, (nom, p) in enumerate(POBS):
    t = c_pob + k * .35
    qq += [dict(tipo="sello", u=p[0], v=p[1], radio=2.4, color=HIELO, t0=t, dur=.6, gira=3 - 6 * (k % 2), semilla=150 + k,
                op=[[t - .05, 0], [t, 1], [c_cart, 1], [c_cart + .6, 0]]),
           LET(t, c_ruta - .2, p, nom, sub="poblado furbolg" if k < 2 else None, dy=5.2, px=24)]
qq += [LET(c_rep - .1, c_ruta - .2, off(PS, 0, 6.0), "REPARTIDOS", sub="por toda la zona", dy=4.0, px=26)]
# ★ «una ruta de uno a otro y volver a Vista Eterna… como un cartero con garrote»: reparto de correo
RUTA_C = [PO, adentro(POLQ, off(PO, 6.0, 3.6)), PS, adentro(POLQ, off(PS, 4.0, -2.6)), PW, adentro(POLQ, off(PW, -2.4, -1.4)), VE3]
TR, DR = c_ruta - .1, c_vista - c_ruta + .2
qq += [dict(tipo="ruta", ruta=RUTA_C, t0=TR, dur=DR, color="#ffe9b0", borde="#3a2410", ancho=.22, guion=.55, hueco=.4, dy=.12, estrella=True,
            op=[[TR - .05, 1], [d_salir, 1], [d_salir + .8, 0]]),
       LET(c_ruta - .1, c_otro + .4, RUTA_C[1], "LA RUTA", sub="de poblado en poblado", dy=4.4, px=26)]
PARA = [("Frostfire", PO, c_ruta + .05), ("Campamento", PS, c_uno + .05), ("Poblado Winterfall", PW, c_otro + .25)]
for k, (nom, p, t) in enumerate(PARA):
    qq += [dict(tipo="carta_cae_f", u=p[0] + .012, v=p[1] + .03, t0=t, dur=.6, alto=4.5, tam=1.1, giro=-12 + 12 * k, para=nom,
                sub="reparto de botín", semilla=170 + k, t1=d_salir, dy=.1, estrella=True)]
qq += [dict(tipo="lacre_t8", u=VE3[0] + .012, v=VE3[1] - .02, t0=c_vend - .4, gotas=[c_vend - .3 - Q0, c_vend - .1 - Q0, c_vend + .1 - Q0],
            sella=c_garr - Q0, radio=.8, t1=d_salir + 1.0, semilla=181),
       LET(c_volv - .1, c_vend + .9, VE3, "VUELTA A VISTA ETERNA", sub="a vender", dy=5.6, px=28),
       dict(tipo="lamina", imagen=icono_grande("inv_hammer_05"), u=VE3[0] + .02, v=VE3[1] - .005, ancho=2.0, giro=-28, t0=c_garr - .15, dur=.35,
            alto=2.6, dy=.3, borde="#c9a24a", estrella=True, op=[[c_garr - .2, 0], [c_garr - .1, 1], [d_farm + 1.2, 1], [d_farm + 1.8, 0]]),
       polvo(c_garr, .7, u=VE3[0], v=VE3[1], radio=.012, n=28, trozos=6, tam=.8, vel=1.0, sube=.8, color="#ffffff", semilla=191),
       dict(tipo="nova", u=VE3[0], v=VE3[1], radio=4.0, t0=c_garr, t1=c_garr + 1.0, cada=2.0, color=ORO, intensidad=24),
       LET(c_cart - .1, d_farm - .2, off(VE3, 0, -4.4), "CARTERO CON GARROTE", dy=5.4, px=28)]
# «Farmeo 9… sin salir del pueblo… profesiones» → dentro de Vista Eterna: faroles y onda
qq += [LET(d_salir - .1, d_qia - .2, off(VE3, -.6, -.6), "SIN SALIR DEL PUEBLO", sub="Vista Eterna", dy=2.2, px=28),
       dict(tipo="lamina", imagen=icono_grande("trade_tailoring"), u=off(VE3, .8, 1.8)[0], v=off(VE3, .8, 1.8)[1], ancho=1.8, giro=0,
            t0=d_prof - .1, dur=.5, alto=2.0, dy=.2, borde="#c9a24a", op=[[d_prof - .15, 0], [d_prof, 1], [d_qia, 1], [d_qia + .6, 0]]),
       LET(d_prof - .1, d_qia - .2, off(VE3, .8, 1.8), "PROFESIONES", sub="Costura", dy=2.4, px=24),
       dict(tipo="nova", u=VE3[0], v=VE3[1], radio=3.6, t0=d_salir, t1=d_pueb + 1.0, cada=2.0, color=HIELO, intensidad=18),
       dict(tipo="luces", ruta=[off(VE3, 2.2 * math.cos(a), 1.6 * math.sin(a)) for a in [i * math.pi / 4 for i in range(9)]], paso=1.6,
            t0=d_prof - .1, dur=1.2, tam=1.0, op=[[d_prof - .1, 1], [Q1 - 2.2, 1], [Q1 - 1.4, 0]])]
# «Qia o Evie Whirlbrew»: las dos goblins de pie, cada una en su sitio, con su nombre
QIA, EVIE = off(VE3, -2.6, 2.2), off(VE3, 2.2, 2.6)
for k, (img, p, t, nom, sub) in enumerate([("qia", QIA, d_qia, "QIA", "Vista Eterna"), ("evie", EVIE, d_evie, "EVIE WHIRLBREW", "Vista Eterna")]):
    qq += [dict(tipo="icono_nevado_t5sol", imagen=f"{R}/atlas/papel/{img}.png", u=p[0], v=p[1], alto=2.8, t0=t - .1, t1=Q1 - 1.4,
                elev=[[t - .1, 0], [t + .45, 1]], sale=[[t, 0], [t + .6, .5]], hunde=.12, op=[[t - .1, 1], [Q1 - 2.2, 1], [Q1 - 1.4, 0]],
                dy=.03, semilla=860 + k),
           LET(t - .05, e_telas - .3, p, nom, sub=sub, dy=4.0, px=24)]
# «venden el patrón de Tela lunar… Costura 230»: tooltip del juego y la Tela lunar
PAT = off(VE3, 6.4, -.6)
qq += [dict(tipo="tooltip", u=PAT[0], v=PAT[1], dy=1.6, alto=2.6, titulo="Patrón: Tela lunar",
            lineas=[["Requiere Costura (230)", "#ffffff"], ["2 Tela vil → 1 Tela lunar", "#1eff00"], ["Vendedor: Qia / Evie Whirlbrew", "#ffd100"]],
            tacha=-1, t0=d_patr - .1, t=e_esp, t1=e_telas - .1),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_moonrag_01"), u=off(PAT, -1.4, 2.6)[0], v=off(PAT, -1.4, 2.6)[1], ancho=1.8, giro=8,
            t0=d_tela - .1, dur=.5, alto=2.4, dy=.2, borde="#b8a8ff", op=[[d_tela - .15, 0], [d_tela, 1], [e_telas - .2, 1], [e_telas + .3, 0]]),
       dict(tipo="nova", u=PAT[0], v=PAT[1], radio=3.0, t0=d_costu - .1, t1=d_230 + 1.0, cada=2.0, color=LUNA, intensidad=20)]
# [bajo el MG LUNAR] «Con dos Telas viles haces una Tela lunar… espera de cuatro días… sin confirmar en Forever»
FV1, FV2, MOON = off(VE3, -2.4, -3.4), off(VE3, -.4, -4.4), off(VE3, 2.6, -3.6)
qq += [dict(tipo="lamina", imagen=icono_grande("inv_fabric_felrag"), u=FV1[0], v=FV1[1], ancho=1.6, giro=-8, t0=e_telas - .1, dur=.5, alto=2.2, dy=.2,
            borde="#7fd04a", op=[[e_telas - .15, 0], [e_telas, 1], [e_tela + .2, 1], [e_tela + .6, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_felrag"), u=FV2[0], v=FV2[1], ancho=1.6, giro=6, t0=e_viles - .1, dur=.5, alto=2.2, dy=.2,
            borde="#7fd04a", op=[[e_viles - .15, 0], [e_viles, 1], [e_tela + .2, 1], [e_tela + .6, 0]]),
       flecha(FV2, MOON, e_tela - .3, LUNA, dur=.8, ancho=.9, arco=2.0, curva=.1, op=[[e_esp + .5, 1], [e_esp + 1.2, 0]]),
       dict(tipo="lamina", imagen=icono_grande("inv_fabric_moonrag_01"), u=MOON[0], v=MOON[1], ancho=2.0, giro=0, t0=e_tela, dur=.5, alto=2.8, dy=.25,
            borde="#b8a8ff", op=[[e_tela - .05, 0], [e_tela + .1, 1], [Q1 - 2.4, 1], [Q1 - 1.6, 0]])]
for k in range(4):                                                  # «cuatro días»: cuatro marcas de día que se encienden
    p, t = off(MOON, -3.0 + 2.0 * k, 3.0), e_esp + .1 + k * .55
    qq += [dict(tipo="sello", u=p[0], v=p[1], radio=.9, color=LUNA, t0=t, dur=.5, gira=2, semilla=210 + k,
                op=[[t - .05, 0], [t, 1], [e_forv, 1], [e_forv + .5, 0]])]
qq += [LET(e_cuat - .1, e_forv - .2, off(MOON, 0, 3.0), "4 DÍAS DE ESPERA", sub="juego original", dy=4.0, px=26),
       dict(tipo="sello", u=MOON[0], v=MOON[1], radio=2.6, color=ROJO, t0=e_forv - .1, dur=.6, gira=-3, semilla=221,
            op=[[e_forv - .15, 0], [e_forv - .1, 1], [Q1 - 2.4, 1], [Q1 - 1.6, 0]]),
       LET(e_forv - .1, Q1 - 1.8, MOON, "SIN CONFIRMAR EN FOREVER", dy=5.6, px=26),
       dict(tipo="nova", u=MOON[0], v=MOON[1], radio=3.4, t0=e_conf - .1, t1=e_conf + 1.0, cada=2.0, color=ROJO, intensidad=20)]

# cámara BAJA y LATERAL: mira al norte (las letras del mapa se leen) y se DESLIZA de oeste a este en travelling, como un
# carro de cine pegado a los valles; el giro apenas cambia (-10 → 16): nunca desciende desde lo alto ni orbita (cuna_1 sí)
MID = [(PO[0] + PW[0]) / 2, (PO[1] + PW[1]) / 2]
camq = [dict(t=Q0, u=PO[0] + .03, v=PO[1] + .03, dist=36, incl=50, giro=-10),
        dict(t=a_nieve + .2, u=PO[0] + .04, v=PO[1] + .03, dist=32, incl=48, giro=-8),
        dict(t=a_wint + .4, u=MID[0], v=MID[1] + .04, dist=42, incl=52, giro=-4),           # los tres poblados en fila
        dict(t=a_fw + .3, u=PW[0] - .01, v=PW[1] + .02, dist=26, incl=48, giro=0),         # Firewater y E'ko
        dict(t=a_grup + .5, u=CAM_B[1][0], v=CAM_B[1][1], dist=28, incl=48, giro=2),         # los peones por el camino
        dict(t=b_sub + .5, u=SUB[0], v=SUB[1] + .03, dist=28, incl=50, giro=4),
        dict(t=b_mira + .4, u=SUB[0], v=SUB[1] + .02, dist=26, incl=48, giro=2),
        dict(t=c_pob + .6, u=MID[0], v=MID[1] + .04, dist=44, incl=54, giro=-6),           # poblados repartidos
        dict(t=c_ruta + .3, u=PO[0] + .03, v=PO[1] + .03, dist=32, incl=48, giro=-8),      # travelling lateral siguiendo la ruta
        dict(t=c_otro + .2, u=PS[0], v=PS[1] + .03, dist=32, incl=48, giro=-4),
        dict(t=c_volv + .3, u=PW[0] - .02, v=PW[1] + .03, dist=30, incl=48, giro=2),
        dict(t=c_vend + .2, u=VE3[0], v=VE3[1] + .03, dist=26, incl=47, giro=6),
        dict(t=c_garr + .4, u=VE3[0], v=VE3[1] + .02, dist=22, incl=46, giro=8),
        dict(t=d_salir + .4, u=VE3[0], v=VE3[1] + .01, dist=30, incl=50, giro=10),
        dict(t=d_qia + .3, u=QIA[0] + .01, v=QIA[1], dist=17, incl=46, giro=12),
        dict(t=d_evie + .5, u=EVIE[0] - .01, v=EVIE[1], dist=17, incl=46, giro=14),
        dict(t=d_patr + .5, u=off(VE3, 3.4, 0)[0], v=VE3[1] + .02, dist=28, incl=48, giro=14),
        dict(t=e_telas + .4, u=FV2[0], v=FV2[1] + .03, dist=24, incl=48, giro=15),
        dict(t=e_esp + .6, u=MOON[0], v=MOON[1] + .04, dist=26, incl=50, giro=16),
        dict(t=e_forv + .4, u=MOON[0], v=MOON[1] + .03, dist=26, incl=50, giro=16),
        dict(t=Q1 - 1.6, u=.56, v=.46, dist=46, incl=56, giro=12),                           # sale al papel
        dict(t=Q1, u=.54, v=.48, dist=54, incl=58, giro=10)]
EST_Q = ["«como un cartero con garrote» → la ruta de poblado en poblado se traza como un reparto de correo: en cada poblado cae un sobre lacrado con su destinatario, en Vista Eterna se lacra el envío y en «garrote» cae un mazo del juego que lo sella de un golpe → principio 2 (la metáfora se vuelve objeto)",
         "«los furbolgs Winterfall» → un chamán Winterfall se despliega de pie en cada uno de los tres poblados, uno tras otro de oeste a este, mientras la cámara baja los recorre en travelling lateral → principio 1"]
toma("cuna_3", Q0, Q1, qq, camq, sol=[40, 64, -30], desenfoque=8, focoRango=.2, estrella=EST_Q,
     anclas=dict(poblado_winterfall=[*PW, 2.0], frostfire=[*PO, 1.5], campamento=[*PS, 1.5], vista_eterna=[*VE3, 2.0],
                 qia=[*QIA, 3.0], evie=[*EVIE, 3.0], patron=[*PAT, 3.0]))
HUECOS["cuna_3"] = [[round(a_furb - .1, 2), round(a_eko + .6, 2), "furbolgs Winterfall en su poblado de Cuna del Invierno (nieve)"],
                    [round(d_farm, 2), round(d_prof - .1, 2), "Vista Eterna por dentro: el pueblo goblin y sus vendedores"]]
json.dump(HUECOS, open(os.path.join(AQUI, "huecos_clip.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
