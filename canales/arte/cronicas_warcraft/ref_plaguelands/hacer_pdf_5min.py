# -*- coding: utf-8 -*-
"""PDF de estudio (USO INTERNO, no se publica): animaciones y formas de presentar en los primeros 5 min de la
referencia «Azeroth Mapped Out – Plaguelands» (youtu.be/itdCdQPT9ug). 8-dic-2026.
Uso: python hacer_pdf_5min.py <ref_0_62.mp4> <ref_55_305.mp4>"""
import os, subprocess, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Image, Spacer, Table, TableStyle, KeepTogether, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

AQUI = os.path.dirname(os.path.abspath(__file__))
REF_A, REF_B = sys.argv[1], sys.argv[2]
CUAD = os.path.join(AQUI, "cuadros_5min"); os.makedirs(CUAD, exist_ok=True)
pdfmetrics.registerFont(TTFont("A", "C:/Windows/Fonts/arial.ttf"))
pdfmetrics.registerFont(TTFont("AB", "C:/Windows/Fonts/arialbd.ttf"))

# (minuto:segundo, [segundo extra para «antes → después»], tipo, título, cómo se ve y se mueve, nuestro kit)
# tipo: MAPA 2D · INTERFAZ · MINIS 3D · MUNDO 3D · MESA 3D · TRANSICIÓN
IT = [
 ("0:00", None, "MESA 3D", "Mesa de trabajo con el mapa del mundo",
  "Abre sobre un escritorio de madera con el mapa de pergamino extendido y objetos 3D encima (bolsa, figurita, velas), luz cálida "
  "y bruma verdosa. La cámara entra casi a ras de la mesa hacia el continente. Vuelve a la mesa en 0:40-0:52 para plantear el video.",
  "Tenemos la capa <b>escritorio</b>; la usamos poco. Ellos la usan como «sala» para el planteamiento y el título."),
 ("0:04", None, "MAPA 2D", "Letras gigantes del continente, intactas",
  "El nombre «EASTERN KINGDOMS» del propio mapa pasa enorme bajo la cámara, inclinado y con desenfoque en los bordes. Nada lo tapa.",
  "Tenemos (regla U15: fondo = mapa M del continente con sus letras)."),
 ("0:08", None, "MAPA 2D", "Zona desaturada = tierra enferma",
  "Las Tierras de la Peste se ven grises/desaturadas mientras el resto del mapa conserva su color. Dice «aquí pasa algo» sin una palabra.",
  "Parcial: <b>region</b>/<b>losa</b> tiñen; falta un modo «desaturar» animado."),
 ("0:10", None, "INTERFAZ", "Ventanita de clip con marco y cintilla de fuente",
  "Ventana pequeña con marco dorado que reproduce un clip del juego actual; abajo a la izquierda, cintilla oscura con el origen del material.",
  "Tenemos <b>tarjeta_video</b> + <b>cintilla_fuente</b>."),
 ("0:12", 14, "TRANSICIÓN", "Brasa que enciende el mapa y nos mete al 3D",
  "Un resplandor naranja nace en un punto del mapa, crece y nos lleva a un mundo 3D de noche con incendios (0:14), "
  "alcantarillas (0:16) y casas ardiendo (0:18-0:20). Es la apertura dramática: ~8 s.",
  "Tenemos <b>brasa</b> + <b>mundo</b> (Modo 3 Inmersión, §3.6)."),
 ("0:22", None, "INTERFAZ", "Partida de Warcraft III en ventana grande con su diálogo",
  "Ventana casi a pantalla completa con el clip del juego viejo y su propio cuadro de diálogo (retrato de Uther + texto). Placa arriba con el nombre.",
  "Tenemos <b>tarjeta_video</b> + <b>placa</b>."),
 ("0:32", 34, "MAPA 2D", "Las zonas suben en losa y aparece su nombre",
  "Las dos zonas se levantan juntas como una pieza con sombra suave; encima aparece «The Plaguelands» con la letra dorada del juego.",
  "Tenemos <b>losa</b> + glow + <b>rotulo_zona</b>."),
 ("0:36", None, "MAPA 2D", "Preguntas escritas sobre el mapa",
  "«WHY THIS NAME?» y luego «WHY IS IT STILL DYING?» aparecen una tras otra, grabadas en el mapa con su tipografía. El gancho se LEE.",
  "Parcial: <b>letrero</b>/<b>escribe</b>; falta el formato «pregunta tras pregunta»."),
 ("0:40", None, "TRANSICIÓN", "Desenfoque y alejamiento",
  "El mapa se desenfoca por completo y la cámara retrocede hasta la mesa. Nunca hay corte seco.",
  "Tenemos (DOF + cámara). Ojo: cada transición del video debe ser distinta (regla nuestra)."),
 ("0:42", None, "INTERFAZ", "Medallones de personaje unidos por una línea",
  "Retratos redondos con marco dorado y placa («A CULT – Kel'Thuzad», «A PRINCE – Arthas») surgen sobre la mesa unidos por una línea fina.",
  "Tenemos <b>medallon</b> + <b>enlace</b>."),
 ("0:44", 46, "MESA 3D", "Cuadros colgando sobre la mesa",
  "Dos capturas con marco de madera bajan y quedan colgadas en el espacio 3D, sobre la mesa, con su sombra.",
  "Parcial: <b>tarjeta_foto</b> es 2D; falta el cuadro 3D colgando en la escena."),
 ("0:48", None, "INTERFAZ", "QUEST ACCEPTED: el título como misión",
  "El título del video aparece como misión aceptada del juego: «QUEST ACCEPTED / Why is it called the Plaguelands? / The corpse of a kingdom…».",
  "Tenemos <b>mision_aceptada</b>."),
 ("0:52", None, "INTERFAZ", "Placa de capítulo + barra de capítulos",
  "Placa de pergamino «CHAPTER I – The Plaguelands Today» entra abajo a la izquierda. Arriba a la derecha queda fija una barra con un punto por "
  "capítulo (se enciende el actual) y arriba a la izquierda una pestaña con el nombre del capítulo. 3 capítulos en 5 min (0:52, 2:09, 3:41).",
  "Tenemos <b>tarjeta_capitulo</b> + <b>rastreador_capitulos</b>."),
 ("0:54", None, "MAPA 2D", "Nombre de zona con la letra del juego",
  "«Western Plaguelands (Contested Territory)» en la letra naranja que sale al entrar a una zona en el juego.",
  "Tenemos <b>rotulo_zona</b>."),
 ("0:57", None, "MAPA 2D", "Río nombrado con letras grabadas",
  "«THONDRORIL RIVER» aparece grabado siguiendo el río, como si siempre hubiera estado en el mapa.",
  "Tenemos <b>letrero</b>."),
 ("0:59", None, "INTERFAZ", "Placa negra con borde dorado",
  "La etiqueta de lugar base: placa oscura, borde dorado, mayúsculas con serifa. Es la que más se usa en todo el video.",
  "Tenemos <b>placa</b>."),
 ("1:01", 65, "MAPA 2D", "Región entera teñida + título espaciado + subplaca",
  "Tres zonas se tiñen de azul como un solo reino, con título grande y espaciado «KINGDOM OF LORDAERON». Debajo de «TIRISFAL GLADES» "
  "se apila una segunda placa: «NOT PART OF THE PLAGUELANDS».",
  "Parcial: <b>region</b> tiñe; la subplaca apilada se arma con <b>placa</b>."),
 ("1:07", None, "MAPA 2D", "Entrar del continente al mapa de la zona (tecla M)",
  "Acercamiento suave del continente al mapa M de la zona (gris, enferma); las vecinas siguen a color y desenfocadas.",
  "Tenemos (U14)."),
 ("1:09", None, "INTERFAZ", "Punto dorado + placa de dos líneas",
  "Un punto brillante marca el lugar y sale la placa «CAER DARROW / Darrowmere Lake» (nombre + qué es).",
  "Tenemos <b>placa_nombre</b>."),
 ("1:11", None, "INTERFAZ", "Tarjeta con imagen unida al punto por línea punteada",
  "Captura con marco dorado, título y descripción («Scholomance – the school beneath Caer Darrow») y una línea punteada hasta el punto.",
  "Tenemos <b>tarjeta_foto</b> + <b>conector</b>."),
 ("1:13", None, "MAPA 2D", "Mancha de color que se expande sobre un lugar",
  "Un círculo morado crece sobre la isla (nigromancia), como tinta que se extiende.",
  "Tenemos <b>sello</b> (no repetirlo en el video)."),
 ("1:17", None, "MINIS 3D", "Un solo mini con su foco de luz",
  "Un personaje 3D pequeño de pie sobre el mapa con un círculo de luz cálida a sus pies; el resto se oscurece un poco.",
  "Tenemos <b>modelo</b> + <b>luz</b>."),
 ("1:25", None, "INTERFAZ", "Cita en tarjeta de papel con su fuente",
  "Tarjeta de pergamino con la cita en mayúsculas pequeñas y, debajo, de dónde sale.",
  "Tenemos <b>cita</b>."),
 ("1:27", 89, "TRANSICIÓN", "Agujero en llamas en el mapa → la ciudad 3D emerge",
  "El papel se quema en el punto de Stratholme (borde de fuego) junto a la pantalla de carga enmarcada; en 1:29 la ciudad sale en 3D oscura "
  "con niebla y la cámara se mete en ella.",
  "Tenemos <b>brasa</b> + <b>diorama</b>/<b>mundo</b>."),
 ("1:31", 101, "MUNDO 3D", "Vuelo por el mundo real del juego",
  "La cámara vuela entre hongos gigantes hacia Naxxramas flotando, con luz verde. Es el SEGUNDO y último 3D grande de los 5 min (~13 s).",
  "Tenemos <b>mundo</b> (≤ 5 % del tiempo)."),
 ("1:37", None, "MUNDO 3D", "Título grande dentro del 3D",
  "«NAXXRAMAS» en letras grandes y espaciadas con brillo, en el tercio inferior; arriba a la izquierda, placa con el contexto.",
  "Tenemos <b>rotulo</b>."),
 ("1:43", None, "INTERFAZ", "Ícono de mazmorra + pantalla de carga",
  "Ícono pequeño de mazmorra con su nombre sobre el mapa y, al lado, la pantalla de carga clásica en un cuadro grande.",
  "Tenemos icono + <b>tarjeta_foto</b>."),
 ("1:45", None, "INTERFAZ", "Medallón unido a un ícono",
  "El medallón de Kel'Thuzad («THE LICH») aparece y se une con una línea al ícono de Naxxramas: quién manda dónde.",
  "Tenemos <b>medallon</b> + <b>enlace</b>."),
 ("1:51", None, "MAPA 2D", "Subzona resaltada en blanco + ventana de clip",
  "El área de la Capilla de la Esperanza de la Luz se rellena/contornea en blanco; al lado, ventana con un clip de juego.",
  "Parcial: falta «contorno de subzona»; <b>tarjeta_video</b> sí."),
 ("1:59", None, "INTERFAZ", "Ventana de diálogo del PNJ con resaltado progresivo",
  "La ventana real del juego (Eitrigg) y, mientras la voz lee, las frases se pintan de amarillo una tras otra.",
  "Tenemos <b>dialogo</b> con resaltados."),
 ("2:05", None, "INTERFAZ", "Palabra clave enorme en el centro",
  "«“KNOWN AS.”» aparece grande en el centro, sobre el mapa, mientras la ventana sigue a un lado.",
  "Parcial (<b>cita</b>/<b>rotulo</b>)."),
 ("2:07", 133, "MAPA 2D", "La zona cambia de color: gris → verde = el pasado",
  "Las Tierras de la Peste se vuelven verdes y vivas (antes de la plaga) y aparece grabado «RICH, GREEN COUNTRY / farms, villages, forests». "
  "Con el capítulo II.",
  "Parcial: falta el cambio de color animado de la zona (de un estado a otro)."),
 ("2:21", None, "INTERFAZ", "Retrato del rey + ícono de capital",
  "Pin de «CAPITAL CITY» y medallón «KING TERENAS» debajo, sobre el reino teñido.",
  "Tenemos <b>medallon</b> + icono."),
 ("2:29", 153, "INTERFAZ", "Mapa viejo de Warcraft III + barrido antes/después",
  "Ventana con el mapa dibujado de Warcraft III (Andorhal); una cortina vertical barre y revela el mapa de WoW del mismo sitio («RUINS OF ANDORHAL»).",
  "Tenemos <b>comparador</b>."),
 ("2:35", 157, "INTERFAZ", "Pueblos que aparecen uno a uno con su placa",
  "Pines con placa salen en secuencia (Hearthglen, Stratholme…) y su subzona brilla un instante.",
  "Tenemos <b>placa</b> en secuencia."),
 ("2:43", None, "INTERFAZ", "Libro del juego abierto con frase resaltada",
  "La interfaz de libro del juego («Annals of Darrowshire») con una frase marcada en amarillo.",
  "Parcial (<b>carta</b>/<b>dialogo</b>); falta el estilo «libro del juego»."),
 ("2:55", None, "INTERFAZ", "Portada de novela parada como fuente",
  "La portada del libro «Of Blood and Honor» queda de pie abajo a la izquierda mientras se cuenta esa historia.",
  "Falta: portada/objeto-fuente de pie."),
 ("2:57", 185, "MINIS 3D", "Minis que ACTÚAN la historia",
  "Tirion camina; aparece Eitrigg; surge una torre en ruinas 3D (3:01) que se DERRUMBA en escombros (3:05-3:07); se forma una escuadra de "
  "caballeros (3:11). Etiqueta «TIRION DEFENDS HIM». Unos 36 s seguidos de minis actuando.",
  "Tenemos <b>modelo</b>/<b>peones</b>; falta un modelo que se derrumba."),
 ("3:01", None, "INTERFAZ", "Cita con retrato pequeño (el personaje habla)",
  "Placa oscura con retrato redondo pequeño + la frase del personaje + su fuente, junto a los minis.",
  "Tenemos <b>cita</b>."),
 ("2:59", None, "INTERFAZ", "Reparto de personajes fijo en las esquinas",
  "Los medallones de Tirion (arriba-derecha) y Eitrigg (arriba-izquierda) se quedan mientras dura su historia: el espectador sabe quién es quién.",
  "Parcial: falta «reparto fijo» que dure varias frases."),
 ("3:19", None, "MAPA 2D", "Flecha curva + cartel rojo de veredicto",
  "Flecha azul curva hacia un ícono, cartel rojo «GUILTY OF TREASON» y placa «KNIGHTS OF THE SILVER HAND».",
  "Tenemos <b>flecha</b> + <b>placa_veredicto</b>."),
 ("3:23", 205, "INTERFAZ", "Medallón que cambia de estado (a gris)",
  "El retrato de Tirion pierde el color (exiliado) y bajo su mini aparece «EXILE / Tirion's hut».",
  "Falta: cambio de estado del medallón."),
 ("3:27", 209, "MINIS 3D", "Ruta roja + ejército de minis en marcha",
  "Una línea roja se dibuja y un grupo de orcos mini corre por ella; cartel rojo «THRALL'S NEW HORDE»; medallón de Eitrigg «FREE».",
  "Parcial: <b>ruta</b> + <b>peones</b>; falta que corran siguiendo la ruta."),
 ("3:35", 217, "INTERFAZ", "Lista que se tacha",
  "Bajo el medallón: «HIS TITLE» se tacha, luego «HIS HOME» se tacha, y queda «HIS SON». Lo que perdió, en tres golpes.",
  "Falta: lista con tachado."),
 ("3:39", 221, "TRANSICIÓN", "Alejamiento al continente + capítulo III",
  "La cámara se aleja hasta ver el norte entero y entra la placa «CHAPTER III – Grain and Cauldrons».",
  "Tenemos."),
 ("3:45", None, "INTERFAZ", "Página escaneada del manual con resaltado que avanza",
  "Escaneo de una página del manual de Warcraft III a la derecha; las líneas se resaltan en amarillo según avanza la voz. Abajo, la caja del juego como fuente; "
  "un mini de Kel'Thuzad en Dalaran con su medallón.",
  "Falta: página escaneada con resaltado progresivo."),
 ("4:03", 251, "MAPA 2D", "Ruta en arco a otro continente",
  "La cámara se aleja hasta Rasganorte; un arco morado va de Dalaran al Trono Helado y regresa a Lordaeron («IN DISGUISE»); cita con retrato abajo.",
  "Tenemos <b>ruta</b> en arco."),
 ("4:15", 257, "INTERFAZ", "Frase del juego centrada con retrato",
  "«I'M SORRY I CAN'T STAY AND CHAT, BUT…» y luego «DUTY CALLS.» centradas bajo un medallón: el chiste lo cuenta el propio juego.",
  "Tenemos <b>cita</b> (variante centrada)."),
 ("4:21", 269, "MINIS 3D", "El culto se multiplica y se esparce",
  "Minis encapuchados aparecen en grupo y se multiplican; puntos morados se reparten por todo el mapa (células del culto).",
  "Parcial: <b>peones</b>; falta «puntos que se esparcen»."),
 ("4:33", 275, "INTERFAZ", "Medallón que cambia de imagen (cara → calavera)",
  "El retrato de Kel'Thuzad se transforma en el del Exánime: «ETERNAL LIFE…».",
  "Falta: cambio de imagen del medallón."),
 ("4:39", None, "INTERFAZ", "Ventana con clip de Warcraft III sobre el mapa",
  "Clip del juego viejo con marco dorado encima del mapa, con cintilla de fuente.",
  "Tenemos <b>tarjeta_video</b>."),
 ("4:43", 287, "INTERFAZ", "Documento que se encoge a la esquina",
  "La página del manual se hace pequeña y se va a la esquina superior derecha; el mapa sigue contando.",
  "Falta: «minimizar a la esquina»."),
 ("4:51", None, "MAPA 2D", "Aros de luz sobre los campos",
  "Círculos verdes brillan sobre las granjas (los graneros que se envenenarán).",
  "Parcial (anillos de una toma vieja; falta el genérico)."),
 ("4:57", None, "INTERFAZ", "Ventana de PNJ del otro lado",
  "Otra ventana de diálogo (Eva Sarkhoff), ahora a la izquierda, con su resaltado. Es la TERCERA vez que usan este formato en 5 min.",
  "Tenemos <b>dialogo</b>."),
]

