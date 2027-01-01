# -*- coding: utf-8 -*-
"""PLAN de clips (lo lee asignar_clips.py): frase → [(video, ini, fin, qué se ve[, recorte])]. Segundos del video ORIGINAL. Las frases sin plan van tapadas por una toma 3D (TAPA).
FOTO_* = _fotos.py (capturas de minecraft.wiki con movimiento) · WARDEN y HEROBRINE = tramos de nuestros videos (se cortan con _prestados en ESTADO).
NodW1tPS2_o descartado (naranja y casi negro). De cBCGc2A0EHE evitar 657-663, 693, 789-813, 825-831, 844, 872-873, 882-885 (negro o menús)."""
CB = "cBCGc2A0EHE"; W = "WARDEN"; HB = "HEROBRINE"; MX = "jE67im87Xa0"   # MX: el cuarto secreto real, con visión nocturna (evitar 0-31 y 250-284: su personaje y tarjetas; 104-106 y 80: texto de modo)
def F(n, a=0, b=3.9, v="captura del juego"): return ("FOTO_" + n, a, b, v)
CRUDOS = []; CAJA = {}; GAMA = {CB: 1.75, MX: 1.5}; COM = {}; RESPALDO = {}
TAPA = [(0, 39.07), (40.27, 64.43), (85.97, 121.0), (157.4, 201.7), (203.1, 279.2), (280.27, 318.9), (346.3, 375.77), (396.0, 429.63), (440.27, 482.93), (485.97, 539.87), (549.93, 606.27)]
RELLENO = [(CB, 573, 576.5, "relleno bajo las tomas 3D: no se ve")]
ANCLAS = {}
PLAN = {
 "ciudad_3": [(CB, 641, 644.9, "el sculk shrieker, de cerca")],
 "ciudad_4": [(CB, 757.8, 761.7, "otro shrieker junto al marco turquesa"), (CB, 637.4, 640.4, "el shrieker al fondo del sculk")],
 "ciudad_5": [(W, 0, 2.9, "el warden sale de la oscuridad"), (W, 2.9, 5.9, "el warden")],
 "ciudad_6": [(CB, 462.5, 465.5, "un sensor de sculk"), (CB, 679.5, 682, "sensores que se encienden"), (CB, 711, 714, "el suelo de sculk")],
 "marco_5": [F("boceto", 0, 3.9, "boceto oficial del marco"), F("boceto", 3.9, 5.9, "sigue el boceto")],
 "marco_6": [(CB, 745, 748.9, "camino al marco"), (CB, 750, 753.9, "el marco turquesa de frente"), F("centro", 0, 3.9, "el marco al fondo del centro")],
 "marco_7": [F("centro", 4, 6.9, "el marco, más cerca")],
 "marco_8": [(CB, 775.5, 778.9, "el marco visto de lado"), F("pasillos", 0, 3.9, "la ciudad y el marco a la derecha"), (CB, 555, 558.5, "la ciudad desde arriba")],
 "marco_9": [F("centro2", 0, 3.9, "el marco de cerca"), (CB, 559, 561.9, "la ciudad desde arriba"), (CB, 764.5, 767.9, "el marco entre shriekers y velas"), (CB, 562, 564.4, "la ciudad")],
 "gancho_5": [(CB, 740, 743, "la ciudad, camino al marco")],
 "puerta_7": [F("puerta2", 3, 4.9, "la puerta escondida")],
 "llave_11": [(CB, 866, 867.9, "un pasillo de la ciudad")],
 "cuarto_0": [F("puerta", 0, 3.6, "la puerta de pistones, por dentro"), (CB, 862.5, 865.9, "un pasillo que baja")],
 "cuarto_6": [F("salon", 0, 3.5, "el cuarto de redstone desde arriba"), (MX, 112.6, 116.1, "el cuarto de redstone real, con sus circuitos")],
 "casas_0": [(CB, 719, 722.5, "calles de la ciudad"), F("pozas", 0, 3.5, "las casas desde arriba")],
 "casas_1": [(CB, 727, 730, "entre las casas"), (CB, 868, 870, "las escaleras de una ruina"), (CB, 722.6, 725, "otra calle")],
 "casas_2": [(MX, 219.2, 222.2, "un salón con pilares bajo la ciudad"), (MX, 224, 226.9, "el pasillo de lana junto a los vidrios")],
 "casas_3": [F("pasillos2", 0, 3.5, "las calles"), (CB, 847.8, 850.8, "velas encendidas en una sala"), (CB, 853.5, 857, "la sala de las velas")],
 "casas_7": [(CB, 735, 738.9, "camino al marco"), (MX, 231.5, 235.4, "la ciudad entera desde arriba"), (CB, 781, 784.9, "el camino de lana"), (CB, 707.5, 710.9, "una ruina con farol"), (CB, 729.9, 731.5, "un pasillo con farol")],
 "otros_0": [F("pozas2", 0, 2.9, "la ciudad, a lo lejos"), (CB, 890, 892, "un arco vacío")],
 "otros_5": [(MX, 238.5, 241.9, "la ciudad vacía, con sus arcos"), (MX, 235.6, 237.6, "ruinas inundadas")],
 "otros_6": [F("puente", 0, 3.4, "el camino al marco en Dungeons II"), F("dungeons", 0, 3.4, "el marco, de frente")],
 "portal_6": [F("sift", 0, 3.9, "el Sift")],
 "nombre_8": [F("portal", 0, 3.6, "arte oficial del portal"), F("portal2", 0, 3.3, "arte oficial del portal")],
 "cara_0": [(CB, 773, 776.9, "de vuelta en la ciudad")],
 "cierre_2": [F("puerta2", 0, 3.4, "la puerta escondida"), F("sift2", 0, 3.4, "el Sift")],
 "cierre_3": [(CB, 785, 787.9, "el camino"), (CB, 870, 871.7, "la sala de las velas"), (CB, 747, 748.5, "el marco al fondo")],
 "cierre_4": [(HB, 8, 11.9, "Herobrine en la niebla"), (HB, 24, 27.9, "los ojos blancos entre los árboles")],
 "cierre_5": [(MX, 99.2, 102.2, "el marco, de frente"), (MX, 196, 199.4, "el pasillo de lana bajo la ciudad"), (CB, 650, 651.5, "la salida")],
 "cierre_6": [F("centro", 4.2, 8.1, "el marco apagado"), F("dungeons", 2, 5.5, "el marco, encendido")],
}
