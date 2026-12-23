# -*- coding: utf-8 -*-
"""Tomas de wow_premios_viaje sobre el mapa del mundo (Gavilán): G (gancho) y P4D (la moneda). Las llama tomas.py."""
from zonas14 import Z14
V = "/videos/wow_premios_viaje/atlas/"
PEG = "/videos/wow_premios_viaje/pegatinas/"
MUNDO = "/videos/_kit_atlas3d/mapas/mundo/azeroth_mundo_4k.jpg"
MOD = ["/nucleo/atlas3d/capas_pro.js", V + "capas_premios.js", V + "capas_correo.js"]
U = {n: (u, v) for n, u, v in Z14}


def luz_mesa(f, exp=1.0, sol=(-40, 52, 26)):
    """luz de escritorio de tarde, sin niebla de campo: el papel manda"""
    return dict(tipo="pro", muestras=24, sombraNubes=[[0, .10], [f, .10]], sol=[[0, list(sol)], [f, [sol[0] + 6, sol[1], sol[2] + 3]]], viento=dict(dir=[.7, .4], fuerza=[[0, .02], [f, .02]], vel=1),
                niebla=dict(densidad=[[0, .0015], [f, .0015]], base=1.0, alto=1.5, dia=1.0, color="#e2c79a", rayo="#ffe6b0", rayos=.25, horizonte=[[0, 0], [f, 0]], max=90, grumos=.5, g=.5),
                lente=dict(obturador=.5, apertura=[[0, 5], [f, 5]], foco=1.0, sol=.012), bloom=dict(k=.22, umbral=.82, abre=.8), ao=.55, aoRadio=.35,
                color=dict(exposicion=exp, contraste=1.06, sat=1.02, vineta=.30, grano=.010, sombras="#e6e4dc", luces="#fff1d4"))


def escena(estrella, nota, f, cam, L, mod=MOD):
    return dict(estrella=estrella, _nota=nota, ancho=1920, alto=1080, fps=30, de=0, a=f, modulos=mod, fondo="#1a130b", near=.05, far=600, desenfoque=5, sombra=dict(min=6), ambientacion=dict(sol=1.55, relleno=.72, solTinte=.06), camara=cam, capas=L)


# ======================================================================================================================
# G «El recorrido cosido» (gancho_3-4): una aguja cose las 14 zonas con un solo hilo y un lacre por parada; matasellos «NIVEL 18» en
# Vallefresno (la vara de Dartol, el primer premio por nivel); la etiqueta de Mulgore enseña lo que trae cada parada; el sobre de luto
BG = dict(completo=1.24, catorce=1.98, continentes=3.90, primer=5.48, dieciocho=7.23, parada=8.93, nivel=9.98, faccion=10.71, quien=11.75, pena=12.98, primera=14.07, muerta=15.61, fin=16.54)   # voz final, gancho_2 regrabado (32.23-48.77; aviso de Tlacuache, 21-dic noche)