def seg(mm_ss):
    m, s = mm_ss.split(":"); return int(m) * 60 + int(s)

def cuadro(t):
    ruta = os.path.join(CUAD, f"c_{t:03d}.jpg")
    if not os.path.exists(ruta):
        src, tt = (REF_A, t) if t < 55 else (REF_B, t - 55 + .4)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{tt:.2f}", "-i", src, "-frames:v", "1",
                        "-vf", "scale=960:-2", "-q:v", "4", ruta], check=True)
    return ruta

COL = {"MAPA 2D": "#3f7d3a", "INTERFAZ": "#7a5a1e", "MINIS 3D": "#2f5f8f", "MUNDO 3D": "#6b2f8f",
       "MESA 3D": "#8f4a2f", "TRANSICIÓN": "#555555"}
st_t = ParagraphStyle("t", fontName="AB", fontSize=12.5, leading=15, spaceAfter=2)
st_d = ParagraphStyle("d", fontName="A", fontSize=10, leading=13)
st_k = ParagraphStyle("k", fontName="A", fontSize=9.5, leading=12, textColor=colors.HexColor("#1d4f7a"))
st_h = ParagraphStyle("h", fontName="AB", fontSize=20, leading=24, spaceAfter=8)
st_p = ParagraphStyle("p", fontName="A", fontSize=11, leading=15, spaceAfter=5)

