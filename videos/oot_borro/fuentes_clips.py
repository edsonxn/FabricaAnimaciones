# -*- coding: utf-8 -*-
"""Fuentes de clips COMPROBADAS para oot_borro (11-dic-2026; formato de mario64_eliminado/fuentes_clips.py). Altura con yt-dlp
y segundos mirados en las hojas de previews/_scan/ (copias a 360p, un cuadro cada 1-6 s, hojas de 640x360 con el segundo
impreso). Catálogo por frase: clips_catalogo.md.

§R69: cada ítem borrado sale con un video donde SE VE ese ítem. Lo que es mod de fans (recreación de la demo de Space World 97
con los datos del overdump de 1997, mapas del overdump restaurados, Aria rearmada) va marcado RECREACIÓN en el catálogo.
ARIA y ARIB son de 480p: el motor solo los baja con FAB_MIN_ALTO=360 (secuencia_yt.py, 11-dic: clip feo del ítem correcto >
clip bonito de otro).

RECORTE = fracción que el motor recorta POR LADO (igual en x e y; luego cubre 16:9), o caja (izq, arr, der, abj) en fracciones
del cuadro cuando el marco no es simétrico. RECORTE_ESPECIAL = excepciones por (fuente, segundo de inicio) que pisan a RECORTE.
"""

FUENTES_ID = {
    # material de 1996-1997 (cuadros reales de la beta)
    "SW97": "qPmRdUfMAR0",     # PPLToast: Space World '97 B-roll (1080p, 152 s): tele alemana; logo «(3) Zelda 64» arriba a la der.
                               #   y subtítulos alemanes abajo en 16-22, 54-58, 104-108 y japoneses en 120-122
    "LAV": "k7TmfBK72LY",      # Lavkia: Zelda 64 Early 1997 Footage (1080p, 140 s): mayo 1997 limpio 2-62; 66-126 tele con «COMING SOON»
    "CHX": "ChxaOHdr6Ug",      # Mark Kurko: ZELDA 64 from 1995 to 1998 (1080p, 1024 s): Shoshinkai 96 28-46, mayo 1997 70-130 (4:3)
    "T96": "WxE_E4Ek8Fs",      # OKeijiDragon: teaser de 1996 (1080p, 28 s): franja vertical japonesa a la izq. (reserva)
    "PEA": "60fAVWVMb3w",      # peasoroms: «Nuevos elementos beta» (1080p, 1604 s): cartucho de F-Zero X 160-170, atlas de Hyrule
                               #   1997 vs final 172-339, texto del overdump en inglés (minas 1266-1276, medallas 1300), Ingo 1428-1480
    "OBI": "VxmD9EvB8gQ",      # The Obsessive Gamer: Beta Items and Abilities (1080p, 899 s): texto del overdump 83-89, hechizos,
                               #   flechas de 6 colores 298-346, hierba 454-467, mina 481-490, piezas de corazón 604-619.
                               #   NUNCA: 228-231 y 192-195 (Zelda 2D), 249-252 (Twilight Princess), 282-284 (Wind Waker),
                               #   479-480 (caparazón de Mario Kart), 288-291 (otro juego)
    "CUT": "HyUDlTb_8jI",      # The Obsessive Gamer: Complete Cut and Altered Maps (1080p, 2658 s): mujer de 1996-97 100-118, Lon Lon
                               #   beta 256-292, archivo de tiro a caballo 1859-1873, Valle Gerudo/desierto del overdump 2423-2459.
                               #   NUNCA 1113 (Breath of the Wild); 2487-2499 ventana de editor
    # recreaciones / restauraciones de fans (RECREACIÓN)
    "APG": "mpcn33k-3Mg",      # Appleguy: Space World 97 Demo Mod (1080p, 1519 s): texto de Saria 138-148, tutorial 196-202 (4:3)
    "ZPI": "lNxMpF5Vtw0",      # Zpinal X: SW97 Kokiri en N64 real (720p, 446 s): «…jara» 104-108, bosque viejo con niebla 330-444,
                               #   Link cae al vacío 426-444; marca roja del canal abajo a la izq.
    "H4K": "oZHAfOh_0zs",      # Hard4Games: Beta Kokiri Forest Restored (1080p, 278 s): bosque viejo con niebla 8-248 (rótulo z64me en 16)
    "ARIA": "ADVOOW4QMkI",     # Nick/Twili13: Restored object_human (480p, 58 s): modelo rearmado y animado 36-42 y 54-57
    "ARIB": "jMPiTODONcE",     # Bruce Shankle: Beta Aria (480p, 41 s): la mujer en la pradera de noche 10-32 (35 = texto de fan)
    "MRC": "6K_UTbP7QTU",      # MrCheeze: Beta Fire, Ice and Wind medallion spells restored (720p, 215 s): limpio
    "HEL": "hel-abpawhk",      # Linkssword123: Beta Horseback Archery (1080p, 187 s): arte de Zelda a la der. -> caja
    "ZFS": "AUci0fV7FWQ",      # ZFG: SW97 Recreation Mod (1080p, 17293 s): menú con «Ice Medal» 6461 y «Shadow Medal» 6601; columna
                               #   de directo a la izq. -> caja (reserva)
    # juego final y remake
    "LP": "GmxkUNP-Xv0",       # ZeldaCentral: OoT Switch Online 100 % (1080p, 64318 s): marco gris NSO. §R28: oot_mitos_reales usó
                               #   46955 y 47004; aquí nada a menos de 60 s de eso
    "LOO": "b_TDCpB2QHw",      # Looygi Bros.: Beta Zelda 64 Content Restored in the Remake (1080p, 568 s): Navi roja del remake
                               #   98-110, N64 amarilla 122-128, Sheik N64 206-227, arte 228-235, boceto 239-242, Sheik con espada en el
                               #   remake 258-282. Círculos amarillos del youtuber en 111-115, 236-238 y 243
    "NIK": "Kbwl62fiO88",      # Nikra: Arwing en el Bosque Kokiri (1080p, 105 s): limpio
    "ZEL": "LaDBeFZUyrQ",      # Zeltik: Why is there an Arwing in OoT (2160p, 535 s): Arwing de cerca 472-490, pradera 159-171,
                               #   Arwing vs Volvagia lado a lado 424-442. NUNCA: 0-12, 54, 246-294, 492-504, 516-534 (otros juegos)
    "MJB": "hqp4Ai44GMs",      # Majoran: Exploring MORE Unused Areas & Cutscenes (2160p, 915 s): subtítulos y logo del canal abajo
}

