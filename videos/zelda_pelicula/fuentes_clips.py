# -*- coding: utf-8 -*-
"""Fuentes de clips COMPROBADAS para zelda_pelicula (19-dic-2026; formato de navi_secretos/fuentes_clips.py). Altura con yt-dlp y
segundos mirados en hojas propias (cuadros sacados por seek del stream de 360p, hojas de 640x360 con el segundo impreso, fuera
del repo en %TEMP%/claude/zelda_scan/). Cada clip elegido revisado en 3 cuadros (+0,5 s, +4,3 s, +8,1 s). Catálogo por frase:
clips_catalogo.md.

§R69: cada frase muestra lo que narra: Breath of the Wild (BOTW) para Zelda de azul, Link que no habla y el año 2017; Tears of the
Kingdom (TOTK) para Ganondorf alto; remake de Ocarina (CINE) para la Trifuerza y Ganondorf con la Trifuerza del Poder; Zelda de
NES 1986 (NES) para el tema de Koji Kondo; y el material ORIGINAL de los intentos: caricatura de 1989 (TOON), piloto CGI de
Imagi de 2007 (IMAGI) y tráiler de broma de IGN del 1-abr-2008 (IGN).
§R71: solo gameplay/cinemáticas del juego (o el material original que se nombra). Lo que traen encima y hay que cortar va en RECORTE.

RECORTE = fracción que el motor recorta POR LADO (igual en x e y; luego cubre 16:9), o caja (izq, arr, der, abj) en fracciones
del cuadro cuando el marco no es simétrico. RECORTE_ESPECIAL = excepciones por (fuente, segundo de inicio) que pisan a RECORTE.
"""