ANCHO = A4[0] - 30 * mm
salida = os.path.join(AQUI, "referencia_5min.pdf")
doc = SimpleDocTemplate(salida, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=13 * mm, bottomMargin=12 * mm,
                        title="Referencia Plaguelands — 5 min — estudio interno")
H = []
H.append(Paragraph("Lo que hace la referencia en sus primeros 5 minutos", st_h))
H.append(Paragraph("«Azeroth Mapped Out – Plaguelands» (youtu.be/itdCdQPT9ug), del 0:00 al 5:03. Estudio interno de la Fábrica (8-dic): "
                   "una ficha por animación o forma de presentar, con su cuadro, cómo se mueve y si ya lo tenemos en el Kit Atlas.", st_p))
n3d = sum(1 for i in IT if i[2] in ("MINIS 3D", "MUNDO 3D", "MESA 3D"))
H.append(Paragraph(f"<b>{len(IT)} fichas</b>: {sum(1 for i in IT if i[2]=='INTERFAZ')} de interfaz, {sum(1 for i in IT if i[2]=='MAPA 2D')} de mapa 2D, "
                   f"{n3d} con objetos 3D, {sum(1 for i in IT if i[2]=='TRANSICIÓN')} transiciones.", st_p))
H.append(Paragraph("<b>Reparto del tiempo</b> (aprox., contado en cuadros cada 2 s):", st_p))
tabla = [["Qué hay en pantalla", "Tiempo", "%"],
         ["Mapa 2D (pergamino / mapa M) con placas, tarjetas y ventanas encima", "≈ 3:10", "≈ 62 %"],
         ["Mapa + minis 3D actuando encima", "≈ 1:00", "≈ 20 %"],
         ["Mundo 3D completo (0:12-0:20 y 1:29-1:42)", "≈ 0:21", "≈ 7 %"],
         ["Clip del juego a casi pantalla completa (0:20-0:30)", "≈ 0:10", "≈ 3 %"],
         ["Mesa 3D con el mapa (0:00-0:02 y 0:40-0:52)", "≈ 0:14", "≈ 5 %"]]