RECORTE = {
    "SW97": 0.0,
    "LAV": 0.0,
    "CHX": 0.125,                           # 4:3 con negro a los lados
    "T96": (0.16, 0.0, 0.125, 0.0),         # fuera la franja japonesa de la izq.
    "PEA": 0.0,
    "OBI": 0.0,
    "CUT": 0.125,                           # capturas 4:3 sobre fondo azul
    "APG": 0.125,
    "ZPI": (0.125, 0.0, 0.125, 0.07),       # 4:3 + marca roja del canal abajo
    "H4K": 0.125,
    "ARIA": 0.0,
    "ARIB": 0.0,
    "MRC": 0.0,
    "HEL": (0.0, 0.0, 0.33, 0.0),           # solo la ventana del juego (fuera el arte de la der.)
    "ZFS": (0.25, 0.0, 0.0, 0.0),           # fuera la columna del directo
    "LP": 0.131,                            # marco gris de Switch Online (4:3)
    "LOO": 0.0,
    "NIK": 0.0,
    "ZEL": 0.0,
    "MJB": (0.0, 0.0, 0.0, 0.16),           # fuera subtítulos y logo del canal
}

# excepciones por (fuente, segundo de inicio)
RECORTE_ESPECIAL = {
    ("SW97", 16): (0.0, 0.0, 0.0, 0.22),        # fuera el subtítulo alemán «Mit der Z-Taste… (rotes Viereck)»
    ("SW97", 110): (0.0, 0.0, 0.0, 0.08),       # Link a caballo (110-118): 104-108 llevaba subtítulo, por si se adelanta
    ("PEA", 160): 0.0,                          # foto del cartucho de pruebas de F-Zero X en la N64
    ("PEA", 200): (0.0, 0.2, 0.5, 0.22),        # solo el atlas de Hyrule de 1997 (mitad izq.), sin el mapa final
    ("PEA", 1266): (0.18, 0.12, 0.18, 0.12),    # texto en inglés «Got a mine!…» con el icono marcado
    ("LOO", 122): 0.125,                        # N64 final en 4:3
    ("LOO", 208): 0.125,
    ("LOO", 218): 0.125,
    ("LOO", 197): 0.125,                        # Impa N64 (la foto de la espada sheikah va dentro, arriba a la der.)
    ("LOO", 228): 0.0,                          # arte oficial
}

# NO sirven o no se usan: solo para mirar
DESCARTADAS = {
    "5NpyXobCaBU": "Jump Of Time (ES): memes, Mario Kart, fotos de Miyamoto/Aonuma, Twilight Princess: casi nada limpio",
    "nXtcPzRj8gI": "Hard4Games Items Preview: cara del youtuber (60) y visor de texturas",
    "AQ_z62W1w_4": "ZFG Playing a Leaked OoT Demo: columna de directo a la izq. y menús",
    "Rn5333pyMNg": "SrDarmith (2160p): avatar del gato abajo a la izq. en todo el video (RECREACIÓN): reserva con caja (0.25, 0, 0, 0)",
    "9EkpXnEguIU": "Majoran parte 1: nada de los 12 ítems (subtítulos + logo)",
    "XV6GP7nulhY / bd2xriTSzMY / ywLBhHs8q5o / 5lP_bvLKvzQ / hE4fP46Ca74": "Arwing <= 480p: hay NIK y ZEL en 1080-2160p",
    "b6YBUPfMWt8": "zel. SW97 Experience trailer = RECREACIÓN de fans (lo mismo que APG/ZPI, más corto)",
    "CLkfUpdi-Po / tEif7JQ7228": "SW97 de GlitterBerri 128p / GCN 240p",
    "8dCkOdHQqHw": "Looygi Link VS Star Fox: sin mirar (hay de sobra con NIK/ZEL)",
}