def g():
    B, f = BG, BG["fin"]
    T = [.50, .92, 1.42, 1.98, 2.28, 2.58, 2.86, 3.36, 3.62, 4.06, 4.34, 4.62, 4.92, 5.20]
    L = [dict(tipo="mapa", textura=MUNDO, segs=160, relieve=0, falda="#2c1f12", quema=.85, sat=.98)]
    L.append(dict(tipo="hilo", puntos=[[u, v] for _, u, v in Z14], tiempos=T, vuela=.94, grueso=[[0, .12], [1.6, .15], [2.8, .23], [5.6, .23], [7.0, .085], [f, .085]], color="#b3161f", semilla=4, ancla="parada", bajo=1.15, huye=dict(u=U["Pantano de las Penas"][0] - .004, v=U["Pantano de las Penas"][1] + .050, r=4.4, t=B["pena"] - .1),
                  sello=dict(radio=1.0, color="#8f1218", colores={"0": "#1c171d"}, zoom=[[0, .95], [2.2, 1.25], [5.6, 1.25], [6.8, .85], [f, .85]])))
    a = U["Vallefresno"]
    L.append(dict(tipo="matasellos", u=a[0] - .032, v=a[1] - .004, radio=2.15, t0=B["dieciocho"], arriba="VALLEFRESNO", centro=[["NIVEL", .40, 120], ["18", .585, 250]], abajo="PRIMER PREMIO", tinta="#1b2c66", papel="#f3e6c4", giro=-11, t1=9.7, ancla="matasellos"))
    m = U["Mulgore"]
    L.append(dict(tipo="etiqueta", u=m[0] + .026, v=m[1] + .012, ata=list(m), ancho=7.4, alto=4.3, t0=B["parada"] - .15, giro=4, inclina=14, titulo="MULGORE", ancla="etiqueta", t1=14.6, renglones=[
        dict(t=B["nivel"] + .18, y=.395, color="#1b2c66", lineas=[["DESDE EL NIVEL 23", .125]]), dict(t=B["faccion"] + .22, y=.565, color="#a3141a", lineas=[["SOLO PARA LA HORDA", .125]]),
        dict(t=B["quien"] + .32, y=.785, color="#2a1a10", lineas=[["¿YA LLEVAS BOLSAS DE DOCE?", .088], ["NO ES PARA TI", .115]])]))
    p = U["Pantano de las Penas"]
    L.append(dict(tipo="sobre_luto", u=p[0] - .004, v=p[1] + .056, ancho=6.0, fondo=3.9, t0=B["primera"] - .25, cae=.85, abre=B["muerta"] - .18, giro=-5, texto=[["Remite:", .10], ["una muerta", .135]], ancla="sobre"))
    L.append(luz_mesa(f))
    cam = [dict(t=0, u=.785, v=.665, dist=27, incl=50, giro=10), dict(t=1.25, u=.775, v=.555, dist=38, incl=52, giro=6), dict(t=2.5, u=.52, v=.48, dist=78, incl=60, giro=0), dict(t=4.2, u=.50, v=.455, dist=88, incl=64, giro=-1),
           dict(t=5.6, u=.43, v=.42, dist=72, incl=62, giro=-3), dict(t=B["dieciocho"] - .25, u=a[0] - .022, v=a[1] + .004, dist=15.5, incl=50, giro=-7), dict(t=8.2, u=a[0] - .022, v=a[1] + .008, dist=14.4, incl=50, giro=-5),
           dict(t=9.35, u=m[0] + .052, v=m[1] + .012, dist=12.6, incl=54, giro=3), dict(t=12.9, u=m[0] + .050, v=m[1] + .014, dist=11.6, incl=55, giro=6), dict(t=13.75, u=.52, v=.60, dist=40, incl=56, giro=0),
           dict(t=14.75, u=p[0] - .004, v=p[1] + .046, dist=12.6, incl=47, giro=-7), dict(t=f, u=p[0] - .004, v=p[1] + .045, dist=10.4, incl=43, giro=-10)]
    E = escena("«catorce zonas, dos continentes» → una aguja cose el viaje entero con un solo hilo y sella con lacre cada parada; «una muerta»: el sobre de luto se abre y sale luz de fantasma → principio 1",
               "G · gancho · frases gancho_3 y gancho_4", f, cam, L)
    return E, [[B["catorce"], "contador 1…14 (un lacre en " + ", ".join(map(str, T)) + ")"]]


# ======================================================================================================================
# P4D «La gemela» (p4_5 desde 2 s): la runa de la Horda y el medallón de la Alianza son las dos caras de la misma moneda; se lanza, cambia de cara y vuela a Tanaris
BD4 = dict(medallon=.18, vilrama=.66, mismos=2.58, nivel=4.18, cuarenta=4.40, cadena=5.68, mazmorra=6.80, zul=7.50, fin=9.04)
_px = [(345,165),(390,150),(450,145),(500,160),(520,190),(535,265),(570,290),(615,310),(660,290),(720,262),(800,232),(850,200),(868,235),(866,300),(870,380),(868,450),(905,480),(938,515),(925,560),(890,600),(830,640),(790,690),(770,740),(755,800),(720,850),(705,890),(712,930),(700,975),(660,1015),(590,1062),(545,1020),(530,975),(495,962),(450,985),(380,990),(290,990),(240,960),(190,960),(158,905),(190,850),(198,790),(195,730),(205,680),(270,640),(310,590),(350,530),(378,460),(385,390),(393,315),(355,265),(340,210)]          # costa y frontera calcadas del mapa (recorte 830,1770 a 2×)
TANARIS = [[round((830 + x / 2) / 4096, 5), round((1770 + y / 2) / 2732, 5)] for x, y in _px]