t = Table(tabla, colWidths=[ANCHO * .66, ANCHO * .17, ANCHO * .17])
t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "A", 10), ("FONT", (0, 0), (-1, 0), "AB", 10),
                       ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#efe4c8")), ("GRID", (0, 0), (-1, -1), .4, colors.grey),
                       ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
H += [t, Spacer(1, 8)]
H.append(Paragraph("<b>Lo que aprendí</b>", st_t))
for x in [
    "Tienes razón: <b>el 3D con objetos no se usa siempre</b>. El mundo 3D completo sale solo 2 veces en 5 min (la apertura y Naxxramas), "
    "~7 % del tiempo y siempre para un lugar o suceso icónico. Los minis 3D salen cuando hay una ESCENA que actuar (Tirion y Eitrigg, el culto).",
    "El escenario es el mapa, y <b>el mapa cuenta con colores</b>: gris = peste, verde = antes de la plaga, azul = el reino, morado = el culto.",
    "<b>Cada frase trae un elemento</b> (placa, medallón, tarjeta, línea, mini, cita): uno nuevo cada 2-3 s.",
    "<b>Fuentes del juego en pantalla</b> con resaltado que avanza al ritmo de la voz: ventana del PNJ, libro del juego, página del manual, cintilla de fuente.",
    "<b>Los personajes son medallones</b> que se quedan en las esquinas mientras dura su historia y <b>cambian de estado</b> (a gris al exiliarse, "
    "de cara a calavera al volverse Exánime).",
    "<b>Los minis actúan</b>: caminan, aparecen, una torre se derrumba, un ejército corre por una ruta roja. No posan.",
    "<b>Interfaz fija</b>: barra de capítulos arriba a la derecha, pestaña con el capítulo arriba a la izquierda, cintilla de fuente abajo a la izquierda. "
    "3 capítulos en 5 min.",
    "Transiciones siempre suaves: desenfoque + alejamiento, o el papel que se quema y deja salir el 3D. Nunca corte seco.",
    "<b>Ojo (dato para ti)</b>: ellos SÍ repiten formatos (ventana de PNJ 3 veces, placa de capítulo 3, medallones muchas) cambiando contenido y lugar. "
    "Nuestra regla «nada se repite» es más estricta que la referencia: cuesta más tiempo por video. La sigo; solo para que lo sepas."]:
    H.append(Paragraph("• " + x, st_p))
