# Toma única de la prueba de Albion Online (Ajolote, 24-dic-2026). python atlas/toma.py -> atlas/tomas/albion_robo.json
import json, os
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/")
U, V, S, D = .322, .293, .643, 110.0      # 25-dic: mapa y piezas REALES (albion/real.js); la versión de dibujo propio está en el commit anterior
FIN = 31.95
T = dict(dren0=2.15, dren1=4.85, voltean=5.15, guardiasFuera=6.45, costa=6.6, costaFin=8.2, brota=7.35, golpe=8.72, suelta=9.55, recoge=10.65,
         palos0=11.75, palos1=12.85, salon=12.55, techo=13.65, baja=15.3, techo2=19.45, tapas=14.2, rotulo=15.55, reja=15.85, llegan=15.7, saluda=17.1, cartel=17.1, cartelFin=19.0,
         sube0=19.2, sube1=21.45, oficial=21.6, noche=22.2, vaBoveda=22.25, roba0=22.9, roba1=24.45, vigia=26.05, nota=25.35, sale=25.85, plan=26.75, huye=27.55, hunde=28.15, fin=FIN)
IC = "T8_BAG T8_2H_CLAYMORE T8_RUNE T8_ARMOR_PLATE_SET1 T8_METALBAR T8_SOUL T8_MOUNT_HORSE T8_2H_BOW T8_RELIC T8_HEAD_PLATE_SET1 T8_PLANKS T8_CAPE T8_2H_FIRESTAFF T8_CLOTH T8_MAIN_SWORD T8_LEATHER T8_MOUNT_OX T8_OFF_SHIELD T8_STONEBLOCK T8_ARMOR_CLOTH_SET1 T6_POTION_HEAL".split()

def C(t, x, z, y, dist, incl, giro=0, fov=35):          # x, z, y locales de la maqueta; dist en unidades del mapa
    return dict(t=t, u=round(U + x * S / 100, 5), v=round(V + z * S / D, 5), y=round(y * S, 3), dist=dist, incl=incl, giro=giro, fov=fov)
ZB = 2.4
cam = [C(0, 0, .5, 2.4, 36, 28, -14), C(2.2, 0, .4, 1.8, 33, 33, -4), C(4.8, 0, .3, .6, 31, 42, 8), C(6.3, 0, .3, .8, 32.5, 40, 12),
       C(7.35, 0, 0, 0, 74, 62, 4), C(8.45, 4.9, 8.6, ZB + .7, 15, 30, 14), C(9.6, 6.0, 9.2, ZB + 1.2, 8.6, 21, 6), C(11.1, 6.0, 9.2, ZB + 1.2, 8.4, 22, -4),
       C(12.6, 0, -1.2, ZB + .6, 27, 33, -12), C(13.7, 0, -2.6, ZB + .8, 19, 43, -5), C(15.0, 0, -4.6, ZB + .7, 11.4, 50, 3),
       C(16.1, 0, 5.9, ZB + 2.1, 12.2, 15, 9), C(18.7, .1, 5.7, ZB + 1.9, 10.6, 15, -5), C(20.0, 0, 3.6, ZB + .8, 11.6, 38, -5), C(21.6, 0, -1.2, ZB + .9, 9.4, 40, 3),
       C(22.2, 0, -1.7, ZB + .9, 9.4, 40, 4), C(23.1, 0, -5.2, ZB + 1.0, 9.0, 35, 5), C(24.6, 0, -4.6, ZB + 1.0, 8.6, 34, -4), C(25.6, 1.1, -3.8, ZB + 1.0, 5.4, 24, -9), C(27.3, 1.25, -3.8, ZB + 1.05, 4.0, 19, 3),
       C(28.5, 2.6, 3.5, ZB, 31, 33, 6), C(29.8, -.6, 9.2, 2.4, 31, 33, -7), C(FIN, -6.0, 13.8, 5.2, 27, 30, -4)]
esc = dict(
    ancho=1920, alto=1080, fps=30, de=0, a=FIN, modulos=["/nucleo/atlas3d/albion/real.js"], luz=1.0, fondo="#1b1712", near=.3,
    sol=[-34, 60, 40], desenfoque=.42, focoRango=9,
    ambientacion=dict(ao=.42, aoRadio=1.2, bruma=0, sat=1.1, contraste=1.03, vineta=.16, sol=1.6, relleno=1.0, solTinte=.06, tonemap=True),
    noche=[[0, 0], [22.15, 0], [23.0, .8], [27.9, .8], [29.2, .12]], bloom=.2,
    capas=[dict(tipo="escritorio", semilla=5, vineta=.5, utileria=[]),
           dict(tipo="mapa", textura="/videos/_atlas_albion/modelos/mapa_real.jpg", segs=80, relieve=0, falda=False),
           dict(tipo="albion_real", base="/videos/_atlas_albion/modelos/", elenco="guardiaA guardiaB portero viajero ladronA ladronB inf vecinoA vecinoB vecinoC vecinoD nuevoA nuevoB consejoA consejoB consejoC consejoD vigia".split(), u=U, v=V, S=S, T=T, textura="/videos/_atlas_albion/modelos/mapa_real.jpg", fuente="/nucleo/datos/fuentes_atlas/Cinzel.ttf",
                costa=json.load(open(A + "/mapas/costa_real.json")), iconos=[f"/videos/_atlas_albion/iconos/{i}.png" for i in IC],
                velas=[[0, 1], [22, 1], [23, .5], [28, .5], [29.2, 1]],
                cielo=[[0, 0], [8.4, 0], [9.2, 1], [11.2, 1], [12.0, 0], [15.5, 0], [16.1, 1], [19.2, 1], [19.9, 0], [25.0, 0], [25.5, 1], [27.4, 1], [28.0, 0]],
                ciudades=[["Arthur's Rest", .1696, .1138], ["Merlyn's Rest", .7367, .0194], ['Bridgewatch Portal', .2140, .4261], ['Lymhurst Portal', .7148, .2275]],   # calibra.py
                placas=[["NEW MEMBER", 0, 5.2, 19.5], ["TRUSTED", 0, 2.2, 20.2], ["OFFICER", 0, -1.45, 21.55]])],
    camara=cam)
json.dump(esc, open(A + "/atlas/tomas/albion_robo.json", "w", encoding="utf-8"))