def p4d():
    B, f = BD4, BD4["fin"]
    i, z = U["Tierras del Interior"], (.262, .728)
    L = [dict(tipo="mapa", textura=MUNDO, segs=160, relieve=0, falda="#2c1f12", quema=.85, sat=.98)]
    L.append(dict(tipo="losa", poligono=TANARIS, grosor=.8, sale=[[0, 0], [B["mazmorra"] - .5, 0], [B["mazmorra"] + .2, 1]], tinteK=.03, brillo="#ffc65a", brilloAncho=2.0, brilloK=[[0, 0], [B["mazmorra"], 0], [B["zul"] + .1, 1.5], [f, .8]], canto="#5a3d1f", ancla="tanaris"))
    c = B["cadena"]
    L.append(dict(tipo="moneda", caras=[PEG + "o_inv_misc_rune_07.png", PEG + "o_inv_misc_coin_09.png"], letras=["RUNA DEL CAPITÁN", "MEDALLÓN VILRAMA"], radio=2.7, canto=.36, ancla="moneda",
                  camino=[[0, *i], [c - .1, *i], [B["zul"], *z]], alza=[[0, 1.7], [.10, 1.6], [.62, 4.4], [1.15, 2.0], [2.5, 2.0], [3.0, 2.9], [3.5, 2.0], [c - .1, 1.8], [c + .9, 9.5], [B["zul"], 1.08], [B["zul"] + .12, 1.35], [B["zul"] + .24, 1.08]],
                  voltea=[[0, -.07], [.10, -.07], [1.15, 1.43], [2.5, 1.43], [3.0, 1.93], [3.5, 2.43], [c - .1, 2.43], [B["zul"], 5.5]], giro=[[0, -6], [c, 5], [B["zul"], 0], [f, 4]], ladea=[[0, 3], [2, -3], [c, 2], [B["zul"], 0]]))
    L.append(dict(tipo="polvo", u=z[0], v=z[1], t0=B["zul"], radio=.036))
    L.append(luz_mesa(f))
    cam = [dict(t=0, u=i[0], v=i[1], dist=13.5, incl=50, giro=-5, y=1.9), dict(t=2.4, u=i[0], v=i[1], dist=12.4, incl=52, giro=0, y=2.0), dict(t=c - .25, u=i[0], v=i[1], dist=12.0, incl=52, giro=4, y=2.0),
           dict(t=c + .85, u=.55, v=.53, dist=52, incl=56, giro=0, y=3), dict(t=B["zul"] + .1, u=z[0], v=z[1] + .004, dist=17.5, incl=50, giro=-4, y=.8), dict(t=f, u=z[0], v=z[1] + .004, dist=14.8, incl=47, giro=-8, y=.8)]
    E = escena("«su gemela» → la runa y el medallón son las dos caras de la misma moneda: se lanza y cambia de cara; «la mazmorra de Zul'Farrak»: cruza el mar girando y cae sobre Tanaris → principio 1",
               "P4D · n.º 4 Medallón Vilrama · frase p4_5 desde el segundo 2", f, cam, L)
    return E, [[B["mismos"], "«MISMOS NÚMEROS»"], [B["nivel"], "«NIVEL 40»"], [round(B["zul"] + .1, 2), "rótulo «ZUL'FARRAK» (ancla moneda)"]]


TOMAS_B = [("G", g), ("P4D", p4d)]