H.append(Spacer(1, 4))
H.append(Paragraph("<b>Lo que nos falta</b> (lo sumo al kit): cambio de estado/imagen del medallón · lista que se tacha · página escaneada con resaltado "
                   "progresivo · documento que se minimiza a la esquina · zona que cambia de color de un estado a otro · contorno de subzona · "
                   "modelo que se derrumba · minis que corren siguiendo una ruta · puntos que se esparcen · portada/objeto-fuente de pie · "
                   "cuadro 3D colgando · reparto fijo de medallones · preguntas que se escriben una tras otra.", st_p))
H.append(PageBreak())

for k, (mmss, extra, tipo, tit, desc, kit) in enumerate(IT, 1):
    t0 = seg(mmss)
    if extra:
        w = (ANCHO - 4 * mm) / 2
        im = Table([[Image(cuadro(t0), w, w * 9 / 16), Image(cuadro(extra), w, w * 9 / 16)]], colWidths=[w + 2 * mm, w + 2 * mm])
        im.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
        cuando = f"{mmss} → {extra // 60}:{extra % 60:02d}"
    else:
        im = Image(cuadro(t0), ANCHO * .82, ANCHO * .82 * 9 / 16); cuando = mmss
    cab = Paragraph(f"<font color='{COL[tipo]}'>■ {tipo}</font> &nbsp; <font color='#888888'>{cuando}</font> &nbsp; {k}. {tit}", st_t)
    H.append(KeepTogether([cab, im, Spacer(1, 3), Paragraph(desc, st_d), Spacer(1, 2),
                           Paragraph("<b>Nuestro kit:</b> " + kit, st_k), Spacer(1, 11)]))
doc.build(H)
print(salida, os.path.getsize(salida) // 1024, "KB")