FUENTES_ID = {
    # ---- reutilizadas de navi_secretos (mismas revisiones; ver su fuentes_clips.py) ----
    "LPA": "_KO2a83jfas",      # LongplayArchive: OoT N64 completo (1080p, capítulos). Aquí: ocarina en el Templo del Tiempo
                               #   9055-9063, Link niño saca la Espada Maestra 9145-9153, Campo de Hyrule 3125-3134.
                               #   NUNCA: 85-110, 1924-1935, 33620-33632, 33676+ (ver navi_secretos)
    "CINE": "L45cq1H2d1s",     # Gamer's Little Playground: OoT REMAKE todas las cinemáticas (2160p, 19508 s, capítulos). Aquí:
                               #   Ciudadela 2280-2289, Malon 2550-2559, la Trifuerza contada por Zelda 2908-2917, Link niño con la
                               #   Espada Maestra y Navi 8320-8329, Link adulto en Epona por el Campo de Hyrule 9495-9503 (9503
                               #   rótulo «Kakariko Village» del juego), Ganondorf con la Trifuerza del Poder 17708-17717
    "MMA": "tvmMygmDSX4",      # LongplayArchive: Majora's Mask N64 (1080p). Aquí: Skull Kid en la torre del reloj con fuegos
                               #   2200-2209; reloj del HUD «04:57» 2320 (2316 fundido, 2324 «You got the Ocarina of Time back!»)
    # ---- nuevas (19-dic) ----
    "BOTW": "UH2mAfvC2HI",     # Gamer's Little Playground: BREATH OF THE WILD All Cutscenes (1080p, 17333 s, sin capítulos): limpio,
                               #   trae tramos jugados con el HUD del juego. Link despierta 74-83, el anciano con OPCIONES de diálogo
                               #   326-335, Link sale a la meseta y logo del juego 278-305 (logo desde 293), recuerdo con Zelda de
                               #   AZUL 5390-5615 (5604 fundido blanco, 5660 otro recuerdo), Zelda triste 5655-5663, tapiz de la
                               #   Calamidad 2795-2803, Medoh sobre el desierto 12815-12823, Rito 13170-13178, Zelda al sol 14695-
                               #   14703, Bosque Kolog 15340-15348
    "TOTK": "BlMBfwDUcPM",     # Gamer's Little Playground: TEARS OF THE KINGDOM All Cutscenes (2160p, 28333 s, sin capítulos): limpio;
                               #   flechita «▷» del juego abajo a la der. en las cinemáticas (se corta con 0,04). Zelda y Link en la
                               #   cueva 140-195 y 330-339, murales 410-419, isla del cielo 1240-1249 y 2040-2049, caída libre
                               #   4013-4022, Link con la Espada Maestra 17215-17224, Ganondorf despierta 26580-26589, rótulo
                               #   «DEMON KING GANONDORF» 26664, pelea con HUD 26715-26755. 4830: el cuadro no abrió en la hoja (sin mirar)
    "NES": "uw-dDRszydY",      # LongplayArchive: The Legend of Zelda NES (720p, 12593 s, capítulos): 4:3 sin marco. Pantalla de
                               #   título «©1986 NINTENDO» 0-12 (9 cambia de color), historia con texto 26, cueva «IT'S DANGEROUS
                               #   TO GO ALONE!» 110, mundo exterior 118-180 (HUD arriba: caja la quita)
    "TOON": "OE4VkfYaP1w",     # GamePlayersUniverse: The Legend of Zelda (1989), episodio 1 «The Ringer» (1080p, 1016 s): 4:3
                               #   limpio, sin marca de agua. 0-60 entrada del Super Mario Super Show con actores (NUNCA). Frases
                               #   «excuse me, princess» (subtítulos automáticos): 104,6-106,3 · 315,8-318 · 683,2-685,2 («Well,
                               #   excuse me, princess!», la clásica)
    "IMAGI": "tTmK1pu4ZjU",    # Larry Bundy Jr: Legend of Zelda Movie Pitch (2007) (720p, 85 s): el piloto CGI de Imagi; buzón
                               #   negro + quemados del estudio («ruin_final» arriba a la izq., «Wed 28-Mar-2007 · bruce · 1514»
                               #   abajo) y la MARCA DEL YOUTUBER «YouTube.com/Larry» abajo a la der. (y 298-313 de 360) -> caja
    "IGN": "HBCzkz3gHb8",      # IGN (canal oficial): Legend of Zelda (April Fools' Day) Movie Trailer Premiere (720p, 167 s):
                               #   el tráiler ORIGINAL de la broma del 1-abr-2008. Buzón negro y mosca «ign.com» abajo a la der. ->
                               #   caja. 0-10 «IGN.COM PRESENTS» (NUNCA), 76-86 negro, 150+ créditos
    # ---- nuevas (22-dic; frases intro, d1-d3 y veredictos) ----
    "BEEDLE": "kWNv4lWM2A0",   # ZeldaCentral: BotW Switch 2 Edition 100 % Walkthrough Part 9 «Beedle & Blood Moon» (1620 s,
                               #   sin comentarios, sin cara ni marca del canal; HUD del juego; pantallas de carga con el logo
                               #   del juego 487, 1451, 1600-1610). Beedle en su puesto del Establo Ribera con la MOCHILA
                               #   gigante: 845-875 (845 «The name's Beedle», 865 opciones de diálogo, 875 menú de la tienda).
                               #   Altura: el 22-dic YouTube pedía «no soy un bot» a esta IP y solo el cliente android_vr
                               #   respondía (lista 360p); revisar la altura real antes de `medios`.
    # 22-dic, segundos nuevos en las fuentes de arriba (mirados en el storyboard sb0 de 320x180, cuadro cada ~10 s):
    #   BOTW: castillo de Hyrule en el valle desde la torre 559-579 (texto de Zelda del juego; 579 la Calamidad), panorámica
    #     de Hyrule con el anciano 659-680, Impa en Kakariko 2635-2650, LUNA DE SANGRE 3530-3557 (3547 texto del juego
    #     «Ganon's power grows... blood moon»), campeones en el Santuario 3876-3906, Dominio Zora con rótulo 4446-4466,
    #     el rey Rhoam vivo con Zelda 5700-5725, Espada Maestra en el pedestal del Árbol Deku 7605-7615, Yunobo 8302-8312
    #     (rótulo «YUNOBO»), desierto 10420-10440, Link y Zelda de cerca 10230 (plano corto: 10220 y 10240 son otra cosa),
    #     aldea Orni 13057-13087 (Saki rosa 13067), final: Link y Zelda en la colina 17193-17213, Zelda de azul 17263-17283
    #   TOTK: islas del cielo 1059-1099, «To the Kingdom of Hyrule» y salto 3028-3048, Link a caballo 4128-4138, Espada
    #     Maestra con Link y Zelda en el bosque 16940-16960, Ganondorf gerudo 20798-20808 (sonríe en 20808), Sonia y
    #     Ganondorf 15371-15391
    #   CINE: Link y Zelda tocan la ocarina con pentagrama 8075-8095, Espada Maestra en su pedestal del Templo del Tiempo
    #     8265-8295, Link adulto despierta callado (habla Navi) 8855-8875, la TRIFUERZA en el cielo contada por Sheik
    #     16700-16740 («power, wisdom, and courage» 16710), «when Ganondorf seized the Triforce, it broke into three parts»
    #     16750, Sheik se vuelve Zelda adulta 16810-16830
}

RECORTE = {
    "LPA": (0.0, 0.06, 0.0, 0.06),          # borde negro fino de la captura N64
    "MMA": (0.0, 0.06, 0.0, 0.06),
    "CINE": 0.0,
    "BOTW": 0.0,
    "TOTK": 0.04,                           # fuera la flechita «▷» de las cinemáticas
    "NES": (0.0, 0.24, 0.0, 0.0),           # fuera el HUD de arriba (si no, el 16:9 lo deja a medias)
    "TOON": 0.0,                            # 4:3: el 16:9 recorta arriba/abajo
    "IMAGI": (0.19, 0.122, 0.11, 0.183),    # fuera buzón, «ruin_final», fila de fecha y «YouTube.com/Larry» (mirado en 55,5/59,3/63,1)
    "IGN": (0.0, 0.12, 0.125, 0.108),       # fuera buzón y mosca de IGN (mirado en 104,5/108,3/112,1)
    "BEEDLE": 0.0,                          # limpio (HUD del juego)
}

# excepciones por (fuente, segundo de inicio)
RECORTE_ESPECIAL = {
    ("NES", 1): 0.0,                        # pantalla de título: sin HUD; el 16:9 deja logo, «©1986 NINTENDO» y PUSH START
}

# NO sirven o no se usan: solo para mirar
DESCARTADAS = {
    "ccWov_3pYCM": "Imagi Zelda pitch (SN VS, 2160p): reel del artista con previsualización gris encima y franja verde de rótulo (NO)",
    "ec6YrD4myII / FLpagY-7pZ4": "WildBrain (dueño de la caricatura): «This video is not available» desde aquí",
    "kURZ8HvSiWg / qzfXxkHrIBM / MEARUpAR8qA": "recopilaciones de «excuse me, princess» de fans: hay episodio original (TOON)",
    "68hPRumXhag / 8oqwFNKN8MA": "resubidas del tráiler de IGN (360p): hay el original de IGN",
    "M2r7Ex7_OiU / zGOM2mcfUt8 / Mb63_szxdYY": "tráileres FALSOS de fans hechos con IA o montaje (NO; nada de fan-films)",
    "RQ6hgzzk_o8": "World of Longplays Zelda NES: 360p (NES de LongplayArchive es 720p)",
    "8DRXGh2uGxo": "SourceSpy91 BotW 67 000 s: no hizo falta (las cinemáticas de GLP traen tramos jugados)",
    "XXqzvhcFJcI / B6z7jhnRH1g / LPx6PzVYfrs": "otros videos de Beedle (22-dic): no hizo falta, BEEDLE trae su presentación",
}
