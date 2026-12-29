# -*- coding: utf-8 -*-
"""MOTION GRAPHICS «interfaz de Elden Ring» por código (Runa Caída; primer uso `er_radagon_atrocidades`, 14-oct-2026).
Hermano de nucleo/mg_tes.py (Skyrim) y mg_wow.py con la estética de los menús de Elden Ring: Garamond (la serif del juego
es una garalda; en Windows la más parecida es GARA.TTF), dorado viejo para los títulos, pergamino para el texto, paneles
casi negros con filete dorado fino y el rótulo grande con banda negra difusa de «ENEMIGO ABATIDO». CERO cifras ni citas
inventadas: solo lo que el guion ya dice.

Uso desde videos/<v>/efectos.py (FX `mg` de nucleo/secuencia_fx.py; acepta de/a o en/dur):
    import mg_er as E
  puesto(arriba, titulo)                         banda negra a lo ancho + título dorado que entra cerrando el espaciado
  descripcion(nombre, texto, tipo=None, icono=None)   ficha de descripción de objeto; *entre asteriscos* = dorado
  mensaje(lineas)                                mensaje del suelo (texto ámbar que brilla); una línea por marca
  doble_vida()                                   esquema de matrimonios: Márika-Godfrey / Radagon-Rennala -> exilio -> fusión
  gemelos()                                      un solo dios que se parte en dos hijos con su maldición
  hilos(centro, nombres, titulo)                 el encanto: un centro dorado con seguidores atados por hilos; la última marca
                                                 corta los hilos y los seguidores se enfrentan (rojo)   (er_miquella_atrocidades)
  cosido(alma, cuerpo, resultado)                alma de uno + cuerpo de otro -> un solo ser «cosido»
  cruces(etiquetas, total=13)                    fila de cruces que se encienden una por marca con lo que se abandona
  triada(filas, titulo)                          columnas que entran por marca; la última resalta en ámbar
  marionetas(titiritero, munecos, dueno)         cruceta con muñecos colgando; la última marca le da la vuelta: el titiritero
                                                 cuelga de los hilos de `dueno` (er_ranni_atrocidades, 21-oct-2026)
  sombra(ama, sombra, amos)                      los Dos Dedos atan a la Empírea y a su sombra; ella corta su hilo y la
                                                 sombra enloquece en rojo
  domino(fichas)                                 fila de fichas que caen una sobre otra (causa -> efecto); la última en rojo
  constelacion(nombres, centro, tu, remate)      estrellas unidas a la Luna que se apagan una por marca; quedan la Luna y «Tú»
  juramento(clausulas, firmas, remate)           contrato en pergamino: cláusulas por marca, firmas que se pudren, sello rojo
                                                 (er_malenia_atrocidades, 23-oct-2026)
  contagio(nombres, centro, remate)              flor escarlata que late; una vena roja tiñe cada nombre del anillo por marca
  floraciones(etiquetas, final)                  tres capullos: se abren la 1.ª y la 2.ª; la 3.ª late en rojo con `final`
  repudio(madre, hijas, remate)                  madre unida a sus hijas por hilos dorados que se parten en rojo
  acuerdo(da, pides, letra, remate)              contrato de dos columnas; la letra pequeña crece en rojo y sella «Deber»
                                                 (er_melina_atrocidades, 27-oct-2026)
  ecos(lineas, firma, revela)                    citas que se escriben con el Círculo de Elden girando; la firma se tacha
  arbol_arde(etapas)                             el Árbol Áureo por código: la llama llega, trepa, la copa arde, llueve ceniza
  muerte_suelta(nombres, remate)                 Runa de la Muerte presa en eslabones que saltan; ondas que tachan a todos
  lanzas(bando, centro, tu)                      las lanzas del enemigo se clavan en el león rojo y vuelven contra ti como
                                                 flechas de gravedad (er_radahn_atrocidades, 28-oct-2026)
  cielo_sujeto(atados, quien, remate)            cielo quieto: hilos de gravedad atan estrellas (destinos) a `quien`; al caer
                                                 se rompen, el cielo gira y cae una estrella
  balanza(izq, der, pesos, remate)               balanza de pruebas que se inclina por marca; al final vuelve al centro
  espejo(padre, hijo, papel_padre, papel_hijo, idolo)   el padre y el hijo acaban en el mismo papel; el ídolo se tacha
  cien(titulo, encendidos, remate)               100 estrellas apagadas; se encienden N (campaña de suscripción, 30-oct-2026)
  dos_nombres(a, b, remate)                      dos cartas (Margit / Morgott) que se funden en una; la primera se deshace
                                                 como su capa raída (er_morgott_atrocidades, 5-nov-2026)
  pila(etiquetas, remate)                        capas de cadáveres que caen sobre la muralla; el Árbol brilla encima
  subsuelo(arriba, abajo, sello, remate)         corte de la ciudad dorada y las celdas del subsuelo; el sello se estampa
  cuenta_atras(numeros, final, sub_final, remate)  Tres/Duo/Unus: anillos rojos que se cierran sobre «Tú»; NIHIL late y vacía
                                                 tu vida (er_mohg_atrocidades, 10-nov-2026)
  reclutamiento(pasos, remate)                   escalera de sangre (Varré, dedo, paño, medalla); arriba, Mohg no responde
  dinastia(cabeza, sub, filas, arriba, remate)   organigrama de la dinastía; la sangre de todas las ramas sube a la Madre Informe
  trono_vacio(nombres, remate)                   nombres que buscan el trono y se tachan; crece el muro de espinas
  votacion(a, b, titulo, caja, remate)           dos voces con su onda (la que habla brilla), caja de comentario que se escribe
                                                 sola y balanza SIN cifras (er_godrick_atrocidades, 11-nov-2026)
  injerto(centro, sub, miembros, remate)         torso al que vuelan miembros uno por marca y se cosen con puntadas rojas
  linaje(raiz, hijos, medio, remate)             corona de Godfrey; el tronco se apaga de oro a gris; los hijos brotan miembros cosidos
  cadena(eslabones, preso, amo, remate)          eslabones de la Orden al preso que se encienden en rojo por marca
  expediente(acusado, sub, cargos, ya, sello)    ficha de acusación recurrente: un cargo por marca con palomita roja y sello
                                                 CULPABLE (er_sinluz_atrocidades, 16-nov-2026)
  audiencia(campeones, tu, remate)               campeones que entran en las fauces de la serpiente; «Tú», el siguiente
  uvas(etiquetas, remate)                        racimo de uvas que giran y son ojos; etiquetas a sus dueños; remate rojo
  paciencia(n, umbral, quien, basta, remate)     9 raíces: doradas hasta la 4.ª, sello «Basta», luego rojas hasta la 9.ª
  estandartes / contencion / gracia_perdida      (er_godfrey_atrocidades, 19-nov-2026)
  inquisicion(instrumentos, remate, titulo)      archivo de la inquisición: una ficha (icono + nombre) por marca y sello rojo
                                                 final (er_rykard_atrocidades, 22-nov-2026)
  red_secuestro(origenes, destino, remate)       lugares que se encienden por marca; líneas punteadas rojas convergen en la placa
  estandarte_caido(emblema, quien, remate)       estandarte con emblema dorado que se agrieta, se tacha en X y cae
  incubadora(etiqueta, sub, remate)              bolsa amniótica húmeda que gotea; serpiente enroscada dentro; etiqueta escrita
  recibo(concepto, pagador, cobrador, pago, sello)   recibo en pergamino, una línea por marca, sello rojo «COBRADO»
  medalla(icono, nombre, efecto, cita, remate)  ficha de talismán: barra de ATAQUE que sube con cada baja, cita en carmín y
                                                 sello sobre el medallón (er_messmer_atrocidades, 24-nov-2026)
  empalados(n, titulo, sub, remate)              lanzas que se alzan con una bestia divina colgada; el fuego sube de todas
  tumba(nombres, motivo, lloro, remate)          corte del suelo: losas con nombre que bajan y se encadenan; cae una lágrima
  sopa(nombre, antes, despues, remate, icono)    cuenco que humea; el vapor se apaga y el termómetro baja a gris frío
  despojados(dentro, fuera, cita, remate)        círculo de la gracia del oro; los de fuera se tachan en carmín con llamas
  tomos(libros, etiqueta, hud)                   torre de tomos (grosor = duración real de cada video) y regla en minutos; la
                                                 torre rompe el panel y se vuelca (er_lugares_pisaste, 4-dic-2026)
  molino(pruebas, arbol, lugar, modo)            molino de Dominula a contraluz del Árbol: una prueba por aspa; modo «avance»
  forja_enterrada(icono, clave, remate)          molde de un señor sin rasgos que se llena de plata, se congela y se entierra
  eclipse_fallido(pasos, quien, desde, ...)      sol helado que pierde el color con cada plegaria; el eclipse falla o no acaba
  mesa_peones(fase, ...)                         la Mesa Redonda en 2.5D como tablero de Gideon (fases avance/peones/recadero)
  tres_avisos(avisos, tu, remate)                la puerta de la casa y tus huellas que no paran; cada aviso sale en rojo con su
                                                 número; la puerta se abre y arde el ojo de la llama (er_midra_atrocidades, 10-dic)
  receta_ciega(autor, nota, ingredientes, ...)   página quemada del manual con los ojos del autor quemados; a la receta le falta
                                                 un ojo y cae en su casilla; el resultado se enciende
  espadon_interior(icono, etapas, remate)        silueta atravesada por el espadón; las púas crecen DENTRO y luego salen como
                                                 ramas; abajo late el pulso: sigue vivo
  linea_perdida(versiones, falta, remate)        el mismo texto del juego en tres idiomas; la última línea que falta en la 1.ª
                                                 columna late como hueco rojo y cae el sello «No aparece»
  precio_traicion(izq, der, remate)              dos probetas de runas que suben hasta la cifra REAL de cada jefe; la razón
                                                 «×1,75» y el remate en carmín (er_bayle_atrocidades, 16-dic-2026)
  flores_caidos(n, lema, recoge)                 silueta del pico con magma; guerreros que suben y caen y donde caen brota una
                                                 Flor cálida; «Tú» sube y las arranca (contador n/n)
  encargo(eslabones, remate, sello)              cadena de manos (retratos) por la que viaja una brasa; sello «SÍ» sobre «Tú»
  algun_dia(cita, repite, remate, icono)         el Corazón (ícono real) late en un anillo de brasas que se apaga línea a línea
                                                 de la cita y se queda en UN segmento temblando: nunca llega a cero
  precio_abrazo / marca_partida / alma_compartida / capas_sueno / orden_corregido      (er_fia_atrocidades, 28-dic-2026)
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ORO, ORO_OSC, PERGAMINO, GRIS, AMBAR, ROJO = (214, 182, 110), (140, 112, 60), (226, 216, 190), (150, 142, 126), (255, 186, 92), (176, 52, 40)
# Tonos derivados de la paleta (er_lugares_pisaste, 4-dic-2026): se definen UNA sola vez aquí y los comparten tomos, molino,
# forja_enterrada, eclipse_fallido y mesa_peones. PLATA = metal sin color (la lágrima líquida y el sol «carente de color»).
PLATA, PLOMO, HIELO_SOL = (204, 208, 214), (118, 124, 134), (236, 244, 255)
AZUL_PINTURA, PIEDRA, HIERRO = (26, 38, 84), (58, 54, 48), (36, 34, 33)
_fc = {}


def fuente(estilo, tam):
    """estilo: «r» (GARA), «b» (GARABD), «i» (GARAIT)."""
    k = (estilo, tam)
    if k not in _fc:
        _fc[k] = ImageFont.truetype({"r": "C:/Windows/Fonts/GARA.TTF", "b": "C:/Windows/Fonts/GARABD.TTF",
                                     "i": "C:/Windows/Fonts/GARAIT.TTF"}[estilo], tam)
    return _fc[k]


def _eo(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def _es_cjk(c):
    """16-dic-2026 (er_bayle: «暴君» salía en cuadritos, §R72): Garamond no trae kanji/kana."""
    o = ord(c)
    return 0x3000 <= o <= 0x30FF or 0x3400 <= o <= 0x9FFF or 0xFF00 <= o <= 0xFFEF


_fcjk = {}


def _fuente_cjk(f):
    """Suplente con kanji del mismo tamaño que `f` (Yu Gothic → MS Gothic → Meiryo)."""
    t = getattr(f, "size", 40)
    if t not in _fcjk:
        _fcjk[t] = f
        for nombre in ("YuGothM.ttc", "msgothic.ttc", "meiryo.ttc"):
            try:
                _fcjk[t] = ImageFont.truetype(nombre, int(t * .9))
                break
            except OSError:
                continue
    return _fcjk[t]


def _ancho(d, s, f, track):
    return sum(d.textlength(c, font=_fuente_cjk(f) if _es_cjk(c) else f) for c in s) + track * (len(s) - 1)


def _texto(d, xy, s, f, color, ancla="la", alfa=255, track=0, sombra=True):
    a = int(max(0, min(255, alfa)))
    if a <= 0:
        return
    if not track:
        if sombra:
            d.text((xy[0] + 2, xy[1] + 2), s, font=f, fill=(0, 0, 0, int(a * .85)), anchor=ancla)
        d.text(xy, s, font=f, fill=tuple(color) + (a,), anchor=ancla)
        return
    w = _ancho(d, s, f, track)
    x = xy[0] - (w / 2 if ancla[0] == "m" else w if ancla[0] == "r" else 0)
    for c in s:
        fc = _fuente_cjk(f) if _es_cjk(c) else f
        if sombra:
            d.text((x + 2, xy[1] + 2), c, font=fc, fill=(0, 0, 0, int(a * .85)), anchor="l" + ancla[1])
        d.text((x, xy[1]), c, font=fc, fill=tuple(color) + (a,), anchor="l" + ancla[1])
        x += d.textlength(c, font=fc) + track


def _brillo(im, radio=10, fuerza=1.0):
    """Halo: copia desenfocada del propio texto debajo (el dorado del juego brilla un poco)."""
    g = im.filter(ImageFilter.GaussianBlur(float(radio)))
    a = np.array(g)
    a[..., 3] = np.clip(a[..., 3].astype(np.float32) * fuerza, 0, 255).astype(np.uint8)
    out = Image.fromarray(a)
    out.alpha_composite(im)
    return out


def _filete(d, cx, y, medio, color=ORO, alfa=255):
    """Línea dorada fina que se desvanece hacia los extremos."""
    for i in range(50):
        u0, u1 = i / 50, (i + 1) / 50
        k = (1 - u0) ** 1.2
        for s in (-1, 1):
            d.line([(cx + s * u0 * medio, y), (cx + s * u1 * medio, y)], fill=color + (int(220 * k * alfa / 255),), width=2)


def _bgra(im, alfa=1.0):
    a = np.array(im)
    if alfa < 1:
        a[..., 3] = (a[..., 3] * max(0.0, alfa)).astype(np.uint8)
    return a[..., [2, 1, 0, 3]].copy()


def _partir(d, s, f, ancho):
    lineas, cur = [], ""
    for w in s.split():
        prueba = (cur + " " + w).strip()
        if d.textlength(prueba.replace("*", ""), font=f) <= ancho or not cur:
            cur = prueba
        else:
            lineas.append(cur)
            cur = w
    return lineas + [cur] if cur else lineas


# ------------------------------------------------------------------ rótulo de puesto («ENEMIGO ABATIDO»)
def puesto(arriba, titulo, ancho=1920, color=ORO):
    """Banda negra difusa a lo ancho; `arriba` chico en pergamino y `titulo` grande dorado con halo, que entra cerrando el
    espaciado (como el aviso de jefe derrotado). Sale fundiéndose."""
    h = 250
    f1, f2 = fuente("r", 40), fuente("r", 92)
    # MIDE (22-nov-2026, er_rykard: «IGLESIA DE LA CIUDAD DE LOS PENADOS» se salía por los dos lados): la letra baja hasta que
    # el texto (con el espaciado final) cabe en el 86 % del ancho; los títulos cortos quedan igual que antes.
    _tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    t2, t1 = 92, 40
    while t2 > 50 and _ancho(_tmp, titulo.upper(), f2, 6) > ancho * .86:
        t2 -= 4
        f2 = fuente("r", t2)
    while t1 > 26 and _ancho(_tmp, arriba.upper(), f1, 8) > ancho * .86:
        t1 -= 2
        f1 = fuente("r", t1)
    # el espaciado de entrada (6 → 36) tampoco puede sacar el título del cuadro: se limita a lo que cabe en el 94 %
    _n = max(1, len(titulo) - 1)
    _extra = max(0.0, min(30.0, (ancho * .94 - _ancho(_tmp, titulo.upper(), f2, 6)) / _n))

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (ancho, h), (0, 0, 0, 0))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).rectangle((ancho * .06, 52, ancho * .94, h - 52), fill=190)
        banda = Image.new("RGBA", im.size, (4, 3, 2, 255))
        banda.putalpha(m.filter(ImageFilter.GaussianBlur(34)))
        im.alpha_composite(banda)
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(txt)
        a = 255 * _eo(dt / .6)
        _texto(d, (ancho / 2, 72), arriba.upper(), f1, PERGAMINO, "mm", a * .9, track=8)
        tr = 6 + _extra * (1 - _eo(dt / 1.1))
        _texto(d, (ancho / 2, 152), titulo.upper(), f2, color, "mm", a, track=tr, sombra=False)
        im.alpha_composite(_brillo(txt, 9, 1.3))
        return _bgra(im, min(1.0, (dur - dt) / .5))
    return fn


# ------------------------------------------------------------------ ficha de descripción de objeto
def descripcion(nombre, texto, tipo=None, icono=None, ancho=900):
    """Panel del inventario: icono opcional a la izquierda (ruta de imagen), nombre en pergamino, `tipo` gris en cursiva,
    filete dorado y el texto de la descripción, que aparece línea a línea. *Entre asteriscos* sale en dorado."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    fn_, ft, fd = fuente("r", 56), fuente("i", 34), fuente("r", 42)
    ic = None
    if icono:
        ic = Image.open(icono).convert("RGBA")
        ic.thumbnail((150, 150), Image.LANCZOS)
    x_txt = 40 + (175 if ic else 0)
    lineas = _partir(tmp, texto, fd, ancho - 80)
    nombres = _partir(tmp, nombre, fn_, ancho - x_txt - 40)
    alto_cab = max(30 + 60 * len(nombres) + (40 if tipo else 0), 190 if ic else 0)
    h = alto_cab + 40 + len(lineas) * 52 + 36
    M = 40

    def base():
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rectangle((M - 6, M - 6, M + ancho + 6, M + h + 6), fill=200)
        sombra = Image.new("RGBA", im.size, (0, 0, 0, 255))
        sombra.putalpha(sh.filter(ImageFilter.GaussianBlur(22)))
        im.alpha_composite(sombra)
        d = ImageDraw.Draw(im)
        d.rectangle((M, M, M + ancho, M + h), fill=(14, 12, 9, 228))
        d.rectangle((M, M, M + ancho, M + h), outline=ORO_OSC + (255,), width=2)
        d.rectangle((M + 7, M + 7, M + ancho - 7, M + h - 7), outline=ORO_OSC + (110,), width=1)
        for cx, cy in ((M, M), (M + ancho, M), (M, M + h), (M + ancho, M + h)):     # rombos en las esquinas
            d.polygon([(cx - 8, cy), (cx, cy - 8), (cx + 8, cy), (cx, cy + 8)], fill=(14, 12, 9, 255), outline=ORO + (255,))
        if ic:
            x0, y0 = M + 34, M + 26
            d.rectangle((x0 - 4, y0 - 4, x0 + 154, y0 + 154), fill=(28, 24, 18, 255), outline=ORO_OSC + (200,))
            im.alpha_composite(ic, (x0 + (150 - ic.width) // 2, y0 + (150 - ic.height) // 2))
        y = M + 30
        for k, ln in enumerate(nombres):
            _texto(d, (M + x_txt, y + 28 + 60 * k), ln, fn_, PERGAMINO, "lm")
        y += 60 * len(nombres)
        if tipo:
            _texto(d, (M + x_txt, y + 18), tipo, ft, GRIS, "lm")
        y = M + alto_cab + 12
        _filete(d, M + ancho / 2, y, ancho * .46)
        return im, y + 28

    cache = {}

    def fn(dt, dur, marcas):
        if "b" not in cache:
            cache["b"] = base()
        im0, y0 = cache["b"]
        im = im0.copy()
        d = ImageDraw.Draw(im)
        y = y0
        dorado = False                                  # el dorado sigue de una línea a la siguiente
        for k, ln in enumerate(lineas):                 # línea a línea, cada 0,35 s
            a = 255 * _eo((dt - .25 - k * .35) / .4)
            x = M + 40
            trozos = ln.split("*")
            for j, trozo in enumerate(trozos):
                if j:
                    dorado = not dorado
                if trozo:
                    _texto(d, (x, y + 22), trozo, fd, ORO if dorado else PERGAMINO, "lm", a)
                    x += d.textlength(trozo, font=fd)
            y += 52
        u = _eo(dt / .35)
        if u < 1:
            im = im.resize((im.width, max(2, int(im.height * (.6 + .4 * u)))), Image.BILINEAR)
        return _bgra(im, min(u, (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ mensaje del suelo
def mensaje(lineas, ancho=1500):
    """Mensaje grabado en el suelo: letras ámbar con halo fuerte que aparecen de izquierda a derecha.
    La línea k entra en la marca k (si faltan marcas, cada 1,6 s); las anteriores se atenúan."""
    f = fuente("r", 84)
    h = 140 + 120 * len(lineas)

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (ancho, h), (0, 0, 0, 0))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).ellipse((ancho * .08, 30, ancho * .92, h - 30), fill=170)
        fondo = Image.new("RGBA", im.size, (3, 2, 1, 255))
        fondo.putalpha(m.filter(ImageFilter.GaussianBlur(40)))
        im.alpha_composite(fondo)
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(txt)
        for k, s in enumerate(lineas):
            t0 = marcas[k] if k < len(marcas) else k * 1.6
            u = (dt - t0) / max(.5, .05 * len(s))
            if u <= 0:
                continue
            n = int(len(s) * min(1.0, u)) + (1 if u < 1 else 0)
            siguiente_ = marcas[k + 1] if k + 1 < len(marcas) else (k + 1) * 1.6 if k + 1 < len(lineas) else 1e9
            a = 255 if dt < siguiente_ else 150
            w = d.textlength(s, font=f)
            y = 70 + 120 * k + 60
            d.text((ancho / 2 - w / 2, y), s[:n], font=f, fill=AMBAR + (a,), anchor="lm")
        im.alpha_composite(_brillo(txt, 14, 2.2))
        return _bgra(im, min(_eo(dt / .4), (dur - dt) / .5))
    return fn


# ------------------------------------------------------------------ esquemas
def _nodo(d, cx, cy, nombre, sub, color, a, fn_, fs, abajo=False):
    """Nodo con nombre encima (o debajo con `abajo`, cuando la línea llega desde arriba) y subtítulo gris debajo."""
    if a <= 0:
        return
    d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=(14, 12, 9, int(a)), outline=color + (int(a),), width=3)
    d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=color + (int(a),))
    if abajo:
        _texto(d, (cx, cy + 24), nombre, fn_, color, "mt", a)
    else:
        _texto(d, (cx, cy - 34), nombre, fn_, color, "mb", a)
    if sub:
        _texto(d, (cx, cy + (90 if abajo else 30)), sub, fs, GRIS, "mt", a)


def _linea(d, p0, p1, u, color, a, ancho=3):
    if u <= 0 or a <= 0:
        return
    x = p0[0] + (p1[0] - p0[0]) * min(1, u)
    y = p0[1] + (p1[1] - p0[1]) * min(1, u)
    d.line([p0, (x, y)], fill=color + (int(a),), width=ancho)


def _panel(w, h):
    M = 50
    im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((M, M, M + w, M + h), 30, fill=215)
    fondo = Image.new("RGBA", im.size, (8, 7, 5, 255))
    fondo.putalpha(m.filter(ImageFilter.GaussianBlur(24)))
    im.alpha_composite(fondo)
    return im, M


def doble_vida(titulo="Dos matrimonios a la vez", w=1500, h=620):
    """marca 0: Márika = Godfrey (arriba) · marca 1: Radagon = Rennala (abajo) · marca 2: Godfrey se apaga («exiliado») y
    Radagon sube a casarse con Márika · marca 3: Radagon se funde con Márika y queda «RADAGON ES MÁRIKA»."""
    fn_, fs, ftit = fuente("r", 50), fuente("i", 36), fuente("r", 40)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", 255 * _eo(dt / .4), track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=255 * _eo(dt / .4))
        yA, yB = M + 210, M + 490
        xM, xG, xR, xN = M + w * .32, M + w * .68, M + w * .32, M + w * .68
        uA, uB, uC, uD = (_eo((dt - mk[i]) / .6) for i in range(4))
        # arriba: Márika - Godfrey
        _nodo(d, xM, yA, "Márika", "reina", ORO, 255 * uA, fn_, fs)
        aG = 255 * uA * (1 - .7 * uC)
        _nodo(d, xG, yA, "Godfrey", "exiliado" if uC > .5 else "primer Señor del Círculo", ORO if uC < .5 else GRIS, aG, fn_, fs)
        _linea(d, (xM + 16, yA), (xG - 16, yA), uA, ORO, 255 * (1 - uC))
        if uC > 0:                                          # la línea rota del exilio
            d.line([(xM + 16, yA), ((xM + xG) / 2 - 20, yA)], fill=GRIS + (int(200 * uC),), width=2)
            d.line([((xM + xG) / 2 + 20, yA), (xG - 16, yA)], fill=GRIS + (int(200 * uC),), width=2)
        # abajo: Radagon - Rennala; en la marca 2 Radagon sube junto a Márika
        sube = uC
        xr = xR + (xM - 270 - xR) * sube
        yr = yB + (yA - yB) * sube
        fusion = uD
        xr = xr + (xM - xr) * fusion
        _nodo(d, xN, yB, "Rennala", "abandonada" if uC > .5 else "reina de Caria", PERGAMINO if uC < .5 else GRIS,
              255 * uB * (1 - .5 * uC), fn_, fs)
        _linea(d, (xr + 16, yr), (xN - 16, yB), uB, PERGAMINO, 255 * uB * (1 - uC))
        if fusion < .98:
            _nodo(d, xr, yr, "Radagon", "rey consorte" if uC > .5 else "", ROJO if uC < .5 else ORO, 255 * uB * (1 - fusion), fn_, fs)
        if uC > 0 and fusion < .9:
            _linea(d, (xr + 16, yr), (xM - 16, yA), 1, ORO, 255 * uC * (1 - fusion), 2)
        if fusion > 0:
            txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dt_ = ImageDraw.Draw(txt)
            _texto(dt_, (M + w / 2, M + 350), "RADAGON ES MÁRIKA", fuente("r", 70), AMBAR, "mm", 255 * fusion, track=6, sombra=False)
            im.alpha_composite(_brillo(txt, 12, 1.8))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def gemelos(w=1300, h=620):
    """marca 0: «Un solo dios» · marca 1: se parte en dos ramas · marca 2: Miquella «infancia eterna» · marca 3: Malenia
    «putrefacción» (la rama de Malenia se tiñe de rojo)."""
    fn_, fs, ftit = fuente("r", 54), fuente("i", 38), fuente("r", 44)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        u0, u1, u2, u3 = (_eo((dt - mk[i]) / .6) for i in range(4))
        cx, ytop = M + w / 2, M + 130
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        _texto(ImageDraw.Draw(txt), (cx, ytop - 20), "UN SOLO DIOS", ftit, ORO, "mm", 255 * u0, track=8, sombra=False)
        im.alpha_composite(_brillo(txt, 10, 1.5))
        d = ImageDraw.Draw(im)
        d.ellipse((cx - 13, ytop + 30, cx + 13, ytop + 56), fill=(14, 12, 9, int(255 * u0)), outline=ORO + (int(255 * u0),), width=3)
        yb = M + 380
        xa, xb = M + w * .27, M + w * .73
        _linea(d, (cx, ytop + 58), (cx, ytop + 140), u1, ORO, 255 * u1)
        _linea(d, (cx, ytop + 140), (xa, ytop + 140), u1, ORO, 255 * u1)
        _linea(d, (cx, ytop + 140), (xb, ytop + 140), u1, ROJO if u3 > .5 else ORO, 255 * u1)
        _linea(d, (xa, ytop + 140), (xa, yb - 14), u1, ORO, 255 * u1)
        _linea(d, (xb, ytop + 140), (xb, yb - 14), u1, ROJO if u3 > .5 else ORO, 255 * u1)
        _nodo(d, xa, yb, "Miquella", None, PERGAMINO, 255 * u1, fn_, fs, abajo=True)
        _nodo(d, xb, yb, "Malenia", None, PERGAMINO, 255 * u1, fn_, fs, abajo=True)
        if u2 > 0:
            _texto(d, (xa, yb + 96), "infancia eterna", fs, GRIS, "mt", 255 * u2)
        if u3 > 0:
            _texto(d, (xb, yb + 96), "putrefacción", fs, ROJO, "mt", 255 * u3)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ er_miquella_atrocidades (19-oct-2026)
def _cruz(d, cx, cy, s, color, a, ancho=4):
    """La cruz de Miquella simplificada: palo largo, travesaño y el arco de la izquierda."""
    if a <= 0:
        return
    c = color + (int(a),)
    d.line([(cx, cy - s), (cx, cy + s * 1.5)], fill=c, width=ancho)
    d.line([(cx - s * .45, cy - s * .35), (cx + s * .45, cy - s * .35)], fill=c, width=ancho)
    d.arc((cx - s * .55, cy - s * .9, cx + s * .25, cy - s * .1), 90, 270, fill=c, width=max(2, ancho - 1))


def hilos(centro, nombres, titulo="El encanto", w=1500, h=640):
    """marca 0: el centro brilla · marcas 1..n: cada seguidor entra atado con un hilo dorado · marca n+1: los hilos se
    cortan, el centro se apaga y los seguidores quedan unidos por líneas rojas (se enfrentan)."""
    fn_, ftit, fs = fuente("r", 46), fuente("r", 40), fuente("i", 34)
    n = len(nombres)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + 250
        rota = _eo((dt - mk[n + 1]) / .5)
        pts = []
        for i in range(n):
            ang = math.pi * (.92 - .84 * i / max(1, n - 1))
            pts.append((cx + math.cos(ang) * w * .40, cy + math.sin(ang) * 260))
        for i, (x, y) in enumerate(pts):
            u = _eo((dt - mk[1 + i]) / .5)
            if u <= 0:
                continue
            if rota < 1:                                    # hilo dorado que ondula; al romperse le falta el centro
                seg, ant = 24, (cx, cy)
                for k in range(1, seg + 1):
                    t = k / seg * u
                    p = (cx + (x - cx) * t, cy + (y - cy) * t + math.sin(t * 9 + dt * 3 + i) * 6)
                    if not (rota > 0 and abs(t - .5) < .1 * rota + .02):
                        d.line([ant, p], fill=ORO + (int(200 * u * (1 - rota)),), width=2)
                    ant = p
            _nodo(d, x, y, nombres[i], None, PERGAMINO if rota < .5 else ROJO, 255 * u, fn_, fs, abajo=True)
        if rota > 0:                                        # se enfrentan entre ellos
            for i in range(n):
                for j in range(i + 1, n):
                    if (i + j) % 2:
                        _linea(d, pts[i], pts[j], rota, ROJO, 150 * rota, 2)
        uc = _eo((dt - mk[0]) / .5)
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dd = ImageDraw.Draw(txt)
        col = ORO if rota < .5 else GRIS
        r = 16 + 3 * math.sin(dt * 4) * (1 - rota)
        dd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (int(255 * uc),))
        _texto(dd, (cx, cy - 34), centro, fuente("r", 60), col, "mb", 255 * uc, sombra=False)
        im.alpha_composite(_brillo(txt, 14, 2.0 * (1 - .6 * rota)))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def cosido(alma=("Radahn", "el alma"), cuerpo=("Mohg", "el cuerpo"), resultado="Consorte prometido",
           titulo="Dos hermanos cosidos en uno", w=1400, h=640):
    """marca 0: el alma (izquierda, dorado) · marca 1: el cuerpo (derecha, rojo) · marca 2: los dos se juntan al centro con
    una costura en zigzag y aparece `resultado`."""
    fn_, fs, fr = fuente("r", 64), fuente("i", 38), fuente("r", 70)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 3
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        u0, u1, u2 = (_eo((dt - mk[i]) / .6) for i in range(3))
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), fuente("r", 40), PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cy = M + h * .45
        xa = M + w * .22 + (w * .12) * u2
        xb = M + w * .78 - (w * .12) * u2
        for x, (nom, sub), col, u in ((xa, alma, ORO, u0), (xb, cuerpo, ROJO, u1)):
            if u <= 0:
                continue
            a = 255 * u
            d.ellipse((x - 110, cy - 110, x + 110, cy + 110), outline=col + (int(a),), width=4)
            _texto(d, (x, cy), nom, fn_, col, "mm", a)
            _texto(d, (x, cy + 130), sub, fs, GRIS, "mt", a * (1 - u2))
        if u2 > 0:                                          # costura entre los dos círculos
            cx = M + w / 2
            for k in range(int(9 * u2)):
                y0 = cy - 120 + k * 27
                d.line([(cx - 16, y0), (cx + 16, y0 + 13)], fill=PERGAMINO + (int(230 * u2),), width=3)
                d.line([(cx + 16, y0 + 13), (cx - 16, y0 + 27)], fill=PERGAMINO + (int(230 * u2),), width=3)
            txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(txt), (cx, M + h - 70), resultado.upper(), fr, AMBAR, "mm", 255 * u2, track=6, sombra=False)
            im.alpha_composite(_brillo(txt, 12, 1.8))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def cruces(etiquetas, total=13, titulo="Las cruces de Miquella", w=1700, h=470, rojo_ultima=False, prefijo="Aquí abandono "):
    """Fila de `total` cruces apagadas; en la marca k se enciende la cruz k y su etiqueta sale debajo (la anterior se
    atenúa). Con `rojo_ultima`, la última etiqueta va en rojo. `prefijo` va delante de cada etiqueta ('' = sin prefijo;
    1-dic-2026, er_marika: las 5 entradas del video)."""
    ftit, fe = fuente("r", 40), fuente("i", 56)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (len(etiquetas) + 1)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        paso = (w - 160) / (total - 1)
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dd = ImageDraw.Draw(txt)
        for i in range(total):
            x = M + 80 + i * paso
            u = _eo((dt - mk[i]) / .4) if i < len(etiquetas) else 0
            _cruz(d, x, M + 175, 44, GRIS, a0 * .55 * (1 - u))
            col = ROJO if (rojo_ultima and i == len(etiquetas) - 1) else ORO
            _cruz(dd, x, M + 175, 44, col, 255 * u)
        im.alpha_composite(_brillo(txt, 10, 1.6))
        d = ImageDraw.Draw(im)
        for k, s in enumerate(etiquetas):
            u = _eo((dt - mk[k]) / .4)
            fin = _eo((dt - mk[k + 1]) / .3) if k + 1 < len(etiquetas) else 0
            a = 255 * u * (1 - fin)
            if a > 0:
                col = ROJO if (rojo_ultima and k == len(etiquetas) - 1) else AMBAR
                _texto(d, (M + w / 2, M + h - 80), prefijo + s, fe, col, "mm", a)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def triada(filas, titulo="Lo que quería de cada uno", w=1500, h=520):
    """filas = [(arriba, abajo), ...]: una columna por marca; la última se resalta en ámbar y las otras se tachan."""
    ftit, fa, fb = fuente("r", 40), fuente("r", 64), fuente("i", 44)
    n = len(filas)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * n
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        ult = _eo((dt - mk[n - 1]) / .5)
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dd = ImageDraw.Draw(txt)
        for i, (arriba, abajo) in enumerate(filas):
            u = _eo((dt - mk[i]) / .5)
            if u <= 0:
                continue
            x = M + w * (i + .5) / n
            if i == n - 1:
                _texto(dd, (x, M + 230), arriba.upper(), fa, AMBAR, "mm", 255 * u, track=4, sombra=False)
                _texto(dd, (x, M + 330), abajo, fb, PERGAMINO, "mm", 255 * u, sombra=False)
            else:
                a = 255 * u * (1 - .5 * ult)
                _texto(d, (x, M + 230), arriba.upper(), fa, ORO, "mm", a, track=4)
                _texto(d, (x, M + 330), abajo, fb, GRIS, "mm", a)
                if ult > 0:                                 # tachado
                    _linea(d, (x - 160, M + 330), (x + 160, M + 330), ult, ROJO, 220 * ult, 4)
        im.alpha_composite(_brillo(txt, 12, 1.8))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ er_ranni_atrocidades (21-oct-2026)
LUNA = (150, 186, 255)


def _muneco(d, cx, cy, s, color, a, bal=0.0):
    """Muñeco de hilo con la cabeza en (cx, cy); `bal` lo balancea. Devuelve (cabeza, mano izq., mano der.) para atar hilos."""
    cadera = (cx + bal * s * .12, cy + s * 1.0)
    hombro = (cx + bal * s * .06, cy + s * .4)
    manos = [(hombro[0] + sg * s * .45, hombro[1] + s * .38 - sg * bal * s * .2) for sg in (-1, 1)]
    if a > 0:
        c = color + (int(a),)
        d.ellipse((cx - s * .22, cy - s * .22, cx + s * .22, cy + s * .22), fill=(14, 12, 9, int(a)), outline=c, width=4)
        d.line([(cx, cy + s * .22), cadera], fill=c, width=5)
        for sg, mano in zip((-1, 1), manos):
            d.line([hombro, (hombro[0] + sg * s * .28, hombro[1] + s * .12), mano], fill=c, width=4)
            d.line([cadera, (cadera[0] + sg * s * .14, cadera[1] + s * .32),
                    (cadera[0] + sg * s * .2, cadera[1] + s * .66 + sg * bal * s * .08)], fill=c, width=4)
    return (cx, cy - s * .22), manos[0], manos[1]


def _cruceta(d, cx, y, ancho, color, a):
    if a <= 0:
        return
    c = color + (int(a),)
    d.line([(cx - ancho / 2, y), (cx + ancho / 2, y)], fill=c, width=7)
    d.line([(cx, y - 34), (cx, y + 34)], fill=c, width=7)
    d.ellipse((cx - 9, y - 9, cx + 9, y + 9), fill=c)


def marionetas(titiritero="Seluvis", munecos=("Nepheli", "Ranni"), dueno="Ranni", titulo="Quién mueve los hilos",
               remate="El titiritero era el muñeco", w=1500, h=660):
    """marca 0: la cruceta del titiritero · marcas 1..n: cada muñeco cuelga de sus hilos (el último en ámbar: el objetivo)
    · marca n+1: la escena se apaga y aparece la cruceta de `dueno` (azul luna) con el titiritero colgando en rojo."""
    fn_, ftit, fr = fuente("r", 48), fuente("r", 40), fuente("i", 50)
    n = len(munecos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx = M + w / 2
        vuelta = _eo((dt - mk[n + 1]) / .7)
        a1 = 255 * _eo((dt - mk[0]) / .5) * (1 - vuelta)
        yc = M + 190
        # --- 1.ª parte: el titiritero y sus muñecos
        _cruceta(d, cx, yc, w * .62, ORO, a1)
        _texto(d, (cx, yc - 48), titiritero, fn_, ORO, "mb", a1)
        for i, nom in enumerate(munecos):
            u = _eo((dt - mk[1 + i]) / .6)
            a = 255 * u * (1 - vuelta)
            if a <= 0:
                continue
            x = M + w * (.5 + (i - (n - 1) / 2) * (.62 / max(1, n)))
            yh = M + 290 - 40 * (1 - u)
            col = AMBAR if i == n - 1 else PERGAMINO
            cab, mi, md = _muneco(d, x, yh, 150, col, a, math.sin(dt * 1.6 + i * 1.3))
            for p, xo in ((cab, 0), (mi, -.12), (md, .12)):
                d.line([(x + xo * w * .3, yc), p], fill=PERGAMINO + (int(a * .55),), width=2)
            _texto(d, (x, yh + 268), nom, fn_, col, "mt", a)
        # --- 2.ª parte: la vuelta
        if vuelta > 0:
            a2 = 255 * vuelta
            txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dd = ImageDraw.Draw(txt)
            _cruceta(dd, cx, yc, w * .34, LUNA, a2)
            _texto(dd, (cx, yc - 48), dueno, fn_, LUNA, "mb", a2, sombra=False)
            im.alpha_composite(_brillo(txt, 12, 1.6))
            d = ImageDraw.Draw(im)
            yh = M + 290
            cab, mi, md = _muneco(d, cx, yh, 150, ROJO, a2, math.sin(dt * 2.2) * 1.3)
            for p, xo in ((cab, 0), (mi, -.1), (md, .1)):
                d.line([(cx + xo * w * .3, yc), p], fill=LUNA + (int(a2 * .7),), width=2)
            _texto(d, (cx + 150, yh + 60), titiritero, fn_, ROJO, "lm", a2)
            _texto(d, (cx, M + h - 60), remate, fr, AMBAR, "mm", 255 * _eo((dt - mk[n + 1] - .6) / .6))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _dedos(d, cx, cy, color, a):
    """Los Dos Dedos: dos dedos largos y pálidos con sus pliegues."""
    if a <= 0:
        return
    for alto, dx in ((120, -22), (104, 22)):
        d.rounded_rectangle((cx + dx - 15, cy - alto, cx + dx + 15, cy), 15, fill=(30, 26, 20, int(a)), outline=color + (int(a),), width=3)
        for f in (.55, .28):
            d.line([(cx + dx - 8, cy - alto * f), (cx + dx + 8, cy - alto * f)], fill=color + (int(a * .6),), width=2)


def sombra(ama="Ranni", sombra_="Blaidd", amos="Los Dos Dedos", titulo="La sombra de Ranni", w=1500, h=660):
    """marca 0: los Dos Dedos · marca 1: hilos dorados a la Empírea y a su sombra (unidos entre sí) · marca 2: ella corta su
    hilo y se vuelve azul luna («libre») · marca 3: la sombra tiembla en rojo («maldición»)."""
    fn_, fs, ftit = fuente("r", 54), fuente("i", 38), fuente("r", 40)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        u0, u1, u2, u3 = (_eo((dt - mk[i]) / .6) for i in range(4))
        cx, ya = M + w / 2, M + 250
        xa, xs, yb = M + w * .30, M + w * .70, M + 470
        _dedos(d, cx, ya, PERGAMINO, 255 * u0)
        _texto(d, (cx, ya + 14), amos, fs, PERGAMINO, "mt", 255 * u0)
        for (x, y), roto, col in (((xa, yb), u2, ORO), ((xs, yb), 0, ROJO if u3 > .5 else ORO)):
            if u1 <= 0:
                continue
            seg, ant = 22, (cx, ya + 56)
            for k in range(1, seg + 1):
                t = k / seg * u1
                p = (cx + (x - cx) * t, ya + 56 + (y - 70 - ya - 56) * t + math.sin(t * 8 + dt * 3) * 5)
                if not (roto > 0 and abs(t - .55) < .14 * roto):
                    d.line([ant, p], fill=col + (int(220 * u1 * (1 - .6 * roto)),), width=3)
                ant = p
        # la Empírea
        col_a = LUNA if u2 > .5 else PERGAMINO
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dd = ImageDraw.Draw(txt)
        r = 18 + 3 * math.sin(dt * 3) * u2
        dd.ellipse((xa - r, yb - r, xa + r, yb + r), fill=col_a + (int(255 * u1),))
        _texto(dd, (xa, yb + 34), ama, fn_, col_a, "mt", 255 * u1, sombra=False)
        im.alpha_composite(_brillo(txt, 12, 1.2 + 1.2 * u2))
        d = ImageDraw.Draw(im)
        _texto(d, (xa, yb + 102), "libre" if u2 > .5 else "Empírea", fs, LUNA if u2 > .5 else GRIS, "mt", 255 * u1)
        # la sombra: tiembla al enloquecer
        xs_ = xs + math.sin(dt * 37) * 7 * u3
        yb_ = yb + math.cos(dt * 29) * 5 * u3
        col_s = ROJO if u3 > .5 else GRIS
        if u1 <= 0:                                          # ImageDraw no mezcla alfa: con 0 abriría un agujero en el panel
            return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
        d.ellipse((xs_ - 26, yb_ - 26, xs_ + 26, yb_ + 26), fill=(6, 5, 4, int(255 * u1)), outline=col_s + (int(255 * u1),), width=4)
        _texto(d, (xs_, yb_ + 34), sombra_, fn_, ROJO if u3 > .5 else PERGAMINO, "mt", 255 * u1)
        _texto(d, (xs_, yb_ + 102), "maldición" if u3 > .5 else "su sombra", fs, col_s, "mt", 255 * u1)
        paso = (xs - xa - 80) / 22                           # el lazo ama-sombra (línea de puntos)
        for k in range(0, int(22 * u1), 2):
            x0 = xa + 40 + k * paso
            d.line([(x0, yb), (x0 + paso, yb)], fill=col_s + (int(200 * u1),), width=3)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def domino(fichas, titulo="La primera ficha", w=1700, h=600):
    """fichas = textos cortos (causa -> efecto). En la marca k cae la ficha k sobre la siguiente y su texto se enciende en
    ámbar (luego queda en pergamino); la última cae del todo y se tiñe de rojo."""
    ftit, fe = fuente("r", 40), fuente("i", 40)
    n = len(fichas)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 1)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        sp = (w - 280) / n                                   # sitio a la derecha para la última, que cae del todo
        tw, th, base = 66, 240, M + 330
        for i, s in enumerate(fichas):
            xc = M + 60 + sp * (i + .5)
            u = _eo((dt - mk[i]) / .55)
            ult = i == n - 1
            tmax = math.radians(76) if ult else math.asin(min(1.0, (sp - tw) / th))
            ang = tmax * (u ** 1.6)
            piv = (xc + tw / 2, base)
            pts = [(piv[0] + px * math.cos(ang) - py * math.sin(ang), piv[1] + px * math.sin(ang) + py * math.cos(ang))
                   for px, py in ((-tw, 0), (0, 0), (0, -th), (-tw, -th))]
            col = ROJO if (ult and u > .5) else (ORO if u > 0 else ORO_OSC)
            d.polygon(pts, fill=(18, 15, 11, int(a0)))
            d.line(pts + [pts[0]], fill=col + (int(a0),), width=3)
            mx, my = (pts[0][0] + pts[2][0]) / 2, (pts[0][1] + pts[2][1]) / 2
            d.ellipse((mx - 7, my - 7, mx + 7, my + 7), fill=col + (int(a0),))
            sig = _eo((dt - mk[i + 1]) / .4) if i + 1 < n else 0
            ct = ROJO if ult else (AMBAR if sig < .5 else PERGAMINO)
            for k, ln in enumerate(_partir(d, s, fe, sp - 14)):
                _texto(d, (xc, base + 40 + k * 46), ln, fe, ct, "mt", 255 * u)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _estrella(d, x, y, r, color, a):
    if a <= 0:
        return
    d.polygon([(x, y - r), (x + r * .28, y - r * .28), (x + r, y), (x + r * .28, y + r * .28), (x, y + r),
               (x - r * .28, y + r * .28), (x - r, y), (x - r * .28, y - r * .28)], fill=color + (int(a),))


def constelacion(nombres, centro="Ranni", tu="Tú", remate="Mil años de noche", titulo="Los que la quisieron", w=1500, h=660):
    """La Luna (`centro`) con una estrella por nombre unida por un hilo de luz; en la marca k la estrella k se apaga y su
    hilo se corta · marca n: aparece «Tú» pegado a la Luna · marca n+1: `remate` en ámbar."""
    fn_, ftit, fr = fuente("r", 42), fuente("r", 40), fuente("r", 64)
    n = len(nombres)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + 300
        for k in range(40):                                  # polvo de estrellas que titila
            x = M + 40 + (k * 337) % (w - 80)
            y = M + 110 + (k * 191) % (h - 160)
            d.point((x, y), fill=PERGAMINO + (int(a0 * .25 * (1 + math.sin(dt * 2 + k))),))
        pts = [(cx + math.cos(-math.pi / 2 + 2 * math.pi * i / n + .3) * w * .36,
                cy + math.sin(-math.pi / 2 + 2 * math.pi * i / n + .3) * 175) for i in range(n)]
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dd = ImageDraw.Draw(txt)
        for i, (x, y) in enumerate(pts):
            ua = _eo((dt - .15 * i) / .5)
            off = _eo((dt - mk[i]) / .5)
            if off < 1:
                _linea(dd, (cx, cy), (x, y), ua, LUNA, 120 * ua * (1 - off), 2)
            col = PERGAMINO if off < .5 else GRIS
            _estrella(dd if off < .5 else d, x, y, 16 + 3 * math.sin(dt * 3 + i) * (1 - off), col, 255 * ua * (1 - .55 * off))
            _texto(d, (x, y + 26), nombres[i], fn_, col, "mt", 255 * ua * (1 - .45 * off))
        dd.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=LUNA + (int(a0),))          # la Luna, en cuarto
        dd.ellipse((cx - 40, cy - 70, cx + 70, cy + 40), fill=(8, 7, 5, int(a0 * .55)))
        u_tu = _eo((dt - mk[n]) / .6)
        if u_tu > 0:
            xt, yt = cx + 150, cy - 30
            _linea(dd, (cx + 55, cy - 10), (xt, yt), u_tu, AMBAR, 255 * u_tu, 4)
            _estrella(dd, xt, yt, 22, AMBAR, 255 * u_tu)
            _texto(dd, (xt + 34, yt), tu, fn_, AMBAR, "lm", 255 * u_tu, sombra=False)
        im.alpha_composite(_brillo(txt, 12, 1.7))
        d = ImageDraw.Draw(im)
        _texto(d, (cx, cy + 80), centro, fn_, LUNA, "mt", a0)
        u_r = _eo((dt - mk[n + 1]) / .6)
        if u_r > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (cx, M + h - 38), remate.upper(), fr, AMBAR, "mm", 255 * u_r, track=8, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.8))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ er_malenia_atrocidades (23-oct-2026)
CARMIN = (196, 40, 52)
TINTA = (46, 32, 20)


def _petalos(d, cx, cy, r, abre, color, a, n=7, giro=0.0):
    """Flor escarlata: `n` pétalos (elipses rotadas) que se abren con `abre` (0 = capullo cerrado, 1 = abierta)."""
    if a <= 0:
        return
    for i in range(n):
        ang = giro + 2 * math.pi * i / n
        sep = r * (.15 + .55 * abre)
        px, py = cx + math.cos(ang) * sep, cy + math.sin(ang) * sep
        largo, ancho = r * (.45 + .5 * abre), r * (.22 + .18 * abre)
        pts = []
        for k in range(16):
            t = 2 * math.pi * k / 16
            ex, ey = math.cos(t) * largo, math.sin(t) * ancho
            pts.append((px + ex * math.cos(ang) - ey * math.sin(ang), py + ex * math.sin(ang) + ey * math.cos(ang)))
        d.polygon(pts, fill=color + (int(a * .85),))
    d.ellipse((cx - r * .18, cy - r * .18, cx + r * .18, cy + r * .18), fill=AMBAR + (int(a),))


def juramento(clausulas, firmas=5, remate="Firme aquí", titulo="Juramento de los caballeros", w=1240, h=660):
    """Contrato en pergamino: marca k (< n) escribe la cláusula k; marca n: aparecen las firmas de los caballeros, que
    luego se pudren (manchas rojas que crecen sin parar); marca n+1: sello rojo `remate` que cae sobre el papel."""
    ftit, fc, fs = fuente("b", 42), fuente("i", 40), fuente("b", 64)
    n = len(clausulas)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        pap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dp = ImageDraw.Draw(pap)
        x0, y0, x1, y1 = M + 70, M + 40, M + w - 70, M + h - 40
        dp.rounded_rectangle((x0, y0, x1, y1), 10, fill=(214, 198, 158, int(a0)))
        dp.rounded_rectangle((x0 + 14, y0 + 14, x1 - 14, y1 - 14), 6, outline=ORO_OSC + (int(a0 * .8),), width=2)
        _texto(dp, ((x0 + x1) / 2, y0 + 58), titulo.upper(), ftit, TINTA, "mm", a0, track=5, sombra=False)
        _filete(dp, (x0 + x1) / 2, y0 + 92, (x1 - x0) * .32, color=ORO_OSC, alfa=a0)
        y = y0 + 140
        for k, c in enumerate(clausulas):
            u = _eo((dt - mk[k]) / 1.1)
            if u <= 0:
                continue
            for ln in _partir(dp, f"{k + 1}. {c}", fc, x1 - x0 - 120):
                vis = ln[:int(len(ln) * u + .999)]
                _texto(dp, (x0 + 60, y), vis, fc, TINTA, "lm", 255 * min(1, u * 3), sombra=False)
                y += 50
            y += 14
        u_f = _eo((dt - mk[n]) / .9)
        manchas = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dm = ImageDraw.Draw(manchas)
        yf = y1 - 90
        for i in range(firmas):
            cx = x0 + 90 + (x1 - x0 - 180) * (i + .5) / firmas
            p = _eo((dt - mk[n] - .18 * i) / .7)
            if p <= 0:
                continue
            pts = [(cx - 70 + 140 * t, yf + 16 * math.sin(t * 9 + i * 1.7) * (1 - t * .4) - 10 * math.cos(t * 21 + i))
                   for t in [j / 40 for j in range(int(40 * p) + 1)]]
            if len(pts) > 1:
                dp.line(pts, fill=TINTA + (int(a0),), width=3)
            dp.line([(cx - 80, yf + 30), (cx + 80, yf + 30)], fill=TINTA + (int(a0 * .5),), width=1)
            pod = max(0.0, dt - mk[n] - .9 - .25 * i)                         # la carne se pudre: no para de crecer
            if pod > 0:
                r = min(70, 14 + 26 * pod)
                for j in range(3):
                    ox, oy = 26 * math.sin(i * 3 + j * 2.1), 14 * math.cos(i * 5 + j)
                    dm.ellipse((cx + ox - r * .7, yf + oy - r * .5, cx + ox + r * .7, yf + oy + r * .5),
                               fill=CARMIN + (int(min(150, 60 + 50 * pod)),))
        pap.alpha_composite(manchas.filter(ImageFilter.GaussianBlur(6)))
        u_s = _eo((dt - mk[n + 1]) / .35)
        if u_s > 0:
            sello = Image.new("RGBA", (560, 170), (0, 0, 0, 0))
            ds = ImageDraw.Draw(sello)
            ds.rounded_rectangle((8, 8, 552, 162), 12, outline=CARMIN + (230,), width=8)
            _texto(ds, (280, 88), remate.upper(), fs, CARMIN, "mm", 235, track=4, sombra=False)
            esc = 1.7 - .7 * u_s
            sello = sello.resize((int(560 * esc), int(170 * esc))).rotate(-9, expand=True)
            sa = np.array(sello)
            sa[..., 3] = (sa[..., 3] * u_s).astype(np.uint8)
            sello = Image.fromarray(sa)
            pap.alpha_composite(sello, (int((x0 + x1) / 2 + 150 - sello.width / 2), int(y0 + 345 - sello.height / 2)))
        im.alpha_composite(pap)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def contagio(nombres, centro="La flor", remate=None, titulo="Lo que pudrió una flor", w=1500, h=660):
    """Flor escarlata al centro que late; un nombre por marca en el anillo: una vena roja sale de la flor y lo tiñe
    (pergamino -> carmín). Con `remate`, la última marca + 1 lo enciende abajo en ámbar."""
    fn_, ftit, fr = fuente("r", 46), fuente("r", 40), fuente("r", 58)
    n = len(nombres)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 1)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + 285
        pts = [(M + 110 + (w - 220) * (i + .5) / n, M + 505 + 22 * math.sin(i * 1.9)) for i in range(n)]
        venas = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dv = ImageDraw.Draw(venas)
        tocados = 0
        for i, (x, y) in enumerate(pts):
            u = _eo((dt - mk[i]) / .7)
            tocados += u > .5
            if u > 0:
                mx, my = (cx + x) / 2 + 40 * math.sin(i * 2.3), (cy + y) / 2 + 30
                seg = [(cx + (mx - cx) * t * 2, cy + (my - cy) * t * 2) if t < .5 else
                       (mx + (x - mx) * (t - .5) * 2, my + (y - my) * (t - .5) * 2) for t in [j / 30 for j in range(int(30 * u) + 1)]]
                if len(seg) > 1:
                    dv.line(seg, fill=CARMIN + (int(230 * u),), width=6)
        im.alpha_composite(_brillo(venas, 8, 1.4))
        d = ImageDraw.Draw(im)
        for i, (x, y) in enumerate(pts):
            u = _eo((dt - mk[i]) / .7)
            ua = _eo((dt - .12 * i) / .5)
            col = tuple(int(PERGAMINO[c] + (CARMIN[c] - PERGAMINO[c]) * u) for c in range(3))
            r = 9 + 5 * u * (1 + math.sin(dt * 5 + i))
            d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(255 * ua),))
            _texto(d, (x, y + 22), nombres[i], fn_, col, "mt", 255 * ua)
        flor = Image.new("RGBA", im.size, (0, 0, 0, 0))
        lat = 1 + .06 * math.sin(dt * 3.2) + .04 * tocados
        _petalos(ImageDraw.Draw(flor), cx, cy, 78 * lat, _eo(dt / 1.2), CARMIN, a0, giro=dt * .15)
        im.alpha_composite(_brillo(flor, 14, 1.5))
        d = ImageDraw.Draw(im)
        _texto(d, (cx + 120, cy - 20), centro, fuente("i", 38), AMBAR, "lm", a0)
        if remate:
            u_r = _eo((dt - mk[n]) / .6)
            if u_r > 0:
                t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
                _texto(ImageDraw.Draw(t2), (cx, M + h - 40), remate.upper(), fr, AMBAR, "mm", 255 * u_r, track=8, sombra=False)
                im.alpha_composite(_brillo(t2, 12, 1.8))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def floraciones(etiquetas, final="Diosa de la putrefacción", titulo="Las tres flores", w=1500, h=600):
    """Tres capullos en fila. Marca k (k < 2) abre la flor k con su etiqueta; la marca 2 enciende el tercero en rojo, que
    late cada vez más grande con `final` debajo (lo que pasaría con la tercera flor)."""
    fe, ftit, ff = fuente("r", 42), fuente("r", 40), fuente("b", 50)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 3
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        flor = Image.new("RGBA", im.size, (0, 0, 0, 0))
        df = ImageDraw.Draw(flor)
        for i in range(3):
            cx, cy = M + w * (i + .5) / 3, M + 280
            u = _eo((dt - mk[i]) / .9)
            ua = _eo((dt - .15 * i) / .5)
            if i < 2:
                _petalos(df, cx, cy, 95, u, CARMIN if u > 0 else ORO_OSC, 255 * ua * (.45 + .55 * max(u, .0)), giro=i)
                txt = f"{i + 1}.ª · {etiquetas[i]}" if u > 0 else f"{i + 1}.ª"
                _texto(d, (cx, cy + 135), txt, fe, PERGAMINO if u > 0 else GRIS, "mt", 255 * ua)
            else:
                lat = (1 + .10 * math.sin(dt * (4 + 3 * u))) * (1 + .35 * u)
                col = ROJO if u > 0 else ORO_OSC
                _petalos(df, cx, cy, 95 * lat, .25 + .75 * u, col, 255 * ua * (.45 + .55 * u), giro=dt * .3 * u)
                _texto(d, (cx, cy + 135), "3.ª · ?" if u <= 0 else "3.ª", fe, GRIS if u <= 0 else ROJO, "mt", 255 * ua)
                if u > 0:
                    _texto(d, (M + w / 2, M + h - 40), final.upper(), ff, ROJO, "mm", 255 * u, track=4)
        im.alpha_composite(_brillo(flor, 12, 1.4))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def repudio(madre, hijas, titulo="Las hijas de la flor", remate="Como hizo tu madre", w=1500, h=640):
    """`madre` arriba unida por hilos dorados a cada hija (entran escalonadas desde la marca 0). Marca 1: los hilos se
    tiñen de rojo y se parten por la mitad, y aparece `remate`. Marca 2 (opcional): la primera hija se enciende en ámbar."""
    fn_, fs, ftit, fr = fuente("r", 46), fuente("i", 32), fuente("r", 40), fuente("i", 44)
    n = len(hijas)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 3
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        mx, my = M + w / 2, M + 170
        corte = _eo((dt - mk[1]) / .6)
        luz = _eo((dt - mk[2]) / .6)
        hil = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(hil)
        for i, (nom, sub) in enumerate(hijas):
            hx, hy = M + 120 + (w - 240) * (i + .5) / n, M + 430
            u = _eo((dt - mk[0] - .25 * i) / .6)
            col = tuple(int(ORO[c] + (ROJO[c] - ORO[c]) * corte) for c in range(3))
            if corte < .05:
                _linea(dh, (mx, my + 16), (hx, hy - 16), u, col, 230 * u, 3)
            else:
                g = 40 * corte
                vx, vy = hx - mx, hy - my
                L = math.hypot(vx, vy)
                ux, uy = vx / L, vy / L
                medio = (mx + vx / 2, my + vy / 2)
                dh.line([(mx, my + 16), (medio[0] - ux * g, medio[1] - uy * g - 10 * corte)], fill=col + (230,), width=3)
                dh.line([(medio[0] + ux * g, medio[1] + uy * g + 18 * corte), (hx, hy - 16)], fill=col + (int(230 * (1 - .5 * corte)),), width=3)
            c_h = AMBAR if (i == 0 and luz > .5) else PERGAMINO
            _nodo(d, hx, hy, nom, sub, c_h, 255 * u, fn_, fs, abajo=True)
        im.alpha_composite(_brillo(hil, 6, 1.3))
        d = ImageDraw.Draw(im)
        _nodo(d, mx, my, madre, None, CARMIN if corte > .5 else ORO, a0, fuente("b", 54), fs)
        if corte > 0:
            _texto(d, (mx, M + h - 46), f"«{remate}»", fr, ROJO, "mm", 255 * corte)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn



# ------------------------------------------------------------------ er_melina_atrocidades (27-oct-2026)
def acuerdo(da, pides, letra=None, titulo="El acuerdo", remate="Deber", w=1500, h=660, cab=("Ella te da", "Tú la llevas")):
    """El trato de Melina como un contrato de dos columnas: «Ella te da» (una línea por marca, con un rombo dorado) y
    «Tú la llevas» (marca len(da)). Con `letra`, la marca siguiente hace crecer la letra pequeña abajo en rojo, los
    regalos se tiñen de carmín (eran un préstamo) y la siguiente estampa el sello `remate`. Pensado para salir dos veces.
    `cab` = las dos cabeceras de columna (19-nov-2026, Godfrey: «Ella os da» / «Vosotros pagáis»)."""
    ftit, fc = fuente("r", 40), fuente("r", 42)
    fs = fuente("b", 60)
    n = len(da)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        xm = M + w * .60
        d.line([(xm, M + 120), (xm, M + h - 170)], fill=ORO_OSC + (int(a0 * .7),), width=2)
        _texto(d, (M + 80, M + 130), cab[0].upper(), fuente("r", 32), GRIS, "lm", a0, track=4)
        _texto(d, (xm + 50, M + 130), cab[1].upper(), fuente("r", 32), GRIS, "lm", a0, track=4)
        u_l = _eo((dt - mk[n + 1]) / .9) if letra else 0.0
        for k, s in enumerate(da):
            u = _eo((dt - mk[k]) / .5)
            if u <= 0:
                continue
            y = M + 200 + 70 * k
            col = tuple(int(ORO[c] + (CARMIN[c] - ORO[c]) * u_l) for c in range(3))
            cx = M + 98 - 30 * (1 - u)
            d.polygon([(cx, y - 14), (cx + 12, y), (cx, y + 14), (cx - 12, y)], fill=col + (int(255 * u * (.78 + .22 * math.sin(dt * 2.4 + k))),))
            _texto(d, (cx + 34, y), s, fc, PERGAMINO if u_l < .5 else (236, 196, 188), "lm", 255 * u)
        u_p = _eo((dt - mk[n]) / .6)
        if u_p > 0:
            for j, ln in enumerate(_partir(d, pides, fc, w * .34)):
                _texto(d, (xm + 50, M + 210 + 56 * j), ln, fc, AMBAR, "lm", 255 * u_p)
        if letra and u_l > 0:
            esc = .35 + .65 * u_l
            f2 = fuente("i", max(12, int(48 * esc)))
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            d2 = ImageDraw.Draw(t2)
            lineas = _partir(d2, letra, f2, w - 200)
            for j, ln in enumerate(lineas):
                yl = M + h - 110 + (j - (len(lineas) - 1) / 2) * 48 * esc
                _texto(d2, (M + w / 2, yl), ln, f2, ROJO, "mm", 255 * u_l)
            im.alpha_composite(_brillo(t2, 8, 1.2 + .4 * math.sin(dt * 4)))
            u_s = _eo((dt - mk[n + 2]) / .35)
            if u_s > 0:
                sello = Image.new("RGBA", (420, 150), (0, 0, 0, 0))
                ds = ImageDraw.Draw(sello)
                ds.rounded_rectangle((8, 8, 412, 142), 12, outline=CARMIN + (235,), width=8)
                _texto(ds, (210, 76), remate.upper(), fs, CARMIN, "mm", 240, track=6, sombra=False)
                e = 1.7 - .7 * u_s
                sello = sello.resize((int(420 * e), int(150 * e))).rotate(8, expand=True)
                sa = np.array(sello)
                sa[..., 3] = (sa[..., 3] * u_s).astype(np.uint8)
                sello = Image.fromarray(sa)
                im.alpha_composite(sello, (int(M + w * .34 - sello.width / 2), int(M + 430 - sello.height / 2)))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def ecos(lineas, firma="una desconocida", revela="su madre", titulo="Palabras de una reina que desapareció", w=1500, h=640):
    """Los ecos de Márika que Melina recita: la marca k escribe la línea k en cursiva (las anteriores se apagan) con el
    Círculo de Elden girando tenue detrás; abajo firma «— `firma`». La marca len(lineas) tacha la firma y escribe
    «— `revela`» en carmín, que late."""
    ftit, fl, ff = fuente("r", 40), fuente("i", 50), fuente("i", 46)
    n = len(lineas)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        cx, cy = M + w / 2, M + h / 2 + 10
        halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(halo)
        for i, r in enumerate((210, 160)):
            g = dt * (.12 if i else -.08)
            for k in range(24):
                t0 = math.degrees(g + 2 * math.pi * k / 24)
                dh.arc((cx - r, cy - r, cx + r, cy + r), t0, t0 + 9, fill=ORO + (int(a0 * .22),), width=3)
        dh.line([(cx, cy - 250), (cx, cy + 250)], fill=ORO + (int(a0 * .16),), width=3)
        im.alpha_composite(_brillo(halo, 6, 1.2))
        d = ImageDraw.Draw(im)
        _texto(d, (cx, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=5)
        _filete(d, cx, M + 80, w * .3, alfa=a0)
        actual = max([k for k in range(n) if dt >= mk[k]] or [-1])
        y = M + 150
        for k, s in enumerate(lineas):
            u = _eo((dt - mk[k]) / 1.0)
            if u <= 0:
                continue
            a = 255 * u * (1.0 if k == actual else .42)
            for ln in _partir(d, s, fl, w - 220):
                vis = ln[:int(len(ln) * min(1, u * 1.4) + .999)]
                _texto(d, (cx, y), vis, fl, PERGAMINO, "mm", a)
                y += 60
            y += 18
        u_r = _eo((dt - mk[n]) / .7)
        yf = M + h - 60
        f1 = "— " + firma
        wf = d.textlength(f1, font=ff)
        _texto(d, (M + w - 110, yf), f1, ff, GRIS, "rm", a0 * (1 - .55 * u_r))
        if u_r > 0:
            d.line([(M + w - 110 - wf * u_r, yf + 2), (M + w - 110, yf + 2)], fill=ROJO + (230,), width=4)
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            f3 = fuente("b", int(58 * (1 + .08 * math.sin(dt * 4))))
            _texto(ImageDraw.Draw(t2), (M + w - 110, yf - 64), "— " + revela.upper(), f3, CARMIN, "rm", 255 * u_r, track=4, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.8))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _llama(d, x, y, alto, ancho, t, fase, a):
    """Lengua de fuego: polígono que ondula (base ancha, punta fina); naranja por fuera, ámbar y blanco dentro."""
    if a <= 0 or alto < 4:
        return
    for capa, (col, k) in enumerate((((230, 92, 30), 1.0), (AMBAR, .62), ((255, 236, 170), .32))):
        izq, der = [], []
        for j in range(13):
            v = j / 12
            o1 = math.sin(t * 7 + fase + v * 5) * ancho * .25 * v
            o2 = math.sin(t * 7 + fase + v * 5 + 1.3) * ancho * .25 * v
            izq.append((x - ancho * k * (1 - v) ** .8 + o1, y - alto * k * v))
            der.append((x + ancho * k * (1 - v) ** .8 + o2, y - alto * k * v))
        d.polygon(izq + der[::-1], fill=col + (int(a * (.85 - .15 * capa)),))


def arbol_arde(etapas, titulo="El pecado capital", w=1500, h=760):
    """El Árbol Áureo por código (tronco y ramas doradas + copa de luces que respiran) sobre la silueta de la capital.
    Marca 0: la llama llega al pie · 1: el fuego trepa por el tronco · 2: la copa entera arde · 3: el árbol se apaga y
    llueve ceniza. Cada marca escribe su etiqueta a la izquierda (la vigente en ámbar; la de la ceniza en gris claro)."""
    ftit, fe = fuente("r", 40), fuente("r", 40)
    rng = np.random.default_rng(7)
    ramas = []

    def _crece(x, y, ang, largo, g, prof):
        x1, y1 = x + math.cos(ang) * largo, y - math.sin(ang) * largo
        ramas.append((x, y, x1, y1, g))
        if prof:
            for s in (-1, 1):
                _crece(x1, y1, ang + s * (.38 + .2 * rng.random()), largo * (.70 + .08 * rng.random()), max(2, g * .62), prof - 1)
    _crece(0, 0, math.pi / 2, 140, 24, 6)
    hojas = [(float(rng.normal(0, 170)), float(-290 - abs(rng.normal(0, 110))), float(rng.random() * 6.28)) for _ in range(150)]
    ceniza = [(float(rng.random()), float(rng.random()), float(.4 + rng.random())) for _ in range(140)]
    edif = [(-.36, .07, .05), (-.26, .10, .08), (-.15, .06, .05), (.13, .08, .06), (.23, .11, .09), (.33, .06, .04)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        bx, by = M + w * .63, M + h - 90
        u0 = _eo((dt - mk[0]) / .8)
        u1, u2 = _eo((dt - mk[1]) / 1.4), _eo((dt - mk[2]) / 1.4)
        apag = _eo((dt - mk[3]) / 1.0)
        cap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cap)
        for x, ew, eh in edif:
            ex, ew, eh = bx + x * w, ew * w * .5, eh * w * 1.6
            dc.rectangle((ex - ew / 2, by - eh, ex + ew / 2, by + 40), fill=(34, 30, 24, int(a0)))
            dc.polygon([(ex - ew / 2, by - eh), (ex, by - eh - ew * .7), (ex + ew / 2, by - eh)], fill=(34, 30, 24, int(a0)))
        im.alpha_composite(cap)
        arb = Image.new("RGBA", im.size, (0, 0, 0, 0))
        da = ImageDraw.Draw(arb)
        col_t = tuple(int(ORO[c] * (1 - apag) + 64 * apag) for c in range(3))
        for x0, y0, x1, y1, g in ramas:
            da.line([(bx + x0, by + y0), (bx + x1, by + y1)], fill=col_t + (int(a0 * .95),), width=max(1, int(g)))
        for x, y, f in hojas:
            r = 5 + 3 * math.sin(dt * 2 + f)
            col = tuple(int(ORO[c] * (1 - u2) + (232, 96, 30)[c] * u2) for c in range(3))
            al = a0 * (.55 + .3 * math.sin(dt * 1.7 + f)) * (1 - apag)
            da.ellipse((bx + x - r, by + y - r, bx + x + r, by + y + r), fill=col + (int(max(0, al)),))
        im.alpha_composite(_brillo(arb, 12, 1.5 * (1 - .7 * apag)))
        fue = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dfu = ImageDraw.Draw(fue)
        vivo = 1 - apag
        if u0 > 0 and vivo > 0:
            _llama(dfu, bx, by + 6, 80 * u0, 36, dt, 0, 255 * u0 * vivo)
        if u1 > 0 and vivo > 0:
            for k in range(7):
                v = k / 6
                if v <= u1:
                    _llama(dfu, bx + 10 * math.sin(k * 2.1), by - 30 - 220 * v, 60 + 30 * u1, 22, dt, k, 230 * vivo)
        if u2 > 0 and vivo > 0:
            for x, y, f in hojas:
                r = (10 + 8 * math.sin(dt * 5 + f)) * u2
                dfu.ellipse((bx + x - r, by + y - r * 1.3, bx + x + r, by + y + r * .7), fill=(236, 104, 34, int(170 * u2 * vivo)))
            for x, y, f in hojas[::9]:
                _llama(dfu, bx + x, by + y + 16, 46 * u2, 16, dt, f, 200 * u2 * vivo)
        im.alpha_composite(_brillo(fue.filter(ImageFilter.GaussianBlur(2.5)), 12, 1.7))
        if apag > 0:
            cz = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dz = ImageDraw.Draw(cz)
            for x, y, v in ceniza:
                yy = M + 100 + ((y + (dt - mk[3]) * .09 * v) % 1.0) * (h - 140)
                xx = M + 60 + x * (w - 120) + 18 * math.sin(dt + y * 9)
                dz.ellipse((xx - 3, yy - 3, xx + 3, yy + 3), fill=(205, 198, 186, int(200 * apag)))
            im.alpha_composite(cz.filter(ImageFilter.GaussianBlur(1)))
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        vig = max([k for k in range(len(etapas)) if dt >= mk[k]] or [-1])
        for k, s in enumerate(etapas):
            u = _eo((dt - mk[k]) / .5)
            if u <= 0:
                continue
            y = M + 170 + 90 * k
            col = (AMBAR if k < 3 else (215, 208, 196)) if k == vig else GRIS
            _texto(d, (M + 80 - 30 * (1 - u), y), s, fe, col, "lm", 255 * u)
            d.line([(M + 80, y + 30), (M + 80 + 330 * u, y + 30)], fill=ORO_OSC + (int(150 * u),), width=1)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def muerte_suelta(nombres, titulo="La Runa de la Muerte", remate="Indiscriminada", w=1500, h=660,
                  origen=("arrancada del", "Orden Áureo")):
    """La Runa de la Muerte (hoja negra con filo rojo que late) presa en un anillo de eslabones dorados (el sello de
    Maliketh). Marca 0: «arrancada del Orden Áureo» · marca 1: los eslabones se rompen uno a uno («sello roto») · marca
    2: ondas negras y rojas se expanden, cada nombre de la fila de abajo se apaga en gris y se tacha, y sale `remate`."""
    ftit, fn_, fr, fs = fuente("r", 40), fuente("r", 42), fuente("b", 62), fuente("i", 34)
    n = len(nombres)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        cx, cy = M + w / 2, M + 270
        u0, u1, u2 = _eo((dt - mk[0]) / .6), _eo((dt - mk[1]) / 1.2), _eo((dt - mk[2]) / 1.6)
        if u2 > 0:
            onda = Image.new("RGBA", im.size, (0, 0, 0, 0))
            do = ImageDraw.Draw(onda)
            for k in range(3):
                r = (u2 * 900 + (dt - mk[2]) * 60 - k * 140) % 1000
                do.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), outline=(150, 20, 30, int(170 * (1 - r / 1000))), width=14)
            im.alpha_composite(onda.filter(ImageFilter.GaussianBlur(10)))
        hoja = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(hoja)
        lat = 1 + .05 * math.sin(dt * 3)
        L, A = 205 * lat, 36 * lat
        dh.polygon([(cx, cy - L), (cx + A, cy - L * .2), (cx + A * .6, cy + L * .6), (cx, cy + L),
                    (cx - A * .6, cy + L * .6), (cx - A, cy - L * .2)], fill=(18, 10, 12, int(a0)), outline=(190, 40, 50, int(a0)))
        dh.line([(cx - 70, cy - L * .25), (cx + 70, cy - L * .25)], fill=(190, 40, 50, int(a0)), width=5)
        im.alpha_composite(_brillo(hoja, 16, 1.6 + .8 * u2))
        cad = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dk = ImageDraw.Draw(cad)
        R, nb = 230, 28
        for k in range(nb):
            t = 2 * math.pi * k / nb + dt * .05
            x, y = cx + math.cos(t) * R, cy + math.sin(t) * R * .62
            orden = ((k * 11) % nb) / nb
            if dt >= mk[1] + orden * 1.2:                          # eslabón roto: sale volando y se apaga
                v = min(1.0, (dt - mk[1] - orden * 1.2) / .9)
                x, y = x + math.cos(t) * 160 * v, y + math.sin(t) * 110 * v + 60 * v * v
                a = a0 * (1 - v)
                if a > 4:
                    dk.ellipse((x - 13, y - 8, x + 13, y + 8), outline=ROJO + (int(a),), width=4)
                continue
            dk.ellipse((x - 13, y - 8, x + 13, y + 8), outline=ORO + (int(a0),), width=4)
        im.alpha_composite(_brillo(cad, 5, 1.1))
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        if u0 > 0:
            _texto(d, (cx + 280, cy - 60), origen[0], fs, GRIS, "lm", 255 * u0 * (1 - .6 * u2))
            _texto(d, (cx + 280, cy - 18), origen[1], fuente("r", 44), ORO, "lm", 255 * u0 * (1 - .6 * u2))
        if u1 > 0:
            _texto(d, (cx - 280, cy - 40), "sello roto", fuente("i", 44), ROJO, "rm", 255 * u1 * (1 - .6 * u2))
        for i, s in enumerate(nombres):
            x, y = M + 120 + (w - 240) * (i + .5) / n, M + h - 130
            ua = _eo((dt - .1 * i) / .5)
            g = _eo(u2 * 1.6 - i / max(1, n) * .6)
            col = tuple(int(PERGAMINO[c] * (1 - g) + 96 * g) for c in range(3))
            _texto(d, (x, y), s, fn_, col, "mm", 255 * ua)
            if g > .4:
                wl = d.textlength(s, font=fn_) / 2 + 10
                d.line([(x - wl, y + 4), (x - wl + 2 * wl * min(1, (g - .4) / .6), y + 4)], fill=(170, 30, 40, 220), width=4)
        if u2 > .5:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (cx, M + h - 46), remate.upper(), fr, (210, 46, 56), "mm", 255 * _eo((u2 - .5) * 2),
                   track=8, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.8))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ er_radahn_atrocidades (28-oct-2026)
def cien(titulo, encendidos, remate=None, w=1240):
    """100 estrellas apagadas que aparecen en barrido desde la marca 0; en la marca 1 se encienden `encendidos`, repartidas;
    remate = (texto, i_marca) en ámbar abajo. Para «de cada 100 que ven el canal, solo N…» (mismo uso que mg_tes.rejilla)."""
    n, cols, P = 100, 20, 56
    h = 150 + 5 * P + (100 if remate else 30)
    vivas = {int(round((k + .5) * n / encendidos + 7)) % n for k in range(encendidos)}
    ftit, fr = fuente("r", 40), fuente("i", 64)

    def fn(dt, dur, marcas):
        t0 = marcas[0] if marcas else .3
        t1 = marcas[1] if len(marcas) > 1 else t0 + 2
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        x0, y0 = M + (w - (cols - 1) * P) / 2, M + 135
        txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dd = ImageDraw.Draw(txt)
        for i in range(n):
            r, c = divmod(i, cols)
            u = _eo((dt - t0 - (r + c) * .025) / .25)
            v = _eo((dt - t1) / .35) if i in vivas else 0
            _estrella(d, x0 + c * P, y0 + r * P, 17, GRIS, 140 * u * (1 - v))
            _estrella(dd, x0 + c * P, y0 + r * P, 17 + 5 * v, ORO, 255 * v)
        im.alpha_composite(_brillo(txt, 10, 1.6))
        if remate and len(marcas) > remate[1] and dt >= marcas[remate[1]]:
            a = 255 * _eo((dt - marcas[remate[1]]) / .4)
            _texto(ImageDraw.Draw(im), (M + w / 2, M + h - 56), remate[0], fr, AMBAR, "mm", a)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _lanza(d, x0, y0, x1, y1, color, a, ancho=5):
    """Asta de (x0,y0) a la punta (x1,y1), con punta triangular."""
    if a <= 0:
        return
    d.line([(x0, y0), (x1, y1)], fill=color + (int(a),), width=ancho)
    ang = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + math.cos(ang) * 22, y1 + math.sin(ang) * 22),
               (x1 + math.cos(ang + 2.5) * 13, y1 + math.sin(ang + 2.5) * 13),
               (x1 + math.cos(ang - 2.5) * 13, y1 + math.sin(ang - 2.5) * 13)], fill=color + (int(a),))


def lanzas(bando="Caballeros de Malenia", centro="Radahn", tu="Tú", titulo="Las lanzas del festival", n=7, w=1500, h=640):
    """Marca 0: las lanzas de `bando` (izquierda, plata) vuelan y se clavan en el león rojo del centro · marca 1: salen
    girando en rojo, con halo violeta de gravedad, y vuelan hacia `tu` (derecha) como flechas."""
    ftit, fn_, fs = fuente("r", 40), fuente("r", 44), fuente("i", 34)
    rng = np.random.default_rng(3)
    angs = [(-.55 + 1.1 * k / (n - 1)) + float(rng.normal(0, .05)) for k in range(n)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 3
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        cx, cy = M + w * .5, M + h * .56
        ox, tx = M + 150, M + w - 150
        u0, u1 = dt - mk[0], dt - mk[1]
        cap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cap)
        lat = 1 + .03 * math.sin(dt * 2.4)
        for k in range(40):                                           # la melena roja del león
            t = 2 * math.pi * k / 40
            r0, r1 = 78 * lat, (118 + 14 * math.sin(k * 1.7 + dt * 3)) * lat
            dc.line([(cx + math.cos(t) * r0, cy + math.sin(t) * r0), (cx + math.cos(t) * r1, cy + math.sin(t) * r1)],
                    fill=(196, 58, 36, int(a0 * .9)), width=6)
        dc.ellipse((cx - 80, cy - 80, cx + 80, cy + 80), fill=(24, 18, 14, int(a0)), outline=ORO + (int(a0),), width=3)
        im.alpha_composite(_brillo(cap, 14, 1.2))
        lz = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(lz)
        for k, ang in enumerate(angs):
            lag = k * .12
            v0 = _eo((u0 - lag) / .55)
            if v0 <= 0:
                continue
            px, py = cx - math.cos(ang) * 92, cy + math.sin(ang) * 92           # punta clavada
            bx, by = px - math.cos(ang) * 210, py + math.sin(ang) * 210         # cola
            sx, sy = ox - 40, cy + math.sin(ang) * 260                           # de dónde sale
            v1 = _eo((u1 - lag * .6) / .9)
            if v1 <= 0:
                x1, y1 = sx + (px - sx) * v0, sy + (py - sy) * v0
                _lanza(dl, x1 - (px - bx), y1 - (py - by), x1, y1, (200, 204, 212), a0 * min(1, v0 * 2))
            else:
                gx, gy = tx - 40, cy + (k - (n - 1) / 2) * 34
                hx, hy = cx + math.cos(ang) * 120, cy - math.sin(ang) * 70
                x1, y1 = hx + (gx - hx) * v1, hy + (gy - hy) * v1
                ang2 = math.atan2(y1 - cy, x1 - (cx - 200))
                _lanza(dl, x1 - math.cos(ang2) * 200, y1 - math.sin(ang2) * 200, x1, y1, (214, 70, 50),
                       a0 * (1 - .7 * max(0, v1 - .85) / .15))
        if u1 > 0:
            ha = np.array(lz.filter(ImageFilter.GaussianBlur(9)))
            ha[..., :3] = (150, 90, 230)
            im.alpha_composite(Image.fromarray(ha))
        im.alpha_composite(lz)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        _texto(d, (cx, cy + 150), centro, fn_, ORO, "mt", a0)
        ua, ub = _eo(u0 / .5), _eo(u1 / .5)
        if ua > 0:
            _texto(d, (ox + 60, M + h - 60), bando, fs, (200, 204, 212), "mm", 255 * ua)
        if ub > 0:
            _texto(d, (tx - 60, M + h - 60), "Ahora, flechas contra ti", fs, (214, 70, 50), "mm", 255 * ub)
            _nodo(d, tx, cy, tu, None, PERGAMINO, 255 * ub, fn_, fs)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def cielo_sujeto(atados, quien="Radahn", remate="Las estrellas vuelven a moverse", titulo="El cielo sujeto", w=1500, h=700):
    """Cielo de estrellas QUIETO. Cada marca ata con un hilo violeta de gravedad a `quien` (abajo) una estrella con su
    etiqueta (lo que su victoria congeló). Marca len(atados): `quien` se tacha, los hilos se rompen en rojo, el cielo empieza
    a girar y cae una estrella grande con estela; sale `remate`."""
    ftit, fe, fq, fr = fuente("r", 40), fuente("r", 36), fuente("r", 46), fuente("i", 46)
    rng = np.random.default_rng(11)
    fondo = [(float(rng.random()), float(rng.random()) * .72, float(.6 + rng.random() * 1.6), float(rng.random() * 6.28))
             for _ in range(160)]
    n = len(atados)
    pos = [(.17 + .66 * (i / max(1, n - 1)), .26 + .10 * (i % 2)) for i in range(n)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        fin = dt - mk[n]
        suelta = _eo(fin / 1.0)
        giro = fin ** 1.6 * .05 if fin > 0 else 0.0
        qx, qy = M + w / 2, M + h - 130
        cx0, cy0 = M + w / 2, M + h * .95
        st = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ds = ImageDraw.Draw(st)
        for x, y, r, f in fondo:
            px, py = M + 40 + x * (w - 80), M + 110 + y * (h - 200)
            if giro:
                ang = giro * (1.2 - y)
                dx, dy = px - cx0, py - cy0
                px, py = cx0 + dx * math.cos(ang) - dy * math.sin(ang), cy0 + dx * math.sin(ang) + dy * math.cos(ang)
            if M + 90 < py < M + h - 30 and M + 20 < px < M + w - 20:
                ds.ellipse((px - r, py - r, px + r, py + r), fill=(230, 226, 240, int(a0 * (.45 + .3 * math.sin(dt * 1.3 + f)))))
        im.alpha_composite(st)
        hl = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(hl)
        for i in range(n):
            u = _eo((dt - mk[i]) / .7)
            if u <= 0:
                continue
            sx, sy = M + pos[i][0] * w, M + pos[i][1] * h + 40
            col = tuple(int((170, 120, 250)[c] * (1 - suelta) + ROJO[c] * suelta) for c in range(3))
            al = 255 * u * (1 - suelta)
            if al > 2:
                for j in range(3):                                     # hilo tenso que vibra
                    off = math.sin(dt * 9 + i + j) * 2
                    _linea(dh, (qx + off, qy - 30), (sx + off, sy), u, col, al * (.6 if j else 1), 3 if j == 0 else 1)
            r = 13 + 2 * math.sin(dt * 2 + i)
            dh.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(250, 244, 255, int(255 * u)))
        im.alpha_composite(_brillo(hl, 10, 1.6))
        d = ImageDraw.Draw(im)
        for i, s in enumerate(atados):
            u = _eo((dt - mk[i]) / .7)
            if u > 0:
                sx, sy = M + pos[i][0] * w, M + pos[i][1] * h + 40
                _texto(d, (sx, sy - 30), s, fe, PERGAMINO, "mb", 255 * u)
        cq = tuple(int(ORO[c] * (1 - suelta) + 90 * suelta) for c in range(3))
        d.ellipse((qx - 26, qy - 26, qx + 26, qy + 26), fill=(20, 14, 10, int(a0)), outline=cq + (int(a0),), width=4)
        _texto(d, (qx, qy + 40), quien, fq, cq, "mt", a0)
        if suelta > 0:
            wl = d.textlength(quien, font=fq) / 2 + 10
            d.line([(qx - wl, qy + 66), (qx - wl + 2 * wl * suelta, qy + 66)], fill=ROJO + (230,), width=4)
            v = min(1.0, max(0.0, (fin - .4) / 1.8))                  # la estrella que cae
            if 0 < v < 1:
                ex, ey = M + w * (.86 - .55 * v), M + 120 + (h - 300) * v ** 1.4
                cola = Image.new("RGBA", im.size, (0, 0, 0, 0))
                dk = ImageDraw.Draw(cola)
                for k in range(18):
                    q = k / 18
                    rr = 14 * (1 - q)
                    dk.ellipse((ex + 120 * q - rr, ey - 90 * q - rr, ex + 120 * q + rr, ey - 90 * q + rr),
                               fill=(200, 160, 255, int(220 * (1 - q))))
                im.alpha_composite(_brillo(cola, 16, 2.0))
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + 60), remate, fr, AMBAR, "mm", 255 * _eo((fin - .3) / .6), sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.4))
        else:
            _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
            _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def balanza(izq, der, pesos, remate="Nunca lo sabremos", titulo="¿Aceptó?", w=1500, h=720):
    """Balanza dorada con dos platillos (`izq`, `der`). Marca k deja caer pesos[k] = ("i"|"d", texto) en su platillo (el
    texto se apila debajo) y el brazo se inclina según cuántas pruebas tiene cada lado. Marca len(pesos): el brazo vuelve
    al centro, las pruebas se atenúan y sale `remate` en ámbar."""
    ftit, fl, fp, fr = fuente("r", 40), fuente("b", 46), fuente("r", 30), fuente("i", 50)
    n = len(pesos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        cx, cy = M + w / 2, M + 210
        L = w * .29
        ni = sum(_eo((dt - mk[k]) / .6) for k, (l, _) in enumerate(pesos) if l == "i")
        nd = sum(_eo((dt - mk[k]) / .6) for k, (l, _) in enumerate(pesos) if l == "d")
        fin = _eo((dt - mk[n]) / 1.2)
        ang = max(-.2, min(.2, (nd - ni) * .07)) * (1 - fin) + .012 * math.sin(dt * 1.5)
        d = ImageDraw.Draw(im)
        d.line([(cx, cy), (cx, M + h - 70)], fill=ORO_OSC + (int(a0),), width=8)
        d.polygon([(cx - 70, M + h - 50), (cx + 70, M + h - 50), (cx, M + h - 95)], fill=ORO_OSC + (int(a0),))
        xi, yi = cx - math.cos(ang) * L, cy - math.sin(ang) * L
        xd, yd = cx + math.cos(ang) * L, cy + math.sin(ang) * L
        br = Image.new("RGBA", im.size, (0, 0, 0, 0))
        db = ImageDraw.Draw(br)
        db.line([(xi, yi), (xd, yd)], fill=ORO + (int(a0),), width=7)
        db.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=ORO + (int(a0),))
        for px, py in ((xi, yi), (xd, yd)):
            for s in (-1, 1):
                db.line([(px, py), (px + s * 110, py + 90)], fill=ORO_OSC + (int(a0),), width=2)
            db.chord((px - 125, py + 50, px + 125, py + 130), 0, 180, fill=(40, 32, 20, int(a0)), outline=ORO + (int(a0),), width=3)
        im.alpha_composite(_brillo(br, 6, 1.0))
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        _texto(d, (xi, yi - 22), izq, fl, ORO, "mb", a0)
        _texto(d, (xd, yd - 22), der, fl, ORO, "mb", a0)
        cnt = {"i": 0, "d": 0}
        for k, (lado, s) in enumerate(pesos):
            u = _eo((dt - mk[k]) / .6)
            if u <= 0:
                continue
            j = cnt[lado]
            cnt[lado] += 1
            px, py = (xi, yi) if lado == "i" else (xd, yd)
            col = tuple(int(PERGAMINO[c] * (1 - .5 * fin)) for c in range(3))
            _texto(d, (px, py + 155 + 50 * j - 40 * (1 - u)), s, fp, col, "mt", 255 * u)
        if fin > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (cx, cy - 60), remate, fr, AMBAR, "mm", 255 * fin, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def espejo(padre=("Radagon", "dejó a Rennala"), hijo=("Radahn", "en un cuerpo prestado"), papel_padre="Consorte de Márika",
           papel_hijo="Consorte de Miquella", idolo="Godfrey", remate="De tal palo, tal astilla", titulo="El padre y el hijo",
           w=1500, h=640):
    """Dos filas en espejo. Marca 0: arriba, `padre` → caja `papel_padre` · marca 1: abajo, `hijo`, que de niño «soñaba con
    ser» `idolo` (se tacha), y su flecha llega a `papel_hijo` · marca 2: las dos cajas se encienden en ámbar unidas por un
    «=» y sale `remate`."""
    ftit, fn_, fs, fc, fr = fuente("r", 40), fuente("b", 48), fuente("i", 32), fuente("r", 40), fuente("i", 50)

    def caja(d, x, y, s, col, a):
        wl = d.textlength(s, font=fc) / 2 + 34
        d.rounded_rectangle((x - wl, y - 40, x + wl, y + 40), 14, fill=(26, 20, 14, int(a)), outline=col + (int(a),), width=3)
        _texto(d, (x, y), s, fc, col, "mm", a)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        u0, u1, u2 = _eo((dt - mk[0]) / .7), _eo((dt - mk[1]) / .7), _eo((dt - mk[2]) / .8)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        xa, xb = M + 210, M + w - 300
        ya, yb = M + 220, M + 450
        col_p = tuple(int(ORO[c] * (1 - u2) + AMBAR[c] * u2) for c in range(3))
        if u0 > 0:
            _nodo(d, xa, ya, padre[0], padre[1], ORO, 255 * u0, fn_, fs)
            _linea(d, (xa + 40, ya), (xb - 200, ya), u0, ORO_OSC, 255 * u0, 3)
            caja(d, xb, ya, papel_padre, col_p, 255 * u0)
        if u1 > 0:
            _nodo(d, xa, yb, hijo[0], hijo[1], ORO, 255 * u1, fn_, fs)
            mx = (xa + xb) / 2 - 70
            g = _eo((dt - mk[1] - .6) / .6)
            _texto(d, (mx, yb - 34), "soñaba con ser", fs, GRIS, "mb", 255 * u1)
            _texto(d, (mx, yb + 6), idolo, fn_, PERGAMINO, "mm", 255 * u1 * (1 - .5 * g))
            if g > 0:
                wl = d.textlength(idolo, font=fn_) / 2 + 10
                d.line([(mx - wl, yb + 10), (mx - wl + 2 * wl * g, yb + 10)], fill=ROJO + (230,), width=5)
                caja(d, xb, yb, papel_hijo, col_p, 255 * g)
        if u2 > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            d2 = ImageDraw.Draw(t2)
            _texto(d2, (xb, (ya + yb) / 2), "=", fuente("b", 84), AMBAR, "mm", 255 * u2, sombra=False)
            _texto(d2, (M + w / 2, M + h - 40), remate, fr, AMBAR, "mm", 255 * u2, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.6))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn



# ================================================================== er_morgott_atrocidades (5-nov-2026)
def _cuernos(d, cx, cy, s, color, a, ancho=4):
    """Cabeza de augurio: óvalo con dos cuernos curvos y cuernecillos en la frente."""
    if a <= 0:
        return
    c = color + (int(a),)
    d.ellipse((cx - s * .55, cy - s * .7, cx + s * .55, cy + s * .7), outline=c, width=ancho)
    for sg in (-1, 1):
        pts = [(cx + sg * s * (.30 + .75 * math.sin(v * 2.2)), cy - s * (.40 + .95 * v - .35 * v * v)) for v in np.linspace(0, 1, 11)]
        d.line(pts, fill=c, width=ancho + 1)
        for j in range(3):
            x = cx + sg * s * (.12 + .1 * j)
            d.line([(x, cy - s * .62), (x + sg * s * .06, cy - s * .86)], fill=c, width=max(2, ancho - 1))


def dos_nombres(a=("Margit", "el Augurio Caído", "el portero del primer castillo"),
                b=("Morgott", "rey de los Augurios", "el último de todos los reyes"),
                remate="Siempre fue él", titulo="Dos nombres, un solo augurio", w=1500, h=640):
    """Marca 0: la carta de `a` (izq) · marca 1: la de `b` (der) · marca 2: las dos se deslizan al centro y se funden en
    una sola (la de `a` se deshace como su capa raída), la cabeza con cuernos brilla y sale `remate` en ámbar."""
    ftit, fn_, fs, fd, fr = fuente("r", 40), fuente("b", 64), fuente("i", 34), fuente("r", 30), fuente("i", 54)
    rng = np.random.default_rng(11)
    grano = rng.random((h // 8 + 14, w // 8 + 14))

    def carta(im, cx, cy, nom, sub, desc, a_, col):
        if a_ <= 0:
            return
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((cx - 270, cy - 200, cx + 270, cy + 200), 18, fill=(20, 16, 11, int(a_ * .92)),
                            outline=col + (int(a_),), width=3)
        _cuernos(d, cx, cy - 70, 78, col, a_, 4)
        _texto(d, (cx, cy + 40), nom, fn_, col, "mm", a_)
        _texto(d, (cx, cy + 95), sub, fs, PERGAMINO, "mm", a_)
        _texto(d, (cx, cy + 145), desc, fd, GRIS, "mm", a_)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        u0, u1, u2 = _eo((dt - mk[0]) / .6), _eo((dt - mk[1]) / .6), _eo((dt - mk[2]) / 1.1)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cy = M + h * .55
        xa = M + w * .27 + (w * .23) * u2
        xb = M + w * .73 - (w * .23) * u2
        if u0 > 0:                                                    # Margit, que se deshace en la fusión
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            carta(capa, xa, cy, *a, 255 * u0, GRIS if u2 > .5 else PERGAMINO)
            if u2 > 0:
                g = np.array(Image.fromarray((grano * 255).astype(np.uint8)).resize(capa.size, Image.NEAREST)) / 255.0
                arr = np.array(capa)
                arr[..., 3] = (arr[..., 3] * (g > u2 * 1.05)).astype(np.uint8)
                capa = Image.fromarray(arr)
            im.alpha_composite(capa)
        if u1 > 0:
            col = tuple(int(ORO[c] * (1 - u2) + AMBAR[c] * u2) for c in range(3))
            carta(im, xb, cy, *b, 255 * u1, col)
        if u1 > 0 and u2 < .3:
            _texto(ImageDraw.Draw(im), (M + w / 2, cy), "?", fuente("b", 90), GRIS, "mm", 255 * u1 * (1 - u2 / .3))
        if u2 > .6:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            k = (u2 - .6) / .4
            _cuernos(ImageDraw.Draw(t2), M + w / 2, cy - 70, 78 + 4 * math.sin(dt * 3), AMBAR, 255 * k, 5)
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 34), remate, fr, AMBAR, "mm", 255 * k, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.6))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _cuerpo(d, cx, cy, L, ang, color, a):
    """Cuerpo caído: rectángulo girado + cabeza."""
    if a <= 0:
        return
    ca, sa = math.cos(ang), math.sin(ang)
    hw, hh = L / 2, L * .13
    pts = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh))]
    d.polygon(pts, fill=(36, 30, 24, int(a)), outline=color + (int(a * .8),))
    hx, hy = cx + (hw + L * .1) * ca, cy + (hw + L * .1) * sa
    d.ellipse((hx - L * .11, hy - L * .11, hx + L * .11, hy + L * .11), fill=(36, 30, 24, int(a)), outline=color + (int(a * .8),))


def pila(etiquetas, remate="Pero el Árbol Áureo se mantiene inquebrantable", titulo="La Segunda Defensa de Leyndell",
         w=1500, h=720):
    """Muralla de Leyndell abajo y el Árbol Áureo arriba. Cada marca k deja caer una capa de cadáveres sobre la pila (cada
    vez más alta) con su etiqueta a la derecha. Marca len(etiquetas): el árbol brilla por encima de la pila y sale `remate`."""
    ftit, fe, fr = fuente("r", 40), fuente("r", 34), fuente("i", 46)
    n = len(etiquetas)
    rng = np.random.default_rng(5)
    capas = []
    for k in range(n):
        capas.append([(float(rng.uniform(-1, 1)), float(rng.uniform(-.6, .6)), float(rng.uniform(95, 135)))
                      for _ in range(max(3, 7 - k))])

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, base = M + w * .36, M + h - 70
        for j in range(9):                                            # sillares de la muralla
            d.rectangle((cx - 380 + j * 85, base, cx - 380 + j * 85 + 80, base + 26), outline=ORO_OSC + (int(a0 * .8),), width=2)
        fin = _eo((dt - mk[n]) / 1.0)
        ar = Image.new("RGBA", im.size, (0, 0, 0, 0))                  # el Árbol Áureo, lejos, arriba
        da = ImageDraw.Draw(ar)
        tx, ty = cx, M + 290
        da.line([(tx, ty + 70), (tx, ty - 10)], fill=ORO + (int(a0 * .7),), width=6)
        for r_, (ox, oy) in ((44, (0, -40)), (34, (-46, -18)), (34, (46, -18)), (28, (-24, -70)), (28, (26, -70))):
            da.ellipse((tx + ox - r_, ty + oy - r_, tx + ox + r_, ty + oy + r_), fill=ORO + (int(a0 * (.30 + .5 * fin)),))
        im.alpha_composite(_brillo(ar, float(14 + 10 * fin), float(1.2 + fin)))
        d = ImageDraw.Draw(im)
        for k, cap in enumerate(capas):
            u = _eo((dt - mk[k]) / .7)
            if u <= 0:
                continue
            ancho = 380 * (1 - .32 * k)
            yk = base - 30 - 52 * k
            for i, (fx, fa, L) in enumerate(cap):
                caida = (1 - _eo((dt - mk[k] - i * .07) / .5)) * 260
                _cuerpo(d, cx + fx * ancho, yk - caida, L, fa, ROJO if k == n - 1 else GRIS, 255 * min(1, u * 1.5))
            ue = _eo((dt - mk[k] - .3) / .5)
            ye = M + h - 110 - 62 * k
            _texto(d, (M + w * .66, ye), etiquetas[k], fe, PERGAMINO, "lm", 255 * ue)
            d.line([(M + w * .66 - 16, ye), (cx + ancho + 40, yk)], fill=ORO_OSC + (int(140 * ue),), width=2)
        if fin > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + 125), remate, fr, AMBAR, "mm", 255 * fin, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _sello(d, cx, cy, r, color, a, giro=0.0):
    if a <= 0:
        return
    c = color + (int(a),)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=4)
    d.ellipse((cx - r * .72, cy - r * .72, cx + r * .72, cy + r * .72), outline=c, width=2)
    for k in range(6):
        t = giro + k * math.pi / 3
        d.line([(cx + math.cos(t) * r * .72, cy + math.sin(t) * r * .72), (cx + math.cos(t) * r, cy + math.sin(t) * r)], fill=c, width=3)
    d.line([(cx - r * .45, cy), (cx + r * .45, cy)], fill=c, width=4)
    d.line([(cx, cy - r * .45), (cx, cy + r * .45)], fill=c, width=4)


def subsuelo(arriba="Leyndell, la capital dorada", abajo="Subsuelo de los marginados", sello="Sellado por Morgott",
             remate="A los de abajo los dejó donde estaban", titulo="Lo que hay debajo del trono", w=1500, h=760, celdas=6):
    """Corte de la ciudad. Marca 0: arriba, la capital dorada (cúpulas y torres) · marca 1: abajo, celdas con augurios
    encerrados (rojo, tiemblan) · marca 2: el sello dorado se estampa en un pasaje a la derecha · marca 3: `remate`;
    las celdas siguen en rojo."""
    ftit, fe, fs, fr = fuente("r", 40), fuente("b", 38), fuente("i", 32), fuente("i", 44)
    rng = np.random.default_rng(2)
    casas, x = [], 120
    while x < w - 160:
        bw, bh = float(rng.uniform(60, 120)), float(rng.uniform(70, 190))
        casas.append((x, bw, bh, rng.random() < .45))
        x += bw + float(rng.uniform(8, 26))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        u0, u1, u2, u3 = (_eo((dt - mk[i]) / .7) for i in range(4))
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        suelo = M + h * .46
        d.line([(M + 60, suelo), (M + w - 60, suelo)], fill=ORO_OSC + (int(a0),), width=4)
        if u0 > 0:                                                    # la ciudad dorada
            cd = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(cd)
            for x, bw, bh, cup in casas:
                x, bh = M + x, bh * u0
                dc.rectangle((x, suelo - bh, x + bw, suelo), outline=ORO + (int(255 * u0),), width=2, fill=(40, 32, 16, int(150 * u0)))
                if cup:
                    dc.pieslice((x, suelo - bh - bw / 2, x + bw, suelo - bh + bw / 2), 180, 360, outline=ORO + (int(255 * u0),),
                                fill=(70, 56, 24, int(170 * u0)), width=2)
            im.alpha_composite(_brillo(cd, 8, 1.0))
            _texto(ImageDraw.Draw(im), (M + w / 2, M + 118), arriba, fe, ORO, "mm", 255 * u0)
        d = ImageDraw.Draw(im)
        if u1 > 0:                                                    # las celdas del subsuelo
            cw = (w * .62) / celdas
            y0, y1 = suelo + 70, M + h - 90
            for i in range(celdas):
                x0 = M + 90 + i * cw
                ui = _eo((dt - mk[1] - i * .12) / .5)
                d.rectangle((x0 + 8, y0, x0 + cw - 8, y1), fill=(22, 10, 8, int(220 * ui)), outline=ROJO + (int(200 * ui),), width=2)
                tiemblo = 2.5 * math.sin(dt * 11 + i * 1.9)
                _cuernos(d, x0 + cw / 2 + tiemblo, (y0 + y1) / 2 + 14, 30, ROJO, 255 * ui, 3)
                for b in range(4):
                    bx = x0 + 18 + b * (cw - 36) / 3
                    d.line([(bx, y0), (bx, y1)], fill=(110, 96, 80, int(200 * ui)), width=3)
            _texto(d, (M + 90 + w * .31, M + h - 52), abajo, fe, ROJO, "mm", 255 * u1)
        if u2 > 0:                                                    # el sello del pasaje
            sx, sy = M + w - 230, suelo + 150
            d.rectangle((sx - 110, suelo + 50, sx + 110, M + h - 90), fill=(14, 10, 6, int(230 * u2)), outline=ORO_OSC + (int(255 * u2),), width=2)
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            esc = 1 + .6 * (1 - u2)
            _sello(ImageDraw.Draw(t2), sx, sy, 62 * esc, ORO, 255 * u2, giro=dt * .3)
            _texto(ImageDraw.Draw(t2), (sx, sy + 105), sello, fs, ORO, "mm", 255 * u2, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.4))
        if u3 > 0:
            t3 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t3), (M + w / 2, suelo + 34), remate, fr, AMBAR, "mm", 255 * u3, sombra=False)
            im.alpha_composite(_brillo(t3, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _trono(d, cx, base, s, color, a):
    if a <= 0:
        return
    c, f = color + (int(a),), (24, 19, 12, int(a * .9))
    d.polygon([(cx - s * .55, base - s * .9), (cx - s * .45, base - s * 2.1), (cx, base - s * 2.45), (cx + s * .45, base - s * 2.1),
               (cx + s * .55, base - s * .9)], fill=f, outline=c)
    d.rectangle((cx - s * .75, base - s * .95, cx + s * .75, base - s * .7), fill=f, outline=c, width=3)
    for sg in (-1, 1):
        d.line([(cx + sg * s * .65, base - s * .7), (cx + sg * s * .7, base)], fill=c, width=5)
    d.line([(cx - s * .9, base), (cx + s * .9, base)], fill=c, width=4)


def trono_vacio(nombres, remate="Nadie puede reclamar el título", titulo="El trono que defendía", w=1500, h=700):
    """Trono vacío al centro. Marca k (k < n): `nombres[k]` entra en el arco y su línea busca el trono; a los 0,8 s se tacha
    en rojo · marca n: crece un muro de espinas delante del trono y sale `remate`."""
    ftit, fn_, fr = fuente("r", 40), fuente("r", 34), fuente("i", 50)
    n = len(nombres)
    rng = np.random.default_rng(9)
    espinas = [(float(rng.uniform(-1, 1)), float(rng.uniform(.3, 1)), float(rng.uniform(-.5, .5))) for _ in range(70)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, base = M + w / 2, M + h - 90
        tr = Image.new("RGBA", im.size, (0, 0, 0, 0))
        _trono(ImageDraw.Draw(tr), cx, base, 120, ORO, a0)
        im.alpha_composite(_brillo(tr, 9, 1.0))
        d = ImageDraw.Draw(im)
        for k, s in enumerate(nombres):
            u = _eo((dt - mk[k]) / .5)
            if u <= 0:
                continue
            ang = math.pi * (.08 + .84 * k / max(1, n - 1))
            nx, ny = cx - math.cos(ang) * w * .38, M + 180 + (1 - math.sin(ang)) * h * .42
            g = _eo((dt - mk[k] - .8) / .4)
            wl0 = d.textlength(s, font=fn_) / 2 + 14
            x0l = nx + (wl0 if nx < cx - 40 else -wl0 if nx > cx + 40 else 0)
            _linea(d, (x0l, ny + (0 if abs(nx - cx) > 40 else 24)), (cx, base - 200), u * (1 - .4 * g), ROJO if g > 0 else ORO_OSC, 200 * u, 2)
            _texto(d, (nx, ny), s, fn_, GRIS if g > .5 else PERGAMINO, "mm", 255 * u)
            if g > 0:
                wl = d.textlength(s, font=fn_) / 2 + 8
                d.line([(nx - wl, ny + 3), (nx - wl + 2 * wl * g, ny + 3)], fill=ROJO + (230,), width=4)
        fin = _eo((dt - mk[n]) / 1.2)
        if fin > 0:
            es = Image.new("RGBA", im.size, (0, 0, 0, 0))
            de = ImageDraw.Draw(es)
            for i, (fx, fh, fa) in enumerate(espinas):
                v = _eo((dt - mk[n] - i * .008) / .6)
                x0 = cx + fx * 260
                alto = fh * 300 * v
                x1, y1 = x0 + fa * 120 * v, base - alto
                de.line([(x0, base), (x1, y1)], fill=(92, 58, 34, int(240 * v)), width=5)
                for j in range(1, 4):
                    px, py = x0 + (x1 - x0) * j / 4, base - alto * j / 4
                    de.line([(px, py), (px + (12 if j % 2 else -12), py - 14)], fill=(150, 60, 40, int(230 * v)), width=3)
            im.alpha_composite(es)
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + 118), remate, fr, AMBAR, "mm", 255 * fin, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def cadena(eslabones, preso="Morgott", amo="La Orden Dorada", remate=None, titulo="La cadena", w=1600, h=620):
    """Cadena de eslabones de `amo` (izq, dorado) a `preso` (der). Marca k enciende el eslabón k (pasa de gris a rojo)
    con su etiqueta debajo · marca n: `preso` se enciende en ámbar y sale `remate` arriba."""
    ftit, fl, fn_, fr = fuente("r", 40), fuente("r", 30), fuente("b", 46), fuente("i", 46)
    n = len(eslabones)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cy = M + h * .46
        xa, xb = M + 150, M + w - 150
        _nodo(d, xa, cy, amo, None, ORO, a0, fn_, fl)
        paso = (xb - xa - 160) / max(1, n)
        ca = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(ca)
        for k in range(n):
            x = xa + 80 + paso * (k + .5)
            u = _eo((dt - mk[k]) / .5)
            col = tuple(int(GRIS[c] * (1 - u) + ROJO[c] * u) for c in range(3))
            bal = 4 * math.sin(dt * 2 + k)
            alto = 34 if k % 2 == 0 else 12
            dc.ellipse((x - paso * .62, cy - alto + bal, x + paso * .62, cy + alto + bal), outline=col + (int(a0),), width=9)
            if u > 0:
                for j, ln in enumerate(_partir(dc, eslabones[k], fl, paso * 1.0)[:3]):
                    _texto(dc, (x, cy + 64 + j * 34 + (0 if k % 2 else 40)), ln, fl, PERGAMINO, "mt", 255 * u)
        im.alpha_composite(_brillo(ca, 5, .9))
        fin = _eo((dt - mk[n]) / .8)
        d = ImageDraw.Draw(im)
        col = tuple(int(PERGAMINO[c] * (1 - fin) + AMBAR[c] * fin) for c in range(3))
        _nodo(d, xb, cy, preso, None, col, a0, fn_, fl)
        if fin > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 50), remate, fr, AMBAR, "mm", 255 * fin, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ============================================================ er_mohg_atrocidades (10-nov-2026)
def cuenta_atras(numeros=("Tres", "Duo", "Unus"), final="Nihil", sub_final="nada, en latín", titulo="El ritual de la sangre",
                 remate="Tu herida, para la madre de la verdad", w=1500, h=700):
    """La cuenta atrás de Mohg en latín. Marca k (< n): entra el número k y un anillo rojo se cierra un poco más alrededor del
    «Tú» del centro. Marca n: NIHIL gigante en rojo que late tres veces y vacía tu barra de vida. Marca n+1: `remate`."""
    ftit, fnum, fnih, fs, ftu = fuente("r", 40), fuente("r", 64), fuente("r", 150), fuente("i", 38), fuente("i", 34)
    n = len(numeros)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + h / 2 + 40
        u_nih = _eo((dt - mk[n]) / .35)
        for i in range(n):
            u = _eo((dt - mk[i]) / .6)
            if u <= 0:
                continue
            r = 250 - 55 * i - 20 * u
            al = int(a0 * (.55 + .45 * u) * (1 - .6 * u_nih))
            d.ellipse((cx - r, cy - r * .62, cx + r, cy + r * .62), outline=ROJO + (al,), width=6)
            ang = math.radians(-150 + 60 * i)
            nx, ny = cx + math.cos(ang) * (r + 120), cy + math.sin(ang) * (r * .62 + 70)
            _texto(d, (nx, ny), numeros[i].upper(), fnum, AMBAR if mk[i + 1] > dt else ORO, "mm", 255 * u * (1 - .7 * u_nih),
                   track=4)
        if u_nih < 1:
            _texto(d, (cx, cy), "Tú", ftu, PERGAMINO, "mm", a0 * (1 - u_nih))
        if u_nih > 0:
            lat = sum(max(0.0, 1 - abs((dt - mk[n] - .25 - .7 * j) / .18)) for j in range(3))
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            _texto(dc, (cx, cy - 10), final.upper(), fnih, ROJO, "mm", 255 * u_nih, track=int(30 - 18 * u_nih), sombra=False)
            im.alpha_composite(_brillo(capa, 14 + 10 * lat, 1.4 + 1.2 * lat))
            d = ImageDraw.Draw(im)
            _texto(d, (cx, cy + 100), sub_final, fs, GRIS, "mm", 255 * u_nih)
            golpes = sum(1 for j in range(3) if dt - mk[n] > .25 + .7 * j)
            vid = 1 - .3 * golpes
            bx, by, bw = cx - 300, M + h - 70, 600
            d.rectangle((bx, by, bx + bw, by + 14), outline=ORO_OSC + (int(200 * u_nih),), width=2)
            d.rectangle((bx + 2, by + 2, bx + 2 + (bw - 4) * vid, by + 12), fill=(150, 30, 30, int(230 * u_nih)))
        u_r = _eo((dt - mk[n + 1]) / .5)
        if u_r > 0:
            _texto(d, (cx, M + h - 120), remate, fs, PERGAMINO, "mm", 255 * u_r)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def reclutamiento(pasos, remate="Y Mohg nunca responde", titulo="El reclutamiento de Varré", w=1600, h=640):
    """Escalera de sangre: pasos = [(nombre, sub)]. Marca k: sube el escalón k (una gota cae y lo tiñe de rojo); una línea de
    sangre une los escalones. Marca n: arriba aparece Mohg (cabeza con cuernos) y `remate`."""
    ftit, fn_, fs = fuente("r", 40), fuente("r", 40), fuente("i", 30)
    n = len(pasos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        sx = (w - 260) / max(1, n)
        prev = None
        for i, (nom, sub) in enumerate(pasos):
            u = _eo((dt - mk[i]) / .5)
            if u <= 0:
                continue
            x0 = M + 60 + sx * i
            y0 = M + h - 110 - (h - 330) * i / max(1, n - 1)
            d.rectangle((x0, y0, x0 + sx - 24, y0 + 16), fill=(30, 12, 10, int(240 * u)), outline=ORO_OSC + (int(255 * u),), width=2)
            tinte = _eo((dt - mk[i] - .35) / .5)
            d.rectangle((x0 + 2, y0 + 2, x0 + 2 + (sx - 28) * tinte, y0 + 14), fill=ROJO + (int(230 * u),))
            if dt - mk[i] < .35:
                gy = y0 - 200 + 200 * max(0.0, (dt - mk[i]) / .35)
                d.ellipse((x0 + sx / 2 - 9, gy - 14, x0 + sx / 2 + 9, gy + 6), fill=ROJO + (230,))
            _texto(d, (x0 + (sx - 24) / 2, y0 - 16), nom, fn_, AMBAR if mk[i + 1] > dt else ORO, "mb", 255 * u)
            if sub:
                _texto(d, (x0 + (sx - 24) / 2, y0 + 30), sub, fs, GRIS, "mt", 255 * u)
            if prev:
                _linea(d, prev, (x0 + 6, y0 + 8), u, ROJO, 255 * u, 3)
            prev = (x0 + sx - 30, y0 + 8)
        u_r = _eo((dt - mk[n]) / .6)
        if u_r > 0:
            tx, ty = M + w - 110, M + 190
            _cuernos(d, tx, ty, 34, ROJO, 220 * u_r, 3)
            _texto(d, (tx, ty + 56), "Mohg", fn_, ROJO, "mt", 255 * u_r)
            if prev:
                _linea(d, prev, (tx - 40, ty + 40), u_r, ROJO, 160 * u_r, 2)
            _texto(d, (M + w / 2 - 80, M + 130), remate, fs, PERGAMINO, "mt", 255 * _eo((dt - mk[n] - .5) / .5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def dinastia(cabeza="Mohg", sub_cabeza="Señor de la Sangre", filas=(), arriba="La Madre Informe", sub_arriba="un dios exterior",
             remate="Todos sangran para ella", titulo="La Dinastía Mohgwyn", w=1600, h=720):
    """Organigrama. Marca 0: Mohg (cabeza con cuernos). Marcas 1..n: cada rama de `filas` [(nombre, sub)] cuelga de él con
    una línea de sangre. Marca n+1: encima aparece `arriba`, una mancha sin forma que late, y la sangre de TODAS las ramas
    sube por las líneas hasta ella. Marca n+2: `remate`."""
    ftit, fn_, fs, fgr = fuente("r", 40), fuente("r", 34), fuente("i", 26), fuente("r", 50)
    n = len(filas)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 4)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + 330
        u0 = _eo((dt - mk[0]) / .5)
        u_m = _eo((dt - mk[n + 1]) / .7)
        sp = (w - 120) / max(1, n)
        by = M + h - 150
        for i, (nom, sub) in enumerate(filas):
            u = _eo((dt - mk[i + 1]) / .5)
            if u <= 0:
                continue
            x = M + 60 + sp * (i + .5)
            _linea(d, (cx, cy + 140), (x, by - 46), u, ROJO, 200 * u, 3)
            if u_m > 0:
                for k in range(3):
                    v = ((dt - mk[n + 1]) * .9 + k / 3 + i * .13) % 1
                    px, py = x + (cx - x) * v, by - 46 + (cy + 140 - by + 46) * v
                    d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=ROJO + (int(230 * u_m),))
            d.ellipse((x - 9, by - 54, x + 9, by - 36), fill=(14, 12, 9, int(255 * u)), outline=ROJO + (int(255 * u),), width=3)
            lns = _partir(d, nom, fn_, sp - 16)
            for k, ln in enumerate(lns):
                _texto(d, (x, by - 20 + k * 38), ln, fn_, AMBAR if mk[i + 2] > dt >= mk[i + 1] else PERGAMINO, "mt", 255 * u)
            if sub:
                _texto(d, (x, by + 26 + 38 * (len(lns) - 1)), sub, fs, GRIS, "mt", 255 * u)
        if u0 > 0:
            _cuernos(d, cx, cy - 10, 40, ROJO if u_m > .5 else ORO, 255 * u0, 4)
            _texto(d, (cx, cy + 46), cabeza, fgr, ORO, "mt", 255 * u0)
            _texto(d, (cx, cy + 102), sub_cabeza, fs, GRIS, "mt", 255 * u0)
        if u_m > 0:
            lat = .5 + .5 * math.sin((dt - mk[n + 1]) * 4.2)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            my = M + 150
            for k in range(9):
                ang = k * 0.7 + dt * (.6 + .1 * k)
                rx, ry = cx + math.cos(ang) * 60, my + math.sin(ang * 1.3) * 18
                rr = 28 + 10 * math.sin(dt * 2 + k)
                dc.ellipse((rx - rr, ry - rr * .7, rx + rr, ry + rr * .7), fill=(120 + int(60 * lat), 18, 22, int(150 * u_m)))
            im.alpha_composite(_brillo(capa, 18, 1.6))
            d = ImageDraw.Draw(im)
            _texto(d, (cx + 150, my - 10), arriba, fn_, ROJO, "lm", 255 * u_m)
            _texto(d, (cx + 150, my + 28), sub_arriba, fs, GRIS, "lm", 255 * u_m)
            _linea(d, (cx, cy - 70), (cx, my + 30), u_m, ROJO, 200 * u_m, 3)
        u_r = _eo((dt - mk[n + 2]) / .5)
        if u_r > 0:
            _texto(d, (cx - 150, M + 150), remate, fs, PERGAMINO, "rm", 255 * u_r)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn



# ───────────── er_godrick_atrocidades (11-nov-2026): votación de voces, injerto y linaje dorado ─────────────
def _onda(d, x0, cy, ancho, alto, t, color, a, activa=True, n=34):
    """Forma de onda de barras (una voz que habla); quieta y baja si no está activa."""
    paso = ancho / n
    for k in range(n):
        if activa:
            h = alto * (.18 + .82 * abs(math.sin(t * 7.3 + k * .61) * math.sin(t * 2.1 + k * .23)))
        else:
            h = alto * .08
        x = x0 + k * paso
        d.rounded_rectangle((x, cy - h / 2, x + paso * .55, cy + h / 2), 3, fill=color + (int(a),))


def votacion(a=("Narrador anterior", "la voz de siempre"), b=("Nuevo profeta", "la voz de hoy"), titulo="Tú decides",
             caja="Escríbelo en los comentarios", remate="El que tenga más comentarios se queda", w=1500, h=680):
    """La votación de voces. Marca 0: carta A con su onda (habla). Marca 1: carta B con su onda; la A se calla.
    Marca 2: caja de comentario donde se escribe «narrador anterior» / «nuevo profeta» con cursor, y una barra de balanza
    que oscila entre las dos SIN cifras (aún no hay votos). Marca 3: `remate` y las dos cartas hablan a la vez."""
    ftit, fn_, fs, fc = fuente("r", 40), fuente("r", 50), fuente("i", 30), fuente("r", 34)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cw, ch = w * .38, 250
        for i, (nom, sub) in enumerate((a, b)):
            u = _eo((dt - mk[i]) / .5)
            if u <= 0:
                continue
            x0 = M + (w * .07 if i == 0 else w * .55)
            y0 = M + 120 + 30 * (1 - u)
            hablando = (mk[i] <= dt < mk[i + 1]) or dt >= mk[3]
            col = AMBAR if hablando else ORO
            d.rounded_rectangle((x0, y0, x0 + cw, y0 + ch), 18, fill=(16, 13, 9, int(235 * u)), outline=col + (int(255 * u),),
                                width=3 if hablando else 2)
            _texto(d, (x0 + cw / 2, y0 + 52), nom, fn_, col, "mm", 255 * u)
            _texto(d, (x0 + cw / 2, y0 + 96), sub, fs, GRIS, "mm", 255 * u)
            _onda(d, x0 + 40, y0 + 175, cw - 80, 90, dt + i * 3, col, 230 * u, hablando)
        u_c = _eo((dt - mk[2]) / .5)
        if u_c > 0:
            bx, by, bw, bh = M + w * .12, M + 430, w * .76, 74
            d.rounded_rectangle((bx, by, bx + bw, by + bh), 12, fill=(24, 20, 14, int(240 * u_c)), outline=GRIS + (int(200 * u_c),),
                                width=2)
            _texto(d, (bx + 16, by - 12), caja, fs, GRIS, "lb", 255 * u_c)
            opciones = [a[0].lower(), b[0].lower()]
            ciclo = (dt - mk[2]) % 5.0
            txt = opciones[int((dt - mk[2]) // 5.0) % 2]
            vis = txt[:int(min(len(txt), max(0, ciclo - .3) * 14))] if ciclo < 4.2 else txt[:int(max(0, (5.0 - ciclo) * 30))]
            _texto(d, (bx + 24, by + bh / 2), vis, fc, PERGAMINO, "lm", 255 * u_c)
            if int(dt * 2.2) % 2 == 0:
                cxp = bx + 28 + (d.textlength(vis, font=fc) if vis else 0)
                d.rectangle((cxp, by + 18, cxp + 3, by + bh - 18), fill=PERGAMINO + (int(230 * u_c),))
            yb = by + bh + 60                                   # balanza sin cifras: oscila entre las dos
            d.rectangle((bx, yb, bx + bw, yb + 12), fill=(30, 26, 20, int(230 * u_c)), outline=ORO_OSC + (int(220 * u_c),), width=2)
            p = .5 + .32 * math.sin((dt - mk[2]) * 1.7) * (0 if dt >= mk[3] else 1)
            d.rectangle((bx + 2, yb + 2, bx + 2 + (bw - 4) * p, yb + 10), fill=AMBAR + (int(200 * u_c),))
            d.ellipse((bx + bw * p - 13, yb - 7, bx + bw * p + 13, yb + 19), fill=ORO + (int(255 * u_c),))
            _texto(d, (bx, yb + 26), a[0], fs, GRIS, "lt", 255 * u_c)
            _texto(d, (bx + bw, yb + 26), b[0], fs, GRIS, "rt", 255 * u_c)
        u_r = _eo((dt - mk[3]) / .5)
        if u_r > 0:
            _texto(d, (M + w / 2, M + h - 34), remate, fs, PERGAMINO, "mm", 255 * u_r)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _puntadas(d, p0, p1, color, a, n=4, s=9):
    """Puntadas en X a lo largo de la unión p0-p1 (costura de un injerto)."""
    for k in range(n):
        f = (k + .5) / n
        x, y = p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f
        d.line((x - s, y - s, x + s, y + s), fill=color + (int(a),), width=3)
        d.line((x - s, y + s, x + s, y - s), fill=color + (int(a),), width=3)


_ANG_INJ = [-150, -30, 165, 15, -110, -70, 140, 40]


def injerto(centro="Godrick", sub_centro="el Injertado", miembros=(), remate=None, titulo="El injerto", w=1600, h=740):
    """Un cuerpo central (torso dorado) al que vuelan miembros desde los bordes, uno por marca: cada miembro = (nombre, sub),
    entra desde lejos, se clava en el torso y se cose con puntadas rojas (gotean); su etiqueta queda en el extremo.
    Marcas 0..n-1 = miembros; marca n = `remate` y el cuerpo entero late en rojo."""
    ftit, fn_, fs, fgr = fuente("r", 40), fuente("r", 34), fuente("i", 26), fuente("r", 50)
    n = len(miembros)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + h / 2 + 60
        u_r = _eo((dt - mk[n]) / .6)
        lat = (.5 + .5 * math.sin((dt - mk[n]) * 5)) * u_r
        col_c = tuple(int(ORO[j] + (ROJO[j] - ORO[j]) * lat) for j in range(3))
        d.ellipse((cx - 95, cy - 115, cx + 95, cy + 115), fill=(26, 21, 14, int(a0)), outline=col_c + (int(a0),), width=4)
        d.ellipse((cx - 40, cy - 195, cx + 40, cy - 118), fill=(26, 21, 14, int(a0)), outline=col_c + (int(a0),), width=4)
        _texto(d, (cx, cy - 12), centro, fgr if len(centro) < 9 else fn_, col_c, "mm", a0)
        _texto(d, (cx, cy + 38), sub_centro, fs, GRIS, "mm", a0)
        for i, (nom, sub) in enumerate(miembros):
            u = _eo((dt - mk[i]) / .55)
            if u <= 0:
                continue
            ang = math.radians(_ANG_INJ[i % 8])
            ux, uy = math.cos(ang), math.sin(ang)
            off = 420 * (1 - u)
            p0 = (cx + ux * (92 + off), cy + uy * (112 + off))
            p1 = (p0[0] + ux * 190, p0[1] + uy * 190)
            col = AMBAR if mk[i + 1] > dt >= mk[i] else PERGAMINO
            d.line((p0, p1), fill=(70, 56, 36, int(255 * u)), width=26)
            d.line((p0, p1), fill=col + (int(200 * u),), width=4)
            d.ellipse((p1[0] - 20, p1[1] - 20, p1[0] + 20, p1[1] + 20), fill=(70, 56, 36, int(255 * u)), outline=col + (int(220 * u),),
                      width=3)
            cos_ = _eo((dt - mk[i] - .5) / .5)
            if cos_ > 0:
                px, py = -uy, ux
                q0 = (p0[0] + px * 26 + ux * 6, p0[1] + py * 26 + uy * 6)
                q1 = (p0[0] - px * 26 + ux * 6, p0[1] - py * 26 + uy * 6)
                _puntadas(d, q0, q1, ROJO, 255 * cos_, n=3)
                if dt - mk[i] < 1.6:
                    for k in range(3):
                        gx = p0[0] + (k - 1) * 10 + ux * 8
                        gy = p0[1] + 10 + (dt - mk[i] - .5) * 60 * (1 + k * .25)
                        d.ellipse((gx - 4, gy - 5, gx + 4, gy + 5), fill=ROJO + (int(200 * cos_),))
            lx, ly = p1[0] + ux * 34, p1[1] + uy * 34
            anc = "lm" if ux > .2 else ("rm" if ux < -.2 else "mm")
            _texto(d, (lx, ly - 16), nom, fn_, col, anc, 255 * u)
            if sub:
                _texto(d, (lx, ly + 22), sub, fs, GRIS, anc, 255 * u)
        if u_r > 0 and remate:
            _texto(d, (M + w / 2, M + h - 34), remate, fs, PERGAMINO, "mm", 255 * u_r)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def linaje(raiz=("Godfrey", "primer Señor del Círculo"), hijos=(("Godrick", "el enclenque de la camada"),
                                                                    ("Godefroy", "encerrado para siempre")),
           medio="la sangre, cada vez más diluida", remate="El linaje dorado", titulo="La sangre de Godfrey", w=1500, h=740,
           injertos=None):
    """Árbol del linaje dorado. Marca 0: la raíz (corona dorada que brilla). Marca 1: el tronco baja y se apaga de oro a gris
    (`medio`, la sangre diluida, en trazos). Marcas 2..n+1: cada hijo cuelga del tronco y le brotan miembros cosidos con
    puntadas rojas (se injerta). Marca n+2: `remate` y la corona pierde el brillo.
    `injertos` = índices de los hijos que se injertan (None = todos; () = ninguno, p. ej. los hijos de Godfrey y Márika)."""
    ftit, fn_, fs, fgr = fuente("r", 40), fuente("r", 42), fuente("i", 28), fuente("r", 56)
    n = len(hijos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 4)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, ry = M + w / 2, M + 175
        u0 = _eo((dt - mk[0]) / .5)
        u_fin = _eo((dt - mk[n + 2]) / .8)
        if u0 > 0:
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            pts = [(cx - 60, ry + 22), (cx - 60, ry - 20), (cx - 30, ry), (cx, ry - 38), (cx + 30, ry), (cx + 60, ry - 20),
                   (cx + 60, ry + 22)]
            dc.polygon(pts, fill=ORO + (int(255 * u0 * (1 - .5 * u_fin)),))
            im.alpha_composite(_brillo(capa, 16.0, 1.6 * (1 - .8 * u_fin)))
            d = ImageDraw.Draw(im)
            _texto(d, (cx + 90, ry - 8), raiz[0], fgr, ORO, "lm", 255 * u0)
            _texto(d, (cx + 92, ry + 38), raiz[1], fs, GRIS, "lm", 255 * u0)
        u1 = _eo((dt - mk[1]) / 1.0)
        yb = M + h - 250
        if u1 > 0:
            pasos = 18
            for k in range(0, int(pasos * u1), 2):
                f = k / pasos
                y0_ = ry + 40 + (yb - 60 - ry - 40) * f
                y1_ = ry + 40 + (yb - 60 - ry - 40) * (f + 1 / pasos)
                col = tuple(int(ORO[j] + (GRIS[j] - ORO[j]) * f) for j in range(3))
                d.line((cx, y0_, cx, y1_), fill=col + (int(255 * (1 - .5 * f)),), width=int(8 - 5 * f))
            _texto(d, (cx - 28, (ry + yb) / 2 - 10), medio, fs, GRIS, "rm", 255 * u1)
        sp = w * .5 / max(1, n - 1) if n > 1 else 0
        for i, (nom, sub) in enumerate(hijos):
            u = _eo((dt - mk[i + 2]) / .5)
            if u <= 0:
                continue
            x = cx - w * .25 + sp * i if n > 1 else cx
            _linea(d, (cx, yb - 60), (x, yb - 60), u, GRIS, 200 * u, 3)
            _linea(d, (x, yb - 60), (x, yb - 14), u, GRIS, 200 * u, 3)
            br = _eo((dt - mk[i + 2] - .4) / .9) if injertos is None or i in injertos else 0.0
            for k in range(5):
                if br * 5 <= k:
                    break
                ang = math.radians(150 + k * 60) if k < 3 else math.radians(-30 + (k - 3) * 240)
                ang = math.radians([160, 200, 20, -20, 90][k])
                q0 = (x + math.cos(ang) * 38, yb + math.sin(ang) * 34)
                q1 = (x + math.cos(ang) * 110, yb + math.sin(ang) * 90)
                if k == 4:
                    continue
                d.line((q0, q1), fill=(110, 80, 50, int(230 * u)), width=14)
                d.ellipse((q1[0] - 11, q1[1] - 11, q1[0] + 11, q1[1] + 11), fill=(110, 80, 50, int(230 * u)))
                _puntadas(d, (q0[0] - 9, q0[1] - 9), (q0[0] + 9, q0[1] + 9), ROJO, 240 * u, n=1, s=9)
            d.ellipse((x - 26, yb - 26, x + 26, yb + 26), fill=(16, 13, 9, int(255 * u)), outline=ORO_OSC + (int(255 * u),), width=4)
            col = AMBAR if mk[i + 3] > dt >= mk[i + 2] else PERGAMINO
            _texto(d, (x, yb + 76), nom, fn_, col, "mt", 255 * u)
            _texto(d, (x, yb + 128), sub, fs, GRIS, "mt", 255 * u)
        u_r = _eo((dt - mk[n + 2]) / .6)
        if u_r > 0:
            _texto(d, (M + w / 2, M + h - 34), remate, fs, PERGAMINO, "mm", 255 * u_r)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn



# ============================================================ er_sinluz_atrocidades (16-nov-2026)
def _sello_txt(im, cx, cy, txt, f, color, a, giro=-12, escala=1.0):
    """Sello de tinta rotado (rectángulo doble + texto) pegado sobre `im`; `escala` > 1 al caer (golpe)."""
    if a <= 0:
        return
    d0 = ImageDraw.Draw(im)
    tw = d0.textlength(txt, font=f)
    W, H = int(tw + 70), int(f.size * 1.6)
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    ds.rectangle((3, 3, W - 4, H - 4), outline=color + (int(a),), width=6)
    ds.rectangle((12, 12, W - 13, H - 13), outline=color + (int(a * .7),), width=2)
    ds.text((W / 2, H / 2), txt, font=f, fill=color + (int(a),), anchor="mm")
    if escala != 1.0:
        s = s.resize((max(1, int(W * escala)), max(1, int(H * escala))))
    s = s.rotate(giro, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def _palomita(d, x, y, s, color, a):
    d.line((x - 22 * s, y, x - 6 * s, y + 18 * s), fill=color + (int(a),), width=7)
    d.line((x - 6 * s, y + 18 * s, x + 26 * s, y - 22 * s), fill=color + (int(a),), width=7)


def expediente(acusado="El Sinluz", sub="sin doncella, sin runas, sin nada", cargos=(), ya=0, sello="CULPABLE",
               titulo="Expediente", w=1400, h=None, ritmo=.035, tmin=.6):
    """Ficha de acusación del juicio al jugador (recurrente: una por puesto). Los `ya` primeros cargos ya están escritos y
    sellados al entrar; marca k (k = 0..) escribe el cargo `ya + k` letra a letra en ámbar y le cae una palomita roja al
    lado; la marca siguiente al último cargo deja caer el sello grande `sello` en diagonal (None = sin sello final).
    `ritmo` = segundos por letra y `tmin` = mínimo por cargo (27-nov-2026: ficha corta → ritmo=.015, tmin=.3, para que el
    cargo termine de escribirse antes de salir)."""
    ftit, fac, fs, fc, fn_, fse = fuente("r", 40), fuente("b", 58), fuente("i", 30), fuente("r", 38), fuente("b", 40), fuente("b", 92)
    n = len(cargos)
    h = h or int(320 + 82 * n + (60 if sello else 0))

    def fn(dt, dur, marcas):
        mk = [-9.0] * ya + list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        _texto(d, (M + 80, M + 150), acusado, fac, ORO, "lm", a0)
        _texto(d, (M + 84, M + 205), sub, fs, GRIS, "lm", a0)
        d.line((M + 80, M + 240, M + w - 80, M + 240), fill=ORO_OSC + (int(a0 * .8),), width=2)
        paso = 82
        for i, c in enumerate(cargos):
            tesc = max(tmin, len(c) * ritmo)
            u = (dt - mk[i]) / tesc
            if u <= 0:
                continue
            y = M + 300 + i * paso
            vis = c[:int(len(c) * min(1, u))]
            act = mk[i + 1] > dt >= mk[i]
            _texto(d, (M + 80, y), f"{i + 1}.", fn_, ROJO, "lm", a0)
            _texto(d, (M + 140, y), vis, fc, AMBAR if act else PERGAMINO, "lm", a0)
            v = _eo((dt - mk[i] - tesc) / .25)
            if v > 0:
                _palomita(d, M + w - 120, y, 1 + 1.2 * (1 - v), ROJO, 255 * v * a0 / 255)
        if sello:
            u = _eo((dt - mk[n]) / .35)
            if u > 0:
                _sello_txt(im, M + w * .68, M + 160, sello, fse, ROJO, 235 * u, giro=-10, escala=1 + .8 * (1 - u))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _fauces(d, cx, cy, r, ab, color, a):
    """Cabeza de serpiente de perfil con la boca hacia la izquierda: cráneo a la derecha con el ojo, mandíbulas que giran
    sobre la bisagra; colmillos en el borde interior. `ab` 0..1 = apertura."""
    if a <= 0:
        return
    bx, by = cx + r * .35, cy
    d.ellipse((bx - r * .05, by - r * .55, bx + r * .95, by + r * .5), fill=(34, 22, 14, int(a)), outline=color + (int(a),), width=5)
    ang = math.radians(6 + 30 * ab)
    L = r * 1.55
    if ab > .08:
        tipu = (bx - L * math.cos(ang), by - L * math.sin(ang))
        tipd = (bx - L * math.cos(ang), by + L * math.sin(ang))
        d.polygon([(bx, by), tipu, tipd], fill=(80, 10, 8, int(a * .85)))
    for s in (-1, 1):
        tip = (bx - L * math.cos(ang), by + s * L * math.sin(ang))
        ex = (-math.sin(ang) * s * 0, 0)
        g = r * .42
        out_h = (bx + r * .1, by + s * g)
        out_t = (tip[0] - 4, tip[1] + s * g * .25)
        d.polygon([(bx, by), tip, out_t, out_h], fill=(34, 22, 14, int(a)), outline=color + (int(a),), width=5)
        for k in range(1, 7):
            f = k / 7
            px = bx + (tip[0] - bx) * f
            py = by + (tip[1] - by) * f
            largo = (38 if k == 6 else 16) * (.35 + .65 * ab)
            d.polygon([(px - 7, py), (px + 7, py), (px - 3, py - s * largo)], fill=PERGAMINO + (int(a),))
    d.ellipse((bx + r * .38, by - r * .4, bx + r * .62, by - r * .2), fill=AMBAR + (int(a),))
    d.line((bx + r * .5, by - r * .39, bx + r * .5, by - r * .21), fill=(10, 8, 6, int(a)), width=4)


def _figura(d, x, cy, esc, col, a, ancho=4):
    """Campeón encapuchado (silueta rellena con filete) con su espada al costado."""
    if a <= 2:
        return
    s = esc
    d.polygon([(x - 34 * s, cy + 95 * s), (x - 20 * s, cy - 30 * s), (x, cy - 48 * s), (x + 20 * s, cy - 30 * s),
               (x + 34 * s, cy + 95 * s)], fill=(30, 25, 18, int(a)), outline=col + (int(a),))
    d.pieslice((x - 26 * s, cy - 100 * s, x + 26 * s, cy - 30 * s), 180, 360, fill=(30, 25, 18, int(a)), outline=col + (int(a),),
               width=max(1, ancho - 1))
    d.rectangle((x - 22 * s, cy - 66 * s, x + 22 * s, cy - 36 * s), fill=(30, 25, 18, int(a)))
    d.line((x - 22 * s, cy - 66 * s, x - 22 * s, cy - 36 * s), fill=col + (int(a),), width=max(1, ancho - 1))
    d.line((x + 22 * s, cy - 66 * s, x + 22 * s, cy - 36 * s), fill=col + (int(a),), width=max(1, ancho - 1))
    d.ellipse((x - 12 * s, cy - 60 * s, x + 12 * s, cy - 40 * s), fill=(6, 5, 4, int(a)))
    d.line((x + 40 * s, cy - 10 * s, x + 40 * s, cy + 100 * s), fill=col + (int(a),), width=ancho)
    d.line((x + 30 * s, cy + 2 * s, x + 50 * s, cy + 2 * s), fill=col + (int(a),), width=ancho)


def audiencia(campeones=("Campeón", "Campeón", "Campeón"), tu="Tú", sub_tu="el siguiente", remate="Eras el siguiente menú",
              titulo="La audiencia con el señor", w=1600, h=640):
    """Fila de campeones encapuchados que avanza hacia las fauces de la serpiente (der). Marca k (0..n-1): el campeón k
    entra en las fauces (se encoge y se apaga) y las mandíbulas se cierran de golpe. Marca n: los demás rótulos se van,
    aparece «Tú» al principio de la fila en ámbar, flechas rojas lo llevan a las fauces abiertas y sale `remate` en rojo."""
    ftit, fn_, fs, fr = fuente("r", 40), fuente("r", 34), fuente("i", 28), fuente("i", 50)
    n = len(campeones)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cy = M + h * .5
        fx = M + w - 300
        ab = .3 + .1 * math.sin(dt * 2)
        for k in range(n):
            e = dt - mk[k]
            if 0 <= e < .9:
                ab = max(0.0, .3 + .7 * e / .45 if e < .45 else 1.0 - (e - .45) / .45)
        u_fin = _eo((dt - mk[n]) / .6)
        ab = ab * (1 - u_fin) + (1.0 + .05 * math.sin(dt * 4)) * u_fin
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        _fauces(ImageDraw.Draw(capa), fx, cy, 140, ab, ORO_OSC if u_fin < .5 else ROJO, a0)
        im.alpha_composite(_brillo(capa, 8, 1.0))
        d = ImageDraw.Draw(im)
        x0, paso = M + 150, (fx - 260 - (M + 150)) / max(1, n)
        for k, nom in enumerate(campeones):
            e = _eo((dt - mk[k]) / .45)
            xi = x0 + paso * (k + .5)
            x = xi + (fx - 90 - xi) * e
            _figura(d, x, cy, 1 - .85 * e, PERGAMINO, a0 * (1 - e))
            _texto(d, (xi, cy + 130), nom, fn_, GRIS if e > .5 else PERGAMINO, "mt", a0 * (1 - .6 * e) * (1 - u_fin))
        if u_fin > 0:
            x = x0 + paso * .5
            lat = .5 + .5 * math.sin(dt * 5)
            _figura(d, x, cy, 1.0, AMBAR, 255 * u_fin, 5)
            _texto(d, (x, cy + 126), tu, fuente("b", 46), AMBAR, "mt", 255 * u_fin)
            _texto(d, (x, cy + 180), sub_tu, fs, GRIS, "mt", 255 * u_fin)
            for j in range(6):
                xx = x + 110 + j * ((fx - 200 - x - 110) / 5)
                d.polygon([(xx, cy - 14), (xx + 26, cy), (xx, cy + 14)], fill=ROJO + (int((110 + 130 * lat) * u_fin),))
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 46), remate, fr, ROJO, "mm", 255 * u_fin, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


_UVAS = [(0, -120), (-70, -60), (70, -60), (-120, 10), (0, 0), (120, 10), (-70, 75), (70, 75), (0, 145)]


def uvas(etiquetas=(), remate="Los dueños de los ojos", titulo="La Uva Shabriri", w=1500, h=740):
    """Racimo de uvas amarillentas colgando de un tallo. Marca 0: las uvas giran una a una y son OJOS (iris ámbar, pupila
    negra, venitas rojas) que parpadean y miran. Marcas 1..n: `etiquetas` (texto, i_uva): una línea sale de esa uva hasta su
    rótulo a los lados. Marca n+1: `remate` en rojo y todos los ojos miran al frente."""
    ftit, fl, fr = fuente("r", 40), fuente("r", 32), fuente("i", 46)
    n = len(etiquetas)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + h / 2 + 40
        bal = 6 * math.sin(dt * 1.3)
        d.line((cx, cy - 250, cx + bal, cy - 165), fill=(90, 70, 40, int(a0)), width=10)
        d.polygon([(cx + bal, cy - 210), (cx + 70 + bal, cy - 240), (cx + 40 + bal, cy - 200)], fill=(70, 90, 40, int(a0)))
        R = 52
        fin = _eo((dt - mk[n + 1]) / .5)
        for i, (ox, oy) in enumerate(_UVAS):
            x, y = cx + ox + bal * (1 - (oy + 150) / 300), cy + oy
            u = _eo((dt - mk[0] - i * .18) / .45)
            d.ellipse((x - R, y - R, x + R, y + R), fill=(196, 178, 84, int(a0)), outline=(120, 96, 40, int(a0)), width=3)
            if u > 0:
                for k in range(4):
                    ang = k * 1.7 + i
                    d.line((x + math.cos(ang) * R * .95, y + math.sin(ang) * R * .95, x + math.cos(ang) * R * .58,
                            y + math.sin(ang) * R * .58), fill=ROJO + (int(170 * u),), width=2)
                mira_x = (1 - fin) * 10 * math.sin(dt * .9 + i * 1.3)
                mira_y = (1 - fin) * 6 * math.cos(dt * .7 + i)
                ir = R * .5 * u
                parp = abs(math.sin(dt * .8 + i * 2.1))
                cierre = 1.0 if parp > .06 else .15
                ex, ey = x + mira_x, y + mira_y
                d.ellipse((ex - ir, ey - ir * cierre, ex + ir, ey + ir * cierre), fill=(214, 140, 40, int(255 * u)))
                d.ellipse((ex - ir * .45, ey - ir * .45 * cierre, ex + ir * .45, ey + ir * .45 * cierre), fill=(10, 8, 6, int(255 * u)))
                if cierre > .5:
                    d.ellipse((ex - ir * .5 + 4, ey - ir * .5, ex - ir * .5 + 11, ey - ir * .5 + 7), fill=(255, 250, 230, int(220 * u)))
            else:
                d.ellipse((x - R * .5, y - R * .6, x - R * .2, y - R * .3), fill=(240, 230, 160, int(a0 * .7)))
        izq = der = 0
        for k, (txt, iu) in enumerate(etiquetas):
            ox, oy = _UVAS[iu % len(_UVAS)]
            lado = -1 if ox < 0 or (ox == 0 and k % 2 == 0) else 1
            fila = izq if lado < 0 else der
            if lado < 0:
                izq += 1
            else:
                der += 1
            u = _eo((dt - mk[k + 1]) / .5)
            if u <= 0:
                continue
            x, y = cx + ox, cy + oy
            tx = cx + lado * (w * .5 - 90)
            ty = M + 190 + fila * 150
            act = mk[k + 2] > dt >= mk[k + 1]
            col = AMBAR if act else PERGAMINO
            lineas = _partir(d, txt, fl, 380)[:2]
            ancho_t = max(d.textlength(l, font=fl) for l in lineas)
            fin_l = (tx - lado * (ancho_t + 16), ty)
            _linea(d, (x + lado * R, y), fin_l, u, col, 200 * u, 3)
            for j, ln in enumerate(lineas):
                _texto(d, (tx, ty - 14 + j * 36), ln, fl, col, "rm" if lado > 0 else "lm", 255 * u)
        if fin > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 36), remate, fr, ROJO, "mm", 255 * fin, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _raiz(d, x, y, s, color, a):
    """Raíz mortuoria esquemática: tubérculo con raicillas retorcidas."""
    if a <= 0:
        return
    d.ellipse((x - 16 * s, y - 26 * s, x + 16 * s, y + 18 * s), fill=(28, 22, 16, int(a)), outline=color + (int(a),), width=3)
    for k, (dx, l) in enumerate(((-10, 46), (0, 58), (10, 42), (-4, 50))):
        pts = [(x + dx * s, y + 14 * s)]
        for j in range(1, 5):
            pts.append((x + dx * s + 6 * s * math.sin(j * 1.9 + k), y + 14 * s + l * s * j / 4))
        d.line(pts, fill=color + (int(a),), width=3)


def paciencia(n=9, umbral=4, quien="Gurranq", basta="«Basta»", remate="Y le llevaste cinco más", titulo="Raíz mortuoria",
              icono=None, w=1600, h=500):
    """Fila de `n` raíces que se entregan a `quien`. Marca 0: se encienden en dorado de la 1 a la `umbral` (escalonadas).
    Marca 1: después de la `umbral` cae el sello `basta` en rojo y la fila se estremece. Marca 2: se encienden en rojo de la
    umbral+1 a la n, cada una con su número. Marca 3: `remate`. `icono` = PNG con alfa del objeto real (se dibuja en cada
    casilla con un halo dorado o rojo; apagado = oscuro); sin icono, raíz esquemática."""
    ftit, fq, fnum, fb, fr = fuente("r", 40), fuente("b", 44), fuente("b", 30), fuente("b", 64), fuente("i", 46)
    ico = None
    if icono:
        ico = Image.open(icono).convert("RGBA")
        bb = ico.getbbox()
        ico = ico.crop(bb) if bb else ico
        k = 150 / max(ico.size)
        ico = ico.resize((max(1, int(ico.width * k)), max(1, int(ico.height * k))), Image.LANCZOS)
        ico_osc = Image.fromarray((np.array(ico) * np.array([.35, .35, .35, 1])).astype(np.uint8))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        _texto(d, (M + 70, M + 44), quien, fq, PERGAMINO, "lm", a0)
        cy = M + h * .55
        x0, paso = M + 130, (w - 260) / (n - 1)
        tiemb = 6 * math.sin(dt * 40) * max(0, 1 - (dt - mk[1]) / .5) if dt >= mk[1] else 0
        for i in range(n):
            x = x0 + paso * i + tiemb
            if i < umbral:
                u = _eo((dt - mk[0] - i * .35) / .35)
                col = tuple(int(GRIS[c] * (1 - u) + ORO[c] * u) for c in range(3))
            else:
                u = _eo((dt - mk[2] - (i - umbral) * .4) / .35)
                col = tuple(int(GRIS[c] * (1 - u) + ROJO[c] * u) for c in range(3))
            if ico is not None:
                if u > 0:
                    halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
                    ImageDraw.Draw(halo).ellipse((x - 60, cy - 105, x + 60, cy + 15), fill=col + (int(150 * u * a0 / 255),))
                    im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(22)))
                im.alpha_composite(ico_osc if u < .5 else ico, (int(x - ico.width / 2), int(cy - 45 - ico.height / 2)))
                d = ImageDraw.Draw(im)
            else:
                _raiz(d, x, cy - 40, 1.25, col, a0 * (.45 + .55 * u))
            if u > 0:
                _texto(d, (x, cy + 70), str(i + 1), fnum, col, "mt", 255 * u)
        ub = _eo((dt - mk[1]) / .3)
        if ub > 0:
            xm = x0 + paso * (umbral - .5)
            d.line((xm, cy - 110, xm, cy + 120), fill=ROJO + (int(200 * ub),), width=4)
            _sello_txt(im, xm, cy - 150, basta, fb, ROJO, 240 * ub, giro=-8, escala=1 + .8 * (1 - ub))
        ur = _eo((dt - mk[3]) / .5)
        if ur > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 40), remate, fr, AMBAR, "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ============================================================ er_godfrey_atrocidades (19-nov-2026)
def estandartes(nombres, remate="", titulo="Reinos conquistados", ya=0, w=1600, h=540):
    """Fila de estandartes con el nombre de cada pueblo vencido. Marca i: el estandarte i se apaga a gris y lo cruza un tajo
    rojo. Marca len(nombres): `remate` en ámbar. `ya` = cuántos salen ya tachados desde el principio (reapariciones)."""
    ftit, fn_, fr = fuente("r", 40), fuente("b", 34), fuente("i", 46)
    n = len(nombres)

    def fn(dt, dur, marcas):
        mk = [-9] * ya + list(marcas)[: n + 1 - ya] + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 46), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 84, w * .3, alfa=a0)
        paso = (w - 160) / n
        bw, bh, top = min(170, paso * .62), 250, M + 120
        for i, nom in enumerate(nombres):
            cx = M + 80 + paso * (i + .5)
            ui = _eo((dt - .15 - i * .18) / .35)
            if ui <= 0:
                continue
            ut = _eo((dt - mk[i]) / .45)
            col = tuple(int(ORO_OSC[c] * (1 - ut) + (70, 66, 58)[c] * ut) for c in range(3))
            sway = 3 * math.sin(dt * 2.2 + i) * (1 - ut)
            x0, x1, y1 = cx - bw / 2, cx + bw / 2, top + bh * ui
            d.line((cx, top - 18, cx, top + bh + 10), fill=ORO + (int(a0 * ui),), width=4)
            poly = [(x0 + sway, top), (x1 + sway, top), (x1, y1), (cx, y1 - 46 * ui), (x0, y1)]
            d.polygon(poly, fill=col + (int(230 * ui),), outline=ORO + (int(200 * ui * (1 - .6 * ut)),))
            d.ellipse((cx - 22, top + 70, cx + 22, top + 114), outline=PERGAMINO + (int(160 * ui * (1 - .7 * ut)),), width=3)
            colt = tuple(int(PERGAMINO[c] * (1 - ut) + GRIS[c] * ut) for c in range(3))
            for k, linea in enumerate(_partir(d, nom, fn_, paso - 16)[:2]):
                _texto(d, (cx, top + bh + 46 + k * 38), linea, fn_, colt, "mm", 255 * ui)
            if ut > 0:
                d.line((x0 - 10, top + 20, x0 - 10 + (bw + 20) * ut, top + 20 + (bh - 40) * ut), fill=ROJO + (235,), width=9)
        ur = _eo((dt - mk[n]) / .5)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 34), remate, fr, AMBAR, "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def contencion(barra="Sed de batalla", freno="Serosh", grito="Hoarah Loux", remate="", icono=None, w=1500, h=460):
    """Barra de `barra` que se llena en rojo y se detiene en un broche dorado (`freno`, con el icono real si se da).
    Marca 0: se llena hasta el broche y aguanta. Marca 1: el broche se pone rojo y tiembla. Marca 2: el broche estalla, la
    barra llega al 100 % y aparece `grito` en grande. Marca 3: `remate`."""
    ftit, fb, fg, fr = fuente("r", 40), fuente("b", 34), fuente("b", 92), fuente("i", 44)
    ico = None
    if icono:
        ico = Image.open(icono).convert("RGBA")
        bb = ico.getbbox()
        ico = ico.crop(bb) if bb else ico
        ico.thumbnail((112, 112), Image.LANCZOS)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + 70, M + 52), barra.upper(), ftit, PERGAMINO, "lm", a0, track=5)
        x0, x1, cy, bh = M + 70, M + w - 70, M + h * .46, 56
        xf = x0 + (x1 - x0) * .78
        d.rounded_rectangle((x0, cy - bh / 2, x1, cy + bh / 2), 14, outline=ORO + (int(a0),), width=3,
                            fill=(20, 16, 12, int(a0 * .9)))
        u0 = _eo((dt - mk[0]) / 1.6)
        u2 = _eo((dt - mk[2]) / .5)
        xe = x0 + 6 + (xf - 30 - x0) * u0 + (x1 - 36 - xf) * u2
        if xe > x0 + 8:
            pul = .5 + .5 * math.sin(dt * 9)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(capa).rounded_rectangle((x0 + 6, cy - bh / 2 + 6, xe, cy + bh / 2 - 6), 10,
                                                   fill=(int(150 + 60 * pul), 30, 26, 255))
            im.alpha_composite(_brillo(capa, 8, 1.0 + u2))
            d = ImageDraw.Draw(im)
        u1 = _eo((dt - mk[1]) / .3)
        tiemb = 7 * math.sin(dt * 45) * u1 * (1 - u2)
        r = 62
        if u2 < 1:
            col = tuple(int(ORO[c] * (1 - u1) + ROJO[c] * u1) for c in range(3))
            a_b = 255 * (1 - u2) * _eo((dt - .2) / .4)
            fx = xf + tiemb
            halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(halo).ellipse((fx - r - 18, cy - r - 18, fx + r + 18, cy + r + 18), fill=col + (int(110 * a_b / 255),))
            im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(16)))
            d = ImageDraw.Draw(im)
            d.ellipse((fx - r, cy - r, fx + r, cy + r), fill=(16, 12, 9, int(a_b)), outline=col + (int(a_b),), width=5)
            if ico is not None and a_b > 0:
                ic = ico.copy()
                ic.putalpha(Image.fromarray((np.array(ic.split()[3]) * (a_b / 255)).astype(np.uint8)))
                im.alpha_composite(ic, (int(fx - ic.width / 2), int(cy - ic.height / 2)))
                d = ImageDraw.Draw(im)
            if u1 > 0:
                for k in range(3):
                    ang = -1.1 + k * 1.05
                    d.line((fx, cy, fx + r * math.cos(ang) * u1, cy + r * math.sin(ang) * u1), fill=ROJO + (int(a_b),), width=3)
            _texto(d, (fx, cy + r + 32), freno, fb, col, "mm", a_b)
        if u2 > 0:
            for k in range(10):
                ang = k * .63
                dist = 40 + 260 * u2
                px, py = xf + dist * math.cos(ang), cy + dist * math.sin(ang) * .7 + 90 * u2 * u2
                d.polygon([(px, py - 12), (px + 12, py), (px, py + 12), (px - 12, py)], fill=ORO + (int(230 * (1 - u2 * .8)),))
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h * .80), grito.upper(), fg, ROJO, "mm", 255 * u2, track=8,
                   sombra=False)
            im.alpha_composite(_brillo(t2, 14, 2.0))
            d = ImageDraw.Draw(im)
        ur = _eo((dt - mk[3]) / .5)
        if ur > 0 and remate:
            _texto(d, (M + w / 2, M + h - 24), remate, fr, AMBAR, "mm", 255 * ur)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def gracia_perdida(enemigos, remate="Cuando cayó su último enemigo", titulo="La gracia en sus ojos", w=1600, h=560):
    """Dos ojos con el iris dorado de la gracia y una lista de enemigos a la izquierda. Marca i (< n): se tacha el enemigo i.
    Marca n: el iris se apaga de oro a gris ceniza. Marca n+1: `remate`."""
    ftit, fn_, fr = fuente("r", 40), fuente("b", 38), fuente("i", 46)
    n = len(enemigos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 46), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 84, w * .3, alfa=a0)
        lx, ly = M + 90, M + 150
        paso = min(70, (h - 230) / max(1, n))
        for i, e in enumerate(enemigos):
            ui = _eo((dt - .2 - i * .15) / .35)
            ut = _eo((dt - mk[i]) / .35)
            col = tuple(int(PERGAMINO[c] * (1 - ut) + GRIS[c] * ut) for c in range(3))
            y = ly + i * paso
            _texto(d, (lx, y), e, fn_, col, "lm", 255 * ui)
            if ut > 0:
                ancho = _ancho(d, e, fn_, 0)
                d.line((lx - 6, y + 2, lx - 6 + (ancho + 12) * ut, y + 2), fill=ROJO + (235,), width=5)
        ua = _eo((dt - mk[n]) / 1.4)
        cy = M + h * .52
        for cx in (M + w * .60, M + w * .82):
            rx, ry = 150, 78
            ojo = Image.new("RGBA", im.size, (0, 0, 0, 0))
            o = ImageDraw.Draw(ojo)
            o.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(226, 216, 190, int(a0 * .9)))
            iris = tuple(int(ORO[c] * (1 - ua) + (84, 80, 74)[c] * ua) for c in range(3))
            o.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=iris + (int(a0),))
            o.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=(10, 8, 6, int(a0)))
            msk = Image.new("L", im.size, 0)
            ImageDraw.Draw(msk).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
            ojo.putalpha(Image.fromarray(np.minimum(np.array(ojo.split()[3]), np.array(msk))))
            if ua < 1:
                hal = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(hal).ellipse((cx - 90, cy - 90, cx + 90, cy + 90), fill=ORO + (int(120 * (1 - ua) * a0 / 255),))
                im.alpha_composite(hal.filter(ImageFilter.GaussianBlur(26)))
            im.alpha_composite(ojo)
            d = ImageDraw.Draw(im)
            d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=ORO + (int(a0),), width=4)
        ur = _eo((dt - mk[n + 1]) / .5)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w * .71, M + h - 40), remate, fr, AMBAR, "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ============================================================ er_rykard_atrocidades (22-nov-2026)
def _ajustar(d, s, estilo, tam, ancho, max_lineas=2, minimo=20):
    """Fuente y líneas para que `s` quepa en `ancho` px en ≤ `max_lineas` líneas: baja el cuerpo de 2 en 2 hasta que
    quepa (tampoco deja que una palabra sola se salga)."""
    t = tam
    while True:
        f = fuente(estilo, t)
        ls = _partir(d, s, f, ancho) or [""]
        if (len(ls) <= max_lineas and max(d.textlength(x, font=f) for x in ls) <= ancho) or t <= minimo:
            return f, ls
        t -= 2


def _f_sello(d, txt, ancho, tam=92):
    """Fuente negrita para un sello de `_sello_txt` que no pase de `ancho` px (texto + marco)."""
    t = tam
    while t > 24 and d.textlength(txt, font=fuente("b", t)) + 70 > ancho:
        t -= 4
    return fuente("b", t)


def _icono(ruta, lado):
    """PNG con alfa recortado a su contenido y escalado a que su lado mayor mida `lado`."""
    if not ruta:
        return None
    ic = Image.open(ruta).convert("RGBA")
    bb = ic.getbbox()
    ic = ic.crop(bb) if bb else ic
    k = lado / max(ic.size)
    return ic.resize((max(1, int(ic.width * k)), max(1, int(ic.height * k))), Image.LANCZOS)


def _con_alfa(ic, a):
    if a >= 255:
        return ic
    c = ic.copy()
    c.putalpha(Image.fromarray((np.array(ic.split()[3]) * (max(0, a) / 255)).astype(np.uint8)))
    return c


def _mezcla(c0, c1, u):
    return tuple(int(c0[i] * (1 - u) + c1[i] * u) for i in range(3))


def _pua(d, cx, cy, r, color, a):
    """Instrumento esquemático (sin icono): estrella de púas con un aro."""
    if a <= 0:
        return
    pts = []
    for k in range(16):
        rr = r if k % 2 == 0 else r * .45
        ang = math.pi * k / 8
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(34, 26, 18, int(a)), outline=color + (int(a),))
    d.ellipse((cx - r * .3, cy - r * .3, cx + r * .3, cy + r * .3), outline=color + (int(a),), width=3)


def inquisicion(instrumentos, remate="En secreto · contra nobles", titulo="Archivo de la inquisición", w=1600, h=None):
    """Archivo de la inquisición: una ficha por instrumento de tortura. Cada elemento = «texto», (texto, icono) o
    (texto, icono, sub); icono = ruta de PNG con alfa (None = púas esquemáticas). Marca k (< n): entra la ficha k (sube y
    se enciende; su icono late en ámbar mientras es la activa). Marca n: los iconos se tiñen de rojo y cae el sello `remate`
    en su franja de abajo. Espera n + 1 marcas."""
    items = []
    for it in instrumentos:
        it = (it,) if isinstance(it, str) else tuple(it)
        items.append((it[0], it[1] if len(it) > 1 else None, it[2] if len(it) > 2 else None))
    n = max(1, len(items))
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    pad, gap = 70, 34
    cw = (w - 2 * pad - gap * (n - 1)) / n
    lado = int(min(210, cw - 40))
    icos = [_icono(ic, lado - 30) for _, ic, _ in items]
    noms = [_ajustar(tmp, t, "b", 38, cw - 28, 2) for t, _, _ in items]
    subs = [_ajustar(tmp, s, "i", 28, cw - 28, 2) if s else None for _, _, s in items]
    alto_txt = max(len(ls) * int(f.size * 1.12) + (len(ss[1]) * int(ss[0].size * 1.15) + 10 if ss else 0)
                   for (f, ls), ss in zip(noms, subs))
    ch = 24 + lado + 22 + alto_txt + 22
    ftit, fnum = fuente("r", 40), fuente("b", 30)
    fse = _f_sello(tmp, remate.upper(), w * .62, 70) if remate else None
    banda = 190 if remate else 30
    top = 120
    h = h or int(top + ch + banda)
    ys = top + ch + banda / 2

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        us = _eo((dt - mk[n]) / .35)
        lat = .5 + .5 * math.sin(dt * 4)
        for i, (texto, _, _) in enumerate(items):
            u = _eo((dt - mk[i]) / .45)
            if u <= 0:
                continue
            act = mk[i + 1] > dt >= mk[i] and i < n
            x0 = M + pad + i * (cw + gap)
            y0 = M + top + 40 * (1 - u)
            cx = x0 + cw / 2
            col = ROJO if us > .5 else AMBAR if act else ORO_OSC
            d.rectangle((x0, y0, x0 + cw, y0 + ch), fill=(18, 15, 11, int(235 * u)), outline=col + (int(255 * u),), width=2)
            bx0, by0 = cx - lado / 2, y0 + 24
            d.rectangle((bx0, by0, bx0 + lado, by0 + lado), fill=(28, 24, 18, int(255 * u)), outline=ORO_OSC + (int(200 * u),))
            if act or us > 0:
                k = (.55 + .45 * lat) * (us if not act else max(us, 1.0))
                hc = ROJO if us > .5 else AMBAR
                halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(halo).ellipse((cx - lado * .38, by0 + lado * .12, cx + lado * .38, by0 + lado * .88),
                                             fill=hc + (int(130 * k * u),))
                im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(20)))
                d = ImageDraw.Draw(im)
            ic = icos[i]
            if ic is not None:
                im.alpha_composite(_con_alfa(ic, 255 * u), (int(cx - ic.width / 2), int(by0 + (lado - ic.height) / 2)))
                d = ImageDraw.Draw(im)
            else:
                _pua(d, cx, by0 + lado / 2, lado * .32, col, 255 * u)
            _texto(d, (bx0 + 10, by0 + 8), str(i + 1), fnum, ROJO, "lt", 255 * u)
            f, ls = noms[i]
            y = by0 + lado + 22
            for ln in ls:
                _texto(d, (cx, y), ln, f, AMBAR if act else PERGAMINO, "mt", 255 * u)
                y += int(f.size * 1.12)
            if subs[i]:
                fs_, ss = subs[i]
                y += 10
                for ln in ss:
                    _texto(d, (cx, y), ln, fs_, GRIS, "mt", 255 * u)
                    y += int(fs_.size * 1.15)
        if remate and us > 0:
            _sello_txt(im, M + w / 2, M + ys, remate.upper(), fse, ROJO, 240 * us, giro=-4, escala=1 + .7 * (1 - us))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _punteada(d, p0, p1, u, fase, color, a, guion=18, hueco=12, ancho=4):
    """Línea punteada de p0 a p1 dibujada hasta la fracción `u`; `fase` (px) hace correr los guiones hacia p1."""
    if u <= 0 or a <= 0:
        return
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if L < 1:
        return
    ux, uy = (p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L
    fin, per = L * min(1, u), guion + hueco
    s = (fase % per) - per
    while s < fin:
        s0, s1 = max(0, s), min(fin, s + guion)
        if s1 > s0:
            d.line([(p0[0] + ux * s0, p0[1] + uy * s0), (p0[0] + ux * s1, p0[1] + uy * s1)], fill=color + (int(a),), width=ancho)
        s += per


def _jaula(d, cx, cy, s, color, a):
    """Celda esquemática: arco con barrotes."""
    if a <= 0:
        return
    w_, h_ = 26 * s, 34 * s
    d.rectangle((cx - w_, cy - h_ * .4, cx + w_, cy + h_), fill=(20, 14, 10, int(a)), outline=color + (int(a),), width=3)
    d.pieslice((cx - w_, cy - h_ * 1.2, cx + w_, cy + h_ * .4), 180, 360, fill=(20, 14, 10, int(a)), outline=color + (int(a),),
               width=3)
    for k in (-2, -1, 0, 1, 2):
        x = cx + k * w_ / 2.6
        d.line((x, cy - h_ * .55 + abs(k) * 4 * s, x, cy + h_), fill=color + (int(a),), width=3)


def red_secuestro(origenes, destino="Cámara de la inquisición", remate="", titulo="Red de secuestro", sub_destino=None,
                  w=1600, h=760):
    """Red de vírgenes raptoras: los `origenes` (lugares) rodean una placa central `destino` (celda + nombre). Todos salen
    apagados en gris. Marca k (< n): se enciende el origen k (onda ámbar) y sale de él una línea punteada roja que corre
    hasta la placa, por la que viajan «pasajeros»; la placa enrojece con cada línea. Marca n: `remate` abajo y la placa
    late. Espera n + 1 marcas (n si no hay remate)."""
    n = max(1, len(origenes))
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    ftit = fuente("r", 40)
    labs = [_ajustar(tmp, o, "b", 34, 400, 2) for o in origenes]
    fd_, lds = _ajustar(tmp, destino, "b", 38, w * .26, 2)
    fsd_, lsd = _ajustar(tmp, sub_destino, "i", 28, w * .26, 1) if sub_destino else (None, [])
    tw = max([tmp.textlength(x, font=fd_) for x in lds] + [tmp.textlength(x, font=fsd_) for x in lsd])
    th = len(lds) * int(fd_.size * 1.1) + (len(lsd) * int(fsd_.size * 1.2) + 6 if lsd else 0)
    pw, ph = 30 + 70 + 22 + tw + 34, max(130, th + 44)
    fr_, lr = _ajustar(tmp, remate, "i", 46, w - 160, 1) if remate else (None, [])
    off = 0 if n % 2 else 180 / n
    angs = [math.radians(180 + 360 * i / n + off) for i in range(n)]
    ss = [math.sin(a) for a in angs]
    alto_lab = [len(ls) * int(f.size * 1.1) for f, ls in labs]
    lab_top = max([a for a, s in zip(alto_lab, ss) if s <= .35] or [0])
    lab_bot = max([a for a, s in zip(alto_lab, ss) if s > .35] or [0])
    ytop, ybot = 110 + lab_top + 40, h - (104 if remate else 30) - lab_bot - 40
    smin, smax = min(ss), max(ss)
    if smax - smin < .3:
        ry, cyr = 0, (ytop + ybot) / 2
    else:
        ry = (ybot - ytop) / (smax - smin)
        cyr = ytop - smin * ry
    rx = w / 2 - 230

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        cx, cy = M + w / 2, M + cyr
        conectadas = sum(_eo((dt - mk[i] - .7) / .5) for i in range(n))
        ur = _eo((dt - mk[n]) / .5) if remate else 0
        roj = min(1.0, conectadas / max(1, n))
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(capa)
        for i in range(n):
            u = _eo((dt - mk[i]) / .35)
            if u <= 0:
                continue
            px, py = cx + rx * math.cos(angs[i]), cy + ry * math.sin(angs[i])
            vx, vy = cx - px, cy - py
            L = math.hypot(vx, vy) or 1
            hw, hh = pw / 2 + 10, ph / 2 + 10
            sx = hw / abs(vx) if abs(vx) > 1e-6 else 9e9
            sy = hh / abs(vy) if abs(vy) > 1e-6 else 9e9
            s_ = 1 - min(sx, sy)
            p0 = (px + vx / L * 20, py + vy / L * 20)
            p1 = (px + vx * s_, py + vy * s_)
            ul = _eo((dt - mk[i] - .15) / .7)
            _punteada(dc, p0, p1, ul, dt * 60, ROJO, 230 * a0 / 255, ancho=5)
            if ul >= 1:
                for j in range(2):
                    f_ = ((dt - mk[i]) * .45 + j * .5) % 1
                    qx, qy = p0[0] + (p1[0] - p0[0]) * f_, p0[1] + (p1[1] - p0[1]) * f_
                    dc.ellipse((qx - 8, qy - 8, qx + 8, qy + 8), fill=(235, 90, 70, int(230 * a0 / 255)))
        im.alpha_composite(_brillo(capa, 6, .9))
        d = ImageDraw.Draw(im)
        for i in range(n):
            px, py = cx + rx * math.cos(angs[i]), cy + ry * math.sin(angs[i])
            u = _eo((dt - mk[i]) / .35)
            act = mk[i + 1] > dt >= mk[i] and i < n
            col = _mezcla(GRIS, AMBAR if act else ORO, u)
            e = dt - mk[i]
            if 0 <= e < 1.2:
                r = 16 + 14 * e
                d.ellipse((px - r, py - r, px + r, py + r), outline=AMBAR + (int(230 * (1 - e / 1.2) * a0 / 255),), width=3)
            d.ellipse((px - 14, py - 14, px + 14, py + 14), fill=(14, 12, 9, int(a0)), outline=col + (int(a0 * (.55 + .45 * u)),),
                      width=4)
            d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=col + (int(a0 * (.4 + .6 * u)),))
            f, ls = labs[i]
            lw = max(d.textlength(x, font=f) for x in ls)
            lx = min(max(px, M + 30 + lw / 2), M + w - 30 - lw / 2)
            lh = int(f.size * 1.1)
            abajo = math.sin(angs[i]) > .35
            y = py + 36 if abajo else py - 36 - lh * len(ls)
            for ln in ls:
                _texto(d, (lx, y), ln, f, col, "mt", a0 * (.6 + .4 * u))
                y += lh
        lat = .5 + .5 * math.sin(dt * 5)
        cpl = _mezcla(ORO_OSC, ROJO, roj)
        halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        k = roj * (.6 + .4 * lat * (1 if ur > 0 else .5))
        ImageDraw.Draw(halo).rounded_rectangle((cx - pw / 2 - 30, cy - ph / 2 - 30, cx + pw / 2 + 30, cy + ph / 2 + 30), 30,
                                               fill=ROJO + (int(170 * k * a0 / 255),))
        im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(22)))
        d = ImageDraw.Draw(im)
        x0, y0 = cx - pw / 2, cy - ph / 2
        d.rectangle((x0, y0, x0 + pw, y0 + ph), fill=(16, 12, 9, int(a0)), outline=cpl + (int(a0),), width=4)
        d.rectangle((x0 + 7, y0 + 7, x0 + pw - 7, y0 + ph - 7), outline=cpl + (int(a0 * .45),), width=1)
        _jaula(d, x0 + 30 + 35, cy + 4, 1.15, cpl, a0)
        y = cy - th / 2
        tx = x0 + 30 + 70 + 22
        for ln in lds:
            _texto(d, (tx, y), ln, fd_, _mezcla(PERGAMINO, (240, 120, 100), roj), "lt", a0)
            y += int(fd_.size * 1.1)
        if lsd:
            y += 6
            for ln in lsd:
                _texto(d, (tx, y), ln, fsd_, GRIS, "lt", a0)
                y += int(fsd_.size * 1.2)
        if ur > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 44), lr[0], fr_, AMBAR, "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _blason(d, cx, cy, r, color, a):
    """Emblema heráldico genérico (sin pretender ser el del juego): aro doble, rombo y estrella de ocho puntas."""
    if a <= 0:
        return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(40, 14, 12, int(a)), outline=color + (int(a),), width=6)
    d.ellipse((cx - r * .84, cy - r * .84, cx + r * .84, cy + r * .84), outline=color + (int(a * .7),), width=2)
    pts = []
    for k in range(16):
        rr = r * (.72 if k % 2 == 0 else .3)
        ang = math.pi * k / 8 - math.pi / 2
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color + (int(a),))
    d.polygon([(cx, cy - r * .26), (cx + r * .2, cy), (cx, cy + r * .26), (cx - r * .2, cy)], fill=(40, 14, 12, int(a)))


def estandarte_caido(emblema="Caballeros de Gelmir", quien="", remate="Un emblema que ya nadie usa", icono=None, titulo="",
                     w=1500, h=640):
    """Estandarte carmesí con un emblema dorado (icono = PNG con alfa del emblema real; None = blasón genérico) y a la
    derecha el nombre `emblema` y `quien` (a quién representa). Marca 0: el emblema se agrieta (grietas que crecen y el oro
    se apaga a gris). Marca 1: tajo rojo en X, el estandarte se ladea y cae un poco; el nombre se tacha. Marca 2: `remate`.
    Espera 3 marcas."""
    import random
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    ftit = fuente("r", 40)
    col_x0 = w * .50
    col_w = w - col_x0 - 70
    fe_, les = _ajustar(tmp, emblema, "b", 60, col_w, 2)
    fq_, lqs = _ajustar(tmp, quien, "i", 36, col_w, 3) if quien else (None, [])
    fr_, lrs = _ajustar(tmp, remate, "i", 46, col_w, 2) if remate else (None, [])
    top = 120 if titulo else 70
    bw, bh = 300, h - top - 70
    px = w * .25
    ecy = top + 30 + bh * .40
    er = 92
    ico = _icono(icono, er * 1.5)
    rng = random.Random(7)
    grietas = []
    for k in range(8):
        ang = k * math.pi / 4 + rng.uniform(-.3, .3)
        pts, x, y = [(0.0, 0.0)], 0.0, 0.0
        for j in range(7):
            ang += rng.uniform(-.5, .5)
            paso = rng.uniform(16, 30)
            x, y = x + paso * math.cos(ang), y + paso * math.sin(ang)
            pts.append((x, y))
        grietas.append(pts)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        if titulo:
            _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
            _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        ug = _eo((dt - mk[0]) / 1.4)
        ux = _eo((dt - mk[1]) / .5)
        uc = _eo((dt - mk[1] - .2) / .9)
        ur = _eo((dt - mk[2]) / .5)
        ban = Image.new("RGBA", im.size, (0, 0, 0, 0))
        db = ImageDraw.Draw(ban)
        cx, y0 = M + px, M + top + 30
        x0, x1, y1 = cx - bw / 2, cx + bw / 2, y0 + bh - 40
        ue = _eo(dt / .7)
        db.line((x0 - 26, y0 - 6, x1 + 26, y0 - 6), fill=ORO + (int(a0),), width=8)
        for xx in (x0 - 26, x1 + 26):
            db.ellipse((xx - 9, y0 - 15, xx + 9, y0 + 3), fill=ORO + (int(a0),))
        yb = y0 + (y1 - y0) * ue
        ola = 7 * math.sin(dt * 2.1) * (1 - .6 * uc)
        poly = [(x0, y0), (x1, y0), (x1 + ola, yb), (cx + ola, yb - 70 * ue), (x0 + ola, yb)]
        tela = _mezcla((112, 26, 22), (64, 30, 26), uc)
        db.polygon(poly, fill=tela + (int(a0),), outline=ORO + (int(a0),))
        db.line([(x0 + 14, y0 + 8), (x0 + 14 + ola, yb - 8)], fill=ORO_OSC + (int(a0),), width=3)
        db.line([(x1 - 14, y0 + 8), (x1 - 14 + ola, yb - 8)], fill=ORO_OSC + (int(a0),), width=3)
        ecx, ecy_ = cx + ola * .4, M + ecy
        if ue > .6:
            ae = 255 * _eo((ue - .6) / .4)
            col = _mezcla(ORO, (110, 104, 92), ug)
            if ug < 1:
                halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(halo).ellipse((ecx - er - 30, ecy_ - er - 30, ecx + er + 30, ecy_ + er + 30),
                                             fill=ORO + (int(110 * (1 - ug) * ae / 255),))
                ban.alpha_composite(halo.filter(ImageFilter.GaussianBlur(20)))
                db = ImageDraw.Draw(ban)
            if ico is not None:
                db.ellipse((ecx - er, ecy_ - er, ecx + er, ecy_ + er), fill=(40, 14, 12, int(ae)), outline=col + (int(ae),), width=6)
                ic = ico
                if ug > 0:
                    g = np.array(ic).astype(np.float32)
                    gris = g[..., :3].mean(axis=2, keepdims=True) * .6
                    g[..., :3] = g[..., :3] * (1 - ug) + gris * ug
                    ic = Image.fromarray(g.astype(np.uint8))
                ban.alpha_composite(_con_alfa(ic, ae), (int(ecx - ic.width / 2), int(ecy_ - ic.height / 2)))
                db = ImageDraw.Draw(ban)
            else:
                _blason(db, ecx, ecy_, er, col, ae)
            if ug > 0:
                for pts in grietas:
                    m = max(2, int(len(pts) * ug + .999))
                    pp = [(ecx + x * (er / 100) * 1.25, ecy_ + y * (er / 100) * 1.25) for x, y in pts[:m]]
                    db.line(pp, fill=(10, 7, 5, int(ae)), width=4)
                    db.line([(x + 2, y + 1) for x, y in pp], fill=PERGAMINO + (int(70 * ae / 255),), width=1)
        if ux > 0:
            db.line((x0 - 16, y0 + 10, x0 - 16 + (bw + 32) * min(1, ux * 2), y0 + 10 + (bh - 60) * min(1, ux * 2)),
                    fill=ROJO + (240,), width=13)
            if ux > .5:
                v = (ux - .5) * 2
                db.line((x1 + 16, y0 + 10, x1 + 16 - (bw + 32) * v, y0 + 10 + (bh - 60) * v), fill=ROJO + (240,), width=13)
        if uc > 0:
            ban = ban.rotate(-9 * uc, resample=Image.BICUBIC, center=(x0 - 26, y0 - 6), translate=(0, 26 * uc))
        im.alpha_composite(ban)
        d = ImageDraw.Draw(im)
        d.line((cx - bw / 2 - 26, M + top + 18, cx - bw / 2 - 26, M + h - 40), fill=ORO_OSC + (int(a0),), width=6)
        if uc > 0:
            for k in range(14):
                t_ = (dt * .35 + k * .137) % 1
                ax = M + px - bw / 2 + (k * 53) % (bw + 60) + 10 * math.sin(dt + k)
                ay = M + top + t_ * (h - top - 60)
                d.ellipse((ax - 3, ay - 3, ax + 3, ay + 3), fill=(150, 142, 126, int(160 * uc * math.sin(t_ * math.pi))))
        cxl = M + col_x0
        alto = len(les) * int(fe_.size * 1.1) + (16 + len(lqs) * int(fq_.size * 1.18) if lqs else 0) + \
            (40 + len(lrs) * int(fr_.size * 1.18) if lrs else 0)
        y = M + top + 30 + (bh - 40 - alto) / 2
        cole = _mezcla(ORO, GRIS, uc)
        for ln in les:
            _texto(d, (cxl, y), ln, fe_, cole, "lt", a0)
            if ux > 0:
                lw = d.textlength(ln, font=fe_)
                yy = y + fe_.size * .55
                d.line((cxl - 8, yy, cxl - 8 + (lw + 16) * ux, yy), fill=ROJO + (235,), width=6)
            y += int(fe_.size * 1.1)
        if lqs:
            y += 16
            for ln in lqs:
                _texto(d, (cxl, y), ln, fq_, GRIS if uc < .5 else (120, 114, 102), "lt", a0)
                y += int(fq_.size * 1.18)
        if lrs and ur > 0:
            y += 40
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dt2 = ImageDraw.Draw(t2)
            for ln in lrs:
                _texto(dt2, (cxl, y), ln, fr_, AMBAR, "lt", 255 * ur, sombra=False)
                y += int(fr_.size * 1.18)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _bolsa(bx, by, rx, ry):
    """Contorno de bolsa amniótica: óvalo con cuello atado arriba y punta de goteo abajo."""
    pts = []
    for k in range(120):
        p = 2 * math.pi * k / 120
        ancho = 1 - .62 * math.exp(-(p / .55) ** 2) - .62 * math.exp(-((2 * math.pi - p) / .55) ** 2)
        x = bx + rx * math.sin(p) * ancho
        y = by - ry * math.cos(p) + 46 * math.exp(-((p - math.pi) / .32) ** 2)
        pts.append((x, y))
    return pts


def incubadora(etiqueta="Vástago no deseado", sub="fruto de un repulsivo ritual de parto", remate="Jamás llegará a secarse",
               titulo="Amnios de serpiente", w=1500, h=700):
    """Bolsa amniótica translúcida y húmeda colgando (gotas que caen sin parar a un charco que crece) con una etiqueta de
    pergamino atada a la derecha. Marca 0: dentro se dibuja una serpiente enroscada que se mueve y la bolsa late en rojo.
    Marca 1: la etiqueta se escribe letra a letra (`etiqueta`) y luego aparece `sub`. Marca 2: `remate` bajo la etiqueta.
    Espera 3 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    ftit = fuente("r", 40)
    col_x0, col_x1 = w * .55, w - 70
    tag_w = col_x1 - col_x0
    fe_, les = _ajustar(tmp, etiqueta, "b", 54, tag_w - 90, 2)
    fs_, lss = _ajustar(tmp, sub, "i", 32, tag_w - 90, 2) if sub else (None, [])
    fr_, lrs = _ajustar(tmp, remate, "i", 44, tag_w, 2) if remate else (None, [])
    tag_h = 50 + len(les) * int(fe_.size * 1.1) + (14 + len(lss) * int(fs_.size * 1.2) if lss else 0) + 40
    bx, rx = w * .29, 170
    top = 110
    ry = min(200, (h - top - 150) / 2 - 20)
    by = top + 50 + ry
    tip = by + ry + 46
    pool = h - 50
    rem_h = (36 + len(lrs) * int(fr_.size * 1.18)) if lrs else 0
    tag_y = max(top + 20, (h - tag_h - rem_h) / 2 + 10)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        us = _eo((dt - mk[0]) / .9)
        ue = dt - mk[1]
        ur = _eo((dt - mk[2]) / .5)
        lat = max(0.0, math.sin(dt * 2 * math.pi * .9)) ** 6 if us > 0 else 0
        resp = 1 + .025 * math.sin(dt * 2.3) + .03 * lat
        X, Y, TIP = M + bx, M + by, M + tip
        cuerpo = _bolsa(X, Y, rx * resp, ry * resp)
        d.line((X, M + top - 10, X, Y - ry * resp + 12), fill=ORO_OSC + (int(a0),), width=4)
        d.ellipse((X - 10, Y - ry * resp, X + 10, Y - ry * resp + 18), fill=(120, 60, 46, int(a0)))
        if us > 0:
            halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(halo).polygon(_bolsa(X, Y, rx * 1.12, ry * 1.1), fill=ROJO + (int((50 + 120 * lat) * us * a0 / 255),))
            im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(26)))
        bol = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dbo = ImageDraw.Draw(bol)
        dbo.polygon(cuerpo, fill=(156, 74, 52, int(120 * a0 / 255)))
        dbo.polygon(_bolsa(X, Y + 10, rx * .8 * resp, ry * .8 * resp), fill=(176, 92, 62, int(70 * a0 / 255)))
        for k in range(5):
            ang0 = -2.4 + k * .9
            pts = [(X + rx * .9 * math.sin(ang0 + j * .12) * (1 - j * .07), Y - ry * .7 * math.cos(ang0 + j * .1) + j * 14)
                   for j in range(8)]
            dbo.line(pts, fill=(110, 30, 26, int(110 * a0 / 255)), width=2)
        if us > 0:
            ser = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ds = ImageDraw.Draw(ser)
            ond = .18 * math.sin(dt * 1.6)
            esc = (.7 + .3 * us) * resp
            tmax = 3.0 * math.pi
            prev = None
            for j in range(140):
                t = tmax * j / 139
                r = (16 + 23 * t / math.pi) * esc
                ang = t + ond + dt * .35
                x, y = X + r * math.cos(ang), Y + 16 + r * math.sin(ang) * .92
                g = (8 + 22 * t / tmax) * esc
                ds.ellipse((x - g, y - g, x + g, y + g), fill=(34, 14, 10, int(225 * us)))
                prev = (x, y, g, ang)
            x, y, g, ang = prev
            hx, hy = x + math.cos(ang + 1.3) * g * 1.4, y + math.sin(ang + 1.3) * g * 1.4
            ds.ellipse((hx - g * 1.5, hy - g * 1.15, hx + g * 1.5, hy + g * 1.15), fill=(34, 14, 10, int(225 * us)))
            ds.ellipse((hx - 5, hy - 6, hx + 5, hy + 2), fill=AMBAR + (int(255 * us),))
            msk = Image.new("L", im.size, 0)
            ImageDraw.Draw(msk).polygon(_bolsa(X, Y, rx * .93 * resp, ry * .93 * resp), fill=255)
            ser.putalpha(Image.fromarray(np.minimum(np.array(ser.split()[3]), np.array(msk))))
            bol.alpha_composite(ser)
            dbo = ImageDraw.Draw(bol)
        brillo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dbr = ImageDraw.Draw(brillo)
        dbr.arc((X - rx * .78, Y - ry * .82, X + rx * .5, Y + ry * .6), 200, 250, fill=(255, 236, 214, int(150 * a0 / 255)), width=10)
        for k in range(6):
            f_ = (dt * .18 + k / 6) % 1
            p = -1.9 + k * .62
            sx = X + rx * .82 * math.sin(p)
            sy = Y - ry * .55 + f_ * ry * 1.2
            dbr.ellipse((sx - 4, sy - 6, sx + 4, sy + 6), fill=(255, 240, 225, int(170 * math.sin(f_ * math.pi) * a0 / 255)))
        bol.alpha_composite(brillo.filter(ImageFilter.GaussianBlur(2)))
        dbo = ImageDraw.Draw(bol)
        dbo.line(cuerpo + [cuerpo[0]], fill=(214, 140, 104, int(210 * a0 / 255)), width=3)
        im.alpha_composite(bol)
        d = ImageDraw.Draw(im)
        PO = M + pool
        prx = min(150, 36 + 14 * dt)
        d.ellipse((X - prx, PO - prx * .16, X + prx, PO + prx * .16), fill=(120, 54, 40, int(200 * a0 / 255)),
                  outline=(190, 110, 84, int(160 * a0 / 255)), width=2)
        per = .85
        for k in range(3):
            t_ = (dt + k * per / 3) % per / per
            cae = TIP + 4 + (PO - TIP - 4) * t_ ** 2
            if t_ < .93:
                d.ellipse((X - 6, cae - 10, X + 6, cae + 8), fill=(196, 104, 80, int(220 * a0 / 255)))
            else:
                v = (t_ - .93) / .07
                rr = 10 + 40 * v
                d.ellipse((X - rr, PO - rr * .22, X + rr, PO + rr * .22), outline=(230, 150, 120, int(200 * (1 - v))), width=2)
        if ue > 0:
            ut = _eo(ue / .45)
            tx0, ty0 = M + col_x0, M + tag_y + 20 * (1 - ut)
            hx, hy = tx0 + 40, ty0 + 40
            d.line([(X + rx * .9, Y - ry * .2), ((X + rx + tx0) / 2, Y - ry * .2 + 60), (hx, hy)],
                   fill=(200, 180, 140, int(220 * ut)), width=3)
            pap = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dp = ImageDraw.Draw(pap)
            dp.polygon([(tx0, ty0 + 30), (tx0 + 30, ty0), (tx0 + tag_w, ty0), (tx0 + tag_w, ty0 + tag_h), (tx0 + 30, ty0 + tag_h),
                        (tx0, ty0 + tag_h - 30)], fill=(214, 198, 158, int(255 * ut)), outline=ORO_OSC + (int(255 * ut),))
            dp.ellipse((hx - 11, hy - 11, hx + 11, hy + 11), fill=(60, 44, 30, int(255 * ut)), outline=ORO_OSC + (int(255 * ut),),
                       width=2)
            tot = sum(len(x) for x in les)
            nv = int(tot * min(1, max(0, ue - .3) / max(.6, tot * .05)) + .999)
            y = ty0 + 50
            for ln in les:
                vis = ln[:max(0, nv)]
                nv -= len(ln)
                _texto(dp, (tx0 + 70, y), vis, fe_, CARMIN, "lt", 255 * ut, sombra=False)
                y += int(fe_.size * 1.1)
            usub = _eo((ue - .3 - max(.6, tot * .05)) / .5)
            if lss and usub > 0:
                y += 14
                for ln in lss:
                    _texto(dp, (tx0 + 70, y), ln, fs_, TINTA, "lt", 255 * usub, sombra=False)
                    y += int(fs_.size * 1.2)
            im.alpha_composite(pap)
            d = ImageDraw.Draw(im)
        if lrs and ur > 0:
            y = M + tag_y + tag_h + 36
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dt2 = ImageDraw.Draw(t2)
            for ln in lrs:
                _texto(dt2, (M + col_x0, y), ln, fr_, AMBAR, "lt", 255 * ur, sombra=False)
                y += int(fr_.size * 1.18)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def recibo(concepto, pagador, cobrador, pago, sello="COBRADO", titulo="Recibo",
           etiquetas=("Pagado a", "Por", "Concepto", "Pago"), w=1240, h=None):
    """Recibo en pergamino con bordes dentados que se despliega. Una línea por marca, escrita a pluma letra a letra:
    marca 0 «Pagado a: `cobrador`», 1 «Por: `pagador`», 2 «Concepto: `concepto`», 3 «Pago: `pago`»; marca 4: cae el sello
    rojo `sello` en su franja de abajo (None = sin sello). Etiquetas medidas: la columna de valores empieza tras la más ancha
    y cada valor se parte en líneas si no cabe. Espera 5 marcas (4 sin sello)."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    filas = list(zip(etiquetas, (cobrador, pagador, concepto, pago)))
    ftit, fl_ = fuente("b", 50), fuente("b", 30)
    pad = 70
    x0r, x1r = 60, w - 60
    lab_w = max(_ancho(tmp, (e + ":").upper(), fl_, 3) for e, _ in filas)
    xv = x0r + pad + lab_w + 34
    val_w = x1r - pad - xv
    vals = [_ajustar(tmp, v, "i", 46, val_w, 2) for _, v in filas]
    alt = [max(56, len(ls) * int(f.size * 1.12)) + 34 for f, ls in vals]
    fse = _f_sello(tmp, sello.upper(), (x1r - x0r) * .55, 84) if sello else None
    banda = 200 if sello else 40
    cab = 150
    h = h or int(30 + cab + sum(alt) + banda + 40)
    y0r, y1r = 30, h - 30
    n = len(filas)

    def dentado(x0, y0, x1, y1):
        pts, dz = [], 22
        k = int((x1 - x0) / dz)
        for i in range(k + 1):
            pts.append((x0 + i * (x1 - x0) / k, y0 + (8 if i % 2 else 0)))
        for i in range(k, -1, -1):
            pts.append((x0 + i * (x1 - x0) / k, y1 - (8 if i % 2 else 0)))
        return pts

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        bob = 2 * math.sin(dt * 1.4)
        X0, X1, Y0, Y1 = M + x0r, M + x1r, M + y0r + bob, M + y1r + bob
        pap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dp = ImageDraw.Draw(pap)
        dp.polygon(dentado(X0, Y0, X1, Y1), fill=(218, 202, 162, 255))
        dp.rectangle((X0 + 16, Y0 + 22, X1 - 16, Y1 - 22), outline=ORO_OSC + (200,), width=2)
        _texto(dp, ((X0 + X1) / 2, Y0 + 66), titulo.upper(), ftit, TINTA, "mm", 255, track=10, sombra=False)
        _filete(dp, (X0 + X1) / 2, Y0 + 108, (X1 - X0) * .3, color=ORO_OSC)
        y = Y0 + cab
        for i, (et, _) in enumerate(filas):
            f, ls = vals[i]
            act = mk[i + 1] > dt >= mk[i]
            ue = dt - mk[i]
            ua = _eo(ue / .3)
            colet = _mezcla((150, 124, 92), CARMIN, ua if act else 0)
            yc = y + 28
            _texto(dp, (X0 + pad, yc), (et + ":").upper(), fl_, colet, "lm", 255, track=3, sombra=False)
            if act:
                dp.polygon([(X0 + pad - 34, yc - 10), (X0 + pad - 18, yc), (X0 + pad - 34, yc + 10)], fill=CARMIN + (int(255 * ua),))
            lh = int(f.size * 1.12)
            for j in range(len(ls)):
                yy = yc + j * lh + f.size * .5
                xb = X1 - pad
                k_ = X0 + (xv - x0r)
                while k_ < xb:
                    dp.line((k_, yy, min(xb, k_ + 6), yy), fill=(150, 124, 92, 170), width=2)
                    k_ += 14
            if ue > 0:
                tot = sum(len(x) for x in ls)
                nv = int(tot * min(1, ue / max(.5, tot * .045)) + .999)
                for j, ln in enumerate(ls):
                    _texto(dp, (X0 + (xv - x0r), yc + j * lh), ln[:max(0, nv)], f, TINTA, "lm", 255, sombra=False)
                    nv -= len(ln)
            y += alt[i]
        if sello:
            us = _eo((dt - mk[n]) / .35)
            if us > 0:
                _sello_txt(pap, (X0 + X1) / 2 + (X1 - X0) * .12, Y1 - 30 - banda / 2, sello.upper(), fse, CARMIN, 235 * us,
                           giro=-6, escala=1 + .8 * (1 - us))
        uabre = _eo(dt / .55)
        if uabre < 1:
            msk = Image.new("L", im.size, 0)
            ImageDraw.Draw(msk).rectangle((0, 0, im.width, Y0 + (Y1 - Y0 + 12) * uabre), fill=255)
            pap.putalpha(Image.fromarray(np.minimum(np.array(pap.split()[3]), np.array(msk))))
        im.alpha_composite(_con_alfa(pap, a0))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ er_messmer_atrocidades (24-nov-2026)
def medalla(icono=None, nombre="Insignia de cruzada", efecto="Aumenta la potencia de ataque tras derrotar a un enemigo",
            cita="estimulados por los gritos de muerte", remate="Tú la llevabas puesta", n_bajas=6, etiqueta="ATAQUE",
            w=1440, h=640):
    """Ficha de talismán con contador de bajas (la Insignia de cruzada). Marca 0: medallón con `icono` y `nombre` ·
    1: `efecto` se escribe en pergamino · 2: caen `n_bajas` marcas rojas (una cada 0,45 s) y la barra de `etiqueta` sube
    con cada una · 3: `cita` en carmín entre comillas, que late · 4: `remate` estampado sobre el medallón (None = sin
    sello). Espera 5 marcas (4 sin sello)."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    X_, W_ = 440, w - 500
    ftit = _ajustar(tmp, nombre.upper(), "b", 46, W_, 1)[0]
    fe_, le = _ajustar(tmp, efecto, "i", 38, W_, 2)
    fc_, lc = _ajustar(tmp, "«" + cita + "»", "i", 46, W_, 2)
    fl_ = fuente("b", 28)
    ic = _icono(icono, 290)
    fse = _f_sello(tmp, remate.upper(), W_ * .62, 64) if remate else None

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _panel(w, h)
        cx, cy, r = M + 215, M + h / 2, 175
        u0 = _eo((dt - mk[0]) / .5)
        if u0 > 0:
            g = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=(150, 50, 20, int(110 * u0)))
            im.alpha_composite(g.filter(ImageFilter.GaussianBlur(34)))
            d = ImageDraw.Draw(im)
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(20, 14, 10, int(200 * u0)), outline=ORO + (int(230 * u0),), width=4)
            d.ellipse((cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), outline=ORO_OSC + (int(200 * u0),), width=2)
            if ic:
                s = .8 + .2 * u0
                ii = ic.resize((max(1, int(ic.width * s)), max(1, int(ic.height * s))), Image.LANCZOS)
                im.alpha_composite(_con_alfa(ii, 255 * u0), (int(cx - ii.width / 2), int(cy - ii.height / 2)))
        d = ImageDraw.Draw(im)
        X = M + X_
        _texto(d, (X, M + 72), nombre.upper(), ftit, ORO, "lm", 255 * u0, track=3)
        if u0 > 0:
            d.line((X, M + 108, X + W_ * u0, M + 108), fill=ORO_OSC + (int(200 * u0),), width=2)
        ue = dt - mk[1]
        if ue > 0:
            nv = int(ue * 34)
            for j, ln in enumerate(le):
                _texto(d, (X, M + 150 + j * int(fe_.size * 1.15)), ln[:max(0, nv)], fe_, PERGAMINO, "lm", 255)
                nv -= len(ln)
        ub = dt - mk[2]
        yb = M + 150 + len(le) * int(fe_.size * 1.15) + 40
        if ub > -0.3:
            ab = 255 * _eo((ub + .3) / .3)
            k = 0 if ub < 0 else min(n_bajas, int(ub / .45) + 1)
            _texto(d, (X, yb), etiqueta, fl_, GRIS, "lm", ab, track=4)
            bx0, bx1 = X + 160, X + W_
            d.rounded_rectangle((bx0, yb - 14, bx1, yb + 14), 6, outline=ORO_OSC + (int(ab),), width=2)
            prog = .18 + .82 * (k / n_bajas) if ub >= 0 else .18
            if k and k < n_bajas:
                prog -= .82 / n_bajas * (1 - _eo((ub - (k - 1) * .45) / .3))
            col = _mezcla(ORO, CARMIN, k / n_bajas)
            d.rounded_rectangle((bx0 + 4, yb - 10, bx0 + 4 + (bx1 - bx0 - 8) * prog, yb + 10), 5, fill=col + (int(ab),))
            ys = yb + 56
            for i in range(k):
                ui = _eo((ub - i * .45) / .25)
                xs = bx0 + 20 + i * 64
                s = 15 * (1.6 - .6 * ui)
                cc = CARMIN + (int(255 * ui),)
                d.line((xs - s, ys - s, xs + s, ys + s), fill=cc, width=6)
                d.line((xs - s, ys + s, xs + s, ys - s), fill=cc, width=6)
                if ui < 1:
                    _texto(d, (xs, ys - 34 - 20 * ui), "+", fl_, AMBAR, "mm", 255 * (1 - ui))
        uc = dt - mk[3]
        if uc > 0:
            pul = .8 + .2 * math.sin(uc * 3)
            for j, ln in enumerate(lc):
                _texto(d, (X, yb + 130 + j * int(fc_.size * 1.12)), ln, fc_, CARMIN, "lm", 255 * _eo(uc / .4) * pul)
        if fse:
            us = _eo((dt - mk[4]) / .35)
            if us > 0:
                _sello_txt(im, X + W_ * .55, M + h - 85, remate.upper(), fse, CARMIN, 240 * us, giro=-6, escala=1 + .8 * (1 - us))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _bestia(d, x, y, s, col, a, bal=0.0):
    """Bestia divina atravesada en la lanza: lomo cruzado en diagonal sobre el asta, cabeza con cuernos colgando a un lado,
    melena en hebras y cuatro patas lacias (silueta rellena con filete)."""
    if a <= 2:
        return
    c = col + (int(a),)
    dx = bal * 8
    ang = math.radians(28)
    L, R = s * 1.5, s * .48
    pts = []
    for k in range(24):
        t = 2 * math.pi * k / 24
        ex, ey = L * math.cos(t), R * math.sin(t) * (1 + .25 * math.cos(t))
        pts.append((x + dx + ex * math.cos(ang) - ey * math.sin(ang), y + ex * math.sin(ang) + ey * math.cos(ang)))
    d.polygon(pts, fill=(26, 18, 12, int(a)), outline=c)
    hx, hy = x + dx - L * math.cos(ang) * .95, y - L * math.sin(ang) * .95
    for j in range(5):
        d.line([(hx + 4 * j, hy), (hx - 6 + 5 * j + bal * 5, hy + s * (1.0 + .15 * j))], fill=c, width=2)
    d.ellipse((hx - s * .42, hy - s * .1, hx + s * .42, hy + s * .75), fill=(26, 18, 12, int(a)), outline=c, width=3)
    for sg in (-1, 1):
        cp = [(hx + sg * s * (.25 + .55 * math.sin(v * 2.0)), hy + s * (.1 - .8 * v + .3 * v * v)) for v in np.linspace(0, 1, 10)]
        d.line(cp, fill=c, width=4)
    for k, u in enumerate((-.75, -.4, .4, .75)):
        px = x + dx + L * u * math.cos(ang)
        py = y + L * u * math.sin(ang) + R * .6
        d.line([(px, py), (px + bal * 5 + (k - 1.5) * 3, py + s * (.9 + .1 * (k % 2)))], fill=c, width=4)


def empalados(n=5, titulo="Las bestias divinas", sub="destripadas, colgadas en sus lanzas y calcinadas",
              remate="Una pira funeraria para la propia torre", w=1500, h=660):
    """Marcas 0..n-1: se alza una lanza por marca con una bestia divina colgada (cabeza con cuernos y cuerpo lacio) ·
    marca n: el fuego sube desde el pie de todas, las bestias se tiñen de brasa y sale `remate`. Espera n+1 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    ftit = _ajustar(tmp, titulo.upper(), "b", 44, w - 200, 1)[0]
    fsub = _ajustar(tmp, sub, "i", 34, w - 200, 1)[0]
    frem = _ajustar(tmp, remate, "i", 44, w - 200, 1)[0]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 58), titulo.upper(), ftit, ORO, "mm", a0, track=6)
        _texto(d, (M + w / 2, M + 104), sub, fsub, PERGAMINO, "mm", a0 * .9)
        suelo = M + h - 130
        d.line((M + 80, suelo, M + w - 80, suelo), fill=ORO_OSC + (int(a0 * .7),), width=2)
        uf = _eo((dt - mk[n]) / 1.2)
        xs = [M + 190 + i * (w - 380) / max(1, n - 1) for i in range(n)]
        for i, x in enumerate(xs):
            ui = _eo((dt - mk[i]) / .6)
            if ui <= 0:
                continue
            top = suelo - (suelo - (M + 170)) * ui
            colL = _mezcla(GRIS, (120, 60, 40), uf)
            _lanza(d, x, suelo + 6, x, top, colL, 255 * ui, ancho=5)
            if ui > .6:
                ab = 255 * _eo((ui - .6) / .4)
                bal = math.sin(dt * 1.3 + i) * (1 - uf * .5)
                colB = _mezcla(PERGAMINO, (240, 110, 50), uf)
                _bestia(d, x, top + 110, 46, colB, ab, bal)
        if uf > 0:
            g = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            for i, x in enumerate(xs):
                for k in range(3):
                    _llama(dg, x + (k - 1) * 34, suelo + 8, (140 + 60 * math.sin(dt * 2 + i + k)) * uf, 34, dt, i * 2.1 + k, 230 * uf)
            im.alpha_composite(_brillo(g, 14, 1.1))
            d = ImageDraw.Draw(im)
            _texto(d, (M + w / 2, M + h - 62), remate, frem, AMBAR, "mm", 255 * _eo((dt - mk[n] - .6) / .5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def tumba(nombres=(("Andreas", "comandante de los Caballeros Negros"), ("Huw", "capitán, su hijo")),
          motivo="Se rebelaron al conocer la naturaleza reptiliana de su señor", lloro="Messmer lloró…",
          remate="pero no los sacó", titulo="Encarcelados en una tumba subterránea", w=1500, h=680):
    """Corte del suelo. Marcas 0..k-1: cada losa con su nombre baja a su tumba bajo tierra y la atan cadenas · marca k:
    `motivo` abajo · marca k+1: una lágrima cae desde arriba y se queda en la superficie con `lloro` · marca k+2: `remate`
    en carmín al lado. Espera k+3 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    k = len(nombres)
    ftit = _ajustar(tmp, titulo.upper(), "b", 40, w - 200, 1)[0]
    fmot, lmot = _ajustar(tmp, motivo, "i", 36, w - 220, 2)
    fll = fuente("i", 44)
    fn_ = fuente("b", 46)
    fsb = fuente("i", 30)
    LAG = (170, 200, 235)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (k + 4)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        sup = M + 210
        _texto(d, (M + w / 2, M + 52), titulo.upper(), ftit, ORO, "mm", a0, track=5)
        tierra = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dt_ = ImageDraw.Draw(tierra)
        dt_.rectangle((M + 30, sup, M + w - 30, M + h - 30), fill=(44, 32, 22, int(a0 * .85)))
        for j in range(5):
            yy = sup + 60 + j * 70
            dt_.line([(M + 40 + x, yy + 6 * math.sin(x / 90 + j)) for x in range(0, w - 80, 20)], fill=(70, 54, 38, int(a0 * .7)), width=2)
        im.alpha_composite(tierra)
        d = ImageDraw.Draw(im)
        for x in range(int(M + 40), int(M + w - 40), 26):
            d.line((x, sup, x - 4, sup - 12 - 6 * math.sin(x)), fill=(120, 104, 70, int(a0 * .8)), width=2)
        d.line((M + 30, sup, M + w - 30, sup), fill=ORO_OSC + (int(a0),), width=3)
        bw, bh = 430, 126
        for i, (nom, sb) in enumerate(nombres):
            ui = _eo((dt - mk[i]) / .9)
            if ui <= 0:
                continue
            cx = M + w / 2 + (i - (k - 1) / 2) * (bw + 120)
            cy = sup - 70 + (sup + 170 - (sup - 70)) * ui
            d.rounded_rectangle((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), 10, fill=(30, 28, 30, 245), outline=GRIS + (255,), width=3)
            _texto(d, (cx, cy - 16), nom.upper(), fn_, PERGAMINO, "mm", 255, track=4)
            _texto(d, (cx, cy + 34), sb, fsb, (190, 182, 166), "mm", 240)
            uc = _eo((dt - mk[i] - .9) / .4)
            if uc > 0:
                for sg in (-1, 1):
                    px = cx + sg * (bw / 2 + 22)
                    m = int(9 * uc)
                    for j in range(m):
                        py = cy - bh * .75 + j * bh * 1.5 / 8
                        if j % 2:
                            d.ellipse((px - 5, py - 10, px + 5, py + 10), outline=(160, 150, 140, 230), width=3)
                        else:
                            d.ellipse((px - 10, py - 6, px + 10, py + 6), outline=(160, 150, 140, 230), width=3)
        um = _eo((dt - mk[k]) / .5)
        if um > 0:
            for j, ln in enumerate(lmot):
                _texto(d, (M + w / 2, M + h - 90 + j * int(fmot.size * 1.1) - (len(lmot) - 1) * fmot.size * .55), ln, fmot, PERGAMINO, "mm", 255 * um)
        ul = dt - mk[k + 1]
        if ul > 0:
            u = _eo(ul / 1.1)
            lx, ly = M + 300, M + 90 + (sup - 22 - (M + 90)) * u
            d.ellipse((lx - 13, ly - 4, lx + 13, ly + 22), fill=LAG + (235,))
            d.polygon([(lx - 12, ly + 4), (lx + 12, ly + 4), (lx, ly - 26)], fill=LAG + (235,))
            if u >= 1:
                rr = 10 + 26 * _eo((ul - 1.1) / .6)
                d.ellipse((lx - rr * 2, sup - 4 - rr * .3, lx + rr * 2, sup - 4 + rr * .3), outline=LAG + (int(200 * (1 - _eo((ul - 1.1) / .8))),), width=2)
            tx = lx + 40
            _texto(d, (tx, M + 140), lloro, fll, LAG, "lm", 255 * _eo((ul - .3) / .4))
            ur = _eo((dt - mk[k + 2]) / .4)
            if ur > 0:
                _texto(d, (tx + d.textlength(lloro + " ", font=fll), M + 140), remate, fll, CARMIN, "lm", 255 * ur)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def sopa(nombre="Potaje de escorpión", antes="Antaño la preparaban con mimo las abuelas de la familia",
         despues="Rancio y agrio", remate="Nadie llegó a comérsela", icono=None, w=1440, h=620):
    """Cuenco (`icono` o uno por código) con vapor y un termómetro a la derecha. Marca 0: humea; `nombre` y `antes` en
    ámbar · marca 1: el vapor se apaga, el termómetro baja de ámbar a gris azulado y `despues` sale en gris frío ·
    marca 2: `remate` en carmín. Espera 3 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    X_, W_ = 640, w - 640 - 220
    ftit = _ajustar(tmp, nombre.upper(), "b", 44, W_, 1)[0]
    fan, lan = _ajustar(tmp, antes, "i", 40, W_, 3)
    fde, lde = _ajustar(tmp, despues, "i", 46, W_, 2)
    fre, lre = _ajustar(tmp, remate, "b", 40, W_, 2)
    ic = _icono(icono, 380)
    FRIO = (130, 150, 170)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        a0 = _eo((dt - mk[0]) / .5)
        cx, cy = M + 330, M + h / 2 + 60
        uf = _eo((dt - mk[1]) / 1.6)
        vap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dv = ImageDraw.Draw(vap)
        for j in range(4):
            pts = []
            for v in np.linspace(0, 1, 24):
                yy = cy - 150 - v * 230
                xx = cx - 90 + j * 60 + 26 * math.sin(v * 7 + dt * 2.2 + j) * v
                pts.append((xx, yy))
            al = 150 * a0 * (1 - uf) * (.6 + .4 * math.sin(dt * 1.7 + j))
            if al > 2:
                dv.line(pts, fill=(235, 225, 210, int(al)), width=9)
        im.alpha_composite(vap.filter(ImageFilter.GaussianBlur(6)))
        if ic:
            ii = ic if uf <= 0 else Image.blend(ic, ic.convert("LA").convert("RGBA"), .55 * uf)
            im.alpha_composite(_con_alfa(ii, 255 * a0), (int(cx - ii.width / 2), int(cy - ii.height / 2)))
        else:
            d0 = ImageDraw.Draw(im)
            d0.pieslice((cx - 170, cy - 120, cx + 170, cy + 120), 0, 180, fill=(40, 30, 22, int(255 * a0)), outline=ORO_OSC + (int(255 * a0),), width=4)
        d = ImageDraw.Draw(im)
        X = M + X_
        _texto(d, (X, M + 70), nombre.upper(), ftit, ORO, "lm", 255 * a0, track=3)
        y = M + 140
        for j, ln in enumerate(lan):
            _texto(d, (X, y + j * int(fan.size * 1.12)), ln, fan, _mezcla(AMBAR, GRIS, uf * .6), "lm", 255 * _eo((dt - mk[0] - .3) / .5))
        y += len(lan) * int(fan.size * 1.12) + 40
        ud = _eo((dt - mk[1] - .4) / .6)
        for j, ln in enumerate(lde):
            _texto(d, (X, y + j * int(fde.size * 1.12)), ln, fde, FRIO, "lm", 255 * ud)
        y += len(lde) * int(fde.size * 1.12) + 40
        ur = _eo((dt - mk[2]) / .5)
        for j, ln in enumerate(lre):
            _texto(d, (X, y + j * int(fre.size * 1.12)), ln, fre, CARMIN, "lm", 255 * ur, track=2)
        tx, t0, t1 = M + w - 110, M + 110, M + h - 150
        if a0 > 0:
            al = int(255 * a0)
            d.rounded_rectangle((tx - 16, t0, tx + 16, t1), 16, outline=PERGAMINO + (al,), width=3)
            nivel = .85 - .7 * uf
            col = _mezcla(AMBAR, FRIO, uf)
            d.rounded_rectangle((tx - 8, t1 - (t1 - t0 - 16) * nivel, tx + 8, t1), 8, fill=col + (al,))
            d.ellipse((tx - 34, t1 - 10, tx + 34, t1 + 58), fill=col + (al,), outline=PERGAMINO + (al,), width=3)
            for j in range(6):
                yy = t0 + 30 + j * (t1 - t0 - 60) / 5
                d.line((tx + 18, yy, tx + 34, yy), fill=PERGAMINO + (int(al * .7),), width=2)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def despojados(dentro="La gracia del oro", fuera=("Los cornamentados", "Sus bestias divinas", "Los Caballeros Negros", "Tú, Sinluz"),
               cita="Quienes se ven despojados del don del oro deberán hacer frente a la muerte", remate=None, w=1500, h=700):
    """Círculo dorado de la gracia en el centro y, alrededor, los que quedan FUERA. Marca 0: la `cita` se escribe arriba y
    el círculo brilla · marcas 1..n: cada nodo de `fuera` se tacha en carmín con llamas al pie · el último (`Tú`) late en
    rojo · marca n+1 (opcional): `remate` abajo. Espera n+1 marcas (+1 con remate)."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    n = len(fuera)
    fci, lci = _ajustar(tmp, "«" + cita + "»", "i", 40, w - 180, 2)
    fd = _ajustar(tmp, dentro, "b", 34, 230, 2)
    fno = fuente("r", 36)
    frem = _ajustar(tmp, remate or "", "b", 40, w - 200, 1)[0]
    angs = np.radians(np.linspace(155, 385, n)) if n > 1 else [math.pi / 2]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        uc = dt - mk[0]
        if uc > 0:
            nv = int(uc * 40)
            for j, ln in enumerate(lci):
                _texto(d, (M + w / 2, M + 60 + j * int(fci.size * 1.12)), ln[:max(0, nv)], fci, PERGAMINO, "mm", 255)
                nv -= len(ln)
        cx, cy, r = M + w / 2, M + h / 2 + 70, 135
        ua = _eo(dt / .6)
        g = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((cx - r * 1.3, cy - r * 1.3, cx + r * 1.3, cy + r * 1.3), fill=(230, 190, 90, int(90 * ua * (.8 + .2 * math.sin(dt * 2)))))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
        d = ImageDraw.Draw(im)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ORO + (int(240 * ua),), width=5)
        d.ellipse((cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14), outline=ORO_OSC + (int(200 * ua),), width=2)
        f_, ls = fd
        for j, ln in enumerate(ls):
            _texto(d, (cx, cy + (j - (len(ls) - 1) / 2) * f_.size * 1.1), ln, f_, ORO, "mm", 255 * ua)
        llamas = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(llamas)
        for i, (nom, ang) in enumerate(zip(fuera, angs)):
            x, y = cx + 540 * math.cos(ang), cy + 205 * math.sin(ang)
            tw = d.textlength(nom, font=fno) + 50
            um = _eo((dt - mk[i + 1]) / .45)
            ultimo = i == n - 1
            col = _mezcla(GRIS, CARMIN, um)
            if ultimo and um > 0:
                col = _mezcla(col, (255, 90, 80), .5 + .5 * math.sin(dt * 5))
            ex, ey = cx + (r + 16) * math.cos(ang), cy + (r + 16) * math.sin(ang) * .9
            for j in range(0, 10, 2):
                u0_, u1_ = j / 10, (j + 1) / 10
                d.line((ex + (x - ex) * u0_, ey + (y - ey) * u0_, ex + (x - ex) * u1_, ey + (y - ey) * u1_), fill=GRIS + (int(150 * ua),), width=2)
            d.rounded_rectangle((x - tw / 2, y - 30, x + tw / 2, y + 30), 12, fill=(16, 12, 10, int(235 * ua)), outline=col + (int(255 * ua),), width=3)
            _texto(d, (x, y), nom, fno, _mezcla(PERGAMINO, (255, 200, 190), um * .4), "mm", 255 * ua)
            if um > 0:
                d.line((x - tw / 2 + 14, y + 2, x - tw / 2 + 14 + (tw - 28) * um, y + 2), fill=CARMIN + (240,), width=4)
                for k in range(3):
                    _llama(dl, x - tw * .3 + k * tw * .3, y + 58, (34 + 10 * math.sin(dt * 3 + k + i)) * um, 14, dt, i + k * 1.7, 220 * um)
        im.alpha_composite(_brillo(llamas, 8, 1.0))
        d = ImageDraw.Draw(im)
        if remate:
            _texto(d, (M + w / 2, M + h - 40), remate, frem, CARMIN, "mm", 255 * _eo((dt - mk[n + 1]) / .4), track=2)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ---------------------------------------------------------------- er_maliketh_atrocidades (27-nov-2026)
def retal(n_col=5, n_fil=3, etiqueta="campeón", marca="Adipocira ennegrecida",
          sub="La marca de quienes sirven a Maliketh", remate="", titulo="El retal de los campeones", w=1500, h=680, semilla=7):
    """Cuerpo de gárgola hecho de parches (rejilla de cuadriláteros con vértices compartidos y costuras). Marca 0: aparecen los
    parches de piedra y el `titulo` · marca 1: cada parche se rellena de cera pálida con `etiqueta` (en cascada, ~2 s) ·
    marca 2: la cera se ennegrece, las costuras brillan en oro y salen `marca` + `sub` · marca 3 (opcional): `remate` en
    carmín. Espera 3 marcas (+1 con remate)."""
    rng = np.random.default_rng(semilla)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    ftit = _ajustar(tmp, titulo.upper(), "b", 42, w - 200, 1)[0]
    fet = fuente("i", 24)
    fma = _ajustar(tmp, marca.upper(), "b", 44, w - 200, 1)[0]
    fsu = _ajustar(tmp, sub, "i", 36, w - 200, 1)[0]
    fre = _ajustar(tmp, remate or " ", "b", 38, w - 200, 1)[0]
    x0, x1, y0, y1 = 170, w - 170, 130, h - 190
    P = np.zeros((n_fil + 1, n_col + 1, 2))
    for i in range(n_fil + 1):
        for j in range(n_col + 1):
            jx = 0 if j in (0, n_col) else rng.uniform(-.28, .28)
            jy = 0 if i in (0, n_fil) else rng.uniform(-.28, .28)
            P[i, j] = (x0 + (j + jx) * (x1 - x0) / n_col, y0 + (i + jy) * (y1 - y0) / n_fil)
    orden = list(rng.permutation(n_fil * n_col))
    PIEDRA, CERA, NEGRA = (92, 90, 86), (222, 212, 184), (26, 23, 21)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = _eo((dt - mk[0]) / .5)
        _texto(d, (M + w / 2, M + 60), titulo.upper(), ftit, ORO, "mm", 255 * a0, track=5)
        un = _eo((dt - mk[2]) / 1.2)
        for q in range(n_fil * n_col):
            i, j = divmod(q, n_col)
            pts = [tuple(P[i, j] + M), tuple(P[i, j + 1] + M), tuple(P[i + 1, j + 1] + M), tuple(P[i + 1, j] + M)]
            k = orden.index(q)
            uc = _eo((dt - mk[1] - k * 2.0 / (n_fil * n_col)) / .5)
            col = _mezcla(_mezcla(PIEDRA, CERA, uc), NEGRA, un)
            d.polygon(pts, fill=col + (int(250 * a0),))
            cs = _mezcla((60, 58, 54), ORO, un)
            d.line(pts + [pts[0]], fill=cs + (int(255 * a0),), width=3 + int(2 * un))
            for e in range(4):          # puntadas cortas perpendiculares a cada costura
                p, r = np.array(pts[e]), np.array(pts[(e + 1) % 4])
                v = (r - p) / (np.linalg.norm(r - p) + 1e-6)
                nrm = np.array((-v[1], v[0])) * 7
                for t in np.linspace(.15, .85, 5):
                    c = p + (r - p) * t
                    d.line((tuple(c - nrm), tuple(c + nrm)), fill=cs + (int(220 * a0),), width=2)
            if uc > 0:
                cx, cy = np.mean(pts, axis=0)
                _texto(d, (cx, cy), etiqueta, fet, _mezcla((70, 60, 44), (150, 130, 90), un), "mm", 255 * uc * (1 - .4 * un), sombra=False)
        if un > 0:
            g = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(g).rectangle((M + x0, M + y0, M + x1, M + y1), outline=ORO + (int(120 * un),), width=8)
            im.alpha_composite(_brillo(g, 12, 1.0))
            d = ImageDraw.Draw(im)
            _texto(d, (M + w / 2, M + h - 120), marca.upper(), fma, ORO, "mm", 255 * un, track=4)
            _texto(d, (M + w / 2, M + h - 68), sub, fsu, PERGAMINO, "mm", 255 * _eo((dt - mk[2] - .5) / .5))
        if remate:
            _texto(d, (M + w / 2, M + h - 24), remate, fre, CARMIN, "mm", 255 * _eo((dt - mk[3]) / .4), track=2)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def recambio(cadena=(("Gurranq", "la bestia"), ("D", "cazador de los muertos"), ("Tú", "el recambio")),
             cita="D: la propia bestia quiere que alguien ocupe su lugar", flujo="raíz mortuoria", iconos=(None, None, None),
             w=1600, h=620, comillas=False):
    """Fila de tarjetas: la bestia a la izquierda y sus cazadores. Marca 0: tarjeta de la bestia + `cita` que se escribe ·
    marca 1: aparece el cazador y raíces (puntos ámbar con `flujo`) viajan hacia la bestia · marca 2: el cazador se apaga
    en gris, se tacha, y la última tarjeta (`Tú`) entra deslizándose y late en carmín; el flujo sale ahora de ella.
    `comillas=True` solo si `cita` es una cita en español VERIFICADA (la de D solo existe en inglés: paráfrasis, 27-nov-2026).
    Espera 3 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    fci, lci = _ajustar(tmp, "«" + cita + "»" if comillas else cita, "i", 40, w - 200, 2)
    fno = fuente("b", 50)
    fsb = fuente("i", 30)
    ffl = fuente("i", 26)
    ics = [_icono(r, 200) for r in iconos]
    bw, bh = 360, 340

    def tarjeta(im, cx, cy, nom, sb, ic, col, a):
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), 16, fill=(18, 14, 11, int(240 * a)), outline=col + (int(255 * a),), width=4)
        if ic is not None:
            im.alpha_composite(_con_alfa(ic, 255 * a), (int(cx - ic.width / 2), int(cy - bh / 2 + 16)))
            d = ImageDraw.Draw(im)
        yy = cy + (bh / 2 - 92 if ic is not None else -10)
        _texto(d, (cx, yy), nom.upper(), fno, _mezcla(PERGAMINO, col, .25), "mm", 255 * a, track=4)
        _texto(d, (cx, yy + 50), sb, fsb, (190, 182, 166), "mm", 230 * a)
        return d

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        uc = dt - mk[0]
        if uc > 0:
            nv = int(uc * 38)
            for j, ln in enumerate(lci):
                _texto(d, (M + w / 2, M + 56 + j * int(fci.size * 1.12)), ln[:max(0, nv)], fci, PERGAMINO, "mm", 255)
                nv -= len(ln)
        cy = M + h / 2 + 60
        xs = [M + 260, M + w / 2 + 60, M + w - 260]
        a0 = _eo((dt - mk[0]) / .5)
        d = tarjeta(im, xs[0], cy, *cadena[0], ics[0], ORO, a0)
        u1 = _eo((dt - mk[1]) / .5)
        u2 = _eo((dt - mk[2]) / .7)
        if u1 > 0:
            col = _mezcla(AMBAR, GRIS, u2)
            d = tarjeta(im, xs[1], cy, *cadena[1], ics[1], col, u1 * (1 - .55 * u2))
            if u2 > 0:
                d.line((xs[1] - bw / 2 + 20, cy - bh / 2 + 20, xs[1] + bw / 2 - 20, cy + bh / 2 - 20), fill=CARMIN + (int(220 * u2),), width=5)
        if u2 > 0:
            late = .5 + .5 * math.sin(dt * 5)
            d = tarjeta(im, xs[2] + 300 * (1 - u2), cy, *cadena[2], ics[2], _mezcla(CARMIN, (255, 100, 90), late * .5), u2)
        src = xs[2] if u2 > .5 else xs[1]
        if u1 > 0:
            xa, xb = src - bw / 2 - 10, xs[0] + bw / 2 + 10
            d.line((xa, cy, xb, cy), fill=AMBAR + (int(90 * u1),), width=3)
            for k in range(7):
                t = (dt * .35 + k / 7) % 1
                x = xa + (xb - xa) * t
                d.ellipse((x - 7, cy - 7, x + 7, cy + 7), fill=AMBAR + (int(230 * u1 * math.sin(math.pi * t)),))
            _texto(d, ((xa + xb) / 2, cy - bh / 2 - 26), flujo, ffl, AMBAR, "mm", 220 * u1)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def nombre_bestia(nombre="Gurranq", significado="Muerte de los Semidioses",
                  temen=("Godfrey", "Radagon", "Godwyn", "Morgott", "Malenia", "Radahn", "Rykard", "Mohg"),
                  remate="No había ni un solo semidiós que no lo temiese", w=1600, h=640):
    """Marca 0: el `nombre` grande en oro · marca 1: las letras se deshacen en ceniza y en su sitio brilla `significado` en
    carmín · marca 2: arriba y abajo aparecen los `temen`, tiemblan y se apagan a gris · marca 3: `remate` abajo.
    Espera 4 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    fno = _ajustar(tmp, nombre.upper(), "b", 150, w - 300, 1)[0]
    fsi = _ajustar(tmp, significado.upper(), "b", 84, w - 200, 1)[0]
    fte = fuente("r", 34)
    fre = _ajustar(tmp, remate, "i", 40, w - 200, 1)[0]
    n = len(temen)
    mitad = (n + 1) // 2
    rng = np.random.default_rng(3)
    cen = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(0, 6.28)) for _ in range(40)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        cx, cy = M + w / 2, M + h / 2 - 20
        a0 = _eo((dt - mk[0]) / .5)
        u1 = _eo((dt - mk[1]) / 1.0)
        _texto(d, (cx, cy - 40 * u1), nombre.upper(), fno, ORO, "mm", 255 * a0 * (1 - u1), track=12)
        if u1 > 0:
            t = (dt - mk[1]) * .6
            for (rx, ry, ph) in cen:
                x, y = cx + rx * 380 + 40 * math.sin(ph + t), cy + ry * 70 - 140 * min(1, t)
                al = 200 * (1 - min(1, t * .8))
                if al > 0:
                    d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(120, 110, 100, int(al)))
            us = _eo((dt - mk[1] - .9) / .8)
            g = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(g), (cx, cy), significado.upper(), fsi, CARMIN, "mm", 200 * us, track=4, sombra=False)
            im.alpha_composite(_brillo(g, 10, .8))
            d = ImageDraw.Draw(im)
            _texto(d, (cx, cy), significado.upper(), fsi, (236, 70, 70), "mm", 255 * us, track=4)
        for i, nom in enumerate(temen):
            ui = _eo((dt - mk[2] - i * .18) / .4)
            if ui <= 0:
                continue
            fila, col_i = (0, i) if i < mitad else (1, i - mitad)
            cnt = mitad if fila == 0 else n - mitad
            x = M + 180 + col_i * (w - 360) / max(1, cnt - 1)
            y = M + 150 if fila == 0 else M + h - 160
            tb = 6 * (1 - _eo((dt - mk[2] - 1.6) / 1.5)) * ui
            x += tb * math.sin(dt * 40 + i)
            col = _mezcla(PERGAMINO, GRIS, _eo((dt - mk[2] - 1.2) / 1.2))
            _texto(d, (x, y), nom, fte, col, "mm", 230 * ui)
        _texto(d, (cx, M + h - 60), remate, fre, PERGAMINO, "mm", 255 * _eo((dt - mk[3]) / .5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def jaula_orden(dentro="Muerte Escrita", arriba="La Orden Dorada", carcelero="Su carcelero: Maliketh",
                cita="La Orden Dorada se creó tras confinar a la Muerte Escrita", suelta="La Muerte, libre", w=1500, h=760):
    """Marca 0: una jaula con un orbe negro-rojo dentro (`dentro`) y la `cita` arriba · marca 1: el Árbol Áureo crece
    ENCIMA de la jaula con `arriba` · marca 2: `carcelero` a un lado con la hoja negra · marca 3 (opcional): los barrotes
    saltan, el orbe sale y el árbol se apaga; `suelta` en carmín. Espera 3 marcas (4 para soltarla)."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    fci, lci = _ajustar(tmp, "«" + cita + "»", "i", 36, w - 200, 2)
    fde = fuente("b", 34)
    far = fuente("b", 40)
    fca = fuente("i", 36)
    fsu = fuente("b", 44)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = _eo((dt - mk[0]) / .5)
        for j, ln in enumerate(lci):
            _texto(d, (M + w / 2, M + 52 + j * int(fci.size * 1.12)), ln, fci, PERGAMINO, "mm", 255 * a0)
        cx, base = M + w / 2, M + h - 80
        jw, jh = 220, 220
        top = base - jh
        us = _eo((dt - mk[3]) / 1.0)
        oy = (top + base) / 2 - us * 150
        ox = cx - us * 420
        g = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((ox - 70, oy - 70, ox + 70, oy + 70), fill=(150, 20, 30, int(160 * a0 * (.8 + .2 * math.sin(dt * 3)))))
        im.alpha_composite(_brillo(g, 26, 1.0))
        d = ImageDraw.Draw(im)
        d.ellipse((ox - 52, oy - 52, ox + 52, oy + 52), fill=(14, 6, 8, int(250 * a0)), outline=(200, 40, 50, int(255 * a0)), width=3)
        _texto(d, (cx, base + 30), dentro.upper(), fde, (230, 90, 90), "mm", 255 * a0, track=3)
        d.rectangle((cx - jw / 2, top, cx + jw / 2, base), outline=ORO_OSC + (int(255 * a0 * (1 - .8 * us)),), width=5)
        for k in range(7):
            x = cx - jw / 2 + k * jw / 6
            dx = us * (k - 3) * 60
            dy = us * (abs(k - 3) * 20 + 40)
            d.line((x + dx, top - dy, x + dx * 1.2, base - dy * .3), fill=ORO_OSC + (int(255 * a0 * (1 - .7 * us)),), width=5)
        u1 = _eo((dt - mk[1]) / 1.2)
        if u1 > 0:
            apag = 1 - .75 * us
            col = _mezcla(GRIS, ORO, apag)
            tr = top - 10
            alto = 230 * u1
            gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(gl).ellipse((cx - 300, tr - alto - 110, cx + 300, tr - alto * .2), fill=col + (int(70 * u1 * apag),))
            im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)))
            d = ImageDraw.Draw(im)
            d.line((cx, tr, cx, tr - alto), fill=col + (int(255 * u1),), width=14)
            for k in range(9):
                t = k / 8
                ang = math.radians(-165 + 150 * t)
                L = (90 + 60 * math.sin(t * 3.1)) * u1
                py = tr - alto * .55
                d.line((cx, py, cx + L * math.cos(ang) * 1.9, py + L * math.sin(ang) * 1.3), fill=col + (int(230 * u1),), width=6)
            _texto(d, (cx + 320, tr - alto * .7), arriba.upper(), far, col, "lm", 255 * _eo((dt - mk[1] - .6) / .5), track=3)
        u2 = _eo((dt - mk[2]) / .5)
        if u2 > 0:
            bx = cx + jw / 2 + 130
            d.polygon([(bx, top - 40), (bx + 16, top - 40), (bx + 10, base - 10), (bx + 6, base - 10)], fill=(20, 10, 10, int(255 * u2)), outline=(190, 40, 40, int(255 * u2)))
            _texto(d, (bx + 40, (top + base) / 2), carcelero, fca, PERGAMINO, "lm", 255 * u2)
        if us > 0:
            _texto(d, (ox, oy + 100), suelta.upper(), fsu, CARMIN, "mm", 255 * us, track=4)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def pruebas(objetos=(("Aojo de puñal negro", "oculta la verdad de la conspiración", None),
                     ("Armadura de Cuchillo Negro", "númenes vinculadas a la propia Márika", None),
                     ("Recuerdo de la Hoja Negra", "Aun así, ella lo traicionó", None)),
            centro="Márika", pregunta="¿Le robaron la Muerte… o se la hizo robar?", w=1600, h=720):
    """Tablero de pruebas. Marcas 0..n-1: cada objeto (icono + nombre + frase clave) aparece arriba · marca n: hilos rojos
    bajan de cada prueba al nodo `centro` con un «?» que late · marca n+1: `pregunta` abajo. Espera n+2 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    n = len(objetos)
    cw = (w - 140) / n
    fno = [_ajustar(tmp, o[0].upper(), "b", 30, cw - 50, 2) for o in objetos]
    ffr = [_ajustar(tmp, "«" + o[1] + "»", "i", 30, cw - 50, 3) for o in objetos]
    ics = [_icono(o[2], 140) for o in objetos]
    fce = fuente("b", 52)
    fpr = _ajustar(tmp, pregunta, "b", 46, w - 160, 1)[0]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        ncx, ncy = M + w / 2, M + h - 190
        u3 = _eo((dt - mk[n]) / .8)
        for i in range(n):
            ui = _eo((dt - mk[i]) / .5)
            if ui <= 0:
                continue
            cx = M + 70 + cw * (i + .5)
            y0 = M + 40
            d.rounded_rectangle((cx - cw / 2 + 16, y0, cx + cw / 2 - 16, y0 + 360), 14, fill=(20, 16, 12, int(240 * ui)), outline=ORO_OSC + (int(255 * ui),), width=3)
            if ics[i] is not None:
                im.alpha_composite(_con_alfa(ics[i], 255 * ui), (int(cx - ics[i].width / 2), int(y0 + 14)))
                d = ImageDraw.Draw(im)
            f_, ls = fno[i]
            yy = y0 + (178 if ics[i] is not None else 60)
            for j, ln in enumerate(ls):
                _texto(d, (cx, yy + j * f_.size * 1.1), ln, f_, ORO, "mm", 255 * ui, track=2)
            yy += len(ls) * f_.size * 1.1 + 16
            f2, l2 = ffr[i]
            for j, ln in enumerate(l2):
                _texto(d, (cx, yy + j * f2.size * 1.12), ln, f2, PERGAMINO, "mm", 255 * _eo((dt - mk[i] - .4) / .5))
            if u3 > 0:
                p0 = (cx, y0 + 362)
                p1 = (cx + (ncx - cx) * u3, p0[1] + (ncy - 62 - p0[1]) * u3)
                d.line((p0, p1), fill=CARMIN + (230,), width=4)
                d.ellipse((p0[0] - 8, p0[1] - 8, p0[0] + 8, p0[1] + 8), fill=CARMIN + (255,))
        if u3 > 0:
            late = .5 + .5 * math.sin(dt * 4)
            g = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(g).ellipse((ncx - 95, ncy - 95, ncx + 95, ncy + 95), fill=(200, 40, 50, int(90 * u3 * (.6 + .4 * late))))
            im.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
            d = ImageDraw.Draw(im)
            d.ellipse((ncx - 62, ncy - 62, ncx + 62, ncy + 62), fill=(16, 10, 10, int(250 * u3)), outline=CARMIN + (int(255 * u3),), width=4)
            _texto(d, (ncx, ncy), "?", fce, (240, 90, 90), "mm", 255 * u3)
            _texto(d, (ncx + 90, ncy), centro.upper(), fce, PERGAMINO, "lm", 255 * u3, track=5)
        _texto(d, (M + w / 2, M + h - 48), pregunta, fpr, CARMIN, "mm", 255 * _eo((dt - mk[n + 1]) / .5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def dos_muertes(izq=("Si nunca le diste raíces", "«¿Para matar a quién?»", "te desprecia"),
                der=("Si terminaste su misión", "«Perdóname, Márika»", "le pide perdón a ella"),
                remate="Cada jugador oyó una sola", titulo="Las dos muertes de Maliketh", w=1600, h=620):
    """Pantalla partida. Marca 0: mitad izquierda (condición, cita, lectura) · marca 1: mitad derecha y la izquierda se
    atenúa · marca 2: `remate` abajo y una línea dorada une las dos. Espera 3 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    half = w / 2 - 80
    ftit = _ajustar(tmp, titulo.upper(), "b", 40, w - 200, 1)[0]
    fco = _ajustar(tmp, max(izq[0], der[0], key=len).upper(), "b", 36, half - 40, 1)[0]
    fci = [_ajustar(tmp, s[1], "i", 48, half - 40, 2) for s in (izq, der)]
    fle = fuente("i", 40)   # 18-dic §R72: antes 32 y gris, ilegible en la hoja 640
    fre = _ajustar(tmp, remate, "b", 42, w - 200, 1)[0]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, M + 50), titulo.upper(), ftit, ORO, "mm", 255 * _eo(dt / .4), track=5)
        d.line((M + w / 2, M + 100, M + w / 2, M + h - 110), fill=ORO_OSC + (int(200 * _eo(dt / .4)),), width=3)
        for k, (s, (f_, ls)) in enumerate(zip((izq, der), fci)):
            uk = _eo((dt - mk[k]) / .5)
            if uk <= 0:
                continue
            aten = 1 - .25 * _eo((dt - mk[1]) / .6) if k == 0 else 1
            cx = M + w / 4 + k * w / 2
            col = (176, 198, 230) if k == 0 else ORO
            _texto(d, (cx, M + 150), s[0].upper(), fco, col, "mm", 255 * uk * aten, track=3)
            for j, ln in enumerate(ls):
                _texto(d, (cx, M + 270 + j * f_.size * 1.12 - (len(ls) - 1) * f_.size * .55), ln, f_, PERGAMINO, "mm", 255 * uk * aten)
            _texto(d, (cx, M + 404), s[2], fle, (240, 228, 205), "mm", 255 * _eo((dt - mk[k] - .6) / .5) * aten)
        ur = _eo((dt - mk[2]) / .5)
        if ur > 0:
            d.line((M + w / 4, M + 450, M + w / 4 + (w / 2) * ur, M + 450), fill=ORO + (220,), width=3)
            _texto(d, (M + w / 2, M + h - 52), remate, fre, CARMIN, "mm", 255 * ur, track=2)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ---------------------------------------------------------------- er_marika_atrocidades (1-dic-2026)
#   iris_doble(izq, der, rebano, sello, traduccion, iconos)   dos ojos (Gracia dorado / Ocultación negro) sobre un rebaño de
#                                                  encapuchados que se calma o se encoge de miedo; sello rojo con kanji
#   exterminio(titulo, filas, remate)              edicto en pergamino: cada sentencia se escribe y una pluma dorada la tacha;
#                                                  remate en carmín y cae el lacre dorado del Círculo
#   puerta_cuerpos(arriba, abajo, pregunta, icono) puerta de cuerpos humanos prensados que se levanta; luz dorada y una diosa
#   trenza(hebras, remate, icono)                  trenza dorada de tres hebras que se sueltan una por marca; la última en rojo
FRIO = (120, 150, 196)


def _f_cjk(tam):
    """Fuente con kanji (YuGothic negrita; Garamond no los tiene)."""
    k = ("cjk", tam)
    if k not in _fc:
        for r in ("C:/Windows/Fonts/YuGothB.ttc", "C:/Windows/Fonts/msjhbd.ttc", "C:/Windows/Fonts/msgothic.ttc"):
            try:
                _fc[k] = ImageFont.truetype(r, tam)
                break
            except OSError:
                continue
    return _fc[k]


def _icono_suave(ruta, lado, alto_max=None):
    """Como `_icono`, pero si el PNG no trae transparencia (fondo negro opaco) le pone una viñeta elíptica difuminada para
    que se funda con el panel; `alto_max` limita el alto."""
    ic = _icono(ruta, lado)
    if ic is None:
        return None
    if alto_max and ic.height > alto_max:
        k = alto_max / ic.height
        ic = ic.resize((max(1, int(ic.width * k)), int(alto_max)), Image.LANCZOS)
    if np.array(ic.split()[3]).min() >= 250:
        m = Image.new("L", ic.size, 0)
        ImageDraw.Draw(m).ellipse((ic.width * .08, ic.height * .04, ic.width * .92, ic.height * 1.02), fill=255)
        m = np.array(m.filter(ImageFilter.GaussianBlur(min(ic.size) * .07))).astype(np.float32)
        lum = np.array(ic.convert("L")).astype(np.float32)                 # llave de luminancia: el negro del fondo se va
        ic.putalpha(Image.fromarray((m * np.clip((lum - 6) / 30, 0, 1) ** .6).astype(np.uint8)))
    return ic


def _sello_kanji(txt, lado, semilla=5):
    """Sello (hanko) rojo cuadrado con los kanji en vertical, recortados en crema, y textura de tinta gastada."""
    rng = np.random.default_rng(semilla)
    s = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    ds.rounded_rectangle((4, 4, lado - 4, lado - 4), int(lado * .08), fill=(170, 28, 32, 250))
    ds.rounded_rectangle((int(lado * .08), int(lado * .08), lado - int(lado * .08), lado - int(lado * .08)), int(lado * .05),
                         outline=(240, 226, 200, 240), width=max(2, lado // 45))
    n = max(1, len(txt))
    zona = lado * .72
    f = _f_cjk(int(zona / n * .9))
    for k, c in enumerate(txt):
        ds.text((lado / 2, lado * .14 + zona * (k + .5) / n), c, font=f, fill=(240, 226, 200, 245), anchor="mm")
    ruido = Image.fromarray((rng.random((lado // 6, lado // 6)) * 255).astype(np.uint8)).resize((lado, lado), Image.BILINEAR)
    r = np.array(ruido).astype(np.float32) / 255
    a = np.array(s).astype(np.float32)
    a[..., 3] *= np.clip((r - .12) / .2, .25, 1.0)
    return Image.fromarray(a.astype(np.uint8))


def _encapuchado(d, x, base, s, col, a, encoge=0.0):
    """Figura encapuchada del rebaño (silueta rellena oscura con filete `col`): capucha en pico, hombros caídos y túnica
    que se abre; `encoge` 0..1 la agacha, la inclina y la estrecha (miedo)."""
    if a <= 2:
        return
    hy = s * (2.5 - .7 * encoge)
    ln = s * .45 * encoge
    perfil = ((0, .0), (.06, .2), (.16, .3), (.27, .32), (.36, .27), (.42, .4), (.5, .5), (.75, .56), (1, .66))
    der, izq = [], []
    for v, an in perfil:                                    # pico de la capucha -> cara -> hombros -> bajo de la túnica
        yy = base - hy * (1 - v)
        an = s * an * (1 - (.12 * encoge if v > .4 else 0))
        eje = x + ln * (1 - v) ** 1.5
        der.append((eje + an, yy))
        izq.append((eje - an, yy))
    poly = der + izq[::-1]
    fondo = _mezcla(col, (10, 8, 6), .6)
    d.polygon(poly, fill=fondo + (int(a),), outline=col + (int(a),))
    fx, fy = x + ln * .85 + s * .03, base - hy * .78
    d.ellipse((fx - s * .15, fy - s * .17, fx + s * .15, fy + s * .2), fill=(4, 3, 3, int(a)))
    for sg in (-1, 1):                                      # pliegues de la túnica
        d.line([(x + ln * .3 + sg * s * .14, base - hy * .45), (x + sg * s * .26, base - 2)], fill=col + (int(a * .5),), width=2)


def _ojo(im, cx, cy, abre, ic, oro, t, a, RX=230, RY=128, RI=116):
    """Ojo almendrado: los párpados se abren con `abre` (0..1); dentro, el iris (PNG real `ic` o por código) que deriva
    despacio; filete doble en el borde. `oro` True = dorado de la Gracia; False = negro con borde frío."""
    if a <= 2 or abre <= .01:
        return
    W, H = int(RX * 2 + 40), int(RY * 2 + 40)
    ox, oy = W / 2, H / 2
    capa = Image.new("RGBA", (W, H), (14, 11, 8, 255) if oro else (5, 6, 9, 255))
    dc = ImageDraw.Draw(capa)
    ix, iy = ox + RX * .07 * math.sin(t * .45), oy + RY * .07 * math.sin(t * .31 + 1)
    if ic is not None:
        capa.alpha_composite(ic, (int(ix - ic.width / 2), int(iy - ic.height / 2)))
    else:
        for k in range(26, 0, -1):
            r = RI * k / 26
            u = 1 - k / 26
            c = _mezcla((96, 62, 22), (255, 214, 128), u ** .6) if oro else _mezcla((44, 58, 80), (3, 3, 5), u ** .5)
            dc.ellipse((ix - r, iy - r, ix + r, iy + r), fill=c + (255,))
        for j in range(72):
            g = 2 * math.pi * j / 72 + .03 * math.sin(j * 7)
            r0, r1 = RI * (.22 + .1 * (j % 3) / 3), RI * (.92 - .08 * (j % 4) / 4)
            dc.line([(ix + r0 * math.cos(g), iy + r0 * math.sin(g)), (ix + r1 * math.cos(g), iy + r1 * math.sin(g))],
                    fill=((255, 236, 180, 70) if oro else (120, 150, 196, 40)), width=1)
        dc.ellipse((ix - RI, iy - RI, ix + RI, iy + RI), outline=((70, 44, 14, 255) if oro else (120, 150, 196, 200)), width=4)
        dc.ellipse((ix - RI * .085, iy - RI * .64, ix + RI * .085, iy + RI * .64), fill=(3, 2, 2, 255))
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ry = RY * abre
    up = [(ox + x, oy - ry * (1 - (x / RX) ** 2)) for x in np.linspace(-RX, RX, 48)]
    lo = [(ox + x, oy + ry * (1 - (x / RX) ** 2)) for x in np.linspace(RX, -RX, 48)]
    ImageDraw.Draw(sombra).line(up, fill=(0, 0, 0, 200), width=22)
    capa.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(9)))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(up + lo, fill=int(a))
    capa.putalpha(m)
    if not oro:                                             # anillo frío que perfila el iris negro
        ani = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ani).ellipse((ix - RI, iy - RI, ix + RI, iy + RI), outline=FRIO + (150,), width=4)
        ani = _brillo(ani, 6, 1.0)
        ani.putalpha(Image.fromarray(np.minimum(np.array(ani.split()[3]), np.array(m))))
        capa.alpha_composite(ani)
    im.alpha_composite(capa, (int(cx - ox), int(cy - oy)))
    col = ORO if oro else FRIO
    lin = Image.new("RGBA", (W + 40, H + 80), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lin)
    o2 = (20, 40)
    dl.line([(p[0] + o2[0], p[1] + o2[1]) for p in up], fill=col + (int(a),), width=4)
    dl.line([(p[0] + o2[0], p[1] + o2[1]) for p in lo], fill=col + (int(a),), width=4)
    for sg in (-1, 1):
        arco = [(ox + o2[0] + x * 1.07, oy + o2[1] + sg * (ry * 1.22 + 6) * (1 - (x / RX) ** 2)) for x in np.linspace(-RX * .8, RX * .8, 30)]
        dl.line(arco, fill=col + (int(a * .45),), width=2)
    im.alpha_composite(lin, (int(cx - ox - o2[0]), int(cy - oy - o2[1])))


def iris_doble(izq=("Iris de la Gracia", "calmar los temores de su rebaño"),
               der=("Iris de la Ocultación", "intensificar los temores de su rebaño"), rebano=14, sello="欺瞞",
               traduccion="Era un engaño. Y por eso era eficaz.", iconos=(None, None), w=1600, h=720):
    """Dos ojos grandes sobre un rebaño de encapuchados. Marca 0: se abre el iris dorado (`izq`; un cono de luz cálida cae
    sobre el rebaño, que aparece quieto y en tono cálido) · marca 1: se abre el iris negro de halo frío (`der`) y la mitad
    del rebaño que queda bajo él se enfría, se encoge y tiembla · marca 2: cae el sello rojo con `sello` (kanji) entre los
    dos ojos y `traduccion` se escribe letra a letra abajo. `iconos` = PNG reales de los iris (opcional). Espera 3 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    half = w / 2 - 120
    fno = _ajustar(tmp, max(izq[0], der[0], key=len).upper(), "b", 40, half, 1)[0]
    fsb = _ajustar(tmp, max(izq[1], der[1], key=len), "i", 34, half, 1)[0]
    ftr = _ajustar(tmp, traduccion, "i", 46, w - 220, 1)[0]
    RX, RY, RI = 230, 128, 116
    ics = [_icono(r, int(RI * 2.12)) if r else None for r in iconos]
    sel = _sello_kanji(sello, 178)
    rng = np.random.default_rng(11)
    ovejas = []
    for i in range(rebano):
        x = 150 + (w - 300) * (i + .5) / rebano + rng.uniform(-12, 12)
        ovejas.append((x, i % 2, rng.uniform(0, 6.28)))
    FRIO_TXT = (176, 196, 226)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        ojos = [(M + w * .25, M + 200), (M + w * .75, M + 200)]
        base = M + 616
        u0 = _eo((dt - mk[0]) / .8)
        u1 = _eo((dt - mk[1]) / .8)
        # halos y conos de luz
        g = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dg = ImageDraw.Draw(g)
        if u0 > 0:
            (x, y), late = ojos[0], .85 + .15 * math.sin(dt * 1.6)
            dg.ellipse((x - RX * 1.2, y - RY * 1.7, x + RX * 1.2, y + RY * 1.7), fill=(230, 180, 80, int(100 * u0 * late)))
            dg.polygon([(x - 90, y + RY), (x + 90, y + RY), (x + w * .25 - 40, base + 10), (x - w * .25 + 40, base + 10)],
                       fill=(230, 180, 90, int(34 * u0 * late)))
        if u1 > 0:
            (x, y), late = ojos[1], .8 + .2 * math.sin(dt * 2.3 + 1)
            dg.ellipse((x - RX * 1.18, y - RY * 1.65, x + RX * 1.18, y + RY * 1.65), outline=FRIO + (int(150 * u1 * late),), width=26)
            dg.polygon([(x - 90, y + RY), (x + 90, y + RY), (x + w * .25 - 40, base + 10), (x - w * .25 + 40, base + 10)],
                       fill=(70, 96, 150, int(40 * u1 * late)))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(34)))
        for k, (x, y) in enumerate(ojos):
            uk = u0 if k == 0 else u1
            if uk > 0:
                _ojo(im, x, y, _eo((dt - mk[k]) / .7), ics[k], k == 0, dt + k * 2, 255 * min(1, uk * 1.5), RX, RY, RI)
        d = ImageDraw.Draw(im)
        for k, ((x, y), s) in enumerate(zip(ojos, (izq, der))):
            uk = _eo((dt - mk[k] - .3) / .5)
            _texto(d, (x, y + RY + 52), s[0].upper(), fno, ORO if k == 0 else FRIO_TXT, "mm", 255 * uk, track=3)
            _texto(d, (x, y + RY + 98), s[1], fsb, PERGAMINO, "mm", 235 * _eo((dt - mk[k] - .6) / .5))
        # rebaño
        fl = Image.new("RGBA", im.size, (0, 0, 0, 0))
        df = ImageDraw.Draw(fl)
        for fila in (1, 0):
            for i, (x0, fi, ph) in enumerate(ovejas):
                if fi != fila:
                    continue
                ua = _eo((dt - mk[0] - .4 - .04 * i) / .6)
                if ua <= 0:
                    continue
                x = M + x0
                frio = x > M + w / 2
                uc = _eo((dt - mk[1] - .4 - .05 * abs(x - M - w / 2) / 90) / .9) if frio else 0.0
                col = _mezcla(_mezcla(PERGAMINO, AMBAR, .45), FRIO, uc)
                tiembla = 3.2 * uc * math.sin(dt * 37 + ph) + 1.2 * uc * math.sin(dt * 23 + ph * 2)
                s = 40 if fila == 0 else 33
                by = base - (0 if fila == 0 else 30)
                af = 255 * ua * (1 if fila == 0 else .8)
                df.ellipse((x - s * .9, by - 6, x + s * .9, by + 8), fill=(0, 0, 0, int(af * .5)))
                _encapuchado(df, x + tiembla, by, s, col, af, uc)
        im.alpha_composite(_brillo(fl, 7, .7))
        # sello y traducción
        us = _eo((dt - mk[2]) / .35)
        if us > 0:
            cx, cy = M + w / 2, M + 200
            gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(gl).rounded_rectangle((cx - 110, cy - 110, cx + 110, cy + 110), 20,
                                                 fill=(200, 30, 36, int(90 * us * (.75 + .25 * math.sin(dt * 2.5)))))
            im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(28)))
            esc = 1 + .9 * (1 - us)
            ss = sel.resize((int(sel.width * esc), int(sel.height * esc)), Image.BICUBIC).rotate(-7, expand=True, resample=Image.BICUBIC)
            im.alpha_composite(_con_alfa(ss, 255 * us), (int(cx - ss.width / 2), int(cy - ss.height / 2)))
            ut = dt - mk[2] - .45
            if ut > 0:
                d = ImageDraw.Draw(im)
                _texto(d, (M + w / 2, M + h - 48), traduccion[:int(ut * 30)], ftr, PERGAMINO, "mm", 255)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _circulo_elden(d, cx, cy, r, color, a, ancho=3):
    """El Círculo de Elden esquemático: anillos apilados de distinto radio y el eje vertical que los atraviesa."""
    if a <= 2:
        return
    c = color + (int(a),)
    for oy, rr in ((0, 1.0), (.3, .7), (.52, .46), (-.42, .36)):
        d.ellipse((cx - r * rr, cy + r * oy - r * rr, cx + r * rr, cy + r * oy + r * rr), outline=c, width=ancho)
    d.arc((cx - r * 1.25, cy - r * .2, cx + r * 1.25, cy + r * 2.3), 200, 340, fill=c, width=ancho)
    d.line([(cx, cy - r * 1.3), (cx, cy + r * 1.35)], fill=c, width=ancho)


def _lacre(lado, semilla=9):
    """Sello de lacre dorado del Círculo: disco de borde irregular, cara abombada, anillo y emblema en bajorrelieve."""
    rng = np.random.default_rng(semilla)
    S = lado
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, R = S / 2, S * .44
    pts = []
    for k in range(40):
        t = 2 * math.pi * k / 40
        rr = R * (1 + .05 * math.sin(t * 5 + 1) + rng.uniform(-.03, .03))
        pts.append((c + rr * math.cos(t), c + rr * math.sin(t)))
    d.polygon(pts, fill=(150, 112, 48, 255))
    for k in range(14):
        u = k / 14
        rr = R * (.95 - .55 * u)
        col = _mezcla((170, 130, 58), (246, 214, 140), u)
        d.ellipse((c - rr - R * .12 * u, c - rr - R * .14 * u, c + rr - R * .12 * u, c + rr - R * .14 * u), fill=col + (255,))
    d.ellipse((c - R * .8, c - R * .8, c + R * .8, c + R * .8), outline=(120, 88, 36, 255), width=max(2, S // 60))
    d.ellipse((c - R * .8 + 3, c - R * .8 + 3, c + R * .8 + 3, c + R * .8 + 3), outline=(250, 226, 160, 140), width=2)
    _circulo_elden(d, c + 2, c - R * .05 + 2, R * .42, (250, 228, 170), 150, max(2, S // 70))
    _circulo_elden(d, c, c - R * .05, R * .42, (104, 74, 28), 255, max(2, S // 70))
    return im


def _pluma(d, tx, ty, L, a, ang=-58):
    """Pluma dorada de escribir con la punta en (tx, ty): cañón, plumón asimétrico con barbas y plumín oscuro."""
    if a <= 2:
        return
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    nx, ny = -uy, ux
    P = lambda s, o: (tx + ux * s * L + nx * o * L, ty + uy * s * L + ny * o * L)
    izq, der = [], []
    for v in np.linspace(.24, 1.0, 22):
        k = math.sin(math.pi * (v - .24) / .76) ** .7
        izq.append(P(v, -.15 * k))
        der.append(P(v, .09 * k))
    d.polygon(izq + der[::-1], fill=(222, 188, 112, int(a)), outline=(112, 80, 30, int(a)))
    for v in np.linspace(.3, .95, 12):
        k = math.sin(math.pi * (v - .24) / .76) ** .7
        d.line([P(v, 0), P(v + .07, -.14 * k)], fill=(150, 112, 50, int(a * .7)), width=1)
        d.line([P(v, 0), P(v + .06, .08 * k)], fill=(150, 112, 50, int(a * .6)), width=1)
    d.line([P(.03, 0), P(1.04, 0)], fill=(96, 68, 26, int(a)), width=3)
    d.polygon([P(0, 0), P(.12, -.022), P(.12, .022)], fill=(40, 30, 20, int(a)))


def _romano(n):
    return ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII")[n - 1] if 0 < n <= 12 else str(n)


def exterminio(titulo="Por la perfección de la Orden Dorada", filas=("Quienes viven en la muerte",
               "Esqueletos que se levantan", "Los que tocaron la raíz", "Los que no encajan"), remate="Hasta el último",
               w=1240, h=None):
    """Edicto en pergamino con el Círculo de Elden en la cabecera. Marcas 0..n-1: la sentencia k (numeral romano + texto)
    se escribe a pluma letra a letra y la pluma dorada la tacha con una raya gruesa de tinta carmín · marca n: `remate` en
    carmín grande y el lacre dorado del Círculo cae al pie. Espera n+1 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    n = len(filas)
    x0r, x1r, pad = 60, w - 60, 90
    anch_t, T = x1r - x0r - 2 * pad, titulo.upper()
    ftit, ltit = None, [T]
    for t in range(46, 37, -2):                             # una línea si cabe sin bajar mucho el cuerpo
        if _ancho(tmp, T, fuente("b", t), 4) <= anch_t:
            ftit = fuente("b", t)
            break
    if ftit is None:                                        # si no, dos líneas equilibradas (nada de palabra huérfana)
        ftit, pal = fuente("b", 46), T.split()
        cortes = [(" ".join(pal[:i]), " ".join(pal[i:])) for i in range(1, len(pal))] or [(T, "")]
        ltit = [x for x in min(cortes, key=lambda c: max(_ancho(tmp, c[0], ftit, 4), _ancho(tmp, c[1], ftit, 4))) if x]
    fnu = fuente("b", 34)
    ffi = [_ajustar(tmp, s, "i", 50, x1r - x0r - 2 * pad - 90, 1)[0] for s in filas]
    fre = fuente("b", 76)
    while fre.size > 30 and _ancho(tmp, remate.upper(), fre, 6) > (x1r - x0r) - 2 * pad - 250:
        fre = fuente("b", fre.size - 4)
    RH = 84
    cab = 120 + len(ltit) * int(ftit.size * 1.12) + 44
    banda = 230
    h = h or int(30 + cab + n * RH + banda + 30)
    y0r, y1r = 30, h - 30
    lac = _lacre(220)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        bob = 2 * math.sin(dt * 1.3)
        X0, X1, Y0, Y1 = M + x0r, M + x1r, M + y0r + bob, M + y1r + bob
        pap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dp = ImageDraw.Draw(pap)
        dp.rounded_rectangle((X0, Y0, X1, Y1), 8, fill=(216, 200, 160, 255))
        sm = Image.new("RGBA", im.size, (0, 0, 0, 0))                  # bordes tostados del pergamino
        ImageDraw.Draw(sm).rounded_rectangle((X0, Y0, X1, Y1), 8, outline=(120, 84, 40, 150), width=26)
        pap.alpha_composite(sm.filter(ImageFilter.GaussianBlur(14)))
        papel = pap
        pap = Image.new("RGBA", im.size, (0, 0, 0, 0))          # tinta en su capa (dibujar con alfa sobre el papel lo agujerea)
        dp = ImageDraw.Draw(pap)
        dp.rectangle((X0 + 18, Y0 + 18, X1 - 18, Y1 - 18), outline=ORO_OSC + (200,), width=2)
        dp.rectangle((X0 + 26, Y0 + 26, X1 - 26, Y1 - 26), outline=ORO_OSC + (110,), width=1)
        cx = (X0 + X1) / 2
        _circulo_elden(dp, cx, Y0 + 66, 30, ORO_OSC, 255, 3)
        for j, ln in enumerate(ltit):
            _texto(dp, (cx, Y0 + 138 + j * int(ftit.size * 1.12)), ln, ftit, TINTA, "mm", 255, track=4, sombra=False)
        _filete(dp, cx, Y0 + cab - 18, (X1 - X0) * .32, color=ORO_OSC)
        pluma = None
        for k, s in enumerate(filas):
            ue = dt - mk[k]
            if ue <= 0:
                continue
            yc = Y0 + cab + k * RH + RH / 2
            xn, xt = X0 + pad, X0 + pad + 90
            _texto(dp, (xn + 40, yc), _romano(k + 1) + ".", fnu, ORO_OSC, "rm", 255 * _eo(ue / .3), sombra=False)
            tesc = max(.6, len(s) * .035)
            nv = int(len(s) * min(1, ue / tesc) + .999)
            _texto(dp, (xt, yc), s[:nv], ffi[k], TINTA, "lm", 255, sombra=False)
            tw = dp.textlength(s, font=ffi[k])
            ut = _eo((ue - tesc - .15) / .55)
            if ut > 0:
                xa, xb = xt - 16, xt + tw + 16
                xe = xa + (xb - xa) * ut
                pts = [(x, yc + 3 + 2.5 * math.sin(x / 37 + k * 2)) for x in np.arange(xa, xe, 6)] + [(xe, yc + 3 + 2.5 * math.sin(xe / 37 + k * 2))]
                if len(pts) > 1:
                    dp.line(pts, fill=(150, 26, 30, 235), width=10, joint="curve")
                    dp.line([(p[0], p[1] - 2) for p in pts], fill=(178, 44, 44, 255), width=3)
            if ue < tesc:
                pluma = (xt + dp.textlength(s[:nv], font=ffi[k]), yc + 10 + 3 * math.sin(dt * 22), 1.0)
            elif ut < 1:
                pluma = (xt - 16 + (tw + 32) * ut, yc + 3, 1.0)
            elif ue < tesc + .7 + .6:
                v = _eo((ue - tesc - .7) / .6)
                pluma = (xt + tw + 16 + 30 * v, yc + 3 - 40 * v, 1 - v)
        papel.alpha_composite(pap)
        if pluma:
            pl = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _pluma(ImageDraw.Draw(pl), pluma[0], pluma[1], 190, 255)
            sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _pluma(ImageDraw.Draw(sh), pluma[0] + 10, pluma[1] + 12, 190, 255)
            sh = _con_alfa(sh.filter(ImageFilter.GaussianBlur(5)), 70)
            sh.alpha_composite(pl)
            papel.alpha_composite(_con_alfa(sh, 255 * pluma[2]))
        pap = papel
        dp = ImageDraw.Draw(pap)
        ur = _eo((dt - mk[n]) / .45)
        yb = Y1 - 30 - banda / 2
        if ur > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (X0 + pad - 10 + 30 * (1 - ur), yb), remate.upper(), fre, CARMIN, "lm", 255 * ur, track=6, sombra=False)
            pap.alpha_composite(t2)
        ul = _eo((dt - mk[n] - .35) / .35)
        if ul > 0:
            lx, ly = X1 - pad - 90, yb
            uo = _eo((dt - mk[n] - .7) / .6)
            if ul >= 1 and uo < 1:                              # onda del golpe sobre el papel
                ra = 104 + 46 * uo
                on = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(on).ellipse((lx - ra, ly - ra, lx + ra, ly + ra), outline=(120, 84, 40, int(110 * (1 - uo))), width=3)
                pap.alpha_composite(on)
            sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(sh).ellipse((lx - 92, ly - 84, lx + 100, ly + 104), fill=(60, 40, 20, int(110 * ul)))
            pap.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
            esc = 1 + .8 * (1 - ul)
            ll = lac.resize((int(lac.width * esc), int(lac.height * esc)), Image.BICUBIC).rotate(-12 + 6 * (1 - ul), expand=True, resample=Image.BICUBIC)
            pap.alpha_composite(_con_alfa(ll, 255 * ul), (int(lx - ll.width / 2), int(ly - ll.height / 2)))
            if ul >= 1:                                         # destello que recorre el lacre
                fase = ((dt - mk[n]) * .5) % 1
                gx = lx - 100 + 200 * fase
                bri = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(bri).polygon([(gx - 14, ly - 90), (gx + 14, ly - 90), (gx - 16, ly + 90), (gx - 44, ly + 90)],
                                            fill=(255, 244, 200, 90))
                m = Image.new("L", im.size, 0)
                ImageDraw.Draw(m).ellipse((lx - 88, ly - 88, lx + 88, ly + 88), fill=255)
                bri.putalpha(Image.fromarray(np.minimum(np.array(bri.split()[3]), np.array(m))))
                pap.alpha_composite(bri.filter(ImageFilter.GaussianBlur(4)))
        uabre = _eo(dt / .55)
        if uabre < 1:
            msk = Image.new("L", im.size, 0)
            ImageDraw.Draw(msk).rectangle((0, 0, im.width, Y0 + (Y1 - Y0 + 12) * uabre), fill=255)
            pap.putalpha(Image.fromarray(np.minimum(np.array(pap.split()[3]), np.array(msk))))
        im.alpha_composite(_con_alfa(pap, a0))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _humano(d, x, y, s, ang, pose, col, extra=0):
    """Cuerpo humano esquemático girado `ang` (cabeza, torso, brazos y piernas con codo/rodilla); `pose` = 8 ángulos.
    `extra` engorda todos los trazos (para el contorno oscuro, que se pinta antes)."""
    ca, sa = math.cos(ang), math.sin(ang)

    def P(px, py):
        return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)

    def bola(p, r):
        d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)

    def seg(p0, p1, g0, g1):                            # trazo que se afina (músculo -> muñeca/tobillo)
        q0, q1 = P(*p0), P(*p1)
        r0, r1 = (g0 * s + extra) / 2, (g1 * s + extra) / 2
        dx, dy = q1[0] - q0[0], q1[1] - q0[1]
        nn = math.hypot(dx, dy) or 1
        nx, ny = -dy / nn, dx / nn
        d.polygon([(q0[0] + nx * r0, q0[1] + ny * r0), (q1[0] + nx * r1, q1[1] + ny * r1),
                   (q1[0] - nx * r1, q1[1] - ny * r1), (q0[0] - nx * r0, q0[1] - ny * r0)], fill=col)
        bola(q0, r0)
        bola(q1, r1)

    def rot(o, L, a_):
        return (o[0] + L * math.cos(a_), o[1] + L * math.sin(a_))

    for sg, (a1, a2) in ((-1, pose[0:2]), (1, pose[2:4])):
        hom = (sg * .27, -.93)
        codo = rot(hom, .5, a1)
        mano = rot(codo, .44, a2)
        seg(hom, codo, .23, .17)
        seg(codo, mano, .16, .11)
        bola(P(*rot(codo, .5, a2)), .08 * s + extra / 2)
    for sg, (a1, a2) in ((-1, pose[4:6]), (1, pose[6:8])):
        cad = (sg * .14, -.08)
        rod = rot(cad, .58, a1)
        pie = rot(rod, .54, a2)
        seg(cad, rod, .3, .19)
        seg(rod, pie, .18, .12)
        seg(pie, rot(pie, .16, a2 + 1.4 * sg), .1, .08)
    seg((0, -.92), (0, -.55), .58, .44)                 # pecho -> cintura -> cadera
    seg((0, -.55), (0, -.12), .36, .44)
    seg((0, -1.0), (0, -1.16), .16, .15)                # cuello
    q = P(0, -1.36)
    rx, ry = .2 * s + extra / 2, .25 * s + extra / 2
    cab = []
    for k in range(16):
        t = 2 * math.pi * k / 16
        ex, ey = rx * math.cos(t), ry * math.sin(t)
        cab.append((q[0] + ex * ca - ey * sa, q[1] + ex * sa + ey * ca))
    d.polygon(cab, fill=col)


def _diosa(d, cx, base, alto, col, fondo, a):
    """Silueta femenina por código: melena larga, brazos abiertos en alto y falda que se abre hasta el suelo."""
    if a <= 2:
        return
    c, f = col + (int(a),), fondo + (int(a),)
    k = alto
    hx, hy = cx, base - k * .88
    pelo = [(hx - k * .07, hy - k * .02), (hx - k * .12, hy + k * .2), (hx - k * .1, hy + k * .42), (hx, hy + k * .36),
            (hx + k * .1, hy + k * .42), (hx + k * .12, hy + k * .2), (hx + k * .07, hy - k * .02)]
    d.polygon(pelo, fill=f, outline=c)
    for sg in (-1, 1):
        d.line([(hx + sg * k * .06, hy + k * .14), (hx + sg * k * .26, hy + k * .02), (hx + sg * k * .42, hy - k * .1)], fill=c, width=max(3, int(k * .035)))
    cuerpo = [(hx - k * .07, hy + k * .1), (hx - k * .05, hy + k * .36), (hx - k * .24, base), (hx + k * .24, base),
              (hx + k * .05, hy + k * .36), (hx + k * .07, hy + k * .1)]
    d.polygon(cuerpo, fill=f, outline=c)
    d.ellipse((hx - k * .06, hy - k * .08, hx + k * .06, hy + k * .07), fill=f, outline=c, width=2)


def puerta_cuerpos(arriba="La cuna de un dios", abajo="Innumerables cuerpos prensados y fundidos",
                   pregunta="¿Un dios que conocemos demasiado bien?", icono=None, w=1500, h=900, semilla=4):
    """Una puerta hecha de cuerpos humanos apilados y fundidos en piedra gris-ocre (relieve). Marca 0: las dos columnas
    se levantan desde el suelo y cierran el arco por arriba; `arriba` encima y `abajo` al pie · marca 1: luz dorada en
    el hueco de la puerta, el borde interior de los cuerpos se ilumina y aparece una figura sobre el arco (`icono` PNG
    real, o una silueta femenina por código) · marca 2: `pregunta` en dorado abajo. Espera 3 marcas."""
    rng = np.random.default_rng(semilla)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    far = _ajustar(tmp, arriba.upper(), "b", 46, w - 200, 1)[0]
    fab = _ajustar(tmp, abajo, "i", 38, w - 200, 1)[0]
    fpr = _ajustar(tmp, pregunta, "b", 48, w - 200, 1)[0]
    Ro, Ri, Ryo, Ryi = 390, 215, 260, 165
    GW, GH = 2 * Ro + 120, 550
    gcx, top_l = GW / 2, 30
    ys = top_l + Ryo
    gb = ys + 215                                       # local: centro, cima del arco, arranque del arco, suelo

    def dentro(x, y):
        dx = x - gcx
        if y >= ys:
            return Ri <= abs(dx) <= Ro and y <= gb
        return (dx / Ro) ** 2 + ((y - ys) / Ryo) ** 2 <= 1 and (dx / Ri) ** 2 + ((y - ys) / Ryi) ** 2 >= 1

    def orden_de(x, y):
        if y >= ys:
            return .55 * (gb - y) / (gb - ys)
        th = math.atan2(ys - y, abs(x - gcx) * Ryo / Ro)
        return .55 + .45 * th / (math.pi / 2)

    def pose():
        br = [rng.uniform(-math.pi, math.pi) for _ in range(2)]
        pi_ = [rng.uniform(.9, 2.3) for _ in range(2)]
        return [br[0], br[0] + rng.uniform(-1.4, 1.4), br[1], br[1] + rng.uniform(-1.4, 1.4),
                pi_[0], pi_[0] + rng.uniform(-.9, .9), pi_[1], pi_[1] + rng.uniform(-.9, .9)]

    cuerpos = []
    while len(cuerpos) < 55:                             # relleno del fondo: más pequeño y en sombra
        x, y = rng.uniform(gcx - Ro, gcx + Ro), rng.uniform(top_l, gb)
        if dentro(x, y):
            cuerpos.append((orden_de(x, y), 0, x, y, rng.uniform(26, 32), rng.uniform(-math.pi, math.pi), pose(), -1.6))
    for sg in (-1, 1):                                  # columnas: cuerpos tumbados apilados como sillares
        y, fila = gb - 24, 0
        while y > ys - 20:
            xc = gcx + sg * (Ri + Ro) / 2 + rng.uniform(-18, 18)
            ang = math.pi / 2 * rng.choice((-1, 1)) + rng.uniform(-.35, .35)
            cuerpos.append((orden_de(xc, y), 1, xc, y, rng.uniform(37, 43), ang, pose(), rng.uniform(-.6, 1)))
            if fila % 2:
                xx = gcx + sg * (Ri + 22 if rng.random() < .5 else Ro - 22)
                cuerpos.append((orden_de(xx, y), 1, xx, y - 10, rng.uniform(30, 35), rng.uniform(-.5, .5) + math.pi * rng.integers(2), pose(), rng.uniform(-.6, 1)))
            y -= rng.uniform(36, 44)
            fila += 1
    for frac in (.28, .74):                             # arco: dos anillos de cuerpos tendidos a lo largo de la curva
        rx, ry = Ri + (Ro - Ri) * frac, Ryi + (Ryo - Ryi) * frac
        L_arco = math.pi * (rx + ry) / 2
        m_ = int(L_arco / 74)
        for j in range(m_):
            ph = math.pi * (j + .5) / m_ + rng.uniform(-.04, .04)
            x, y = gcx + rx * math.cos(ph), ys - ry * math.sin(ph)
            tx, ty = -rx * math.sin(ph), -ry * math.cos(ph)
            ang = math.atan2(tx, -ty) + math.pi * rng.integers(2) + rng.uniform(-.3, .3)
            cuerpos.append((orden_de(x, y), 1, x, y, rng.uniform(34, 40), ang, pose(), rng.uniform(-.6, 1)))
    cuerpos.sort(key=lambda c: (c[1], c[0]))
    yy0, xx0 = np.mgrid[0:GH, 0:GW].astype(np.float32)
    o_col = .55 * (gb - yy0) / (gb - ys)
    o_arc = .55 + .45 * np.arctan2(ys - yy0, np.abs(xx0 - gcx) * Ryo / Ro) / (math.pi / 2)
    o_px = np.clip(np.where(yy0 >= ys, o_col, o_arc) * 250, 0, 250)
    masa = Image.new("L", (GW, GH), 0)                  # masa de piedra oscura en la que van incrustados los cuerpos
    dm = ImageDraw.Draw(masa)
    dm.ellipse((gcx - Ro + 14, ys - Ryo + 14, gcx + Ro - 14, ys + Ryo - 14), fill=255)
    dm.rectangle((gcx - Ro + 14, ys, gcx + Ro - 14, gb), fill=255)
    dm.ellipse((gcx - Ri - 6, ys - Ryi - 6, gcx + Ri + 6, ys + Ryi + 6), fill=0)
    dm.rectangle((gcx - Ri - 6, ys, gcx + Ri + 6, GH), fill=0)
    masa = np.array(masa.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255
    base_rgb = np.dstack([np.full((GH, GW), v, np.float32) for v in (58, 50, 40)]) + rng.normal(0, 6, (GH, GW, 1))
    piedra = Image.fromarray(np.dstack([np.clip(base_rgb, 0, 255), masa * 255]).astype(np.uint8))
    ordm = Image.fromarray(np.where(masa > .02, o_px, 255).astype(np.uint8))
    dpi, dor = ImageDraw.Draw(piedra), ImageDraw.Draw(ordm)
    for (o, capa_, x, y, s, ang, pz, var) in cuerpos:
        r_ = int(min(250, o * 250))
        _humano(dpi, x, y, s, ang, pz, (40, 34, 27, 255), extra=6)
        _humano(dor, x, y, s, ang, pz, r_, extra=6)
        k_ = 1 + .1 * var
        _humano(dpi, x, y, s, ang, pz, (int(152 * k_), int(139 * k_), int(113 * k_), 255))
    clip = Image.new("L", (GW, GH), 0)
    dc = ImageDraw.Draw(clip)
    dc.ellipse((gcx - Ro - 12, ys - Ryo - 12, gcx + Ro + 12, ys + Ryo + 12), fill=255)
    dc.rectangle((gcx - Ro - 12, ys, gcx + Ro + 12, gb + 2), fill=255)
    dc.ellipse((gcx - Ri + 10, ys - Ryi + 10, gcx + Ri - 10, ys + Ryi - 10), fill=0)
    dc.rectangle((gcx - Ri + 10, ys, gcx + Ri - 10, GH), fill=0)
    dc.rectangle((0, gb + 3, GW, GH), fill=0)
    clip = clip.filter(ImageFilter.GaussianBlur(2))
    hueco = Image.new("L", (GW, GH), 0)
    dh = ImageDraw.Draw(hueco)
    dh.ellipse((gcx - Ri, ys - Ryi, gcx + Ri, ys + Ryi), fill=255)
    dh.rectangle((gcx - Ri, ys, gcx + Ri, gb), fill=255)
    A = np.array(piedra).astype(np.float32)
    alfa = np.minimum(A[..., 3], np.array(clip).astype(np.float32))
    L = A[..., :3].mean(axis=2)
    Lb = np.array(Image.fromarray(L.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32)
    gx = np.zeros_like(Lb)
    gy = np.zeros_like(Lb)
    gx[:, 1:-1] = Lb[:, 2:] - Lb[:, :-2]
    gy[1:-1, :] = Lb[2:, :] - Lb[:-2, :]
    luz_rel = np.clip(-(gx + gy) * .7, -70, 70)
    yy = np.linspace(0, 1, GH)[:, None]
    grano = rng.normal(0, 7, (GH, GW))
    rgb = A[..., :3] * (1.12 - .38 * yy)[..., None] + luz_rel[..., None] + grano[..., None]
    rim = np.array(hueco.filter(ImageFilter.GaussianBlur(26))).astype(np.float32) / 255
    rim = np.clip(rim * 2.2, 0, 1)
    lit = rgb + rim[..., None] * np.array((150, 110, 30), np.float32) * (L[..., None] / 160)
    piedra_rgb = np.clip(rgb, 0, 255).astype(np.uint8)
    piedra_lit = np.clip(lit, 0, 255).astype(np.uint8)
    ordf = np.array(ordm).astype(np.float32)
    hu = np.array(hueco).astype(np.float32) / 255
    luz = np.zeros((GH, GW, 4), np.uint8)
    yy2, xx2 = np.mgrid[0:GH, 0:GW]
    nucleo = np.exp(-(((xx2 - gcx) / (Ri * 1.05)) ** 2 + ((yy2 - (gb - 40)) / 320.0) ** 2))
    rayos = .9 + .1 * np.sin((xx2 - gcx) / 13.0 + np.sin((xx2 - gcx) / 41.0) * 2.0)
    luz[..., 0] = np.clip(236 + 19 * nucleo, 0, 255).astype(np.uint8)
    luz[..., 1] = np.clip(160 + 80 * nucleo, 0, 255).astype(np.uint8)
    luz[..., 2] = np.clip(70 + 150 * nucleo ** 2, 0, 255).astype(np.uint8)
    luz[..., 3] = np.clip(hu * (95 + 150 * nucleo) * rayos, 0, 255).astype(np.uint8)
    luz_in = Image.fromarray(luz)
    spill = Image.new("RGBA", (GW, GH), (0, 0, 0, 0))
    spill.putalpha(hueco.filter(ImageFilter.GaussianBlur(60)).point(lambda v: int(v * .75)))
    spill = Image.composite(Image.new("RGBA", (GW, GH), (240, 180, 80, 255)), spill, spill.split()[3])
    luz_img = Image.new("RGBA", (GW, GH), (0, 0, 0, 0))
    luz_img.alpha_composite(spill)
    luz_img.alpha_composite(luz_in)
    ic = _icono_suave(icono, 300, alto_max=170) if icono else None
    polvo = [(rng.uniform(-Ro, Ro), rng.uniform(0, 1), rng.uniform(.5, 1.5), rng.uniform(0, 6.28)) for _ in range(36)]
    motas = [(rng.uniform(-Ri * .9, Ri * .9), rng.uniform(0, 1), rng.uniform(.6, 1.4), rng.uniform(0, 6.28)) for _ in range(30)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        ox, oy = int(M + w / 2 - gcx), int(M + 255 - top_l)
        a0 = _eo((dt - mk[0]) / .5)
        _texto(d, (M + w / 2, M + 48), arriba.upper(), far, ORO, "mm", 255 * a0, track=6)
        suelo = oy + gb
        _filete(d, M + w / 2, suelo + 2, w * .36, color=ORO_OSC, alfa=255 * a0)
        u1 = _eo((dt - mk[1]) / 1.0)
        if u1 > 0:
            late = .88 + .12 * math.sin(dt * 1.7)
            im.alpha_composite(_con_alfa(luz_img, 255 * u1 * late), (ox, oy))
        p = _eo((dt - mk[0]) / 2.6) if dt >= mk[0] else 0.0
        if p > 0:
            k = np.clip((p * 1.06 * 255 - ordf) / 14, 0, 1)
            rgb = piedra_rgb if u1 <= 0 else (piedra_rgb * (1 - u1) + piedra_lit * u1).astype(np.uint8)
            capa = np.dstack([rgb, (alfa * k).astype(np.uint8)])
            im.alpha_composite(Image.fromarray(capa), (ox, oy))
        pv = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(pv)
        for (px, py0, v, ph) in polvo:                        # polvo de piedra que cae del arco
            if p <= .2:
                break
            yy_ = ((py0 + dt * .06 * v) % 1)
            x = ox + gcx + px + 6 * math.sin(dt * .7 + ph)
            y = oy + top_l + yy_ * (gb - top_l)
            al = 120 * min(1, p) * math.sin(math.pi * yy_)
            d.ellipse((x - 1.6, y - 1.6, x + 1.6, y + 1.6), fill=(170, 160, 140, int(al)))
        im.alpha_composite(pv)
        if u1 > 0:
            gm = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dg = ImageDraw.Draw(gm)
            for (px, py0, v, ph) in motas:                    # motas doradas que suben por el hueco
                yy_ = (py0 + dt * .09 * v) % 1
                x = ox + gcx + px + 10 * math.sin(dt * .9 + ph)
                y = oy + gb - yy_ * (gb - (ys - Ryi))
                r = 2.2 * v
                dg.ellipse((x - r, y - r, x + r, y + r), fill=(255, 236, 170, int(230 * u1 * math.sin(math.pi * yy_))))
            im.alpha_composite(_brillo(gm, 5, 1.2))
            fx, fb = M + w / 2, oy + top_l - 6
            uf = _eo((dt - mk[1] - .4) / .8)
            if uf > 0:
                gl = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse((fx - 230, fb - 70, fx + 230, fb + 40), fill=(240, 190, 90, int(120 * uf * (.85 + .15 * math.sin(dt * 2)))))
                im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(36)))
                sube = 18 * (1 - uf)
                if ic is not None:
                    im.alpha_composite(_con_alfa(ic, 255 * uf), (int(fx - ic.width / 2), int(fb - ic.height + sube)))
                else:
                    gd = Image.new("RGBA", im.size, (0, 0, 0, 0))
                    _diosa(ImageDraw.Draw(gd), fx, fb + sube, 168, ORO, (26, 18, 10), 255 * uf)
                    im.alpha_composite(_brillo(gd, 8, 1.0))
        d = ImageDraw.Draw(im)
        _texto(d, (M + w / 2, suelo + 46), abajo, fab, PERGAMINO, "mm", 255 * _eo((dt - mk[0] - 1.6) / .6))
        u2 = _eo((dt - mk[2]) / .6)
        if u2 > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 58), pregunta, fpr, ORO, "mm", 255 * u2, track=2, sombra=False)
            im.alpha_composite(_brillo(t2, 10, .9))
            _texto(ImageDraw.Draw(im), (M + w / 2, M + h - 58), pregunta, fpr, (240, 210, 140), "mm", 255 * u2, track=2)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def trenza(hebras=("¿Su plegaria?", "¿Su deseo?", "¿Su confesión?"), remate="Márika nunca regresó a casa", icono=None,
           w=1500, h=680):
    """Trenza dorada de tres hebras entrelazadas por código (se ondula y brilla, con chispas). Marcas 0..n-1: la hebra k
    se suelta por la punta y se aleja hasta su etiqueta (`hebras[k]`); la última se vuelve roja · marca n: la trenza se
    apaga a gris y `remate` se escribe letra a letra abajo. `icono` (PNG del talismán) se muestra pequeño arriba a la
    izquierda como referencia. Espera n+1 marcas."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    n = len(hebras)
    X0, X1, XT, YC, A, WD = 170, 930, 1040, 300, 44, 26
    fhe = [_ajustar(tmp, s, "i", 50, w - XT - 130, 1)[0] for s in hebras]
    fre = _ajustar(tmp, remate, "i", 54, w - 200, 1)[0]
    ic = _icono(icono, 140) if icono else None
    dys = list(np.linspace(-175, 175, n)) if n > 1 else [0.0]
    rng = np.random.default_rng(8)
    chispas = [(rng.uniform(X0, X1 + 60), rng.uniform(-90, 90), rng.uniform(0, 6.28), rng.uniform(.5, 1.4)) for _ in range(46)]
    P_ = 150.0

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        a0 = _eo(dt / .6)
        ua = _eo((dt - mk[n]) / 1.4)
        runs, puntas = [], []
        for k in range(n):
            ur = _eo((dt - mk[k]) / 1.2)
            roja = ur if k == n - 1 else 0.0
            xc = X1 - (X1 - X0) * .2 * ur
            xe = X1 + (XT - X1) * ur
            N = 170
            pts = []
            for j in range(N + 1):
                x = X0 + (xe - X0) * j / N
                th = (x - X0) / P_ * 2 * math.pi - dt * .5 + 2 * math.pi * k / n
                env = min(1.0, (x - X0) / 70) ** .8
                yb = YC + A * env * math.sin(th) + 9 * math.sin(x / 170 + dt * .8)
                zb = math.sin(2 * th) * env
                if ur > 0 and x > xc:
                    q = min(1.0, (x - xc) / 140)
                    wg = q * q * (3 - 2 * q)
                    v = min(1.0, (x - xc) / max(1.0, XT - xc))
                    yl = YC + dys[k] * (1 - (1 - v) ** 2) + 10 * math.sin(x / 55 + dt * 2.2 + k) * v
                    yb = yb * (1 - wg) + yl * wg
                    zb = zb * (1 - wg) + 1.3 * wg
                pts.append((x + M, yb + M, zb))
            cur = [pts[0]]                                  # tramos entre cruces: cada uno se pinta entero (sin costuras)
            for q in pts[1:]:
                cur.append(q)
                if len(cur) > 2 and (q[2] >= 0) != (cur[-2][2] >= 0):
                    runs.append((sum(c[2] for c in cur) / len(cur), k, roja, cur))
                    cur = [q]
            if len(cur) > 1:
                runs.append((sum(c[2] for c in cur) / len(cur), k, roja, cur))
            puntas.append((k, roja, pts[-1], pts[-5], sum(c[2] for c in pts[-6:]) / 6))
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(capa)
        al = int(255 * a0)

        def tonos(roja, z):
            claro = _mezcla((252, 220, 140), (240, 100, 84), roja)
            oscuro = _mezcla((104, 72, 28), (96, 16, 20), roja)
            c = _mezcla(oscuro, claro, (max(-1.0, min(1.3, z)) + 1) / 2.3)
            return _mezcla(c, (84, 78, 70), ua * (1 - .4 * roja)), _mezcla(oscuro, (60, 56, 50), ua)

        def punta(k, roja, p, q, z):
            dx, dy = p[0] - q[0], p[1] - q[1]
            nn = math.hypot(dx, dy) or 1
            ux, uy, nx, ny = dx / nn, dy / nn, -dy / nn, dx / nn
            col, osc = tonos(roja, z)
            for j in range(9):
                o = (j - 4) / 4
                L = 30 + 14 * (1 - abs(o)) + 4 * math.sin(j * 2.3)
                c1 = (p[0] - ux * 8 + nx * o * WD * .4, p[1] - uy * 8 + ny * o * WD * .4)
                c2 = (p[0] + ux * L * .5 + nx * o * (WD * .5 + 4), p[1] + uy * L * .5 + ny * o * (WD * .5 + 4))
                c3 = (p[0] + ux * L + nx * o * (WD * .5 + 12) + 3 * math.sin(dt * 2 + j), p[1] + uy * L + ny * o * (WD * .5 + 12))
                dc.line([c1, c2, c3], fill=(col if j % 2 else _mezcla(col, osc, .35)) + (al,), width=3 if abs(o) < .6 else 2, joint="curve")

        for (zm, k, roja, r) in sorted(runs, key=lambda t: t[0]):
            col, osc = tonos(roja, zm)
            xy = [(c[0], c[1]) for c in r]
            dc.line(xy, fill=_mezcla(osc, (16, 12, 8), .5) + (al,), width=WD + 6, joint="curve")
            for j in range(0, len(r) - 1, 5):
                ch = r[max(0, j - 1): j + 7]
                cz, _ = tonos(roja, sum(c[2] for c in ch) / len(ch))
                dc.line([(c[0], c[1]) for c in ch], fill=cz + (al,), width=WD, joint="curve")
            nor = []
            for j in range(len(r)):
                a_, b_ = r[max(0, j - 1)], r[min(len(r) - 1, j + 1)]
                dx, dy = b_[0] - a_[0], b_[1] - a_[1]
                nn = math.hypot(dx, dy) or 1
                nor.append((-dy / nn, dx / nn))
            for o, cc, ww in ((-.27, _mezcla(col, (255, 248, 215), .6), 4), (-.05, _mezcla(col, (255, 240, 200), .25), 1),
                              (.2, _mezcla(col, osc, .55), 2), (.36, _mezcla(col, osc, .7), 1)):
                dc.line([(c[0] + nv[0] * o * WD, c[1] + nv[1] * o * WD) for c, nv in zip(r, nor)], fill=cc + (al,), width=ww, joint="curve")
        for pu in puntas:
            punta(*pu)
        # atadura dorada a la izquierda y mechón
        bx, by = M + X0 - 4, M + YC + 9 * math.sin(X0 / 170 + dt * .8)
        colb = _mezcla(ORO, (84, 78, 70), ua)
        for j in range(7):
            ang = math.radians(160 + (j - 3) * 9)
            dc.line([(bx, by + (j - 3) * 3), (bx + 70 * math.cos(ang), by + 70 * math.sin(ang) + 3 * math.sin(dt * 1.5 + j))],
                    fill=_mezcla(colb, (120, 90, 40), .4) + (int(al * .9),), width=3)
        dc.rounded_rectangle((bx - 9, by - 26, bx + 11, by + 26), 6, fill=colb + (al,), outline=(90, 64, 26, al), width=2)
        dc.line([(bx - 9, by - 8), (bx + 11, by - 8)], fill=(90, 64, 26, al), width=2)
        dc.line([(bx - 9, by + 8), (bx + 11, by + 8)], fill=(90, 64, 26, al), width=2)
        im.alpha_composite(_brillo(capa, 12, 1.25 * (1 - .85 * ua)))
        d = ImageDraw.Draw(im)
        for (cx_, cy_, ph, v) in chispas:                      # chispas que suben y titilan
            yy = (cy_ - (dt * 18 * v)) % 180 - 90
            tw = .5 + .5 * math.sin(dt * 3 * v + ph)
            alc = 210 * a0 * tw * (1 - ua) * math.sin(math.pi * (yy + 90) / 180)
            if alc > 4:
                x, y = M + cx_ + 6 * math.sin(dt + ph), M + YC + yy
                r = 1.4 + 1.2 * tw
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 228, 150, int(alc)))
        for k, s in enumerate(hebras):
            ue = dt - mk[k] - .7
            if ue <= 0:
                continue
            roja = k == n - 1
            col = (240, 96, 88) if roja else _mezcla(ORO, PERGAMINO, .3)
            atn = 1 - .45 * ua * (0 if roja else 1)
            y = M + YC + dys[k] + 10 * math.sin(XT / 55 + dt * 2.2 + k)
            _texto(d, (M + XT + 66 + 14 * (1 - _eo(ue / .5)), y), s, fhe[k], col, "lm", 255 * _eo(ue / .5) * atn)
        if ic is not None:
            im.alpha_composite(_con_alfa(ic, 235 * a0 * (1 - .5 * ua)), (int(M + 40), int(M + 34 + 4 * math.sin(dt * 1.1))))
        ut = dt - mk[n] - .5
        if ut > 0:
            _texto(d, (M + w / 2, M + h - 62), remate[:int(ut * 26)], fre, PERGAMINO, "mm", 255)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ============================================================ er_lugares_pisaste (4-dic-2026)
#   tomos(libros, etiqueta, hud)                   torre de tomos (grosor = duración real de cada video) junto a una regla en
#                                                  minutos: cascada que acelera, pestañas-ficha, la cámara se aleja y la torre
#                                                  ROMPE el panel; vuelco y losa vacía con el Círculo encendido
#   molino(pruebas, arbol, lugar, modo)            molino de Dominula a contraluz del Árbol: cada ráfaga cuelga una prueba de
#                                                  un aspa de celosía; el haz del Árbol gira como un faro y su placa se voltea;
#                                                  «?» al rojo en el eje; frenan las aspas; corro de bailarinas
#   forja_enterrada(icono, clave, remate)          molde en corte que se llena de plata; una columna de luz la congela; la
#                                                  cámara se aleja a Nokron, la tierra lo entierra y se pinta un cielo mate
#   eclipse_fallido(pasos, quien, desde, ...)      sol helado que pierde el color con cada plegaria mientras el eclipse lo
#                                                  muerde; falla y vuelve el azul; bucle sin fin
#   mesa_peones(fase, ...)                         la Mesa Redonda en 2.5D como tablero de Gideon: piezas con CARA, dedo de
#                                                  guantelete, aldea y cueva; TU pieza pasa de ceniza a hierro
# Ayudantes comunes de cámara (las cinco mueven cámara dentro del panel): _back, _eio, _camara, _sacudida.
def _back(u, k=1.6):
    """Entrada con rebote (easeOutBack): se pasa un poco y vuelve. Copia de peg_anim._back (no confundir con
    peg_anim._rebote, que es un bote de pelota)."""
    u = max(0.0, min(1.0, u))
    return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2


def _eio(u):
    """Suave al entrar y al salir (smoothstep)."""
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _camara(capa, zoom, cx, cy, tam=None):
    """Cámara dentro del panel: devuelve `capa` (RGBA) vista con `zoom` y su punto (cx, cy) en el centro del cuadro de
    salida (`tam`, por defecto el de la capa). zoom < 1 aleja (lo de fuera queda transparente)."""
    W, H = tam or capa.size
    a = 1.0 / max(zoom, 1e-3)
    return capa.transform((int(W), int(H)), Image.AFFINE, (a, 0, cx - a * W / 2, 0, a, cy - a * H / 2),
                          resample=Image.BICUBIC)


def _sacudida(dt, t0, amp, tau=.35):
    """Temblor de impacto que se apaga solo: (dx, dy) en px desde `t0`; (0, 0) antes."""
    if t0 is None or dt < t0 or amp <= 0:
        return 0.0, 0.0
    v = dt - t0
    k = amp * math.exp(-v / tau)
    return k * math.sin(v * 71 + 1.3), k * math.cos(v * 57 + .4)


def _hm(seg):
    """Segundos -> «7 min» / «5 h 29 min» (minutos enteros, sin redondear hacia arriba)."""
    m = int(seg // 60)
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


def _txt_brillo(im, xy, s, f, color, ancla="mm", a=255, radio=10, fuerza=1.5, track=0):
    """Texto con halo propio (solo en su recuadro: barato aunque `im` sea el lienzo entero)."""
    if a <= 2 or not s:
        return
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    tw = _ancho(tmp, s, f, track) if track else tmp.textlength(s, font=f)
    th = f.size * 1.4
    pad = int(radio * 3 + 6)
    cap = Image.new("RGBA", (int(tw + 2 * pad), int(th + 2 * pad)), (0, 0, 0, 0))
    _texto(ImageDraw.Draw(cap), (pad, pad + th / 2), s, f, color, "lm", a, track=track, sombra=False)
    cap = _brillo(cap, radio, fuerza)
    x = xy[0] - (tw / 2 if ancla[0] == "m" else tw if ancla[0] == "r" else 0) - pad
    y = xy[1] - th / 2 - pad
    im.alpha_composite(cap, (int(x), int(y)))
    _texto(ImageDraw.Draw(im), (x + pad, y + pad + th / 2), s, f, color, "lm", a, track=track)


def tomos(libros, etiqueta="ligeramente", hud="videos", vuelco=1, lienzo=(1920, 1080), w=1500, h=880, alto_mundo=2400.0,
          semilla=15):
    """Comparación de TAMAÑO con datos reales: torre de tomos tumbados con el lomo a cámara (nombre en dorado y duración en
    gris); el GROSOR de cada tomo es proporcional a sus segundos. A la izquierda, una regla de latón en MINUTOS cuya primera
    rayita lleva `etiqueta` (ámbar, como un mensaje del suelo). HUD fijo arriba a la derecha: cuántos tomos + total
    («5 h 29 min»). `libros` = [(nombre, segundos), …] de ABAJO arriba. Devuelve un cuadro del tamaño de `lienzo` con el
    panel del kit dentro (en efectos.py: x=.5, y=.5), para que la torre pueda salirse del panel y del cuadro.
    Marcas (6): 0 la etiqueta se escribe con la cámara pegada a la base · 1 cae el 1.er tomo y arranca la cascada, cada vez
    más deprisa (la cámara sube como una grúa) · 2 asoman de todos los tomos pestañas-ficha del kit («la fuente») · 3
    aterriza el último, pesado (destello, temblor, HUD completo) · 4 la cámara se aleja y baja (zoom 0,37): la torre rompe
    el borde de arriba del panel (cabe entera en el cuadro); la etiqueta queda diminuta, rodeada por dos aros ámbar · 5 la torre se ladea y se
    vuelca hacia `vuelco` (1 = derecha; golpe ≈ +1,05 s), y queda la losa vacía con el Círculo de Elden encendido.
    Si faltan marcas: cascada de 4,5 s desde la 1, sin pestañas, alejamiento a +0,5 s y vuelco a dur-2,2 s."""
    LW, LH = lienzo
    n = len(libros)
    segs = [float(s) for _, s in libros]
    kpx = alto_mundo / sum(segs)                       # px de mundo por segundo de video
    ths = [s * kpx for s in segs]
    pie = [-sum(ths[:i]) for i in range(n)]            # Y del pie de cada tomo (0 = losa, arriba = negativo)
    acum = [sum(segs[:i + 1]) for i in range(n)]
    TW, RX = 460.0, -330.0                             # ancho de los tomos y borde derecho de la regla
    sg = 1 if vuelco >= 0 else -1
    PIV = (sg * TW / 2, 0.0)                           # esquina de la base sobre la que vuelca
    rng = np.random.default_rng(semilla)
    CUEROS = (TINTA, _mezcla(CARMIN, (0, 0, 0), .5), (26, 22, 18))
    cuero, prev = [], -1
    for i in range(n):
        c = int(rng.integers(0, 3))
        if c == prev:
            c = (c + 1) % 3
        cuero.append(CUEROS[c])
        prev = c
    tab_dy = rng.uniform(-.15, .15, n)
    vetas = [(rng.uniform(-370, 370), rng.uniform(8, 100), rng.uniform(30, 110), rng.uniform(-.25, .25)) for _ in range(26)]
    motas = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(1.0, 2.6), rng.uniform(0, 6.28)) for _ in range(46)]
    X0, Y0 = (LW - w) / 2, (LH - h) / 2
    X1, Y1 = X0 + w, Y0 + h
    pan_bg, Mp = _panel(w, h)
    glow = Image.new("RGBA", (520, 260), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((60, 60, 460, 200), fill=(255, 214, 130, 255))
    glow = glow.filter(ImageFilter.GaussianBlur(40))
    fhud_t, fhud_l = fuente("r", 34), fuente("i", 46)

    def tiempos(dur, marcas):
        mk = list(marcas)
        m0 = mk[0] if len(mk) > 0 else .2
        m1 = mk[1] if len(mk) > 1 else m0 + 1.0
        m2 = mk[2] if len(mk) > 2 else None
        m3 = mk[3] if len(mk) > 3 else m1 + 4.5
        m4 = mk[4] if len(mk) > 4 else m3 + .5
        m5 = mk[5] if len(mk) > 5 else max(m4 + 2.0, dur - 2.2)
        ti = [m1 + (m3 - m1) * (i / max(1, n - 1)) ** .7 for i in range(n)]   # aterrizajes: cada vez más seguidos
        return m0, m1, m2, m3, m4, m5, ti

    def altura(dt, ti):
        return sum(th * _eo((dt - t + .28) / .4) for th, t in zip(ths, ti))

    def camara(dt, m1, m3, m4, m5, ti):
        def previa(t):
            H = altura(t, ti)
            q = min(1.0, H / alto_mundo) ** .8
            z = 1.8 + (.95 - 1.8) * q
            return z, -110 * (1 - q), min(-H + .12 * h / z, -.3 * h / z)
        if dt < m4:
            z, cx, cy = previa(dt)
            return z, cx + 6 * math.sin(dt * .7) * (dt > m3), cy
        z4, cx4, cy4 = previa(m4)
        u = _eio((dt - m4) / .95)
        z = math.exp(math.log(z4) + (math.log(.37) - math.log(z4)) * u)
        yb = (LH / 2 - cy4 * z4) + (Y0 + .95 * h - (LH / 2 - cy4 * z4)) * u    # la base baja al 95 % del panel
        cy, cx = -(yb - LH / 2) / z, cx4 * (1 - u)
        ub = _eio((dt - m5 - 1.15) / .6)                                       # tras el golpe: vuelve a la losa vacía
        if ub > 0:
            zt, cyt = .75, 55 - 40 / .75
            z = math.exp(math.log(z) + (math.log(zt) - math.log(z)) * ub)
            cy = cy + (cyt - cy) * ub
        return z, cx, cy

    def angulo(v):                                     # vuelco (grados) a los v s de la marca 5
        if v <= 0:
            return 0.0
        if v < .45:
            return 8 * _eio(v / .45)
        if v < 1.05:
            return 8 + 87 * ((v - .45) / .6) ** 2
        return 95.0

    def fn(dt, dur, marcas):
        m0, m1, m2, m3, m4, m5, ti = tiempos(dur, marcas)
        z, cx, cy = camara(dt, m1, m3, m4, m5, ti)
        sx, sy = 0.0, 0.0
        for i, t in enumerate(ti):                     # golpes: 3 px cada tomo, 6 el último, 8 el vuelco
            a_, b_ = _sacudida(dt, t, 6 if i == n - 1 else 3, .15)
            sx, sy = sx + a_, sy + b_
        a_, b_ = _sacudida(dt, m5 + 1.05, 8, .3)
        sx, sy = sx + a_, sy + b_
        ocx, ocy = LW / 2 + sx, LH / 2 + sy

        def S(X, Y):
            return ocx + (X - cx) * z, ocy + (Y - cy) * z

        im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        im.alpha_composite(pan_bg, (int(X0 - Mp), int(Y0 - Mp)))
        d0 = ImageDraw.Draw(im)
        for (px_, py_, r, ph) in motas:                # polvo dorado de fondo con paralaje 0,3
            x = X0 + ((px_ * w - cx * z * .3) % w)
            y = Y0 + ((py_ * h - cy * z * .3 + 8 * math.sin(dt * .5 + ph)) % h)
            al = int(90 * (.5 + .5 * math.sin(dt * 1.3 + ph)))
            d0.ellipse((x - r, y - r, x + r, y + r), fill=ORO + (al,))
        mw = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        d = ImageDraw.Draw(mw)
        imp = m5 + 1.05
        u_fin = _eo((dt - imp) / .4)
        # --- regla de latón en minutos
        a_reg = 255 * _eo((dt - m0 + .2) / .5) * (1 - u_fin)
        if a_reg > 2:
            top_r = -alto_mundo * 1.06
            p0, p1 = S(RX - 14, 16), S(RX, top_r)
            d.rectangle((p0[0], p1[1], p1[0], p0[1]), fill=ORO_OSC + (int(a_reg),))
            d.line((p1[0], p1[1], p1[0], p0[1]), fill=ORO + (int(a_reg),), width=1)
            yv0, yv1 = -40, LH + 40
            pmin = 60 * kpx * z
            for mi in range(1, int(alto_mundo * 1.05 / (60 * kpx)) + 1):
                xx, yy = S(RX, -mi * 60 * kpx)
                if yy < yv0 or yy > yv1:
                    continue
                if mi % 60 == 0:
                    L = 34
                elif mi % 10 == 0:
                    if pmin * 10 < 4:
                        continue
                    L = 16
                else:
                    if pmin < 4.5:
                        continue
                    L = 8
                d.line((xx, yy, xx + L, yy), fill=ORO + (int(a_reg),), width=2 if L > 8 else 1)
            fh = fuente("r", int(max(22, min(34, 30 * z ** .5))))
            for hh in range(1, int(sum(segs) // 3600) + 1):
                yh = -hh * 3600 * kpx
                xx, yy = S(RX - 14, yh)
                if not (yv0 < yy < yv1):
                    continue
                tc = next((ti[i] for i in range(n) if -pie[i] + ths[i] >= -yh), None)
                fl = math.exp(-(dt - tc) / .5) if tc is not None and dt >= tc else 0.0
                _texto(d, (xx - 12, yy), f"{hh} h", fh, _mezcla(PERGAMINO, (255, 226, 140), fl), "rm", a_reg)
        # --- losa con el Círculo de Elden grabado
        a_l = 255 * _eo((dt - .05) / .4)
        q = [S(-380, 0), S(380, 0), S(380, 110), S(-380, 110)]
        d.polygon(q, fill=PIEDRA + (int(a_l),))
        tq = [S(-380, 0), S(380, 0), S(366, -16), S(-366, -16)]
        d.polygon(tq, fill=_mezcla(PIEDRA, PERGAMINO, .18) + (int(a_l),))
        for (vx, vy, L, ang) in vetas:
            p0, p1 = S(vx, vy), S(vx + L * math.cos(ang), vy + L * math.sin(ang))
            if max(p0[1], p1[1]) <= S(0, 110)[1]:
                d.line((p0, p1), fill=GRIS + (int(a_l * .3),), width=1)
        d.line((q[0], q[1]), fill=ORO_OSC + (int(a_l * .8),), width=max(1, int(2 * z)))
        cxl, cyl = S(0, 58)
        ucir = _eo((dt - imp - .3) / .6)
        col_c = _mezcla(ORO_OSC, ORO, ucir)
        _circulo_elden(d, cxl, cyl - 4 * z, 40 * z, col_c, a_l * (.2 + .8 * ucir), max(1, int(3 * z)))
        # --- la etiqueta («ligeramente») en la primera rayita
        ul = dt - m0
        if ul > 0:
            xt, yt = S(RX - 14, -60 * kpx)
            fs = int(28 + 16 * max(0.0, min(1.0, (z - .37) / (1.5 - .37))))
            fe = fuente("i", fs)
            nlet = min(len(etiqueta), int(ul / .045) + 1)
            al_e = 255 * (1 - .4 * u_fin)
            d.line((xt - 14, yt, xt - 2, yt), fill=AMBAR + (int(al_e * .8),), width=2)
            _txt_brillo(mw, (xt - 18, yt), etiqueta[:nlet], fe, AMBAR, "rm", al_e, 10, 1.5)
            ua = dt - m4 - .7
            if ua > 0 and dt < imp:
                wl = d.textlength(etiqueta, font=fe)
                xr, yr = xt - 18 - wl / 2, yt
                for j in range(2):                      # dos aros que laten alrededor de la palabra
                    ph = (ua * .9 + j * .5) % 1.0
                    rx_, ry_ = wl / 2 + 14 + 26 * ph, fs * .62 + 14 + 22 * ph
                    d.ellipse((xr - rx_, yr - ry_, xr + rx_, yr + ry_),
                              outline=AMBAR + (int(220 * (1 - ph) * min(1, ua * 2)),), width=3)
        # --- tomos (pestañas detrás, luego el tomo); el de arriba enseña su tapa
        H_actual = altura(dt, ti)
        n_vis = sum(1 for t in ti if dt >= t - .28)
        sq_marika = 1 - .03 * math.exp(-(dt - ti[-1]) / .09) * math.cos((dt - ti[-1]) * 26) if dt >= ti[-1] else 1.0
        for i in range(n):
            t = ti[i]
            if dt < t - .28:
                break
            th_i = math.radians(angulo(dt - m5 - .02 * i))
            if th_i >= math.radians(94):
                continue
            c_, s_ = math.cos(th_i), math.sin(th_i)
            v = dt - t
            if v < 0:                                   # cayendo (gravedad) desde fuera del cuadro
                uu = (v + .28) / .28
                caida = -(1100 / z) * (1 - uu * uu)
            else:
                caida = 0.0
            sq = (1 - .06 * math.exp(-v / .07) * math.cos(v * 30)) if v >= 0 else 1.0
            sq *= sq_marika
            base_i = sum(ths[j] * (sq_marika if dt >= ti[j] else 1) for j in range(i)) * -1 + caida
            hgt = ths[i] * sq

            def R(X, Y):                                # gira alrededor de la esquina de la base
                if th_i:
                    dx_, dy_ = X - PIV[0], Y - PIV[1]
                    X, Y = PIV[0] + dx_ * c_ - dy_ * s_ * sg, PIV[1] + dx_ * s_ * sg + dy_ * c_
                return S(X, Y)

            yb, yt_ = base_i, base_i - hgt
            # pestaña-ficha del kit asomando por la derecha
            if m2 is not None and dt >= m2 - .3:
                pt = 1.0 if t - .28 >= m2 else _back((dt - m2 - .03 * i) / .3)
                if pt > 0:
                    th_t = max(22.0, min(46.0, ths[i] * .55))
                    ym = (yb + yt_) / 2 + tab_dy[i] * ths[i]
                    xa, xb = TW / 2 - 12, TW / 2 - 12 + 72 * pt
                    pol = [R(xa, ym - th_t / 2), R(xb, ym - th_t / 2), R(xb, ym + th_t / 2), R(xa, ym + th_t / 2)]
                    d.polygon(pol, fill=(14, 12, 9, 255), outline=ORO_OSC + (255,))
                    if pt > .6 and z > .5:
                        for fr in (.36, .66):
                            yy = ym - th_t / 2 + th_t * fr
                            d.line((R(TW / 2 + 4, yy), R(TW / 2 - 12 + 60 * pt * (1 if fr < .5 else .7), yy)),
                                   fill=PERGAMINO + (200,), width=max(1, int(2 * z)))
            # cuerpo con degradado de cilindro (5 franjas)
            col = cuero[i]
            for j, fct in enumerate((.72, .96, 1.16, .98, .76)):
                ya, yb2 = yb - hgt * j / 5, yb - hgt * (j + 1) / 5
                cc = tuple(int(min(255, c * fct)) for c in col)
                d.polygon([R(-TW / 2, ya), R(TW / 2, ya), R(TW / 2, yb2), R(-TW / 2, yb2)], fill=cc + (255,))
            d.polygon([R(-TW / 2, yb), R(TW / 2, yb), R(TW / 2, yt_), R(-TW / 2, yt_)], outline=(12, 10, 8, 255))
            bw = max(1, int(3 * z))
            for xb_ in (-.38 * TW, .38 * TW):
                d.line((R(xb_, yb - 1), R(xb_, yt_ + 1)), fill=ORO_OSC + (255,), width=bw)
            e = min(22.0, hgt * .45)
            for (xc_, yc_, sx_, sy_) in ((-TW / 2, yb, 1, -1), (TW / 2, yb, -1, -1), (-TW / 2, yt_, 1, 1), (TW / 2, yt_, -1, 1)):
                d.polygon([R(xc_, yc_), R(xc_ + sx_ * e, yc_), R(xc_, yc_ + sy_ * e)], fill=ORO_OSC + (255,))
            if i == n_vis - 1 and v >= 0 and dt < m5:   # la tapa del de arriba, en 2,5D
                d.polygon([R(-TW / 2, yt_), R(TW / 2, yt_), R(TW / 2 - 10, yt_ - 12), R(-TW / 2 + 10, yt_ - 12)],
                          fill=tuple(min(255, int(c * 1.3)) for c in col) + (255,))
            if th_i < math.radians(.3):                 # lomo: nombre y duración (solo derecho)
                fsz = min(hgt * .5, 34.0) * z
                if fsz >= 7:
                    nm = libros[i][0].upper()
                    xm, ym2 = S(-20, (yb + yt_) / 2)
                    if i == n - 1:
                        _txt_brillo(mw, (xm, ym2), nm, fuente("r", int(fsz)), (255, 222, 150), "mm", 255, 8, 1.3,
                                    track=max(1, int(4 * z)))
                    else:
                        _texto(d, (xm, ym2), nm, fuente("r", int(fsz)), ORO, "mm", 255, track=max(1, int(4 * z)))
                    xd, yd = S(TW / 2 - 27, (yb + yt_) / 2)
                    _texto(d, (xd, yd), f"{int(segs[i]) // 60}:{int(segs[i]) % 60:02d}", fuente("i", max(7, int(fsz * .62))),
                           GRIS, "mm", 230)
            if v >= 0 and v < .5:                       # soplo de polvo al aterrizar
                for j in range(7):
                    ang = math.pi * (j + .5) / 7
                    r = (40 + 120 * _eo(v / .5)) * z
                    xx, yy = S(0, yb)
                    xx += (TW / 2 * z + r) * math.cos(ang) * (1 if j % 2 else -1) * .55
                    yy -= r * .25 * math.sin(ang)
                    rr = 5 * z + 3
                    d.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=ORO + (int(110 * (1 - v / .5)),))
        if dt >= imp and dt < imp + .8:                 # polvo del vuelco
            v = dt - imp
            for j in range(16):
                xx, yy = S(PIV[0] + sg * (30 + j * 40) * _eo(v / .8), 0)
                rr = (6 + 16 * _eo(v / .8)) * (1 + .3 * math.sin(j * 2.1))
                yy -= (8 + 30 * _eo(v / .8)) * (.5 + .5 * math.sin(j * 1.7))
                d.ellipse((xx - rr, yy - rr * .6, xx + rr, yy + rr * .6), fill=PERGAMINO + (int(70 * (1 - v / .8)),))
        # --- recorte del panel: hasta la marca 4 todo vive dentro; luego la torre se sale por arriba (y del cuadro)
        u4 = _eio((dt - m4) / .6)
        top_clip = int(Y0 + 4 - u4 * (Y0 + 80))
        A = np.array(mw)
        A[:max(0, top_clip), :, 3] = 0
        A[int(Y1) - 4:, :, 3] = 0
        A[:, :int(X0) + 4, 3] = 0
        A[:, int(X1) - 4:, 3] = 0
        if u4 > 0 and Y0 > 8:                           # sombra de lo que pasa por encima del clip
            fuera = Image.fromarray(A[:int(Y0) + 20, :, 3])
            sh = fuera.filter(ImageFilter.GaussianBlur(10)).point(lambda v_: int(v_ * .55))
            capa_sh = Image.new("RGBA", fuera.size, (0, 0, 0, 255))
            capa_sh.putalpha(sh)
            im.alpha_composite(capa_sh, (12, 14))
        im.alpha_composite(Image.fromarray(A))
        # --- HUD fijo (contador + total)
        nl = sum(1 for t in ti if dt >= t)
        a_h = 255 * _eo((dt - m1) / .3) * (1 - u_fin)
        if nl > 0 and a_h > 2:
            hud_im = Image.new("RGBA", (440, 330), (0, 0, 0, 0))
            dh = ImageDraw.Draw(hud_im)
            tl = ti[nl - 1]
            esc = 1.25 - .25 * _back((dt - tl) / .3)
            fbig = fuente("b", max(20, int(120 * esc)))
            _texto(dh, (220, 96), str(nl), fbig, (255, 226, 150) if nl == n else ORO, "mm", a_h, sombra=False)
            hud_im = _brillo(hud_im, 12, 1.8 if nl == n else 1.2)
            dh = ImageDraw.Draw(hud_im)
            _texto(dh, (220, 96), str(nl), fbig, (255, 230, 160) if nl == n else ORO, "mm", a_h)
            _filete(dh, 220, 172, 150, alfa=a_h)
            _texto(dh, (220, 200), hud.upper(), fhud_t, PERGAMINO, "mm", a_h, track=6)
            _texto(dh, (220, 262), _hm(acum[nl - 1]), fhud_l, AMBAR, "mm", a_h)
            im.alpha_composite(hud_im, (int(X1 - 440 - 30), int(Y0 + 24)))
        uf = dt - ti[-1]                                # destello del último tomo
        if 0 <= uf < .6:
            xg, yg = S(0, -H_actual)
            im.alpha_composite(_con_alfa(glow, 200 * math.exp(-uf / .18)), (int(xg - 260), int(yg - 130)))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ---------------------------------------------------------------------------------------------------------------------
# molino (er_lugares_pisaste: p4b_5 completo + avance en p4b_2) - «Las cuatro aspas de Dominula»
# ---------------------------------------------------------------------------------------------------------------------
CAPA_BAILARINA = (64, 92, 158)      # filo azul de la capa (dossier): COMPROBAR contra el clip real antes del render


def _arbol_aureo(W, H, tx, ty, ancho, base_y, semilla=3):
    """Árbol Áureo lejano, como se ve desde Altus, en una capa W×H (sin resplandor): tronco ancho y pálido de hebras
    trenzadas que nace en `base_y` y una copa en RED de ramas blanco-doradas que se bifurcan hacia arriba y hacia
    fuera desde (tx, ty + 80), con filamentos colgando de las puntas (`ancho` = alcance; puede salirse del cuadro)."""
    rng = np.random.default_rng(semilla)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    top = ty + 80
    for k in range(16):                                        # tronco: hebras pálidas que se trenzan
        x0, ph, an = tx + rng.uniform(-90, 90), rng.uniform(0, 6.28), int(rng.integers(6, 12))
        pts = []
        for j in range(32):
            v = j / 31
            y = base_y + (top - base_y) * v
            x = x0 + (tx + (x0 - tx) * .3 - x0) * v ** .8 + 9 * math.sin(v * 7 + ph) * (1 - v)
            pts.append((x, y))
        d.line(pts, fill=_mezcla((214, 186, 128), (255, 244, 214), rng.uniform(0, 1)) + (215,), width=an)

    def rama(x, y, ang, L, an, nivel):
        if nivel > 4 or L < 18:
            return
        ex_, ey_ = x + L * math.cos(ang), y + L * math.sin(ang)
        cx_ = (x + ex_) / 2 + rng.uniform(-.12, .12) * L
        cy_ = (y + ey_) / 2 + rng.uniform(-.12, .12) * L
        pts = [((1 - s) ** 2 * x + 2 * (1 - s) * s * cx_ + s * s * ex_, (1 - s) ** 2 * y + 2 * (1 - s) * s * cy_ + s * s * ey_)
               for s in np.linspace(0, 1, 9)]
        d.line(pts, fill=_mezcla((246, 222, 160), (255, 248, 226), rng.uniform(0, 1)) + (int(210 - 30 * nivel),),
               width=max(1, int(an)))
        if nivel >= 3:                                         # filamentos que cuelgan de las puntas
            for j in range(2):
                fl = rng.uniform(20, 70)
                d.line([(ex_, ey_), (ex_ + rng.uniform(-6, 6), ey_ + fl)], fill=(255, 238, 200, 110), width=1)
        for j in range(int(rng.integers(2, 4))):
            rama(ex_, ey_, ang + rng.uniform(-.5, .5), L * rng.uniform(.55, .75), an * .62, nivel + 1)
    for k in range(11):                                        # ramas maestras: de casi horizontal a vertical
        a = math.pi * (1.06 + .88 * k / 10) + rng.uniform(-.05, .05)
        rama(tx + rng.uniform(-20, 20), top, a, ancho * rng.uniform(.34, .5), 9, 0)
    for k in range(80):                                        # destellos
        a = rng.uniform(math.pi, 2 * math.pi)
        u = rng.uniform(.1, 1)
        x, y = tx + ancho * u * math.cos(a), top + ancho * .7 * u * math.sin(a)
        r = rng.uniform(1.2, 2.6)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 244, 210, int(rng.uniform(100, 220))))
    return im


def _alma_varada(alto=112):
    """Alma varada GENÉRICA dibujada por código (figura encapuchada arrodillada, azul pálido translúcido con halo), para
    cuando no hay una captura fiable del alma concreta (R32: mejor un pictograma que la cara de otra alma)."""
    S = 3
    W, H = int(alto * .9) * S, alto * S
    m = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    _encapuchado(ImageDraw.Draw(m), W / 2, H - 4 * S, H / 2.32, (255, 255, 255), 255, encoge=.55)
    A = np.array(m.split()[3], np.float32) / 255
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    col = np.zeros((H, W, 4), np.float32)
    col[..., 0], col[..., 1], col[..., 2] = 236 - 60 * yy, 240 - 40 * yy, 255 - 10 * yy
    col[..., 3] = A * (235 - 120 * yy ** 1.5)                 # se desvanece hacia los pies, como las almas del juego
    fig = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8))
    halo = Image.new("RGBA", (W, H), (150, 196, 255, 0))
    halo.putalpha(Image.fromarray((A * 150).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9 * S)))
    halo.alpha_composite(fig)
    return halo.resize((W // S, H // S), Image.LANCZOS)


def _placa_arco(ic=None, alma=None, arbol=False, reverso=False):
    """Placa colgante en arco (marco dorado, fondo negro) en un lienzo 340×180 con la anilla del cordel en (170, 12):
    `ic` = PNG con alfa (se encaja entero) · `alma` = captura opaca ya recortada (llena la ventana) · `arbol` = Árbol
    Áureo en miniatura dibujado por código · `reverso` = la cara de atrás, negra y vacía."""
    S = Image.new("RGBA", (340, 180), (0, 0, 0, 0))
    d = ImageDraw.Draw(S)
    x0, x1, yt, yb = 105, 235, 22, 172

    def silueta(dd, ins, fill=None, outline=None, width=1):
        r = 65 - ins
        if fill is not None:                                   # (sin fill ni outline, PIL pintaría el borde en blanco)
            dd.pieslice((170 - r, yt + ins, 170 + r, yt + ins + 2 * r), 180, 360, fill=fill)
            dd.rectangle((x0 + ins, yt + 63, x1 - ins, yb - ins), fill=fill)
        if outline:
            dd.arc((170 - r, yt + ins, 170 + r, yt + ins + 2 * r), 180, 360, fill=outline, width=width)
            dd.line([(x0 + ins, yt + 65), (x0 + ins, yb - ins), (x1 - ins, yb - ins), (x1 - ins, yt + 65)], fill=outline,
                    width=width)

    silueta(d, 0, fill=ORO_OSC + (255,))
    silueta(d, 4, fill=(10, 8, 6, 250) if not reverso else (5, 4, 3, 255))
    if not reverso:
        if alma is not None:                                   # la captura llena la ventana con forma de arco
            win = Image.new("L", S.size, 0)
            silueta(ImageDraw.Draw(win), 10, fill=255)
            k = max(114 / alma.width, 134 / alma.height)
            a2 = alma.resize((int(alma.width * k) + 1, int(alma.height * k) + 1), Image.LANCZOS)
            capa = Image.new("RGBA", S.size, (0, 0, 0, 0))
            capa.paste(a2, (int(170 - a2.width / 2), yt + 10))
            capa.putalpha(Image.fromarray(np.minimum(np.array(capa.split()[3]), np.array(win))))
            S.alpha_composite(capa)
        elif ic is not None:
            i2 = _icono(ic, 104) if isinstance(ic, str) else ic
            S.alpha_composite(i2, (int(170 - i2.width / 2), int(104 - i2.height / 2)))
        elif arbol:                                            # Árbol Áureo en miniatura
            t = Image.new("RGBA", S.size, (0, 0, 0, 0))
            dt_ = ImageDraw.Draw(t)
            for k in range(-3, 4):
                dt_.line([(170 + k * 5, 160), (170 + k * 2, 112), (170, 96)], fill=ORO + (230,), width=3)
            for k in range(26):
                a = math.pi * (1.06 + .88 * k / 25)
                xa, ya = 170 + 46 * math.cos(a), 96 + 26 * math.sin(a)
                dt_.line([(xa, ya), (xa + 6 * math.cos(a), ya + 30 + 10 * (k % 3))], fill=(255, 214, 130, 230), width=2)
            S.alpha_composite(_brillo(t, 5, 1.6))
        silueta(d, 8, outline=ORO + (200,), width=1)
    d.line([(170, 18), (170, yt + 2)], fill=ORO + (255,), width=3)
    d.ellipse((164, 6, 176, 18), outline=ORO + (255,), width=3)
    silueta(d, 1, outline=ORO + (255,), width=3)
    return S


def molino(pruebas=None, arbol="Un árbol sagrado que lo toleraba", lugar=("DOMINULA", "la aldea de los molinos"),
           pregunta=("¿Qué se celebraba en Dominula?", "El juego no lo dice."), modo="completo", bailarinas=8,
           capa=CAPA_BAILARINA, w=1600, h=880, semilla=11):
    """«Las cuatro aspas de Dominula»: el molino real de la aldea (torre redonda de piedra con galería y techo cónico,
    4 aspas de CELOSÍA, como en la captura del juego) a contraluz del Árbol Áureo, lejano y desenfocado, que baña la
    aldea con un abanico de rayos ámbar. Cada prueba cuelga de un aspa en una placa en arco; todo gira alrededor del eje.
    `pruebas` = 3 tuplas (etiqueta = palabras de la voz, ruta del PNG, gesto "gota"|"huesos"|"tiembla", recorte) donde
    `recorte` = (x0, y0, x1, y1) relativo si el PNG es una captura (se recorta desde arriba: cabeza y hombros, R44) o
    None si trae alfa; ruta None con gesto "tiembla" = alma varada genérica por código (sin captura fiable, R32).
    La 4.ª placa es el Árbol (`arbol` = su etiqueta). Etiquetas SOLO en español, en una banda oscura
    a la derecha, con 4 rombos que se van llenando. Título abajo a la izquierda (`lugar`).
    modo "completo" (w=1600, h=880), 9 marcas: 0 traje (ráfaga de 1/8 de vuelta, cae su placa; mancha carmín y una
    gota que deja su punto en el suelo) · 1 grasa (ráfaga, placa, 7 astillas de hueso que rebotan al pie) · 2 alma
    (ráfaga, placa) · 3 «tiembla» (3 aros dorados de música salen del pie; al cruzar la placa, tiembla y se desdobla en
    un fantasma azul) · 4 árbol (ráfaga; CAMBIO DE FOCO: el molino se desenfoca y el Árbol se enfoca y brilla) · 5
    «toleraba» (el abanico gira y se aleja, la luz baja al 15 %, la aldea se enfría y la placa del Árbol se voltea: su
    reverso está vacío) · 6 «¿Qué se celebraba?» (un «?» al rojo en el eje: blanco → ámbar → carmín, con humo; las
    aspas empiezan a girar) · 7 «El juego no lo dice» (el viento cae, las aspas frenan) · 8 «Pero las bailarinas»
    (corro de `bailarinas` encapuchadas con filo `capa` alrededor del pie; las aspas vuelven a girar; la cámara baja).
    modo "avance" (p. ej. w=1200, h=660), 2 marcas: 0 los rayos se avivan sobre el molino · 1 el haz se va y la aldea
    se enfría. Sin placas, sin título y sin «?»; las aspas giran despacio."""
    WW, WH = 1600, 880                                         # el mundo se dibuja a 1600×880 y se escala a (w, h)
    YH = 616                                                   # horizonte
    EX, EY, R = 560.0, 322.0, 300.0                            # eje de las aspas y su radio
    ATT, LC = .9 * R, 34.0                                     # anilla de la placa sobre el aspa y largo del cordel
    TX, TY, TA = 1180.0, 205.0, 480.0                          # Árbol: tronco y copa
    YG = 796.0                                                 # suelo delante de la torre
    completo = modo != "avance"
    rng = np.random.default_rng(semilla)
    pan_bg, Mp = _panel(w, h)
    # --- capas fijas
    arb = _arbol_aureo(WW, WH, TX, TY, TA, YH + 10, semilla + 1)
    arb_blando, arb_nitido = arb.filter(ImageFilter.GaussianBlur(5.5)), arb.filter(ImageFilter.GaussianBlur(1.1))
    halo = Image.new("RGBA", (WW, WH), (0, 0, 0, 0))
    dh = ImageDraw.Draw(halo)
    dh.ellipse((TX - 620, TY - 260, TX + 620, TY + 300), fill=(255, 196, 110, 70))
    dh.rectangle((0, YH - 120, WW, YH), fill=(200, 140, 60, 34))                  # cielo dorado de Altus en el horizonte
    dh.ellipse((TX - 70, TY + 60, TX + 70, YH), fill=(255, 236, 190, 70))          # resplandor del tronco
    halo = halo.filter(ImageFilter.GaussianBlur(90))
    nucleo = Image.new("RGBA", (620, 360), (0, 0, 0, 0))
    ImageDraw.Draw(nucleo).ellipse((70, 70, 550, 290), fill=(255, 226, 160, 120))
    nucleo = nucleo.filter(ImageFilter.GaussianBlur(55))
    abanico = Image.new("RGBA", (1000, 1000), (0, 0, 0, 0))   # rayos a media resolución, vértice en el centro, hacia +x
    da = ImageDraw.Draw(abanico)
    for k in range(9):
        ang = math.radians(-24 + 48 * k / 8 + rng.uniform(-2, 2))
        sem, L = math.radians(rng.uniform(1.2, 2.8)), rng.uniform(420, 500)
        da.polygon([(500, 500), (500 + L * math.cos(ang - sem), 500 + L * math.sin(ang - sem)),
                    (500 + L * math.cos(ang + sem), 500 + L * math.sin(ang + sem))], fill=AMBAR + (int(rng.uniform(40, 70)),))
    abanico = abanico.filter(ImageFilter.GaussianBlur(7))
    ang_aldea = math.atan2(700 - (TY + 30), EX - TX)          # el haz apunta al pie del molino
    # aldea (tejados a dos aguas y matas otoñales) + suelo
    aldea = Image.new("RGBA", (WW, WH), (0, 0, 0, 0))
    dl = ImageDraw.Draw(aldea)
    x = -20.0
    while x < WW + 20:
        if rng.random() < .35:
            r = rng.uniform(16, 34)
            for j in range(3):
                cx_, cy_ = x + r + rng.uniform(-8, 8), YH - r * .8 + rng.uniform(-6, 6)
                dl.ellipse((cx_ - r, cy_ - r, cx_ + r, cy_ + r), fill=(54, 36, 18, 245))
            x += r * 2
        else:
            bw, bh = rng.uniform(46, 104), rng.uniform(18, 40)
            dl.rectangle((x, YH - bh, x + bw, YH), fill=(30, 23, 16, 250))
            dl.polygon([(x - 5, YH - bh), (x + bw / 2, YH - bh - bw * .34), (x + bw + 5, YH - bh)], fill=(26, 19, 13, 250))
            x += bw + rng.uniform(-4, 10)
    for yy in range(YH, WH):
        v = (yy - YH) / (WH - YH)
        dl.line([(0, yy), (WW, yy)], fill=(int(20 - 8 * v), int(15 - 6 * v), int(10 - 4 * v), 230))
    dl.line([(0, YH), (WW, YH)], fill=ORO_OSC + (90,), width=1)
    # torre del molino (sin aspas) y su filo de luz (lado del Árbol)
    torre = Image.new("RGBA", (WW, WH), (0, 0, 0, 0))
    dtw = ImageDraw.Draw(torre)
    yT0, yT1 = 342.0, 772.0

    def semi(y):
        return 75 + 23 * (y - yT0) / (yT1 - yT0)
    for yy in range(int(yT0), int(yT1)):
        hw = semi(yy)
        for j in range(12):                                    # sombreado cilíndrico: oscuro a la izquierda
            u0, u1 = j / 12, (j + 1) / 12
            c = _mezcla((34, 31, 27), (84, 76, 64), (u0 + u1) / 2)
            dtw.line([(EX - hw + 2 * hw * u0, yy), (EX - hw + 2 * hw * u1, yy)], fill=c + (255,))
    for k, yy in enumerate(np.arange(yT0 + 20, yT1, 22)):    # hiladas y juntas
        hw = semi(yy)
        dtw.line([(EX - hw, yy), (EX + hw, yy)], fill=(24, 21, 18, 200), width=2)
        for j in range(5):
            xj = EX - hw + 2 * hw * ((j + .5 * (k % 2)) / 5)
            dtw.line([(xj, yy - 20), (xj, yy)], fill=(24, 21, 18, 140), width=1)
    yg_ = 528.0                                                # galería con barandilla
    hw = semi(yg_) + 34
    dtw.rectangle((EX - hw, yg_, EX + hw, yg_ + 12), fill=(46, 36, 26, 255))
    dtw.line([(EX - hw, yg_ - 30), (EX + hw, yg_ - 30)], fill=(58, 44, 30, 255), width=4)
    for xx in np.arange(EX - hw + 4, EX + hw, 17):
        dtw.line([(xx, yg_ - 30), (xx, yg_)], fill=(58, 44, 30, 255), width=3)
    for (xx, yy) in ((EX - 30, 420), (EX + 34, 600)):         # ventanucos
        dtw.rectangle((xx - 7, yy - 16, xx + 7, yy + 16), fill=(10, 8, 6, 255))
    dtw.pieslice((EX - 26, 696, EX + 26, 748), 180, 360, fill=(12, 9, 7, 255))  # puerta en arco
    dtw.rectangle((EX - 26, 722, EX + 26, yT1), fill=(12, 9, 7, 255))
    dtw.polygon([(EX, 232), (EX - 118, yT0 + 6), (EX + 118, yT0 + 6)], fill=(46, 34, 26, 255))      # techo cónico
    for k in range(1, 7):
        v = k / 7
        dtw.line([(EX - 118 * v, 232 + (yT0 + 6 - 232) * v), (EX + 118 * v, 232 + (yT0 + 6 - 232) * v)],
                 fill=(30, 22, 16, 255), width=2)
    filo = Image.new("RGBA", (WW, WH), (0, 0, 0, 0))
    df = ImageDraw.Draw(filo)
    for yy in range(int(yT0), int(yT1)):
        hw = semi(yy)
        df.line([(EX + hw - 9, yy), (EX + hw, yy)], fill=AMBAR + (120,))
    df.line([(EX, 232), (EX + 118, yT0 + 6)], fill=AMBAR + (170,), width=4)
    filo = filo.filter(ImageFilter.GaussianBlur(2))
    mascara = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    mascara = np.array(mascara.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255
    motas = [(rng.uniform(0, WW), rng.uniform(80, YH), rng.uniform(1.2, 2.8), rng.uniform(0, 6.28)) for _ in range(40)]
    molinillos = ((150.0, 612.0, .8), (1452.0, 606.0, .65))  # molinos lejanos de la aldea
    # --- placas
    pruebas = list(pruebas or ())
    placas, gestos = [], []
    for (et, ruta, gesto, rec) in pruebas[:3]:
        if ruta and rec is not None:
            src = Image.open(ruta).convert("RGBA")
            bx = (int(rec[0] * src.width), int(rec[1] * src.height), int(rec[2] * src.width), int(rec[3] * src.height))
            placas.append(_placa_arco(alma=src.crop(bx)))
        elif ruta is None and gesto == "tiembla":             # sin captura fiable del alma: la genérica por código
            placas.append(_placa_arco(ic=_alma_varada()))
        else:
            placas.append(_placa_arco(ic=ruta))
        gestos.append(gesto)
    etiquetas = [p[0] for p in pruebas[:3]] + [arbol]
    placas.append(_placa_arco(arbol=True))
    gestos.append("arbol")
    reverso = _placa_arco(reverso=True)
    KP = 1.3                                                   # escala de las placas (lienzo 340×180 → 442×234)
    _esc = lambda im_: im_.resize((int(340 * KP), int(180 * KP)), Image.LANCZOS)
    placas, reverso = [_esc(x) for x in placas], _esc(reverso)
    PVX, PVY = 170 * KP, 12 * KP                               # anilla (pivote) dentro del lienzo de la placa
    fantasma = {}
    huesos = [(rng.uniform(-110, 110), rng.uniform(-260, -60), rng.uniform(-14, 14), rng.uniform(0, 3.14),
               rng.uniform(10, 18)) for _ in range(7)]
    ftit, fsub = fuente("r", 48), fuente("i", 34)
    BX0, BX1, BY0, BY1 = 965, 1545, 374, 530                  # banda de las etiquetas (coordenadas del panel)

    def tiempos(dur, marcas):
        mk = list(marcas)
        if not completo:
            m0 = mk[0] if mk else .4
            m1 = mk[1] if len(mk) > 1 else m0 + 2.4
            return [m0, m1]
        mk = mk[:9]
        while len(mk) < 9:
            mk.append(mk[-1] + 1.6 if mk else .35)
        return mk

    def omega(t, m):                                           # giro continuo (°/s) desde la marca 6
        if not completo:
            return 14.0
        m6, m7, m8 = m[6], m[7], m[8]
        if t < m6:
            return 0.0
        w6 = 45 * _eio((min(t, m7) - m6) / 1.0)
        if t < m7:
            return w6
        w = w6 * math.exp(-(t - m7) / .45)
        if t >= m8:
            w += 72 * _eio((t - m8) / .5)
        return w

    def theta(t, m):
        if not completo:
            return 45 - 14.0 * t
        rf = (m[0], m[1], m[2], m[4])
        th = 45.0
        for j, r in enumerate(rf):
            if t > r:
                th -= (45 if j == 0 else 90) * _back((t - r) / .7, 1.1)
        if t > m[6]:                                           # integral del giro
            s, x_ = 0.0, m[6]
            while x_ < t:
                st = min(.02, t - x_)
                s += omega(x_ + st / 2, m) * st
                x_ += st
            th -= s
        return th

    def aspas(dw, th, u_luz):
        """Las 4 aspas de celosía, dibujadas al doble y reducidas (bordes limpios)."""
        B = int(R + 24)
        cap = Image.new("RGBA", (4 * B, 4 * B), (0, 0, 0, 0))
        dc = ImageDraw.Draw(cap)
        C = 2 * B

        def P(c, s, r, o):
            return (C + 2 * (r * c - o * s), C + 2 * (r * s + o * c))
        for k in range(4):
            a = math.radians(th + 90 * k)
            c, s = math.cos(a), math.sin(a)
            dc.polygon([P(c, s, -14, -7), P(c, s, R, -6), P(c, s, R, 6), P(c, s, -14, 7)], fill=(48, 35, 24, 255))
            for o, wd in ((74, 8), (30, 4), (52, 4)):
                dc.line([P(c, s, 54, o), P(c, s, R - 4, o)], fill=(86, 64, 42, 255), width=wd)
            r = 54.0
            while r <= R - 2:
                dc.line([P(c, s, r, 6), P(c, s, r, 74)], fill=(86, 64, 42, 255), width=6)
                r += 26
            dc.line([P(c, s, R - 4, 6), P(c, s, R - 4, 76)], fill=(86, 64, 42, 255), width=8)
            if u_luz > .02:
                dc.line([P(c, s, 54, 77), P(c, s, R - 4, 77)], fill=AMBAR + (int(150 * u_luz),), width=3)
        cap = cap.resize((2 * B, 2 * B), Image.LANCZOS)
        dw.alpha_composite(cap, (int(EX - B), int(EY - B)))

    def bailarina(d, x, base, s, a, giro):
        if a <= 2:
            return
        ab = s * (.55 + .5 * min(1.0, abs(giro) / 60))         # la capa se abre con la velocidad
        d.polygon([(x - s * .28, base - s * 1.55), (x + s * .28, base - s * 1.55), (x + ab, base), (x - ab, base)],
                  fill=(10, 9, 9, int(a)), outline=capa + (int(a),))
        _encapuchado(d, x, base, s * .82, capa, a)

    def fn(dt, dur, marcas):
        m = tiempos(dur, marcas)
        th = theta(dt, m)
        om = omega(dt, m)
        if completo:
            u_foc = _eio((dt - m[4] - .1) / .5) * (1 - _eio((dt - m[5] - .5) / .8))
            u_gira = _eio((dt - m[5]) / 1.4)
            u_frio = _eio((dt - m[5] - .2) / 1.2)
            u_viva = 0.0
            u_corro = _eio((dt - m[8]) / .45)
        else:
            u_foc, u_corro = 0.0, 0.0
            u_viva = _eo((dt - m[0]) / .5) * (1 - _eio((dt - m[1]) / .6))
            u_gira = _eio((dt - m[1]) / 1.2)
            u_frio = _eio((dt - m[1] - .1) / 1.0)
        mundo = Image.new("RGBA", (WW, WH), (0, 0, 0, 0))
        # --- fondo: halo, Árbol (blando ↔ nítido), núcleo que se aparta, rayos
        mundo.alpha_composite(halo)
        arbol_im = Image.blend(arb_blando, arb_nitido, u_foc) if u_foc > .01 else arb_blando
        mundo.alpha_composite(arbol_im)
        if u_foc > .01:
            mundo.alpha_composite(_con_alfa(arbol_im, int(255 * .3 * u_foc)))
        mundo.alpha_composite(_con_alfa(nucleo, int(255 * (1 - .35 * u_frio))),
                              (int(TX - 370 + 230 * u_gira), int(TY - 150)))
        ang = ang_aldea - math.radians(150) * u_gira
        k_r = (1 + .7 * u_viva) * (1 - .85 * u_gira) * (1 + .15 * math.sin(dt * 1.7))
        if k_r > .02:
            s_ = 2.0
            ax, ay = TX - 30 + 120 * u_gira, TY + 30
            c, s = math.cos(ang), math.sin(ang)
            ray = abanico.transform((WW, WH), Image.AFFINE, (c / s_, s / s_, 500 - (c * ax + s * ay) / s_,
                                                             -s / s_, c / s_, 500 - (-s * ax + c * ay) / s_),
                                    resample=Image.BILINEAR)
            mundo.alpha_composite(_con_alfa(ray, int(255 * min(1.0, k_r))) if k_r < 1 else ray)
            if k_r > 1:
                mundo.alpha_composite(_con_alfa(ray, int(255 * (k_r - 1))))
        # --- delante: molinos lejanos, aldea, (bailarinas de atrás), torre, aspas, eje, placas, (bailarinas de delante)
        fr = Image.new("RGBA", (WW, WH), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        for (mx, my, ks) in molinillos:
            d.rectangle((mx - 9 * ks, my - 46 * ks, mx + 9 * ks, my), fill=(30, 23, 16, 255))
            d.polygon([(mx, my - 62 * ks), (mx - 13 * ks, my - 44 * ks), (mx + 13 * ks, my - 44 * ks)], fill=(26, 19, 13, 255))
            for k in range(4):
                a = math.radians(-20 * dt + 90 * k + mx)
                d.line([(mx, my - 48 * ks), (mx + 34 * ks * math.cos(a), my - 48 * ks + 34 * ks * math.sin(a))],
                       fill=(40, 30, 20, 255), width=max(2, int(4 * ks)))
        fr.alpha_composite(aldea)
        corro = []
        if u_corro > 0:
            giro_c = 70 * (dt - m[8])
            for i in range(bailarinas):
                b = math.radians(360 * i / bailarinas + giro_c)
                corro.append((math.sin(b), EX + 250 * math.cos(b), YG - 14 + 44 * math.sin(b)))
            corro.sort()
            for (prof, x_, y_) in corro:
                if prof < 0:
                    bailarina(d, x_, y_, 36 + 7 * prof, 255 * u_corro, 90)
        fr.alpha_composite(torre)
        if 1 - u_frio > .02:
            fr.alpha_composite(_con_alfa(filo, int(255 * (1 - u_frio) * (1 + .4 * u_viva) / 1.4)))
        aspas(fr, th, (1 - u_frio) * (.7 + .3 * u_viva))
        # placas colgando de las aspas
        dims = 1 - .55 * u_corro
        pos_placa = {}
        if completo:
            rf = (m[0], m[1], m[2], m[4])
            for p in range(4):
                tc = rf[p] + .22
                if dt < tc:
                    continue
                a = math.radians(th + 90 * p)
                axp, ayp = EX + ATT * math.cos(a), EY + ATT * math.sin(a)
                lc = LC * max(.05, _back((dt - tc) / .45, 2.2))
                phi = 3 * math.sin(dt * 1.3 + p * 1.7) - .35 * om * math.sin(a)
                for r in rf:
                    if dt > r:
                        phi += 11 * math.exp(-(dt - r) / .8) * math.sin(2 * math.pi * (dt - r) / 1.1)
                jx = jy = 0.0
                fan = 0.0
                if gestos[p] == "tiembla" and dt > m[3]:       # los aros de música la atraviesan
                    dist = math.hypot(axp - EX, ayp + LC + 75 * KP - (YG - 26))
                    for j in range(3):
                        tj = m[3] + .35 * j
                        if dt > tj:
                            rr = 40 + 600 * _eo((dt - tj) / 1.7)
                            fan = max(fan, max(0.0, 1 - abs(rr - dist) / 70))
                    jx, jy = 4 * fan * math.sin(dt * 90), 3 * fan * math.cos(dt * 77)
                spr = placas[p]
                if gestos[p] == "gota" and dt > tc + .6:       # mancha carmín en el borde de abajo
                    spr = spr.copy()
                    ds = ImageDraw.Draw(spr)
                    g = _eo((dt - tc - .6) / .5)
                    ds.ellipse(tuple(v * KP for v in (182 - 15 * g, 164 - 7 * g, 182 + 15 * g, 166 + 6 * g)), fill=CARMIN + (235,))
                    ds.ellipse(tuple(v * KP for v in (172 - 7 * g, 160 - 4 * g, 172 + 7 * g, 162 + 3 * g)),
                               fill=_mezcla(CARMIN, (0, 0, 0), .3) + (235,))
                if gestos[p] == "arbol" and dt > m[5] + .1:    # se voltea sobre su cordel: el reverso está vacío
                    cf = math.cos(math.pi * _eio((dt - m[5] - .1) / .7))
                    base_s = spr if cf >= 0 else reverso
                    sc = max(.03, abs(cf))
                    nw = max(2, int(130 * KP * sc))
                    HP = base_s.height
                    body = base_s.crop((int(105 * KP), 0, int(235 * KP), HP)).resize((nw, HP), Image.LANCZOS)
                    spr = Image.new("RGBA", base_s.size, (0, 0, 0, 0))
                    spr.alpha_composite(base_s.crop((int(160 * KP), 0, int(180 * KP), int(22 * KP))), (int(160 * KP), 0))
                    spr.alpha_composite(body, (int(PVX - nw / 2), 0))
                rot = spr.rotate(phi, resample=Image.BICUBIC, center=(PVX, PVY))
                rx_ = axp + lc * math.sin(math.radians(phi)) + jx
                ry_ = ayp + lc * math.cos(math.radians(phi)) + jy
                d.line([(axp, ayp), (rx_, ry_)], fill=ORO_OSC + (int(255 * dims),), width=2)
                if fan > .05:                                   # fantasma azul que se desdobla
                    gh = fantasma.get(p)
                    if gh is None:
                        A = np.array(placas[p]).astype(np.float32)
                        A[..., :3] = A[..., :3] * .3 + np.array(LUNA, np.float32) * .7
                        gh = fantasma[p] = Image.fromarray(A.astype(np.uint8))
                    fr.alpha_composite(_con_alfa(gh.rotate(phi, resample=Image.BICUBIC, center=(PVX, PVY)), int(150 * fan)),
                                       (int(rx_ - PVX + 16 * fan), int(ry_ - PVY - 7 * fan)))
                fr.alpha_composite(_con_alfa(rot, int(255 * dims)), (int(rx_ - PVX), int(ry_ - PVY)))
                pos_placa[p] = (rx_, ry_)
            d = ImageDraw.Draw(fr)
            # gota del traje y su punto en el suelo
            p0 = gestos.index("gota") if "gota" in gestos else None
            if p0 is not None:
                td = rf[p0] + .22 + 1.15
                if dt > td:
                    gx = EX + ATT + 12 * KP
                    gy0 = EY + LC + 158 * KP
                    v = dt - td
                    gy = gy0 + .5 * 2600 * v * v
                    if gy < YG:
                        d.ellipse((gx - 4, gy - 6, gx + 4, gy + 5), fill=CARMIN + (240,))
                    else:
                        g = _eo((v - math.sqrt(2 * (YG - gy0) / 2600)) / .2)
                        d.ellipse((gx - 9 * g - 2, YG - 3, gx + 9 * g + 2, YG + 3), fill=CARMIN + (220,))
            # astillas de hueso de la grasa
            p1 = gestos.index("huesos") if "huesos" in gestos else None
            if p1 is not None:
                th0 = rf[p1] + .22 + .75
                if dt > th0:
                    x0, y0, G = EX + ATT, EY + LC + 160 * KP, 2600.0
                    for j, (vx, vy, wr, a0, ln) in enumerate(huesos):
                        v = dt - th0 - .05 * j
                        if v <= 0:
                            continue
                        yg = YG - 6 + 4 * (j % 3)
                        t1 = (-vy + math.sqrt(vy * vy + 2 * G * (yg - y0))) / G
                        if v < t1:
                            x_, y_, an = x0 + vx * v, y0 + vy * v + .5 * G * v * v, a0 + wr * v
                        else:
                            vb = -.28 * (vy + G * t1)
                            t2 = -2 * vb / G
                            tau = min(v - t1, t2)
                            x_ = x0 + vx * t1 + .35 * vx * tau
                            y_ = yg + vb * tau + .5 * G * tau * tau
                            an = a0 + wr * t1 + .4 * wr * tau
                        c_, s_ = math.cos(an) * ln / 2, math.sin(an) * ln / 2
                        d.line([(x_ - c_, y_ - s_), (x_ + c_, y_ + s_)], fill=(232, 226, 212, 255), width=4)
            # aros de música desde la fiesta (pie de la torre)
            if dt > m[3] and dt < m[3] + 2.6:
                for j in range(3):
                    tj = m[3] + .35 * j
                    if dt > tj:
                        q = _eo((dt - tj) / 1.7)
                        rr = 40 + 600 * q
                        al = 210 * (1 - q)
                        if al > 3:
                            d.ellipse((EX - rr, YG - 26 - rr * .8, EX + rr, YG - 26 + rr * .8), outline=ORO + (int(al),), width=3)
            for (prof, x_, y_) in corro:
                if prof >= 0:
                    bailarina(d, x_, y_, 36 + 7 * prof, 255 * u_corro, 90)
        d = ImageDraw.Draw(fr)
        d.ellipse((EX - 34, EY - 34, EX + 34, EY + 34), fill=HIERRO + (255,), outline=ORO_OSC + (255,), width=3)
        for k in range(4):
            a = math.radians(th + 45 + 90 * k)
            bx_, by_ = EX + 26 * math.cos(a), EY + 26 * math.sin(a)
            d.ellipse((bx_ - 3, by_ - 3, bx_ + 3, by_ + 3), fill=ORO_OSC + (255,))
        # el «?» grabado al rojo en el eje (marca 6) y su hilo de humo
        if completo and dt >= m[6]:
            v = dt - m[6]
            pop = _back(v / .35, 2.0)
            col = (_mezcla((255, 250, 235), AMBAR, min(1, v / .5)) if v < .5 else
                   _mezcla(AMBAR, CARMIN, min(1, (v - .5) / .8)))
            if v > .3:
                for j in range(14):
                    yy = EY - 30 - j * 9 - 14 * (v - .3)
                    xx = EX + 6 * math.sin(j * .7 + v * 3) * (j / 14)
                    d.ellipse((xx - 2.5, yy - 2.5, xx + 2.5, yy + 2.5), fill=GRIS + (int(90 * (1 - j / 14) * min(1, (v - .3) * 2) * max(0, 1 - (v - 2.5) / 1.5)),))
            _txt_brillo(fr, (EX, EY + 2), "?", fuente("b", max(8, int(72 * pop))), col, "mm", 255, 8, 1.8)
            d = ImageDraw.Draw(fr)
        # foco: el molino se desenfoca cuando miramos al Árbol
        if u_foc > .02:
            fr = fr.filter(ImageFilter.GaussianBlur(4.5 * u_foc))
        if u_frio > .01:                                       # velo frío sobre la aldea y el molino
            A = np.array(fr).astype(np.float32)
            tinte = 1 + (np.array(FRIO, np.float32) / 196 - 1) * .85 * u_frio
            A[..., :3] *= tinte * (1 - .12 * u_frio)
            fr = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8))
        mundo.alpha_composite(fr)
        dm = ImageDraw.Draw(mundo)
        for (px_, py_, r, ph) in motas:                        # polvo dorado que flota
            xx = (px_ + 14 * dt) % WW
            yy = py_ + 10 * math.sin(dt * .8 + ph)
            dm.ellipse((xx - r, yy - r, xx + r, yy + r), fill=ORO + (int(80 * (.5 + .5 * math.sin(dt * 1.4 + ph))),))
        if u_frio > .01:
            mundo.alpha_composite(Image.new("RGBA", (WW, WH), FRIO + (int(26 * u_frio),)))
        # --- cámara
        z, cx, cy = 1.0, WW / 2, WH / 2
        if completo:
            z = 1 + .1 * u_foc + .16 * u_corro
            cx = WW / 2 + 120 * u_foc - 180 * u_corro
            cy = WH / 2 + 130 * u_corro
            cx = min(max(cx, WW / (2 * z)), WW - WW / (2 * z))     # sin asomar el borde del mundo
            cy = min(max(cy, WH / (2 * z)), WH - WH / (2 * z))
        if abs(z - 1) > 1e-3 or abs(cx - WW / 2) > .5 or abs(cy - WH / 2) > .5:
            mundo = _camara(mundo, z, cx, cy)
        if (w, h) != (WW, WH):
            mundo = mundo.resize((w, h), Image.LANCZOS)
        A = np.array(mundo)
        A[..., 3] = (A[..., 3].astype(np.float32) * mascara).astype(np.uint8)
        im = pan_bg.copy()
        im.alpha_composite(Image.fromarray(A), (Mp, Mp))
        di = ImageDraw.Draw(im)
        # --- interfaz (siempre nítida): título, banda de etiquetas con 4 rombos, la pregunta
        if completo:
            def scr(X, Y):
                return Mp + ((X - cx) * z + WW / 2) * w / WW, Mp + ((Y - cy) * z + WH / 2) * h / WH
            ui = Image.new("RGBA", im.size, (0, 0, 0, 0))
            du = ImageDraw.Draw(ui)
            a_t = 255 * _eo((dt - .1) / .5) * (1 - .6 * u_corro)
            _texto(du, (Mp + 58, Mp + h - 96), lugar[0], ftit, PERGAMINO, "ls", a_t, track=10)
            _texto(du, (Mp + 60, Mp + h - 50), lugar[1], fsub, ORO, "ls", a_t)
            _filete(du, Mp + 200, Mp + h - 34, 150, alfa=a_t)
            rf = (m[0], m[1], m[2], m[4])
            fin_k = (m[1], m[2], m[4], m[6])
            n_on = sum(1 for r in rf if dt >= r + .2)
            vis = []
            for k in range(4):
                t_in, t_out = rf[k] + .3, fin_k[k] - .05
                if t_in <= dt <= t_out + .3:
                    ua = _eo((dt - t_in) / .35) * (1 - _eio((dt - t_out) / .3))
                    if ua > .01:
                        vis.append((k, ua))
            u_q = _eo((dt - m[6] + .05) / .4) * (1 - _eio((dt - m[8]) / .4)) if dt >= m[6] - .05 else 0.0
            a_band = max([ua for _, ua in vis] + [u_q])
            if a_band > .01:                                   # banda oscura (capa aparte: el texto va encima)
                band = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(band).rounded_rectangle((Mp + BX0, Mp + BY0, Mp + BX1, Mp + BY1), 16,
                                                       fill=(8, 7, 5, int(210 * a_band)),
                                                       outline=ORO_OSC + (int(140 * a_band),), width=2)
                im.alpha_composite(band)
            a_pip = max([ua for _, ua in vis] + [0.0])
            for k in range(4):                                 # rombos: cuántas pruebas van
                xr, yr = Mp + BX0 + 36 + 30 * k, Mp + BY0 + 24
                pts = [(xr, yr - 8), (xr + 8, yr), (xr, yr + 8), (xr - 8, yr)]
                if a_pip > .01:
                    if k < n_on:
                        du.polygon(pts, fill=ORO + (int(255 * a_pip),))
                    else:
                        du.polygon(pts, outline=ORO_OSC + (int(220 * a_pip),))
            for (k, ua) in vis:
                col = PERGAMINO if k < 3 else _mezcla(PERGAMINO, FRIO, .7 * u_gira)
                f, ls = _ajustar(du, etiquetas[k], "r", 52, BX1 - BX0 - 60, 2, 34)
                yc = (BY0 + BY1) / 2 + 12 - (len(ls) - 1) * f.size * .55
                for j, ln in enumerate(ls):
                    _texto(du, (Mp + BX0 + 30 + 30 * (1 - ua), Mp + yc + j * f.size * 1.1), ln, f, col, "lm", 255 * ua)
                pp = pos_placa.get(k)
                if pp is not None and math.cos(math.radians(th + 90 * k)) > .97:
                    _punteada(du, scr(pp[0] + 70 * KP, pp[1] + 88 * KP), (Mp + BX0 - 6, Mp + (BY0 + BY1) / 2), ua, dt * 30,
                              ORO_OSC, 210 * ua, 10, 8, 2)
            if u_q > .01:                                      # la pregunta y «el juego no lo dice»
                f, ls = _ajustar(du, pregunta[0], "i", 50, BX1 - BX0 - 60, 2, 34)
                u7 = _eo((dt - m[7]) / .4)
                y0_ = (BY0 + BY1) / 2 - (len(ls) - 1) * f.size * .55 - 16 * u7
                for j, ln in enumerate(ls):
                    _texto(du, (Mp + (BX0 + BX1) / 2, Mp + y0_ + j * f.size * 1.1), ln, f,
                           _mezcla(PERGAMINO, GRIS, .5 * u7), "mm", 255 * u_q)
                if u7 > 0:
                    _texto(du, (Mp + (BX0 + BX1) / 2, Mp + BY1 - 26), pregunta[1], fuente("r", 34), GRIS, "mm",
                           255 * u_q * u7, track=2)
            im.alpha_composite(ui)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))

    return fn


# ---------------------------------------------------------------------------------------------------------------------
# forja_enterrada (er_lugares_pisaste: p3b_1) - «La forja enterrada»
# ---------------------------------------------------------------------------------------------------------------------
def _boveda(X, ancho=1950.0, suelo=400.0, alto=1500.0):
    """Techo de la cueva (cara de abajo de la tierra): superelipse aplanada que baja al suelo en ±`ancho`."""
    q = (X / ancho) ** 4
    return suelo - alto * math.sqrt(1 - q) if q < 1 else suelo


def _nokron(escala=.5, semilla=5):
    """Silueta de Nokron, Ciudad Eterna, calcada de la captura del juego: torres góticas con almenas, pináculos y
    ventanas ojivales, una rotonda con cúpula (X = -600, cima Y = -330), un puente de columnas, un arco y árboles
    dorados al pie. Mundo X -2000..2000, Y -1200..420 (suelo Y = 400), dibujado a `escala`; las alturas respetan la
    bóveda (`_boveda`). Devuelve el sprite RGBA."""
    rng = np.random.default_rng(semilla)
    X0, Y0, S = -2000.0, -1200.0, escala
    im = Image.new("RGBA", (int(4000 * S), int(1620 * S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def P(x, y):
        return ((x - X0) * S, (y - Y0) * S)

    def R(x0, y0, x1, y1, c):
        d.rectangle(P(x0, y0) + P(x1, y1), fill=c)

    LEJOS, CERCA, FILO, HUECO = (60, 68, 88, 255), (30, 35, 48, 255), (96, 112, 146, 255), (12, 14, 20, 255)

    def torre(x, an, frac, col, aguja=False):
        alto = frac * (400 - _boveda(x)) * .6
        top = 400 - alto
        R(x - an / 2, top, x + an / 2, 400, col)
        for k in range(int(an // 26) + 1):                      # almenas
            xx = x - an / 2 + k * 26
            R(xx, top - 18, min(xx + 13, x + an / 2), top, col)
        for sx in (-1, 1):                                      # pináculos de las esquinas
            xc = x + sx * (an / 2 - 6)
            d.polygon([P(xc - 9, top - 18), P(xc, top - 90), P(xc + 9, top - 18)], fill=col)
        if aguja:
            d.polygon([P(x - an * .32, top - 18), P(x, top - an * 1.25), P(x + an * .32, top - 18)], fill=col)
        d.line([P(x - an / 2, top), P(x + an / 2, top)], fill=FILO, width=max(1, int(3 * S)))
        filas = max(2, int(alto // 170))
        for i in range(filas):                                  # ventanas ojivales
            yy = top + 70 + i * (alto - 140) / filas
            for sx in ((-.22, .22) if an > 140 else (0,)):
                xw = x + sx * an
                R(xw - 11, yy, xw + 11, yy + 58, HUECO)
                d.pieslice(P(xw - 11, yy - 11) + P(xw + 11, yy + 11), 180, 360, fill=HUECO)

    for (x, an, fr) in ((-1300, 110, .62), (-300, 120, .78), (-80, 92, .9), (200, 130, .7), (430, 100, .82),
                        (1060, 120, .66), (1380, 104, .72)):
        torre(x, an, fr, LEJOS, aguja=rng.random() < .5)
    R(240, -40, 1420, 0, LEJOS)                                 # puente de columnas
    for xx in np.arange(260, 1420, 72):
        R(xx, 0, xx + 16, 400, LEJOS)
    d.line([P(240, -40), P(1420, -40)], fill=FILO, width=max(1, int(3 * S)))
    for (x, an, fr, ag) in ((-1760, 130, .7, False), (-1460, 180, .9, True), (-1160, 200, .8, False),
                            (-860, 160, .95, True), (640, 190, .85, False), (920, 170, .98, True), (1220, 210, .8, False),
                            (1520, 160, .9, True), (1790, 120, .7, False)):
        torre(x, an, fr, CERCA, aguja=ag)
    R(-720, -160, -480, 400, CERCA)                             # rotonda con cúpula
    d.pieslice(P(-720, -280) + P(-480, -40), 180, 360, fill=CERCA)
    R(-616, -330, -584, -270, CERCA)
    d.arc(P(-720, -280) + P(-480, -40), 180, 360, fill=FILO, width=max(1, int(3 * S)))
    for xx in np.arange(-700, -480, 44):
        R(xx, -110, xx + 10, 400, HUECO)
    R(300, 110, 460, 400, CERCA)                                # arco
    R(332, 210, 428, 400, HUECO)
    d.pieslice(P(332, 162) + P(428, 258), 180, 360, fill=HUECO)
    R(-2000, 400, 2000, 420, CERCA)
    for k in range(22):                                         # árboles de copa dorada al pie (tronco + copa alta)
        x = rng.uniform(-1900, 1900)
        if abs(x) < 380:
            continue
        hh = rng.uniform(110, 170)
        d.line([P(x, 400), P(x + rng.uniform(-8, 8), 400 - hh * .7)], fill=(40, 34, 26, 255), width=max(2, int(12 * S)))
        for j in range(4):
            r = rng.uniform(26, 40)
            xx, yy = x + rng.uniform(-34, 34), 400 - hh + rng.uniform(-24, 30)
            d.ellipse(P(xx - r, yy - r * .8) + P(xx + r, yy + r * .8),
                      fill=_mezcla((58, 56, 40), (96, 86, 50), rng.uniform(0, 1)) + (255,))
    return im


def forja_enterrada(icono=None, clave="INTENTO", permiso="Sin pedir permiso a los dioses",
                    titulo=("NOKRON", "Ciudad Eterna"), remate=("UN CIELO", "PINTADO"), nivel_final=.78, n_estrellas=26,
                    w=1500, h=820, semilla=3):
    """«La forja enterrada» (causa y castigo en una sola toma, en CORTE): un molde de piedra con el hueco de un señor
    SIN RASGOS (solo una corona sencilla) se llena de plata líquida que vierte el icono real `icono` (lágrima mimética)
    por un canal de colada; en la base del molde va grabado `clave`. Detrás, desenfocada, la silueta de Nokron (calcada
    de la captura: torres góticas con pináculos, rotonda con cúpula, puente de columnas, arco).
    Marcas (6): 0 entra el molde, el icono se inclina y empieza la colada · 1 «fabricarse»: la plata sube de los pies al
    pecho · 2 «sin pedir permiso»: baja una COLUMNA de luz dorada; la plata se congela a `nivel_final` (plomo mate con
    vetas doradas), el chorro se parte, la cabeza queda vacía con el contorno gris, `clave` pasa a CARMÍN y sale
    `permiso` en ámbar · 3 «lo enterraron»: la cámara se aleja con rebote, la ciudad se enfoca (`titulo`), cae una
    cortina de tierra que se apila en 4 estratos sobre la bóveda, corta la luz y todo tiembla · 4 «cielo pintado»: la
    cámara sube al techo; 5 pinceladas de azul con borde de pincel seco y `n_estrellas` gotas de pintura MATE (dos
    chorrean); `remate` con la 2.ª palabra en carmín · 5 «era de noche»: la cámara baja; una estrella se agrieta, la
    escama cae, rebota en la cúpula y deja ver la roca gris."""
    rng = np.random.default_rng(semilla)
    pan_bg, Mp = _panel(w, h)
    SU = 400.0                                                  # suelo de la plaza
    # --- ciudad (nítida y desenfocada)
    CS = .5
    ciudad = _nokron(CS, semilla + 2)
    ciudad_bl = ciudad.filter(ImageFilter.GaussianBlur(4.5))
    # --- molde: sprite en coordenadas locales (X + 300, Y + 360)
    OX, OY, MW, MH = 300, 360, 600, 790
    der = [(0, -272), (12, -250), (24, -272), (35, -250), (46, -272), (48, -222), (31, -222)]
    for k in range(1, 9):                                       # cabeza: media elipse de -222 a -142
        yy = -222 + 80 * k / 8
        der.append((46 * math.sqrt(max(0.0, 1 - ((yy + 186) / 50) ** 2)), yy))
    der += [(20, -140), (22, -118), (100, -104), (132, -84), (140, -50), (136, 60), (128, 140), (146, 240), (156, 300)]
    hueco = der + [(0, 300)] + [(-x, y) for (x, y) in reversed(der[1:])]
    hueco_px = [(x + OX, y + OY) for (x, y) in hueco]
    m_l = Image.new("L", (MW, MH), 0)
    ImageDraw.Draw(m_l).polygon(hueco_px, fill=255)
    MASK = np.array(m_l) > 127
    YT, YB = -272.0, 300.0
    base = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
    db = ImageDraw.Draw(base)
    db.rectangle((OX - 230, OY - 300, OX + 230, OY + 330), fill=PIEDRA + (255,))
    ray = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
    dr_ = ImageDraw.Draw(ray)
    for k in range(-40, 40):                                    # rayado del corte
        x0 = OX - 230 + k * 22
        dr_.line([(x0, OY + 330), (x0 + 630, OY - 300)], fill=ORO_OSC + (90,), width=2)
    rm = Image.new("L", (MW, MH), 0)
    ImageDraw.Draw(rm).rectangle((OX - 230, OY - 300, OX + 230, OY + 330), fill=255)
    ray.putalpha(Image.fromarray(np.minimum(np.array(ray.split()[3]), np.array(rm))))
    base.alpha_composite(ray)
    db.line([(OX, OY - 300), (OX, OY + 330)], fill=(24, 22, 20, 255), width=3)      # junta de las dos mitades
    db.rectangle((OX - 230, OY - 300, OX + 230, OY + 330), outline=ORO_OSC + (255,), width=3)
    db.rectangle((OX - 272, OY + 330, OX + 272, OY + 405), fill=(46, 42, 38, 255))   # peana con la palabra grabada
    db.line([(OX - 272, OY + 330), (OX + 272, OY + 330)], fill=ORO_OSC + (255,), width=3)
    canal = [(OX - 205, OY - 262), (OX - 205, OY + 288), (OX - 150, OY + 288)]
    db.polygon([(OX - 248, OY - 300), (OX - 162, OY - 300), (OX - 196, OY - 260), (OX - 214, OY - 260)], fill=(10, 9, 9, 255))
    db.line(canal, fill=(10, 9, 9, 255), width=16)
    db.line([(x - 9, y) for x, y in canal[:2]], fill=ORO_OSC + (200,), width=1)
    db.polygon(hueco_px, fill=(8, 8, 11, 255))
    # perímetro del hueco (para el contorno a trazos que corre)
    per, Lacc = [], 0.0
    for i in range(len(hueco_px)):
        a_, b_ = hueco_px[i], hueco_px[(i + 1) % len(hueco_px)]
        L = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
        per.append((a_, b_, Lacc, L))
        Lacc += L
    vetas = []                                                  # grietas doradas de la plata congelada
    for k in range(7):
        x, y = rng.uniform(-110, 110), YB - nivel_final * (YB - YT) + 4
        pts = [(x, y)]
        while y < YB - 8:
            y += rng.uniform(16, 34)
            x += rng.uniform(-16, 16)
            pts.append((x, y))
        vetas.append([(px + OX, py + OY) for px, py in pts])
    # --- icono, columna de luz, tierra, pinceladas, estrellas
    ic = _icono(icono, 150) if icono else None
    if ic is not None:
        ic = _brillo(ic.rotate(-14, resample=Image.BICUBIC, expand=True), 8, 1.1)
        ic = ic.resize((int(ic.width * .87), int(ic.height * .87)), Image.LANCZOS)
    CW = 340                                                    # columna: mundo 680 × 2400 a escala .5
    A = np.zeros((1200, CW, 4), np.float32)
    xs_ = np.arange(CW) - CW / 2
    prof = np.exp(-(xs_ / 95.0) ** 2) * .5 + np.exp(-(xs_ / 34.0) ** 2) * .5
    for yy in range(1200):
        v = yy / 1199
        A[yy, :, :3] = np.array(_mezcla(ORO, AMBAR, v), np.float32)
        A[yy, :, 3] = 235 * prof * (.5 + .5 * v)
    col_spr = Image.fromarray(A.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
    motas = [(rng.uniform(-150, 150), rng.uniform(0, 1), rng.uniform(2, 4.5)) for _ in range(30)]
    CAPAS = [0, 110, 220, 330, 1700]
    TIERRA = [TINTA, (88, 64, 36), (62, 46, 30), (76, 58, 36)]
    granos = [(rng.uniform(-2000, 2000), rng.uniform(0, 1), rng.uniform(2, 5), int(rng.integers(0, 4))) for _ in range(220)]
    trazos = []
    for k in range(5):
        x0, x1 = rng.uniform(-1500, -700), rng.uniform(700, 1500)
        if k % 2:
            x0, x1 = x1, x0
        off, an = rng.uniform(60, 250), rng.uniform(150, 220)
        cerdas = [(rng.uniform(-.5, .5), rng.uniform(.72, 1.0), rng.uniform(.0, .12), rng.uniform(-14, 14),
                   _mezcla(AZUL_PINTURA, (44, 60, 120), rng.uniform(0, 1))) for _ in range(34)]
        trazos.append((x0, x1, off, an, cerdas, k))
    estrellas = []
    for k in range(n_estrellas):
        x = rng.uniform(-1350, 1350)
        estrellas.append((x, _boveda(x) + rng.uniform(70, 300), rng.uniform(9, 18),
                          [rng.uniform(.6, 1.15) for _ in range(8)], rng.uniform(0, 1) < .5))
    XE = -600.0
    estrellas.append((XE, _boveda(XE) + 150, 34, [1, .8, 1.1, .9, 1, .85, 1.05, .95], True))   # la que se descascara
    chorrean = (3, 11)
    f_perm, f_tit, f_sub = fuente("i", 48), fuente("r", 54), fuente("i", 36)
    f_rem = fuente("b", 70)
    mascara = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    mascara = np.array(mascara.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255

    def nivel(dt, m):                                           # fracción de la colada y si ya se congeló
        m0, m1, m2 = m[0], m[1], m[2]
        if dt < m0 + .2:
            return 0.0
        if dt < m1:
            return .15 * _eo((dt - m0 - .2) / max(.3, m1 - m0 - .2))
        if dt < m2 + .35:
            return .15 + .55 * _eio((dt - m1) / max(.3, m2 - m1))
        return .7 + (nivel_final - .7) * _eo((dt - m2 - .35) / .3)

    def camara(dt, m):
        m1, m3, m4, m5 = m[1], m[3], m[4], m[5]
        z3 = .84 + .05 * _eio((min(dt, m3) - m1) / max(.5, m3 - m1))
        z, cy = z3, -62.0
        if dt >= m3:
            u = (dt - m3) / 1.0
            z = z3 + (.38 - z3) * _back(u, 1.2)
            cy = -62 + (-540 + 62) * _eio(u)
        if dt >= m4:
            u = _eio((dt - m4) / 1.1)
            z, cy = z + (.55 - z) * u, cy + (-880 - cy) * u
        if dt >= m5:
            u = _eio((dt - m5) / 1.0)
            z, cy = z + (.46 - z) * u, cy + (-600 - cy) * u
        return max(.2, z), 0.0, cy

    def fn(dt, dur, marcas):
        m = list(marcas)[:6]
        while len(m) < 6:
            m.append(m[-1] + 1.8 if m else .25)
        z, cx, cy = camara(dt, m)
        sx, sy = _sacudida(dt, m[3] + .9, 7, .35)
        ocx, ocy = w / 2 + sx, h / 2 + sy

        def T(X, Y):
            return ocx + (X - cx) * z, ocy + (Y - cy) * z

        def afin(spr, X0, Y0, esc):
            """Pinta `spr` (mundo: su píxel (0,0) en (X0, Y0), `esc` px por unidad) con la cámara, en una capa w×h."""
            a = esc / z
            return spr.transform((w, h), Image.AFFINE, (a, 0, (cx - X0) * esc - a * ocx, 0, a, (cy - Y0) * esc - a * ocy),
                                 resample=Image.BILINEAR)
        L = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        # --- ciudad: desenfocada mientras forjan, nítida al alejarse
        u_c = _eio((dt - m[3] - .1) / .8)
        cimg = Image.blend(ciudad_bl, ciudad, u_c) if 0 < u_c < 1 else (ciudad if u_c >= 1 else ciudad_bl)
        L.alpha_composite(_con_alfa(afin(cimg, -2000, -1200, CS), int(255 * (.55 + .45 * u_c))))
        # --- molde con la plata
        fr_ = nivel(dt, m)
        congela = _eo((dt - m[2] - .35) / .5)
        M = base.copy()
        dm = ImageDraw.Draw(M)
        ys = YB - fr_ * (YB - YT)
        if fr_ > 0:
            y0i, y1i = int(OY + YT) - 6, int(OY + YB) + 2
            x0i, x1i = OX - 162, OX + 162
            sub = MASK[y0i:y1i, x0i:x1i]
            yy, xx = np.mgrid[y0i:y1i, x0i:x1i].astype(np.float32)
            amp = 5 * (1 - congela)
            sup = OY + ys + amp * np.sin((xx - OX) * .05 + dt * 6)
            dentro = sub & (yy > sup)
            prof_ = np.clip((yy - sup) / 160, 0, 1)
            refl = np.maximum(0, np.sin((xx - OX) * .06 + dt * 2.2)) ** 8
            rgb = np.stack([226 - 70 * prof_, 230 - 66 * prof_, 238 - 60 * prof_], -1) + 34 * refl[..., None]
            men = (yy - sup) < 7
            rgb[men] = (246, 250, 255)
            plomo = np.array(PLOMO, np.float32) + 6 * np.sin(xx * .7 + yy * .3)[..., None]
            rgb = rgb * (1 - congela) + plomo * congela
            arr = np.array(M)
            reg = arr[y0i:y1i, x0i:x1i]
            reg[dentro, :3] = np.clip(rgb[dentro], 0, 255).astype(np.uint8)
            reg[dentro, 3] = 255
            M = Image.fromarray(arr)
            dm = ImageDraw.Draw(M)
            if congela > 0:                                     # vetas doradas de arriba abajo
                uv = _eo((dt - m[2] - .5) / .6)
                capa_v = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
                dv = ImageDraw.Draw(capa_v)
                for pts in vetas:
                    n = max(2, int(len(pts) * uv))
                    dv.line(pts[:n], fill=ORO + (230,), width=2)
                capa_v.putalpha(Image.fromarray(np.minimum(np.array(capa_v.split()[3]), np.array(m_l))))
                M.alpha_composite(capa_v)
                dm = ImageDraw.Draw(M)
        # chorro por el canal mientras cuelan
        pour = dt > m[0] + .15 and dt < m[2] + .45
        if dt > m[0] + .15:
            a_c = 255 if pour else int(255 * (1 - _eo((dt - m[2] - .45) / .6)))
            colc = _mezcla(PLATA, PLOMO, congela)
            if a_c > 4:
                dm.line(canal, fill=colc + (a_c,), width=8)
                if pour:
                    for k in range(12):
                        s = ((dt * 380 + k * 70) % 840)
                        x_, y_ = (canal[0][0], canal[0][1] + s) if s < 550 else (canal[1][0] + (s - 550) * .19, canal[1][1])
                        dm.line([(x_, y_), (x_, y_ + 14) if s < 550 else (x_ + 10, y_)], fill=(250, 252, 255, a_c), width=4)
        # contorno a trazos que corre (solo por encima de la plata); se apaga a gris al congelarse
        fase = dt * 60
        for (a_, b_, l0, Lg) in per:
            ymid = (a_[1] + b_[1]) / 2 - OY
            if fr_ > 0 and ymid > ys - 3:
                continue
            col = _mezcla(ORO, GRIS, congela)
            s = -((l0 + fase) % 26)
            while s < Lg:
                s0, s1 = max(0.0, s), min(Lg, s + 14)
                if s1 > s0:
                    p0 = (a_[0] + (b_[0] - a_[0]) * s0 / Lg, a_[1] + (b_[1] - a_[1]) * s0 / Lg)
                    p1 = (a_[0] + (b_[0] - a_[0]) * s1 / Lg, a_[1] + (b_[1] - a_[1]) * s1 / Lg)
                    dm.line([p0, p1], fill=col + (235,), width=3)
                s += 26
        # la palabra grabada: oro viejo -> carmín con brillo al congelarse
        uk = _eo((dt - m[2] - .4) / .5)
        if uk > 0:
            _txt_brillo(M, (OX, OY + 368), clave, fuente("b", 50), _mezcla(ORO_OSC, CARMIN, uk), "mm", 255, 9, 1.2 + uk,
                        track=14)
        else:
            _texto(dm, (OX, OY + 368), clave, fuente("b", 50), _mezcla(ORO_OSC, (30, 27, 24), .35), "mm", 255, track=14,
                   sombra=False)
        a_m = 255 * _eo((dt - m[0] + .25) / .4)
        L.alpha_composite(_con_alfa(afin(M, -OX, -OY, 1.0), int(a_m)))
        # --- icono que vierte y su hilo de plata
        if ic is not None:
            pop = _back((dt - m[0]) / .45, 1.6)
            if pop > .02:
                ic2 = ic.resize((max(1, int(ic.width * z * pop)), max(1, int(ic.height * z * pop))), Image.LANCZOS)
                xi, yi = T(-200, -455)
                L.alpha_composite(_con_alfa(ic2, int(255 * min(1, pop) * (1 - _eo((dt - m[3]) / .5)))),
                                  (int(xi - ic2.width / 2), int(yi - ic2.height / 2)))
        dl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dd = ImageDraw.Draw(dl)
        if dt > m[0] + .15 and dt < m[2] + 1.2:
            ytop, ybot = -385.0, -268.0
            if dt > m[2] + .35:                                 # el chorro se parte: abajo cae, arriba vuelve
                v = dt - m[2] - .35
                cut = -330.0
                dd.line([T(-205, ytop), T(-205, max(ytop, cut - 260 * v))], fill=PLATA + (230,), width=max(2, int(7 * z)))
                y_ca = cut + .5 * 2600 * v * v
                if y_ca < ybot:
                    dd.line([T(-205, y_ca), T(-205, min(ybot, y_ca + 50))], fill=PLATA + (230,), width=max(2, int(7 * z)))
            else:
                dd.line([T(-205, ytop), T(-205, ybot)], fill=PLATA + (235,), width=max(2, int(7 * z)))
                for k in range(3):
                    s = (dt * 300 + k * 40) % 117
                    dd.line([T(-205, ytop + s), T(-205, ytop + s + 12)], fill=(255, 255, 255, 235), width=max(2, int(4 * z)))
        L.alpha_composite(dl)
        # --- columna de luz (sin figura): baja del borde y congela la plata
        u_l = _eo((dt - m[2]) / .35)
        tapa = _eo((dt - m[3] - .05) / .9)
        a_l = u_l * (1 - tapa) * (1 - .25 * congela)
        if a_l > .01:
            yb_w = -2000 + (380 + 2000) * u_l
            filas = min(1200, int((yb_w + 2000) * .5))
            if filas > 2:
                spr = col_spr.crop((0, 1200 - filas, CW, 1200))
                k_p = 1 + .12 * math.sin(dt * 5.3)               # la luz late
                L.alpha_composite(_con_alfa(afin(spr, -CW, yb_w - filas / .5, .5), int(min(255, 215 * a_l * k_p))))
                capa_m = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                dmo = ImageDraw.Draw(capa_m)
                for (mx, ph, r) in motas:                       # motas doradas que bajan por la columna
                    my = -900 + ((dt * 160 + ph * 1300) % 1300)
                    if my < yb_w:
                        x_, y_ = T(mx, my)
                        dmo.ellipse((x_ - r, y_ - r, x_ + r, y_ + r), fill=(255, 236, 180, int(200 * a_l)))
                L.alpha_composite(capa_m)
        # --- tierra: cae y se apila en 4 estratos sobre la bóveda
        if dt > m[3]:
            capa_t = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            dt_ = ImageDraw.Draw(capa_t)
            F = 330 * min(1.0, tapa / .75) + 1370 * max(0.0, (tapa - .75) / .25)
            Xv0, Xv1 = cx - (w / 2 + 40) / z, cx + (w / 2 + 40) / z
            XS = np.linspace(max(-2200, Xv0), min(2200, Xv1), 60)
            for k in range(4):
                a_, b_ = CAPAS[k], min(CAPAS[k + 1], F)
                if b_ <= a_:
                    break
                lo = [T(X, _boveda(X) - a_) for X in XS]
                hi = [T(X, _boveda(X) - b_) for X in XS[::-1]]
                dt_.polygon(lo + hi, fill=TIERRA[k] + (255,))
                dt_.line(lo, fill=ORO_OSC + (200,), width=2)
            if tapa < 1:                                        # cortina de granos
                yv0 = cy - (h / 2) / z
                for (gx, ph, r, c) in granos:
                    if not (Xv0 < gx < Xv1):
                        continue
                    lim = _boveda(gx) - F
                    gy = yv0 + ((dt * 2600 + ph * 3000) % 3000)
                    if gy < lim:
                        x_, y_ = T(gx, gy)
                        dt_.rectangle((x_, y_, x_ + r, y_ + r * 1.6), fill=TIERRA[c] + (230,))
            vpol = _eo((dt - m[3] - .9) / .6)                   # polvo al asentarse
            if 0 < vpol < 1:
                for X in XS[::3]:
                    x_, y_ = T(X, _boveda(X) + 10)
                    r = (10 + 30 * vpol)
                    dt_.ellipse((x_ - r, y_ - r * .5, x_ + r, y_ + r * .5), fill=(120, 100, 70, int(110 * (1 - vpol))))
            L.alpha_composite(capa_t)
        # --- cielo pintado: pinceladas de pincel seco y estrellas mate que chorrean
        if dt > m[4]:
            capa_p = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            dp = ImageDraw.Draw(capa_p)
            for (x0, x1, off, an, cerdas, k) in trazos:
                u = _eo((dt - m[4] - .1 - .28 * k) / .7)
                if u <= 0:
                    continue
                for (o, fin, ini, wob, colr) in cerdas:
                    e = min(u, fin)
                    if e <= ini:
                        continue
                    pts = []
                    for s in np.linspace(ini, e, 24):
                        X = x0 + (x1 - x0) * s
                        Y = _boveda(X) + off + o * an + wob * math.sin(X / 230 + k) + 30 * math.sin(X / 420 + k)
                        pts.append(T(X, Y))
                    dp.line(pts, fill=colr + (235,), width=max(1, int(an / 34 * z * 1.5)))
            hueco_e = None
            for i, (X, Y, r, forma, gota) in enumerate(estrellas):
                t_e = m[4] + 1.5 + .04 * i
                if dt < t_e:
                    continue
                pop = _back((dt - t_e) / .25, 2.0)
                es_la = i == len(estrellas) - 1
                xs0, ys0 = T(X, Y)
                rr = r * z * pop
                col = _mezcla(PERGAMINO, LUNA, .35 if i % 3 else .0)
                if es_la and dt > m[5] + .35:
                    hueco_e = (xs0, ys0, rr)
                    continue
                pts = [(xs0 + rr * forma[j] * math.cos(j * math.pi / 4), ys0 + rr * forma[j] * .8 * math.sin(j * math.pi / 4))
                       for j in range(8)]
                dp.polygon(pts, fill=col + (240,))
                if i in chorrean:                               # la pintura chorrea
                    lg = 70 * _eo((dt - t_e - .4) / 1.8)
                    if lg > 1:
                        dp.line([(xs0, ys0), (xs0, ys0 + lg * z)], fill=col + (230,), width=max(2, int(5 * z)))
                        dp.ellipse((xs0 - 4 * z - 1, ys0 + lg * z - 3 * z, xs0 + 4 * z + 1, ys0 + lg * z + 5 * z), fill=col + (230,))
                if es_la and dt > m[5]:                         # se agrieta
                    g = _eo((dt - m[5]) / .3)
                    dp.line([(xs0 - rr * .9 * g, ys0 - rr * .2), (xs0 + rr * .1, ys0 + rr * .1), (xs0 + rr * .7 * g, ys0 - rr * .6)],
                            fill=(30, 26, 22, 255), width=max(2, int(3 * z)))
            if hueco_e is not None:                             # debajo de la pintura: la roca gris
                xs0, ys0, rr = hueco_e
                dp.polygon([(xs0 + rr * 1.1 * math.cos(j * .8), ys0 + rr * .9 * math.sin(j * .8)) for j in range(8)],
                           fill=(104, 98, 90, 255), outline=(40, 34, 30, 255))
                dp.line([(xs0 - rr * .5, ys0 - rr * .2), (xs0 + rr * .4, ys0 + rr * .3)], fill=(70, 64, 58, 255), width=2)
            L.alpha_composite(capa_p)
            if dt > m[5] + .35:                                 # la escama cae, rebota en la cúpula y sigue cayendo
                v = dt - m[5] - .35
                X, Y, r = estrellas[-1][0], estrellas[-1][1], estrellas[-1][2]
                G, Yc = 3000.0, -330.0
                t1 = math.sqrt(2 * (Yc - Y) / G)
                if v < t1:
                    fx_, fy_, an = X, Y + .5 * G * v * v, v * 5
                else:
                    tau = v - t1
                    vb = -.35 * G * t1
                    fx_, fy_, an = X + 260 * tau, Yc + vb * tau + .5 * G * tau * tau, t1 * 5 + tau * 11
                xs0, ys0 = T(fx_, fy_)
                rr = r * z * 1.25
                capa_f = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                ImageDraw.Draw(capa_f).polygon([(xs0 + rr * math.cos(an + j * 2.1), ys0 + rr * .7 * math.sin(an + j * 2.1)) for j in range(3)],
                                               fill=PERGAMINO + (255,), outline=AZUL_PINTURA + (255,))
                L.alpha_composite(capa_f)
        # --- recorte con esquinas redondas y panel
        Aa = np.array(L)
        Aa[..., 3] = (Aa[..., 3].astype(np.float32) * mascara).astype(np.uint8)
        im = pan_bg.copy()
        im.alpha_composite(Image.fromarray(Aa), (Mp, Mp))
        ui = Image.new("RGBA", im.size, (0, 0, 0, 0))
        du = ImageDraw.Draw(ui)
        a_p = 255 * _eo((dt - m[2] - .2) / .4) * (1 - _eio((dt - m[3] - .2) / .4))
        if a_p > 2:
            _txt_brillo(ui, (Mp + w - 60, Mp + 70), permiso, f_perm, AMBAR, "rm", a_p, 8, 1.3)
        a_t = 255 * _eo((dt - m[3] - .5) / .5) * (1 - _eio((dt - m[4] - .1) / .4))
        if a_t > 2:
            _texto(du, (Mp + 60, Mp + 80), titulo[0], f_tit, PERGAMINO, "ls", a_t, track=12)
            _texto(du, (Mp + 62, Mp + 124), titulo[1], f_sub, ORO, "ls", a_t)
            _filete(du, Mp + 180, Mp + 142, 130, alfa=a_t)
        if dt > m[4] + .15:                                     # remate: «UN CIELO PINTADO», la 2.ª palabra en carmín
            u = (dt - m[4] - .15) / .45
            esc = 1.12 - .12 * _back(u, 1.6) if u < 1 else 1.0
            a_r = 255 * _eo(u)
            t1, t2 = remate[0] + " ", remate[1]
            w1, w2 = du.textlength(t1, font=f_rem), du.textlength(t2, font=f_rem)
            cap = Image.new("RGBA", (int(w1 + w2 + 80), 140), (0, 0, 0, 0))
            _texto(ImageDraw.Draw(cap), (40, 70), t1, f_rem, LUNA, "lm", a_r)
            _txt_brillo(cap, (40 + w1, 70), t2, f_rem, CARMIN, "lm", a_r, 9, 1.6)
            if abs(esc - 1) > .005:
                cap = cap.resize((int(cap.width * esc), int(cap.height * esc)), Image.LANCZOS)
            band = Image.new("RGBA", (int(w1 + w2 + 120), 120), (0, 0, 0, 0))
            ImageDraw.Draw(band).rounded_rectangle((0, 0, band.width - 1, 119), 18, fill=(6, 7, 10, int(170 * _eo(u))))
            ui.alpha_composite(band, (int(Mp + w / 2 - band.width / 2), int(Mp + h - 150)))
            ui.alpha_composite(cap, (int(Mp + w / 2 - cap.width / 2), int(Mp + h - 90 - cap.height / 2)))
        im.alpha_composite(ui)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))

    return fn


# ---------------------------------------------------------------------------------------------------------------------
# eclipse_fallido (er_lugares_pisaste: p2_4-p2_5, p2b_0 y p2b_6) - «El sol que no se dejó tragar»
# ---------------------------------------------------------------------------------------------------------------------
def _castillo_sol(w, h, base=650, semilla=7):
    """Silueta plana del Castillo de Sól a contraluz (calcada del perfil de la captura): muralla almenada, torres
    redondas, torreón con tejado en punta, frontón de la iglesia con rosetón, la torre más alta (la del alma) y pinos
    nevados, con nieve en las almenas. Devuelve (capa RGBA w×h, ventanas [(x, y, de_la_torre_alta)], cima de la torre
    alta (x, y))."""
    rng = np.random.default_rng(semilla)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    SIL, NIEVE = (20, 22, 28, 255), PERGAMINO + (200,)
    ventanas = []

    def almenas(x0, x1, y, paso=18):
        x = x0
        while x < x1:
            d.rectangle((x, y - 12, min(x + paso / 2, x1), y), fill=SIL)
            d.line([(x, y - 12), (min(x + paso / 2, x1), y - 12)], fill=NIEVE, width=2)
            x += paso
    sx = w / 1500
    for (x, hh) in ((70, 170), (115, 210), (160, 150), (1390, 190), (1430, 230), (1468, 160)):   # pinos
        x *= sx
        for k in range(4):
            yb, an = base - k * hh * .22, hh * .28 * (1 - k * .18)
            d.polygon([(x - an, yb), (x, yb - hh * .42), (x + an, yb)], fill=SIL)
            d.line([(x - an * .6, yb - hh * .12), (x, yb - hh * .3)], fill=NIEVE, width=2)
    d.rectangle((170 * sx, 560, 1330 * sx, base), fill=SIL)
    almenas(170 * sx, 1330 * sx, 560)
    for (x, r, top) in ((230, 50, 500), (470, 58, 470), (780, 48, 520), (1180, 60, 490)):          # torres redondas
        x *= sx
        d.rectangle((x - r, top, x + r, base), fill=SIL)
        almenas(x - r - 6, x + r + 6, top, 16)
        d.rectangle((x - r - 6, top, x + r + 6, top + 10), fill=SIL)
        for yy in (top + 40, top + 95):
            ventanas.append((x + rng.uniform(-r * .4, r * .4), yy, False))
    x = 620 * sx                                                # torreón con tejado en punta
    d.rectangle((x - 60, 430, x + 60, base), fill=SIL)
    d.polygon([(x - 70, 432), (x, 352), (x + 70, 432)], fill=SIL)
    d.line([(x - 70, 432), (x, 352)], fill=NIEVE, width=3)
    for yy in (470, 530):
        ventanas += [(x - 25, yy, False), (x + 25, yy, False)]
    x = 900 * sx                                                # iglesia: frontón y rosetón
    d.rectangle((x - 70, 470, x + 70, base), fill=SIL)
    d.polygon([(x - 80, 472), (x, 410), (x + 80, 472)], fill=SIL)
    d.line([(x - 80, 472), (x, 410), (x + 80, 472)], fill=NIEVE, width=2)
    ventanas.append((x, 500, False))
    ventanas += [(x - 40, 560, False), (x + 40, 560, False)]
    xa, ya = 1020 * sx, 330                                     # la torre más alta (la del alma)
    d.rectangle((xa - 36, ya, xa + 36, base), fill=SIL)
    d.rectangle((xa - 44, ya, xa + 44, ya + 12), fill=SIL)
    almenas(xa - 44, xa + 44, ya, 14)
    ventanas += [(xa, ya + 60, True), (xa, ya + 130, False), (xa, ya + 200, False)]
    for k in range(9):                                          # ventanas de la muralla
        ventanas.append((rng.uniform(260, 1300) * sx, rng.uniform(590, 630), False))
    for yy in range(base, h):                                   # suelo nevado
        v = (yy - base) / max(1, h - base)
        d.line([(0, yy), (w, yy)], fill=(int(46 - 18 * v), int(50 - 18 * v), int(62 - 20 * v), 255))
    d.line([(0, base), (w, base)], fill=(150, 160, 180, 160), width=2)
    return im, ventanas, (xa, ya)


def _rico(d, xy, s, f, a, base=PERGAMINO):
    """Una línea centrada con marcas: *x* en oro, ~x~ en carmín (subtítulos de diálogo del juego)."""
    trozos, col, buf = [], base, ""
    for ch in s:
        if ch in "*~":
            if buf:
                trozos.append((buf, col))
            buf = ""
            mc = ORO if ch == "*" else CARMIN
            col = base if col == mc else mc
        else:
            buf += ch
    if buf:
        trozos.append((buf, col))
    ancho = sum(d.textlength(t, font=f) for t, _ in trozos)
    x = xy[0] - ancho / 2
    for t, c in trozos:
        _texto(d, (x, xy[1]), t, f, c, "lm", a)
        x += d.textlength(t, font=f)


def eclipse_fallido(pasos, quien=None, desde=0.0, destinatario=None, arma=None, w=1500, h=760, semilla=4):
    """«El sol que no se dejó tragar»: un sol FRÍO (corona de púas curvas como el filo del Shotel) sobre la silueta del
    Castillo de Sól, con un altar de huesos GENÉRICOS (cráneo y costillar, sin nombre) y una chispa de ceniza en el
    pecho. El eclipse avanza como un disco negro desde arriba a la izquierda y se mide solo por el COLOR que pierde el
    sol (azul helado -> PLATA, «carente de color»); nunca lo tapa entero (tope 0,86).
    `pasos` = [(acción, texto, original), …], una por marca. Acciones: «sol» (se enciende con rebote y abre la corona),
    «frio» (pasa a azul helado, nieva, sube el castillo y se encienden sus ventanas), «muerde» (el disco muerde: 0,35),
    «avanza» (0,72), «huesos» (sube el altar), «chispa» (la chispa late), «alma» (alma azul arrodillada en la torre
    alta y, si `destinatario` = (nombre, png, (x0, y0, x1, y1) relativo), su camafeo con la CARA, apagado, sin
    respuesta), «falla» (sacudida, anillo de diamante, el disco se va y vuelve el azul), «apaga» (las ventanas se
    apagan de abajo arriba salvo la del alma), «sin_alma» (la chispa muere con humo y sale «sin alma»), «arma» (el PNG
    `arma` = Shotel encaja su media luna sobre el borde del sol y se funde en la corona; las ventanas titilan
    nerviosas), «bucle» (el disco va y vuelve cada vez más rápido; cada retirada deja una media luna fantasma; no
    termina), «texto» (solo cambia el subtítulo). `texto` = subtítulo de una línea (*x* oro, ~x~ carmín; "" lo
    borra; None no lo cambia); `original` = la línea inglesa en pequeño; `quien` = hablante en versalitas encima.
    `desde` = cobertura inicial (2.ª y 3.ª aparición: el castillo y el altar ya están)."""
    rng = np.random.default_rng(semilla)
    pan_bg, Mp = _panel(w, h)
    SC, SR = (w / 2, 235.0), 100.0
    DIRX, DIRY = -math.sqrt(.5), -math.sqrt(.5)
    acciones = [p[0] for p in pasos]
    cast, ventanas, cima = _castillo_sol(w, h)
    fases_v = [rng.uniform(0, 6.28) for _ in ventanas]
    S = int(2 * (SR + 95))
    yy_, xx_ = np.mgrid[0:S, 0:S].astype(np.float32)
    rr_ = np.hypot(xx_ - S / 2, yy_ - S / 2)
    HALO = np.clip(np.exp(-(rr_ - SR) / 34.0), 0, 1) * (rr_ > SR - 2)
    DISCO = np.clip(SR + .8 - rr_, 0, 1)
    LUM = .8 + .2 * np.clip(1 - (rr_ / SR) ** 2, 0, 1)
    angs = [2 * math.pi * k / 28 + rng.uniform(-.05, .05) for k in range(28)]
    largos = [rng.uniform(.75, 1.25) for _ in range(28)]
    nieve = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0, 6.28), k % 2) for k in range(170)]
    camafeo = None
    if destinatario:
        src = Image.open(destinatario[1]).convert("RGB")
        bx = destinatario[2] if len(destinatario) > 2 else (.10, .20, .66, .76)
        c_ = src.crop((int(bx[0] * src.width), int(bx[1] * src.height), int(bx[2] * src.width), int(bx[3] * src.height)))
        c_ = c_.resize((156, 156), Image.LANCZOS)
        g = np.array(c_.convert("L").convert("RGB")).astype(np.float32)
        A = np.array(c_).astype(np.float32) * .45 + g * .55
        A = A * np.array((.92, .96, 1.06), np.float32)
        c_ = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert("RGBA")
        mk = Image.new("L", (156, 156), 0)
        ImageDraw.Draw(mk).ellipse((0, 0, 155, 155), fill=255)
        c_.putalpha(mk)
        camafeo = Image.new("RGBA", (176, 176), (0, 0, 0, 0))
        dc = ImageDraw.Draw(camafeo)
        dc.ellipse((0, 0, 175, 175), fill=(10, 8, 6, 255))
        camafeo.alpha_composite(c_, (10, 10))
        dc.ellipse((4, 4, 171, 171), outline=ORO + (255,), width=4)
    shotel = None
    if arma:
        ic = Image.open(arma).convert("RGBA")
        k = SR * 1.02 / (.233 * ic.width)                        # el filo interior del arco = el borde del sol
        shotel = (ic.resize((int(ic.width * k), int(ic.height * k)), Image.LANCZOS), .374, .58)
    f_sub, f_ori, f_quien = fuente("r", 46), fuente("i", 28), fuente("r", 24)

    def cuando(acc, m):
        return m[acciones.index(acc)] if acc in acciones else None

    def cobertura(dt, m):
        c = desde
        for i, (acc, _, _) in enumerate(pasos):
            t0 = m[i]
            if dt <= t0:
                break
            if acc == "muerde":
                c = c + (.35 - c) * _back((dt - t0) / .9, 1.2)
            elif acc == "avanza":
                c = c + (.72 - c) * _back((dt - t0) / 1.1, 1.2)
            elif acc == "falla":
                c = c + (-1.7 - c) * _eio((dt - t0 - .15) / 1.4)
            elif acc == "bucle":
                tau, D, k = dt - t0, 1.2, 0
                while tau > D:
                    tau -= D
                    k += 1
                    D = max(.5, D * .78)
                return -.3 + 1.04 * math.sin(math.pi * tau / D) ** 1.2, k
        return c, -1

    def ciclos_bucle(dt, m):
        t0 = cuando("bucle", m)
        if t0 is None or dt <= t0:
            return []
        out, t, D = [], t0, 1.2
        while t + D <= dt:
            out.append(t + D)
            t += D
            D = max(.5, D * .78)
        return out

    def sol_sprite(cc, ck, largo, vivo):
        A = np.zeros((S, S, 4), np.float32)
        a_h = HALO * .42 * vivo
        A[..., :3] = np.array(ck, np.float32)
        A[..., 3] = a_h
        pm = Image.new("L", (S, S), 0)
        dp = ImageDraw.Draw(pm)
        for a0, lg in zip(angs, largos):
            L = (34 + 42 * largo) * lg * vivo
            pts = []
            for j in range(7):
                v = j / 6
                r = SR - 4 + L * v
                aa = a0 + .16 * v * v
                hw = .055 * (1 - v) + .004
                pts.append((S / 2 + r * math.cos(aa - hw), S / 2 + r * math.sin(aa - hw)))
            for j in range(6, -1, -1):
                v = j / 6
                r = SR - 4 + L * v
                aa = a0 + .16 * v * v
                hw = .055 * (1 - v) + .004
                pts.append((S / 2 + r * math.cos(aa + hw), S / 2 + r * math.sin(aa + hw)))
            dp.polygon(pts, fill=230)
        a_s = np.array(pm.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255
        ck2 = np.array(_mezcla(ck, (255, 255, 255), .25), np.float32)
        A[..., :3] = A[..., :3] * (1 - a_s[..., None]) + ck2 * a_s[..., None]
        A[..., 3] = np.maximum(A[..., 3], a_s)
        a_d = DISCO * vivo
        A[..., :3] = A[..., :3] * (1 - a_d[..., None]) + np.array(cc, np.float32) * LUM[..., None] * a_d[..., None]
        A[..., 3] = np.maximum(A[..., 3], a_d)
        A[..., 3] *= 255
        return Image.fromarray(np.clip(A, 0, 255).astype(np.uint8))

    def fn(dt, dur, marcas):
        m = list(marcas)[:len(pasos)]
        while len(m) < len(pasos):
            m.append(m[-1] + 1.6 if m else .3)
        t_sol, t_frio, t_hue = cuando("sol", m), cuando("frio", m), cuando("huesos", m)
        t_alma, t_falla, t_apaga = cuando("alma", m), cuando("falla", m), cuando("apaga", m)
        t_sin, t_arma, t_chis = cuando("sin_alma", m), cuando("arma", m), cuando("chispa", m)
        vivo = 1.0 if t_sol is None else max(0.0, _back((dt - t_sol) / .5, 1.6)) if dt > t_sol else 0.0
        u_frio = 1.0 if t_frio is None else _eo((dt - t_frio) / .8)
        cov, k_b = cobertura(dt, m)
        cov_v = max(0.0, cov)
        perd = min(1.0, cov_v / .86)
        if t_alma is not None and (t_falla is None or dt < t_falla):   # el disco empuja sin poder cerrar
            cov_v += .012 * math.sin(dt * 23)
        sx, sy = _sacudida(dt, t_falla, 6, .45)
        mundo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dw = ImageDraw.Draw(mundo)
        # --- sol frío
        if vivo > .01:
            cc = _mezcla(_mezcla((255, 248, 236), HIELO_SOL, u_frio), PLATA, perd)
            ck = _mezcla(_mezcla((255, 236, 200), LUNA, u_frio), PLATA, perd)
            largo = .35 + .65 * cov_v / .72 if t_falla is None or dt < t_falla else max(.2, cov_v)
            spr = sol_sprite(cc, ck, min(1.4, largo), min(1.0, vivo))
            if vivo != 1:
                ns = max(2, int(S * vivo))
                spr = spr.resize((ns, ns), Image.LANCZOS)
            mundo.alpha_composite(spr, (int(SC[0] - spr.width / 2), int(SC[1] - spr.height / 2)))
        # medias lunas fantasma del bucle
        for k, tf in enumerate(ciclos_bucle(dt, m)):
            a = 160 * (1 - _eo((dt - tf) / 2.2))
            if a > 3:
                rr = SR * (1.16 + .07 * k)
                dw.arc((SC[0] - rr, SC[1] - rr, SC[0] + rr, SC[1] + rr), 150, 300, fill=PLATA + (int(a),), width=3)
        # --- el disco del eclipse
        disco_on = desde > 0 or any(a_ in ("muerde", "avanza", "bucle") and dt > m[i] for i, a_ in enumerate(acciones))
        if disco_on and cov > -1.6 and vivo > .5:
            dist = 2 * SR * (1 - cov_v) if cov >= 0 else 2 * SR * (1 - cov)
            dx, dy = SC[0] + DIRX * dist, SC[1] + DIRY * dist
            rd = SR * 1.03
            if t_alma is not None and (t_falla is None or dt < t_falla):
                dx += 1.5 * math.sin(dt * 31)
            dw.ellipse((dx - rd, dy - rd, dx + rd, dy + rd), fill=(6, 6, 9, 255), outline=(60, 66, 80, 255), width=2)
        # anillo de diamante al destaparse (falla)
        if t_falla is not None and t_falla + .1 < dt < t_falla + 1.3:
            v = (dt - t_falla - .1) / 1.2
            a = math.sin(math.pi * min(1, v)) ** .7
            px, py = SC[0] - DIRX * SR * .97, SC[1] - DIRY * SR * .97
            perla = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
            dp = ImageDraw.Draw(perla)
            dp.ellipse((96, 96, 124, 124), fill=(255, 255, 255, 255))
            for ang in (0, math.pi / 2):
                L = 90 * a
                dp.line([(110 - L * math.cos(ang), 110 - L * math.sin(ang)), (110 + L * math.cos(ang), 110 + L * math.sin(ang))],
                        fill=(255, 255, 255, 230), width=3)
            perla = _brillo(perla, 18, 2.2)
            mundo.alpha_composite(_con_alfa(perla, int(255 * a)), (int(px - 110), int(py - 110)))
        # --- castillo (sube con rebote si hay «frio»), ventanas que rezan
        dy_c = 0.0 if t_frio is None else 260 * (1 - _back((dt - t_frio) / .8, 1.4)) if dt > t_frio else 260
        a_c = 1.0 if t_frio is None else _eo((dt - t_frio) / .4)
        if a_c > .01:
            mundo.alpha_composite(_con_alfa(cast, int(255 * a_c)) if a_c < 1 else cast, (0, int(dy_c)))
            dw = ImageDraw.Draw(mundo)
            nerv = 1.0 if t_arma is not None and dt > t_arma else 0.0
            ys_v = sorted(set(int(v[1]) for v in ventanas), reverse=True)
            for j, (vx, vy, alta) in enumerate(ventanas):
                on = a_c * (_eo((dt - (t_frio or -9) - .3 - .03 * j) / .3) if t_frio is not None else 1.0)
                if t_apaga is not None and dt > t_apaga and not alta:
                    orden = ys_v.index(int(vy)) / max(1, len(ys_v) - 1)
                    on *= 1 - _eo((dt - t_apaga - 1.4 * orden) / .25)
                fl = .75 + .25 * math.sin(dt * (3 + 9 * nerv) + fases_v[j]) + nerv * .3 * math.sin(dt * 31 + j)
                a = 255 * on * max(0.0, min(1.0, fl))
                if a > 3:
                    dw.ellipse((vx - 4, vy + dy_c - 6, vx + 4, vy + dy_c + 6), fill=AMBAR + (int(a),))
        # nieve en dos capas
        a_n = u_frio
        if a_n > .01:
            for (px_, ph, fase, capa) in nieve:
                vel, r = (38, 1.6) if capa == 0 else (70, 2.6)
                x = (px_ * w + 18 * math.sin(dt * .9 + fase) - dt * (6 if capa else 3)) % w
                y = (ph * h + dt * vel) % h
                dw.ellipse((x - r, y - r, x + r, y + r), fill=(226, 232, 244, int((110 if capa == 0 else 190) * a_n)))
        # --- altar con huesos genéricos y la chispa
        a_alt = 1.0 if t_hue is None else _back((dt - t_hue) / .6, 1.4) if dt > t_hue else 0.0
        if a_alt > .01:
            oy = 110 * (1 - a_alt)
            capa = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            ax, ay = 220, 640 + oy                               # altar delante, a la izquierda (fuera del subtítulo)
            gris = 0.0 if t_sin is None else _eo((dt - t_sin) / .8)
            hueso = _mezcla((214, 204, 180), GRIS, .7 * gris)
            dc.rectangle((ax - 150, ay, ax + 150, ay + 110), fill=(64, 60, 56, 255))
            dc.rectangle((ax - 168, ay - 14, ax + 168, ay + 4), fill=(84, 78, 72, 255), outline=(30, 28, 26, 255))
            dc.ellipse((ax - 136, ay - 62, ax - 84, ay - 14), fill=hueso + (255,))           # cráneo
            dc.rectangle((ax - 124, ay - 24, ax - 96, ay - 10), fill=hueso + (255,))
            dc.ellipse((ax - 125, ay - 46, ax - 113, ay - 34), fill=(20, 18, 16, 255))
            dc.ellipse((ax - 108, ay - 46, ax - 96, ay - 34), fill=(20, 18, 16, 255))
            dc.line([(ax - 62, ay - 20), (ax + 132, ay - 20)], fill=hueso + (255,), width=7)  # costillar
            for k in range(7):
                xr = ax - 44 + 27 * k
                dc.arc((xr - 17, ay - 68, xr + 17, ay - 6), 200, 340, fill=hueso + (255,), width=6)
            mundo.alpha_composite(capa)
            # la chispa: se entibia con el eclipse, casi prende, y muere
            calor = min(1.0, max(0.0, (cov_v - .15) / .6))
            if t_chis is not None and dt > t_chis:
                calor = max(calor, .75 + .2 * math.sin((dt - t_chis) * 9))
            if t_sin is not None and dt > t_sin:
                calor *= (1 - _eo((dt - t_sin) / .6)) * (.6 + .4 * math.sin(dt * 47))
            cxp, cyp = ax + 38, ay - 32
            col = _mezcla(GRIS, AMBAR, calor)
            ch = Image.new("RGBA", (80, 80), (0, 0, 0, 0))
            r = 4 + 4 * calor
            ImageDraw.Draw(ch).ellipse((40 - r, 40 - r, 40 + r, 40 + r), fill=col + (int(120 + 135 * max(calor, .15)),))
            if calor > .05:
                ch = _brillo(ch, 6 + 8 * calor, 1 + 1.5 * calor)
            mundo.alpha_composite(ch, (int(cxp - 40), int(cyp - 40)))
            if t_sin is not None and dt > t_sin + .3:            # hilo de humo gris
                v = dt - t_sin - .3
                dw = ImageDraw.Draw(mundo)
                for j in range(16):
                    yy = cyp - 6 - j * 7 - 10 * v
                    xx = cxp + 7 * math.sin(j * .6 + v * 2.5) * (j / 16)
                    al = 110 * (1 - j / 16) * min(1, v * 2)
                    dw.ellipse((xx - 2.5, yy - 2.5, xx + 2.5, yy + 2.5), fill=GRIS + (int(al),))
        # --- el alma de la azotea (B): arrodillada, con halo, en la torre más alta
        if t_alma is not None and dt > t_alma:
            pa = _back((dt - t_alma) / .5, 1.6)
            xs_, ys_ = cima[0], cima[1] + dy_c
            al = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
            da = ImageDraw.Draw(al)
            da.ellipse((48, 30, 66, 48), fill=LUNA + (235,))
            da.polygon([(52, 48), (66, 48), (74, 74), (88, 92), (50, 96), (44, 72)], fill=LUNA + (215,))
            da.ellipse((44, 20, 70, 28), outline=(220, 236, 255, 230), width=2)
            al = _brillo(al, 7, 1.6)
            ns = max(2, int(120 * pa))
            al = al.resize((ns, ns), Image.LANCZOS)
            mundo.alpha_composite(al, (int(xs_ - ns / 2), int(ys_ - ns * .8)))
        # --- capa del mundo con la sacudida
        im = pan_bg.copy()
        im.alpha_composite(mundo, (int(Mp + sx), int(Mp + sy)))
        ui = Image.new("RGBA", im.size, (0, 0, 0, 0))
        du = ImageDraw.Draw(ui)
        # camafeo con la CARA (sin respuesta) y la línea punteada desde el alma
        if camafeo is not None and t_alma is not None and dt > t_alma + .25:
            pc = _back((dt - t_alma - .25) / .5, 1.6)
            xc, yc = Mp + w - 150, Mp + 140
            _punteada(du, (Mp + cima[0] + 14, Mp + cima[1] - 30), (xc - 80, yc + 40), _eo((dt - t_alma - .4) / .6), dt * 20,
                      ORO_OSC, 150, 10, 9, 2)
            ns = max(2, int(176 * pc))
            ui.alpha_composite(camafeo.resize((ns, ns), Image.LANCZOS), (int(xc - ns / 2), int(yc - ns / 2)))
            _texto(du, (xc, yc + 106), destinatario[0].upper(), fuente("r", 28), ORO, "mm", 255 * min(1, pc), track=6)
        if t_sin is not None and dt > t_sin + .4:               # rótulo «sin alma», sin nombre
            _texto(du, (Mp + 220, Mp + 548), "SIN ALMA", fuente("r", 32), GRIS, "mm", 255 * _eo((dt - t_sin - .4) / .5),
                   track=8)
        # Shotel: encaja su media luna sobre el borde del sol y se funde en la corona
        if shotel is not None and t_arma is not None and dt > t_arma:
            v = dt - t_arma
            ic, fx_, fy_ = shotel
            esc = 1.55 - .55 * _back(v / .7, 1.4)
            a = 255 * _eo(v / .3) * (1 - .75 * _eo((v - 1.6) / 1.4))
            ns = (max(2, int(ic.width * esc)), max(2, int(ic.height * esc)))
            ic2 = ic.resize(ns, Image.LANCZOS) if esc != 1 else ic
            ui.alpha_composite(_con_alfa(ic2, int(a)), (int(Mp + sx + SC[0] - fx_ * ns[0]), int(Mp + sy + SC[1] - fy_ * ns[1])))
        # subtítulo de diálogo: hablante, línea y original inglés
        txt, ori, t_txt, t_fin = None, None, None, None
        for i, (acc, tx, og) in enumerate(pasos):
            if m[i] <= dt and tx is not None:
                if tx == "":
                    t_fin = m[i]
                else:
                    txt, ori, t_txt, t_fin = tx, og, m[i], None
        if txt:
            a = 255 * _eo((dt - t_txt) / .25) * (1 - (_eo((dt - t_fin) / .3) if t_fin else 0))
            if a > 2:
                band = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(band).rounded_rectangle((Mp + w / 2 - 360, Mp + h - 128, Mp + w / 2 + 360, Mp + h - 14), 16,
                                                       fill=(6, 6, 8, int(.62 * a)))
                im.alpha_composite(band)
                if quien:
                    _texto(du, (Mp + w / 2, Mp + h - 108), quien.upper(), f_quien, ORO_OSC, "mm", a, track=5)
                _rico(du, (Mp + w / 2, Mp + h - 72), txt, f_sub, a)
                if ori:
                    _texto(du, (Mp + w / 2, Mp + h - 34), ori, f_ori, GRIS, "mm", a * .9)
        im.alpha_composite(ui)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))

    return fn


# ------------------------------------------------------------------ er_lugares_pisaste (4-dic-2026): mesa_peones
BRONCE, MARFIL, CENIZA, NOGAL = (172, 120, 64), (226, 214, 188), (112, 108, 102), (70, 44, 26)
RT_MESA, ALTO_MESA, LUZ_GRACIA = 600.0, 260.0, 560.0   # radio de la mesa, su altura sobre las losas y la de la luz (u)
_MESA_TEX = {}
_MAT_PIEZA = {"hierro": (HIERRO, ORO), "marfil": (MARFIL, ORO_OSC), "bronce": (BRONCE, ORO), "ceniza": (CENIZA, (84, 80, 76))}


def _comp(dst, src, x, y):
    """alpha_composite que admite que `src` se salga del cuadro por cualquier lado."""
    x, y = int(round(x)), int(round(y))
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(dst.width, x + src.width), min(dst.height, y + src.height)
    if x1 > x0 and y1 > y0:
        dst.alpha_composite(src, (x0, y0), (x0 - x, y0 - y, x1 - x, y1 - y))


def _cara_redonda(ruta, foco, lado, brillo=1.0):
    """Cara recortada en círculo de `lado` px; foco = (cx, cy, zoom) con el mismo convenio que peg_estilos._encuadre."""
    from PIL import ImageEnhance
    im = Image.open(ruta).convert("RGB")
    cx, cy, z = foco
    cw = min(im.width / z, im.height)
    x0 = min(max(0, cx * im.width - cw / 2), im.width - cw)
    y0 = min(max(0, cy * im.height - cw / 2), im.height - cw)
    c = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + cw))).resize((lado, lado), Image.LANCZOS)
    if brillo != 1.0:
        c = ImageEnhance.Brightness(c).enhance(brillo)
    c = c.filter(ImageFilter.UnsharpMask(2, 50, 2)).convert("RGBA")
    m = Image.new("L", (lado * 2, lado * 2), 0)
    ImageDraw.Draw(m).ellipse((0, 0, lado * 2 - 1, lado * 2 - 1), fill=255)
    c.putalpha(m.resize((lado, lado), Image.LANCZOS))
    return c


class _CamMesa:
    """Cámara de cine sobre la mesa: mira a (tx, ty, tz) desde la distancia D con elevación `el` (grados sobre la mesa),
    `yaw` (0 = desde nuestro lado, las 6 del reloj; la cabecera de Gideon son las 12) y `roll` (grados). Mundo: X a la
    derecha, Y hacia nosotros, Z arriba; 1 u = 1 px de la textura de la mesa."""

    def __init__(s, tx, ty, tz, D, el, yaw, roll, W, H, F):
        e, y = math.radians(el), math.radians(yaw)
        s.t = np.array([tx, ty, tz], float)
        s.C = s.t + D * np.array([math.cos(e) * math.sin(y), math.cos(e) * math.cos(y), math.sin(e)])
        f = s.t - s.C
        s.f = f / np.linalg.norm(f)
        r = np.cross([0.0, 0.0, 1.0], s.f)
        s.r = r / np.linalg.norm(r)
        s.u = np.cross(s.f, s.r)
        s.cr, s.sr = math.cos(math.radians(roll)), math.sin(math.radians(roll))
        s.W, s.H, s.F = W, H, F

    def p(s, X, Y, Z=0.0):
        """(X, Y, Z) del mundo (escalares o arrays) -> (x, y) en el cuadro y la profundidad zc."""
        P = np.stack(np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float), np.asarray(Z, float)), -1) - s.C
        xc, yc, zc = P @ s.r, P @ s.u, np.maximum(P @ s.f, 1.0)
        sx, sy = s.F * xc / zc, -s.F * yc / zc
        return s.W / 2 + sx * s.cr - sy * s.sr, s.H / 2 + sx * s.sr + sy * s.cr, zc

    def homografia(s, Z, escala, desp):
        """Textura (px) -> cuadro para el plano de altura Z; la textura mide `escala` u por px y su px 0 es -desp."""
        import cv2
        X = s.t[0] + np.array([-250.0, 250, 250, -250])
        Y = s.t[1] + np.array([-250.0, -250, 250, 250])
        xs, ys, _ = s.p(X, Y, Z)
        src = np.float32(np.stack([(X + desp) / escala, (Y + desp) / escala], -1))
        return cv2.getPerspectiveTransform(src, np.float32(np.stack([xs, ys], -1)))


def _mesa_texturas(casillas, semilla=6):
    """Texturas cenitales en caché: la mesa (RGBA 1400², 1 px = 1 u, centro (0, 0), radio 600: tablones de nogal con veta,
    taracea de 24 sectores, canto, quemado bajo el haz de espadas y las casillas con placa de latón grabada, todo con la
    luz de la Gracia en el centro) y las losas del suelo (RGB 1600² a 2.5 u/px, en sombra bajo la mesa)."""
    k = (tuple(casillas), semilla)
    if k in _MESA_TEX:
        return _MESA_TEX[k]
    rng = np.random.default_rng(semilla)
    T = 1400
    yy, xx = np.mgrid[0:T, 0:T].astype(np.float32)
    X, Y = xx - T / 2, yy - T / 2
    r = np.hypot(X, Y)
    ang = np.arctan2(X, -Y)
    tab = (np.floor((X + T / 2) / 100.0).astype(int)) % 16
    tono, fase = rng.uniform(-.1, .1, 16)[tab], rng.uniform(0, 6.28, 16)[tab]
    v = np.sin((X * .8 + 26 * np.sin(Y / 160 + fase) + 7 * np.sin(Y / 41 + fase * 2)) / 2.3)
    veta = (v > .78) * .2 + (v > .95) * .12 + .05 * np.sin(X / 7 + 3 * np.sin(Y / 95 + fase))
    img = np.array(NOGAL, np.float32)[None, None] * (1 + tono - veta)[..., None]
    img *= (1 + rng.normal(0, .035, (T, T)).astype(np.float32))[..., None]
    img[((X + T / 2) % 100) < 2.2] *= .45                  # juntas entre tablones

    def anillo(r0, r1, col, a=1.0):
        m = (r >= r0) & (r < r1)
        img[m] = img[m] * (1 - a) + np.array(col, np.float32) * a
    anillo(516, 532, (150, 106, 58), .8)                   # taracea de arce
    marq = (r >= 532) & (r < 552)
    seg = (ang / (2 * np.pi) * 24) % 1
    raya = (seg < .04) | (seg > .96)
    img[marq & raya] = (160, 120, 66)
    img[marq & ~raya] *= .8
    anillo(552, 556, ORO_OSC, .9)
    anillo(572, 600, (34, 21, 12))                         # canto
    anillo(596, 600, (96, 66, 38))
    quem = np.exp(-(r / 150) ** 2) * (.75 + .25 * np.sin(ang * 23))
    img *= (1 - .7 * quem)[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    f = fuente("b", 46)
    for nom, (cx, cy) in zip(casillas, ((-330, 190), (330, 190))):
        if not nom:
            continue
        x, y = cx + T / 2, cy + T / 2
        d.ellipse((x - 124, y - 124, x + 124, y + 124), fill=(20, 12, 7, 120), outline=(176, 140, 70, 255), width=7)
        d.ellipse((x - 111, y - 111, x + 111, y + 111), outline=(120, 92, 44, 255), width=2)
        s = nom.upper()
        pw, py = max(250, _ancho(d, s, f, 6) + 70), y + 160
        d.rounded_rectangle((x - pw / 2, py - 36, x + pw / 2, py + 36), 10, fill=(150, 116, 56, 255),
                            outline=(86, 64, 30, 255), width=4)
        d.line([(x - pw / 2 + 12, py - 27), (x + pw / 2 - 12, py - 27)], fill=(214, 186, 120, 255), width=2)
        _texto(d, (x, py + 4), s, f, (214, 186, 120), "mm", 210, track=6, sombra=False)    # filo de luz
        _texto(d, (x, py + 2), s, f, (52, 34, 14), "mm", 255, track=6, sombra=False)       # el grabado
    im.alpha_composite(capa)
    img = np.array(im, np.float32)[..., :3]
    t = np.exp(-(r / 260) ** 2)
    img *= (.24 + .95 * np.exp(-(r / 430) ** 2))[..., None]
    img *= np.stack([1 + .3 * t, 1 + .14 * t, 1 - .12 * t], -1)
    tabla = np.dstack([np.clip(img, 0, 255), np.clip(600.5 - r, 0, 1) * 255]).astype(np.uint8)
    # losas del suelo
    S, U = 1600, 2.5
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    X, Y = (xx - S / 2) * U, (yy - S / 2) * U
    r = np.hypot(X, Y)
    fila = np.floor(Y / 130.0)
    desf = rng.uniform(0, 190, 64)[fila.astype(int) % 64]
    col = np.floor((X + desf) / 190.0)
    tono = rng.uniform(.78, 1.18, 97)[(fila * 37 + col * 11).astype(int) % 97]
    suelo = np.array((52, 47, 40), np.float32)[None, None] * (tono * (1 + rng.normal(0, .06, (S, S))))[..., None]
    suelo[((Y - fila * 130) < 5) | (((X + desf) - col * 190) < 5)] *= .35
    L = (.07 + .75 * np.exp(-(r / 1100) ** 2)) * (.3 + .7 * np.clip((r - 560) / 200, 0, 1))
    suelo *= L[..., None] * np.array([1.06, 1.0, .9], np.float32)
    _MESA_TEX[k] = (tabla, np.clip(suelo, 0, 255).astype(np.uint8))
    return _MESA_TEX[k]


def _pieza(mat, cabeza=None, K=3.0):
    """Pieza del tablero de Gideon, de pie (150 u a K px/u) -> (sprite, ancla de la base). `mat`: hierro (sus peones, filete
    de oro) · marfil (las víctimas) · bronce (Nepheli) · ceniza (Tú). `cabeza`: cara redonda (Image) en medallón con doble
    filete, "bola" (peón sin nombre) o "capucha" (la silueta del Sinluz)."""
    col, fil = _MAT_PIEZA[mat]
    S = 2
    k = K * S
    W, H = int(84 * k), int(152 * k)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = W / 2

    def Y(u):
        return H - 6 * k - u * k

    def rad(u):
        return 11 + 15 * ((82 - u) / 68) ** 1.6
    osc, clar = _mezcla(col, (0, 0, 0), .45), _mezcla(col, (255, 246, 228), .22)
    d.ellipse((cx - 34 * k, Y(0) - 11 * k, cx + 34 * k, Y(0) + 11 * k), fill=osc)
    d.rectangle((cx - 34 * k, Y(10), cx + 34 * k, Y(0)), fill=col)
    d.ellipse((cx - 34 * k, Y(10) - 11 * k, cx + 34 * k, Y(10) + 11 * k), fill=clar)
    d.rectangle((cx - 28 * k, Y(15), cx + 28 * k, Y(10)), fill=col)
    d.ellipse((cx - 28 * k, Y(15) - 9 * k, cx + 28 * k, Y(15) + 9 * k), fill=col)
    us = np.linspace(15, 82, 18)
    d.polygon([(cx - rad(u) * k, Y(u)) for u in us] + [(cx + rad(u) * k, Y(u)) for u in us[::-1]], fill=col)
    d.rectangle((cx - 7 * k, Y(92), cx + 7 * k, Y(82)), fill=col)
    d.ellipse((cx - 19 * k, Y(84) - 6 * k, cx + 19 * k, Y(84) + 6 * k), fill=clar)
    a = np.array(im, np.float32)                           # volumen de cilindro + brillo metálico
    xs = np.arange(W, dtype=np.float32)
    mult = .5 + .85 * np.exp(-((xs - (cx - 9 * k)) / (17 * k)) ** 2) + .15 * np.exp(-((xs - (cx + 22 * k)) / (5 * k)) ** 2)
    a[..., :3] *= mult[None, :, None]
    spec = np.exp(-((xs - (cx - 12 * k)) / (4.5 * k)) ** 2) * (75 if mat in ("hierro", "bronce") else 28)
    a[..., :3] += spec[None, :, None] * (a[..., 3:4] > 0)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    w2 = max(2, int(1.6 * k))
    d.arc((cx - 34 * k, Y(10) - 11 * k, cx + 34 * k, Y(10) + 11 * k), 0, 180, fill=fil, width=w2)
    d.arc((cx - 34 * k, Y(0) - 11 * k, cx + 34 * k, Y(0) + 11 * k), 0, 180, fill=_mezcla(fil, (0, 0, 0), .3), width=w2)
    d.arc((cx - 19 * k, Y(84) - 6 * k, cx + 19 * k, Y(84) + 6 * k), 0, 180, fill=fil, width=w2)
    rb = rad(40)
    d.arc((cx - rb * k, Y(40) - 5 * k, cx + rb * k, Y(40) + 5 * k), 0, 180, fill=fil, width=w2)
    hy, R = Y(116), 27 * k
    if isinstance(cabeza, Image.Image) or cabeza == "capucha":
        d.ellipse((cx - R - 3 * k, hy - R - 3 * k, cx + R + 3 * k, hy + R + 3 * k), fill=fil)
        d.ellipse((cx - R - 1.4 * k, hy - R - 1.4 * k, cx + R + 1.4 * k, hy + R + 1.4 * k), fill=(16, 12, 9))
        if isinstance(cabeza, Image.Image):
            im.alpha_composite(cabeza.resize((int(2 * R), int(2 * R)), Image.LANCZOS), (int(cx - R), int(hy - R)))
        else:
            sil = Image.new("RGBA", (int(2 * R), int(2 * R)), (0, 0, 0, 0))
            _encapuchado(ImageDraw.Draw(sil), R, 2 * R + 4 * k, 17.5 * k, ORO if mat == "hierro" else (178, 172, 162), 255)
            m = Image.new("L", sil.size, 0)
            ImageDraw.Draw(m).ellipse((0, 0, sil.width - 1, sil.height - 1), fill=255)
            sa = np.array(sil)
            sa[..., 3] = (sa[..., 3].astype(np.float32) * np.array(m, np.float32) / 255).astype(np.uint8)
            im.alpha_composite(Image.fromarray(sa), (int(cx - R), int(hy - R)))
        d.ellipse((cx - R + 2 * k, hy - R + 2 * k, cx + R - 2 * k, hy + R - 2 * k), outline=_mezcla(fil, (0, 0, 0), .25),
                  width=max(1, int(.9 * k)))
    else:                                                   # peón sin nombre: bola de metal con banda
        R2 = 21 * k
        for i in range(24):
            u = i / 23
            rr = R2 * (1 - .82 * u)
            ox, oy = cx - 7 * k * u, hy - 8 * k * u
            d.ellipse((ox - rr, oy - rr, ox + rr, oy + rr),
                      fill=_mezcla(osc, (150, 146, 140) if mat == "hierro" else clar, u ** 1.4))
        d.arc((cx - R2, hy - 5 * k, cx + R2, hy + 5 * k), 0, 180, fill=fil, width=w2)
    return im.resize((W // S, H // S), Image.LANCZOS), (.5, (H - 6 * k) / H)


def _vasija_codigo(K=3.0):
    """Vasija de marfil por código (si no hay icono): 46 u de alto."""
    S = 2
    k = K * S
    W, H = int(44 * k), int(50 * k)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = W / 2
    d.ellipse((cx - 20 * k, H - 40 * k, cx + 20 * k, H - 2 * k), fill=MARFIL)
    d.rectangle((cx - 8 * k, H - 48 * k, cx + 8 * k, H - 34 * k), fill=MARFIL)
    d.ellipse((cx - 10 * k, H - 50 * k, cx + 10 * k, H - 45 * k), fill=_mezcla(MARFIL, (0, 0, 0), .5))
    return im.resize((W // S, H // S), Image.LANCZOS), (.5, .96)


def _silla(cara=None, K=2.0):
    """Silla de respaldo alto de la cabecera (como las de la Mesa Redonda), de pie sobre las losas: 606 u -> (sprite, ancla).
    Con `cara` lleva un medallón grande con doble filete; sin ella, el medallón queda en sombra (nadie sabe quién juega)."""
    S = 2
    k = K * S
    W, H = int(270 * k), int(614 * k)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = W / 2

    def Y(u):
        return H - 4 * k - u * k
    madera, osc, fil = (56, 36, 22), (26, 16, 10), ORO_OSC
    for sx in (-1, 1):
        d.rectangle((cx + sx * 104 * k - 8 * k, Y(236), cx + sx * 104 * k + 8 * k, Y(0)), fill=osc)
    d.rectangle((cx - 122 * k, Y(250), cx + 122 * k, Y(232)), fill=madera)
    d.polygon([(cx - 110 * k, Y(250)), (cx - 110 * k, Y(520)), (cx - 60 * k, Y(566)), (cx, Y(606)), (cx + 60 * k, Y(566)),
               (cx + 110 * k, Y(520)), (cx + 110 * k, Y(250))], fill=madera)
    a = np.array(im, np.float32)
    xs, ys = np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)
    a[..., :3] *= (.55 + .6 * np.exp(-((xs - cx + 20 * k) / (70 * k)) ** 2))[None, :, None]
    a[..., :3] *= (.7 + .4 * np.clip((H - ys) / H, 0, 1))[:, None, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.line([(cx - 96 * k, Y(262)), (cx - 96 * k, Y(514)), (cx - 54 * k, Y(554)), (cx, Y(590)), (cx + 54 * k, Y(554)),
            (cx + 96 * k, Y(514)), (cx + 96 * k, Y(262)), (cx - 96 * k, Y(262))], fill=fil, width=int(1.8 * k))
    for gx in (-75, -40, 40, 75):
        d.line([(cx + gx * k, Y(276)), (cx + gx * k, Y(350))], fill=osc, width=int(3 * k))
    for sx in (-1, 1):
        d.ellipse((cx + sx * 110 * k - 10 * k, Y(536), cx + sx * 110 * k + 10 * k, Y(516)), fill=fil)
    hy, R = Y(452), 78 * k
    d.ellipse((cx - R - 6 * k, hy - R - 6 * k, cx + R + 6 * k, hy + R + 6 * k), fill=ORO)
    d.ellipse((cx - R - 2.5 * k, hy - R - 2.5 * k, cx + R + 2.5 * k, hy + R + 2.5 * k), fill=(14, 10, 8))
    if cara is not None:
        im.alpha_composite(cara.resize((int(2 * R), int(2 * R)), Image.LANCZOS), (int(cx - R), int(hy - R)))
        d.ellipse((cx - R + 3 * k, hy - R + 3 * k, cx + R - 3 * k, hy + R - 3 * k), outline=ORO_OSC, width=int(1.2 * k))
    else:
        d.ellipse((cx - R, hy - R, cx + R, hy + R), fill=(24, 17, 12))
    return im.resize((W // S, H // S), Image.LANCZOS), (.5, (H - 4 * k) / H)


def _guantelete(K=2.5):
    """Mano de guantelete con el índice extendido (apunta hacia abajo; ancla = la punta): falanges de acero con aristas
    de oro y uña en punta, los otros tres dedos cerrados con sus nudillos, el pulgar y el dorso de láminas. ~330 u."""
    S = 2
    k = K * S
    W, H = int(200 * k), int(332 * k)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = 70 * k                                             # eje del índice

    def P(x, v):
        return (x0 + x * k, H - 2 * k - v * k)

    def caja(xa, va, xb, vb, rr):
        return (x0 + xa * k, H - 2 * k - vb * k, x0 + xb * k, H - 2 * k - va * k), int(rr * k)
    acero, claro, osc = (66, 68, 76), (156, 158, 168), (22, 22, 26)
    lw = max(2, int(1.5 * k))
    d.polygon([P(-34, 168), P(110, 168), P(128, 332), P(-48, 332)], fill=acero, outline=ORO, width=lw)    # dorso
    for j, v in enumerate((204, 240, 276, 312)):                                                      # láminas
        d.line([P(-38 - 2 * j, v), P(114 + 4 * j, v)], fill=ORO, width=lw)
        d.line([P(-38 - 2 * j, v + 5), P(114 + 4 * j, v + 5)], fill=osc, width=lw)
    d.line([P(40, 176), P(46, 328)], fill=claro, width=int(2.5 * k))
    d.polygon([P(-34, 236), P(-60, 200), P(-68, 152), P(-50, 140), P(-34, 170)], fill=acero, outline=ORO, width=lw)  # pulgar
    for j, xo in enumerate((44, 72, 98)):                                                             # dedos cerrados
        bb, rr = caja(xo - 14, 126 + 6 * j, xo + 14, 186 - 4 * j, 12)
        d.rounded_rectangle(bb, rr, fill=acero, outline=ORO, width=lw)
        d.line([P(xo - 6, 176 - 4 * j), P(xo - 6, 138 + 6 * j)], fill=claro, width=int(2 * k))
    bb, rr = caja(-21, 144, 22, 192, 14)                                                              # nudillo del índice
    d.rounded_rectangle(bb, rr, fill=acero, outline=ORO, width=lw)
    for (v0, v1, an) in ((98, 150, 17), (52, 102, 15), (14, 56, 13)):                                # falanges
        bb, rr = caja(-an, v0, an, v1, an * .8)
        d.rounded_rectangle(bb, rr, fill=acero, outline=ORO, width=lw)
        d.line([P(-an * .45, v1 - 7), P(-an * .45, v0 + 7)], fill=claro, width=int(2 * k))
    d.polygon([P(-12, 20), P(12, 20), P(0, 0)], fill=acero, outline=ORO, width=lw)                   # uña en punta
    a = np.array(im, np.float32)
    xs = np.arange(W, dtype=np.float32)
    a[..., :3] *= (.72 + .45 * np.exp(-((xs - x0 - 20 * k) / (70 * k)) ** 2))[None, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return im.resize((W // S, H // S), Image.LANCZOS), (x0 / W, (H - 2 * k) / H)


def _pegar(dst, spr, x, y, k, ang=0.0, alfa=1.0, luz=1.0, blur=0.0, sq=1.0, ancla=(.5, 1.0)):
    """Pega `spr` escalado por k con su punto `ancla` (fracción del sprite) en (x, y). ang: grados (antihorario) sobre el
    ancla; luz multiplica el color; blur desenfoca (px); sq aplasta en vertical (rebote) conservando el volumen."""
    if alfa <= .01 or k <= 0:
        return
    W2, H2 = max(2, int(spr.width * k / math.sqrt(sq))), max(2, int(spr.height * k * sq))
    if W2 > 5000 or H2 > 5000:
        return
    s = spr.resize((W2, H2), Image.LANCZOS if k < .8 else Image.BICUBIC)
    if abs(luz - 1) > .005 or alfa < .995:
        a = np.array(s, np.float32)
        a[..., :3] *= luz
        a[..., 3] *= alfa
        s = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if blur > .4:
        s = s.filter(ImageFilter.GaussianBlur(blur))
    ax, ay = ancla[0] * W2, ancla[1] * H2
    if abs(ang) > .2:
        R = int(math.hypot(max(ax, W2 - ax), max(ay, H2 - ay))) + 2
        can = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0))
        can.paste(s, (int(R - ax), int(R - ay)))
        _comp(dst, can.rotate(ang, resample=Image.BICUBIC), x - R, y - R)
    else:
        _comp(dst, s, x - ax, y - ay)


def _viaje(dt, inicio, movs):
    """Estado (tupla de números) que parte de `inicio` y en cada (t0, t1, destino) viaja suave hasta `destino`."""
    s = np.array(inicio, float)
    for (t0, t1, dest) in movs:
        if dt <= t0:
            break
        s = s + (np.array(dest, float) - s) * _eio((dt - t0) / max(1e-3, t1 - t0))
    return s


def _caida(dt, t0, h0=240.0):
    """Pieza que cae en t0 (toca la mesa en t0 + .3 s) y rebota -> (altura, aplastamiento) o None si aún no cae."""
    if dt < t0:
        return None
    v = dt - t0
    if v < .3:
        return h0 * (1 - (v / .3) ** 2), 1.0
    v -= .3
    z = 24 * math.sin(math.pi * v / .3) if v < .3 else 0.0
    return z, 1 - .1 * math.exp(-v / .08) * math.cos(v * 22)


def mesa_peones(fase="peones", jefe=("Sir Gideon Ofnir", "el Omnisciente", None, (.44, .30, 1.7)),
                hija=("Nepheli", "su hija", None, (.50, .27, 1.9)),
                peon=("Asesino de augurios", "su peón", None, (.57, .22, 4.2)),
                sub=("Ensha", "su subordinado", None, (.50, .22, 2.3)),
                cueva=("Latenna", "la albináurica", None, (.54, .25, 2.9)),
                tu=("Tú", "el recadero"), titulo="Sus peones", casillas=("La aldea", "La cueva"), medallon=None,
                vasija=None, n_vasijas=6, w=1700, h=900, semilla=6):
    """La Mesa Redonda como tablero de Gideon (R48; er_lugares_pisaste, 4-dic-2026). La mesa real (nogal, el haz de
    espadas clavadas y la columna de la Gracia, la ÚNICA luz: cada pieza echa su sombra hacia fuera) en 2.5D con cámara
    de cine, losas a la altura del suelo y desenfoque de profundidad; las piezas son figuras de pie que miran a cámara y su
    COLOR cuenta quién es quién: sus peones de HIERRO con filete de oro, las víctimas de MARFIL, Nepheli de BRONCE y Tú de
    CENIZA. Gideon no es una pieza: es el que juega (su cara en el medallón de la silla de la cabecera y su dedo de
    guantelete). Cada personaje = (nombre, sub, ruta PNG, foco (cx, cy, zoom)[, brillo]) con el convenio de
    peg_estilos._encuadre (R44: la cara se ve); sin ruta, la pieza lleva cabeza lisa. casillas = placas de latón grabadas
    en la madera a las 8 y a las 4 del reloj; vasija/medallon = iconos reales.
      fase="avance" (3 marcas, ~7 s; casillas=("El pueblo", None)): la pieza Tú ya está en tu borde · m0 una línea reglada
          dorada llega a «EL PUEBLO» · m1 el dedo (solo una mano: la silla de la cabecera sigue en sombra, sin cara) empuja
          la pieza por la línea · m2 la Gracia parpadea y se apaga.
      fase="peones" (5 marcas, ~15 s): la cámara baja sobre Gideon (cara + placa que se graba) y Nepheli · m0 «Su padre la
          echó»: +.7 s el dedo la golpea, resbala, cae a las losas y queda volcada («fuera» en carmín) · m1 la cámara va a
          la cara de Gideon (halo) · m2 caen con rebote sus peones (4 de hierro + el Asesino con su cara) y se graba
          «SUS PEONES» · m3 rodean la Gracia hasta «LA ALDEA» con marca de arrastre; las vasijas se vuelcan y se abre un
          anillo de brasa · m4 foco al Asesino y su rótulo (después, el clip real).
      fase="recadero" (4 marcas, ~11.5 s): el después (aldea quemada, Asesino y Ensha volcados) · m0 la cámara va a
          «LA CUEVA»: dos peones de hierro se le cierran a Latenna, que se echa atrás y SIGUE EN PIE · m1 cae Tú, de ceniza,
          en tu borde · m2 dos líneas regladas rectas, a la aldea y a la cueva · m3 el dedo de Gideon se posa en tu pieza y
          la empuja: pasa de ceniza a HIERRO con filete de oro y el rótulo cambia a «EL RECADERO» en carmín.
    El panel ocupa casi todo el lienzo (x=.5, y=.5)."""
    import cv2
    K, KS, KD = 3.0, 2.0, 2.5                               # px por u de las piezas, la silla y el guantelete
    F = h / (2 * math.tan(math.radians(17)))
    tabla, suelo = _mesa_texturas(casillas, semilla)

    def cara(t, lado):
        if not t or len(t) < 3 or not t[2]:
            return None
        return _cara_redonda(t[2], t[3], lado, t[4] if len(t) > 4 else 1.0)
    lp = int(54 * K * 2)
    spr = {"tu": _pieza("ceniza", "capucha", K), "tu_h": _pieza("hierro", "capucha", K), "peon": _pieza("hierro", "bola", K),
           "silla": _silla(cara(jefe, int(156 * KS * 2)) if fase != "avance" else None, KS), "dedo": _guantelete(KD)}
    if fase != "avance":
        spr["asesino"] = _pieza("hierro", cara(peon, lp) or "bola", K)
        spr["nepheli"] = _pieza("bronce", cara(hija, lp) or "bola", K)
        spr["ensha"] = _pieza("hierro", cara(sub, lp) or "bola", K)
        spr["latenna"] = _pieza("marfil", cara(cueva, lp) or "bola", K)
    spr["vasija"] = (_icono(vasija, int(46 * K)), (.5, .94)) if vasija else _vasija_codigo(K)
    if medallon:
        spr["medallon"] = (_icono(medallon, int(40 * K)), (.5, .9))
    ESC_P = 1.35                                            # las piezas, algo más grandes que un peón de ajedrez
    KP, ZC = K / ESC_P, 146 * ESC_P                         # px por u de su sprite; altura de la cabeza
    kesc = {"silla": KS, "dedo": KD}
    rng = np.random.default_rng(semilla)
    espadas = []
    for i in range(13):                                     # el haz de espadas clavadas en el centro
        a = 2 * math.pi * i / 13 + rng.uniform(-.18, .18)
        rb, tl, L = rng.uniform(10, 50), math.radians(rng.uniform(8, 30)), rng.uniform(300, 440)
        b = np.array([rb * math.cos(a), rb * math.sin(a), 0.0])
        dv = np.array([math.sin(tl) * math.cos(a), math.sin(tl) * math.sin(a), math.cos(tl)])
        espadas.append((b, b + dv * L * .76, b + dv * L, np.array([-math.sin(a), math.cos(a), 0.0])))
    ALDEA, CUEVA, SILLA = np.array([-330.0, 190.0]), np.array([330.0, 190.0]), (0.0, -735.0)
    ZMED = -ALTO_MESA + 452                                 # altura del centro del medallón de la silla
    NEPH0, dN = np.array([190.0, -455.0]), np.array([.6, -.8])           # la echa por el borde del fondo
    t_borde = next(float(x) for x in np.arange(0, 2, .004)
                   if np.hypot(*(NEPH0 + dN * 420 * (1 - math.exp(-3.2 * x)))) >= RT_MESA)
    t_suelo = t_borde + math.sqrt(2 * ALTO_MESA / 2600)
    NEPH_F = NEPH0 + dN * 420 * (1 - math.exp(-3.2 * t_suelo))
    PEONES0 = [np.array([x, -318 + abs(x) * .16]) for x in (-215.0, -108.0, 0.0, 108.0, 215.0)]   # el 2 es el Asesino
    DEST = [ALDEA + np.array(o) for o in ((-150.0, -70.0), (125.0, -105.0), (0.0, 0.0), (155.0, -5.0), (-140.0, 40.0))]
    VAS = [ALDEA + 84 * np.array([math.cos(math.radians(30 + 360 * j / n_vasijas)),
                                  math.sin(math.radians(30 + 360 * j / n_vasijas))]) for j in range(n_vasijas)]

    def polar(p):
        return math.degrees(math.atan2(p[0], -p[1])) + 360, math.hypot(*p)

    def en_arco(i, u):
        """Peón i rodeando la Gracia por las 10 (sin cruzar la luz) de su sitio ante Gideon a la aldea."""
        (f0, r0), (f1, r1) = polar(PEONES0[i]), polar(DEST[i])
        f, r = math.radians(f0 + (f1 - f0) * u), r0 + (r1 - r0) * u + 60 * math.sin(math.pi * u)
        return np.array([r * math.sin(f), -r * math.cos(f)])

    def rot(X, Y, Z, n, s=None, a=255.0, cn=PERGAMINO, cs=ORO, glow=False, modo="abajo", rev=1.0):
        return dict(X=X, Y=Y, Z=Z, n=n, s=s, a=a, cn=cn, cs=cs, glow=glow, modo=modo, rev=rev)

    def estado(dt, dur, mk):
        E = {"items": [dict(k="gracia", X=0.0, Y=0.0, Z=0.0)], "lineas": [], "arrastres": [], "polvo": [], "brasas": [],
             "quemas": [], "rotulos": [], "dedo": None, "titulo": None, "halo": 0.0, "sac": (0.0, 0.0), "luz": 1.0}
        it = E["items"].append
        silla = dict(k="silla", X=SILLA[0], Y=SILLA[1], Z=-ALTO_MESA, suelo=True, rb=120.0, alto=600.0, luz=1.35)
        if fase == "avance":
            m0, m1, m2 = mk[:3]
            p0 = np.array([0.0, 470.0])
            dv = (ALDEA - p0) / np.linalg.norm(ALDEA - p0)
            fin = ALDEA - dv * 128
            pt = p0 + (fin - p0) * .62 * _eio((dt - m1 - .35) / 1.9)
            luz = .8
            if dt > m2:
                v = dt - m2
                luz = .8 * (1 - .8 * _eio(v / 1.3)) * (1 + .4 * math.sin(v * 37) * math.exp(-v * 2.2))
            E["luz"] = luz
            E["cam"] = _viaje(dt, (-110, 240, 40, 1200, 32, -7, 0), [(0, m2, (-160, 250, 40, 1050, 31, -3, 0)),
                                                                      (m2, dur, (-180, 240, 40, 1000, 31, -2, 0))])
            E["foco"] = (pt[0], pt[1], 60.0)
            it(dict(silla, luz=.4))
            for q in VAS:
                it(dict(k="vasija", X=q[0], Y=q[1], Z=0.0, luz=.45, rb=20.0 * ESC_P, alto=46.0 * ESC_P))
            it(dict(k="tu", X=pt[0], Y=pt[1], Z=0.0))
            E["lineas"].append((p0, fin, _eo((dt - m0) / 1.3)))
            u = _eo((dt - (m1 - .45)) / .6) * (1 - _eio((dt - m2 - .45) / .6))
            if u > 0:
                E["dedo"] = ((pt[0] - dv[0] * 18, pt[1] - dv[1] * 18, ZC), u)
            E["rotulos"].append(rot(pt[0], pt[1], 0.0, tu[0], a=255 * _eo(dt / .4) * min(1.0, luz / .8)))
            return E
        if fase == "peones":
            m0, m1, m2, m3, m4 = mk[:5]
            ts = m0 + .7
            pn, zn, an, ln = NEPH0.copy(), 0.0, 0.0, 1.0
            if dt >= ts:
                tau = dt - ts
                pn = NEPH0 + dN * 420 * (1 - math.exp(-3.2 * tau))
                if tau > t_borde:
                    zn = -min(ALTO_MESA, .5 * 2600 * (tau - t_borde) ** 2)
                if tau > t_suelo:
                    an, ln = -86 * _back((tau - t_suelo) / .35, 1.0), 1 - .5 * _eo((tau - t_suelo) / .4)
                E["arrastres"].append(([NEPH0 + dN * 420 * (1 - math.exp(-3.2 * x)) for x in
                                        np.linspace(0, min(tau, t_borde), 8)], 1.0))
            it(dict(k="nepheli", X=pn[0], Y=pn[1], Z=zn, ang=an, luz=ln, suelo=zn < -5))
            u = _eo((dt - (ts - .45)) / .45) * (1 - _eio((dt - ts - .35) / .5))
            if u > 0:
                q = NEPH0 + dN * 40 * _eo((dt - ts) / .25)
                E["dedo"] = ((q[0] - dN[0] * 40, q[1] - dN[1] * 40, ZC - 8), u)
            it(silla)
            fuera = dt >= ts + t_suelo
            E["rotulos"].append(rot(pn[0], pn[1], zn, hija[0], "fuera" if fuera else hija[1],
                                    255 * _eo((dt - .3) / .4) * (1 - _eio((dt - m1 - .2) / .5)), cs=CARMIN if fuera else ORO))
            E["rotulos"].append(rot(SILLA[0], SILLA[1], ZMED - 104, jefe[0], jefe[1],
                                    255 * (1 - _eio((dt - m2 + .2) / .4)), modo="placa", rev=(dt - .25) / .9))
            E["halo"] = _eo((dt - m1 - .6) / .6) * (1 - _eio((dt - m2 + .3) / .5))
            for i in range(5):
                tc = m2 + .05 + .12 * i
                c = _caida(dt, tc, 230.0)
                if c is None:
                    continue
                u = _eio((dt - m3 - .06 * i) / 1.25)
                p = en_arco(i, u) if u > 0 else PEONES0[i]
                it(dict(k="asesino" if i == 2 else "peon", X=p[0], Y=p[1], Z=c[0], sq=c[1]))
                E["polvo"].append((PEONES0[i], (dt - tc - .3) / .55))
                if u > 0:
                    E["arrastres"].append(([en_arco(i, x) for x in np.linspace(0, u, 16)], .8))
            for j, q in enumerate(VAS):
                uv = _eo((dt - m3 - 1.15 - .12 * j) / .3)
                o = (q - ALDEA) / 84 * 12 * uv
                it(dict(k="vasija", X=q[0] + o[0], Y=q[1] + o[1], Z=0.0, ang=(1 if q[0] < ALDEA[0] else -1) * 82 * uv,
                        rb=20.0 * ESC_P, alto=46.0 * ESC_P))
            ub = _eo((dt - m3 - 1.25) / .7)
            if ub > 0:
                E["quemas"].append((ALDEA, 150 * ub, .55 * ub))
                E["brasas"].append((ALDEA, 140 * ub, ub))
            E["titulo"] = (titulo, (dt - m2 - .85) / .6, 1 - _eio((dt - m3 - .9) / .5))
            E["rotulos"].append(rot(DEST[2][0], DEST[2][1], 0.0, peon[0], peon[1], 255 * _eo((dt - m4 - .25) / .4)))
            E["sac"] = _sacudida(dt, m2 + .35, 1.5)
            E["cam"] = _viaje(dt, (20, -520, 120, 1400, 56, 24, 0), [
                (0, .9, (20, -520, 90, 1100, 36, 24, 0)),
                (ts + .25, ts + 1.2, (110, -590, 50, 1080, 34, 20, 0)),
                (m1, m1 + 1.4, (0, SILLA[1], ZMED, 470, 22, 8, 0)),
                (m2 - .55, m2 + .25, (-40, -330, 60, 1100, 34, -40, 0)),
                (m3, m3 + 1.4, (-200, -20, 0, 1400, 52, -12, 0)),
                (m4 - .1, m4 + .9, (ALDEA[0], ALDEA[1], 150, 470, 22, -8, 0))])
            E["foco"] = _viaje(dt, (NEPH0[0], NEPH0[1], 60), [(m1, m1 + 1.2, (0, SILLA[1], ZMED)),
                                                             (m2 - .5, m2 + .3, (0, -310, 60)),
                                                             (m3, m3 + 1.2, (ALDEA[0], ALDEA[1], 40)),
                                                             (m4 - .1, m4 + .8, (ALDEA[0], ALDEA[1], 150))])
            return E
        # fase "recadero"
        m0, m1, m2, m3 = mk[:4]
        it(silla)
        it(dict(k="ensha", X=-210.0, Y=-500.0, Z=0.0, ang=80.0, luz=.6))
        it(dict(k="nepheli", X=NEPH_F[0], Y=NEPH_F[1], Z=-ALTO_MESA, ang=-86.0, luz=.5, suelo=True))
        E["quemas"].append((ALDEA, 150.0, .55))
        E["brasas"].append((ALDEA, 140.0, .35))
        for q in VAS:
            o = (q - ALDEA) / 84 * 12
            it(dict(k="vasija", X=q[0] + o[0], Y=q[1] + o[1], Z=0.0, ang=(1 if q[0] < ALDEA[0] else -1) * 82, luz=.7,
                    rb=20.0 * ESC_P, alto=46.0 * ESC_P))
        it(dict(k="asesino", X=ALDEA[0] + 10, Y=ALDEA[1] + 8, Z=0.0, ang=84.0, luz=.65))
        if "medallon" in spr:
            it(dict(k="medallon", X=ALDEA[0] + 64, Y=ALDEA[1] + 54, Z=0.0, sq=.55, luz=1.3, alto=0.0))
        for i in (0, 1):
            it(dict(k="peon", X=DEST[i][0], Y=DEST[i][1], Z=0.0, luz=.85))
        uc = _eio((dt - m0 - .35) / 1.05)
        for sg in (-1, 1):
            p = CUEVA + np.array([sg * 230.0, -170.0]) + (np.array([sg * -110.0, 176.0])) * uc
            it(dict(k="peon", X=p[0], Y=p[1], Z=0.0))
            if 0 < uc < 1:
                E["arrastres"].append(([CUEVA + np.array([sg * 230.0, -170.0]) + np.array([sg * -110.0, 176.0]) * x
                                        for x in np.linspace(0, uc, 8)], .6))
        ul = _eo((dt - m0 - 1.05) / .4)
        it(dict(k="latenna", X=CUEVA[0], Y=CUEVA[1] - 12 * ul, Z=0.0, sq=1 - .03 * ul))
        tt = m1 + .25
        c = _caida(dt, tt, 280.0)
        py = 500 - 22 * _eio((dt - m3 - .3) / .6)
        if c is not None:
            uh = _eo((dt - m3 - .45) / .55)
            it(dict(k="tu", X=0.0, Y=py, Z=c[0], sq=c[1], alfa=1 - uh))
            if uh > 0:
                it(dict(k="tu_h", X=0.0, Y=py, Z=c[0], sq=c[1], alfa=uh, luz=1.15))
            E["polvo"].append((np.array([0.0, 500.0]), (dt - tt - .3) / .55))
        tu0 = np.array([0.0, 500.0])
        for dest in (ALDEA, CUEVA):
            dv = (dest - tu0) / np.linalg.norm(dest - tu0)
            E["lineas"].append((tu0, dest - dv * 128, _eo((dt - m2) / 1.4)))
        u = _eo((dt - (m3 - .25)) / .55) * (1 - _eio((dt - m3 - 1.5) / .6))
        if u > 0:
            E["dedo"] = ((0.0, py + 4, ZC), u)
        E["sac"] = _sacudida(dt, m3 + .5, 3.0)
        E["rotulos"] += [rot(-210.0, -500.0, 0.0, sub[0], sub[1], 220 * (1 - _eio((dt - m0 - .1) / .5))),
                         rot(CUEVA[0], CUEVA[1], 0.0, cueva[0], cueva[1],
                             255 * _eo((dt - m0 - .7) / .4) * (1 - _eio((dt - m3 + .5) / .4))),
                         rot(0.0, py, 0.0, tu[0], None, 255 * _eo((dt - tt - .45) / .4) * (1 - _eio((dt - m3 - .45) / .3))),
                         rot(0.0, py, 0.0, tu[1], None, 255 * _eo((dt - m3 - .55) / .35), cn=CARMIN, glow=True, modo="der")]
        E["cam"] = _viaje(dt, (-20, 40, 0, 1560, 52, -13, 0), [
            (0, m0 + .1, (-10, 40, 0, 1530, 52, -10, 0)),
            (m0 + .05, m0 + 1.35, (CUEVA[0], CUEVA[1], 70, 650, 34, 10, 0)),
            (m1 - .05, m1 + .85, (0, 420, 40, 920, 38, 0, 0)),
            (m2 - .05, m2 + 1.1, (0, 230, 0, 1360, 50, 0, 0)),
            (m2 + 1.1, m3 - .3, (10, 230, 0, 1290, 49, 6, 0)),
            (m3 - .3, m3 + .55, (0, 485, 150, 560, 24, 0, 2))])
        E["foco"] = _viaje(dt, (0, 0, 0), [(m0, m0 + 1.2, (CUEVA[0], CUEVA[1], 70)), (m1 - .05, m1 + .8, (0, 500, 60)),
                                           (m2, m2 + 1, (0, 260, 0)), (m3 - .3, m3 + .5, (0, 485, 150))])
        return E

    # ---- dibujo
    mask_r = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask_r).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    mask_r = mask_r.filter(ImageFilter.GaussianBlur(6))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    vin = (1 - .55 * np.clip(np.hypot((xx - w / 2) / (w * .62), (yy - h / 2) / (h * .66)), 0, 1) ** 2.2)[..., None]
    del yy, xx
    q = 4
    circ = np.linspace(0, 2 * math.pi, 40)
    girados = {}
    panel0, M = _panel(w, h)

    def _mezclar(S, capa):
        """Funde una capa RGBA sobre S (float, en su sitio) solo dentro del recuadro de lo dibujado."""
        bb = capa.getbbox()
        if not bb:
            return
        A = np.asarray(capa.crop(bb), np.float32)
        a = A[..., 3:4] / 255
        reg = S[bb[1]:bb[3], bb[0]:bb[2]]
        reg *= 1 - a
        reg += A[..., :3] * a
    phis = np.linspace(0, 2 * math.pi, 97)[:-1]

    def sombras(cam, items, plano, luz):
        """Sombras de las piezas sobre su plano (mesa o losas), largas y hacia fuera: la Gracia es la única luz."""
        L = Image.new("L", (w // q, h // q), 0)
        d = ImageDraw.Draw(L)
        for i in items:
            X, Y = i["X"], i["Y"]
            r, alto, rb = math.hypot(X, Y), i.get("alto", 150.0 * ESC_P), i.get("rb", 32.0 * ESC_P)
            a = luz * i.get("alfa", 1.0) * max(0.0, 1 - max(0.0, i["Z"] - plano) / 300)
            if r < 1 or alto <= 0 or a <= .02 or float(cam.p(X, Y, plano)[2]) < 60:
                continue
            ux, uy = X / r, Y / r
            nx, ny = -uy, ux
            Ls = float(np.clip(alto * r / max(60.0, LUZ_GRACIA - plano - alto), 50, 520)) * (.45 if abs(i.get("ang", 0)) > 45 else 1)
            th = np.linspace(math.pi / 2, 3 * math.pi / 2, 9)
            PX = np.r_[X + rb * (np.cos(th) * ux + np.sin(th) * nx), X + ux * Ls - nx * rb * .55, X + ux * Ls + nx * rb * .55]
            PY = np.r_[Y + rb * (np.cos(th) * uy + np.sin(th) * ny), Y + uy * Ls - ny * rb * .55, Y + uy * Ls + ny * rb * .55]
            xs, ys, _ = cam.p(PX, PY, plano)
            d.polygon(list(zip(xs / q, ys / q)), fill=int(210 * min(1.0, a)))
        L = L.filter(ImageFilter.GaussianBlur(2.5)).resize((w, h), Image.BILINEAR)
        return np.asarray(L, np.float32) / 255

    def pieza(dst, cam, i, luz, fzc, dof, en_suelo=False):
        s_, anc = spr[i["k"]]
        x, y, zc = (float(v) for v in cam.p(i["X"], i["Y"], i["Z"]))
        if zc < 60:                                         # detrás de la cámara
            return
        r = math.hypot(i["X"], i["Y"])
        lz = i.get("luz", 1.0) * (.62 + .6 * math.exp(-(r / 520) ** 2)) * (1.0 if en_suelo else luz)
        bl = 0.0 if en_suelo else float(np.clip((abs(zc - fzc) - 140) / 260, 0, 1)) * 5 * dof
        ang = round(i.get("ang", 0.0))
        if ang:                                             # volcada: se gira una vez a su resolución y se guarda
            ck = (i["k"], ang)
            if ck not in girados:
                ax, ay = anc[0] * s_.width, anc[1] * s_.height
                R = int(math.hypot(max(ax, s_.width - ax), max(ay, s_.height - ay))) + 2
                can = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0))
                can.paste(s_, (int(R - ax), int(R - ay)))
                girados[ck] = can.rotate(ang, resample=Image.BICUBIC)
            s_, anc = girados[ck], (.5, .5)
        _pegar(dst, s_, x, y, F / zc / kesc.get(i["k"], KP), 0.0, i.get("alfa", 1.0), lz, bl, i.get("sq", 1.0), anc)

    def canto(dst, cam):
        """El canto de la mesa (la mitad que mira a cámara), para que se lea su grosor sobre las losas."""
        X, Y = RT_MESA * np.sin(phis), -RT_MESA * np.cos(phis)
        vis = (np.sin(phis) * (cam.C[0] - X) - np.cos(phis) * (cam.C[1] - Y)) > 0
        if not vis.any():
            return
        s0 = int(np.argmin(vis)) if not vis.all() else 0
        orden = [(s0 + j) % 96 for j in range(97)]
        d = ImageDraw.Draw(dst)
        run = []
        for j in orden + [None]:
            if j is not None and vis[j]:
                run.append(j)
                continue
            if len(run) >= 2:
                xa, ya, _ = cam.p(X[run], Y[run], 0.0)
                xb, yb, _ = cam.p(X[run], Y[run], -48.0)
                d.polygon(list(zip(xa, ya)) + list(zip(xb[::-1], yb[::-1])), fill=(36, 23, 13, 255))
                d.line(list(zip(xa, ya)), fill=(104, 72, 42, 255), width=2)
            run = []

    def encima(S, cam, E, dt):
        """Lo que se dibuja sobre la madera: quemado, arrastres, líneas regladas, polvo de las caídas y brasa."""
        if not (E["lineas"] or E["arrastres"] or E["polvo"] or E["brasas"] or E["quemas"]):
            return S
        ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        gl = Image.new("RGBA", (w // 2, h // 2), (0, 0, 0, 0))
        dg = ImageDraw.Draw(gl)
        for (c, R, a) in E["quemas"]:
            xs, ys, _ = cam.p(c[0] + R * np.cos(circ), c[1] + R * np.sin(circ), 0.0)
            d.polygon(list(zip(xs, ys)), fill=(10, 6, 4, int(170 * a)))
        for (pts, a) in E["arrastres"]:
            if len(pts) < 2:
                continue
            P = np.array(pts)
            xs, ys, zc = cam.p(P[:, 0], P[:, 1], 0.0)
            wpx = max(2, int(10 * F / float(np.mean(zc))))
            d.line(list(zip(xs, ys)), fill=(168, 126, 74, int(110 * a)), width=wpx, joint="curve")
            d.line(list(zip(xs, ys)), fill=(30, 18, 10, int(120 * a)), width=max(1, wpx // 4))
        for (A, B, u) in E["lineas"]:
            if u <= 0:
                continue
            P1 = A + (B - A) * u
            xs, ys, zc = cam.p([A[0], P1[0]], [A[1], P1[1]], 1.0)
            kp = F / float(np.mean(zc))
            wl = max(2, int(3.4 * kp))
            d.line([(xs[0], ys[0]), (xs[1], ys[1])], fill=(236, 200, 120, 255), width=wl)
            dg.line([(xs[0] / 2, ys[0] / 2), (xs[1] / 2, ys[1] / 2)], fill=(255, 200, 110, 190), width=max(2, wl))
            Ln = float(np.linalg.norm(B - A))
            dv = (B - A) / Ln
            nv = np.array([-dv[1], dv[0]])
            for j, s in enumerate(np.arange(0, Ln * u, 40.0)):
                q0 = A + dv * s
                lt = 26 if j % 5 == 0 else 13
                tx, ty, _ = cam.p([q0[0], q0[0] + nv[0] * lt], [q0[1], q0[1] + nv[1] * lt], 1.0)
                d.line([(tx[0], ty[0]), (tx[1], ty[1])], fill=(236, 200, 120, 235), width=max(1, int(1.8 * kp)))
            if u < 1:
                dg.ellipse((xs[1] / 2 - 9, ys[1] / 2 - 9, xs[1] / 2 + 9, ys[1] / 2 + 9), fill=(255, 236, 180, 255))
        for (c, uu) in E["polvo"]:
            if 0 <= uu < 1:
                R = 30 + 90 * _eo(uu)
                xs, ys, _ = cam.p(c[0] + R * np.cos(circ), c[1] + R * np.sin(circ), 0.0)
                d.line(list(zip(xs, ys)), fill=(206, 186, 146, int(150 * (1 - uu))), width=3)
        for (c, R, a) in E["brasas"]:
            fl = .75 + .25 * math.sin(dt * 13 + 1) * math.sin(dt * 7.3)
            xs, ys, zc = cam.p(c[0] + R * np.cos(circ), c[1] + R * np.sin(circ), 0.0)
            pts = list(zip(xs, ys))
            d.line(pts, fill=_mezcla(CARMIN, AMBAR, .35) + (int(230 * a * fl),), width=max(2, int(7 * F / float(np.mean(zc)))))
            dg.line([(x / 2, y / 2) for x, y in pts], fill=(255, 110, 50, int(220 * a * fl)), width=6)
        _mezclar(S, ov)
        bb = gl.getbbox()
        if bb:                                              # el brillo, solo en su recuadro
            x0, y0 = max(0, bb[0] - 24), max(0, bb[1] - 24)
            x1, y1 = min(gl.width, bb[2] + 24), min(gl.height, bb[3] + 24)
            G = np.asarray(gl.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(7))
                           .resize((2 * (x1 - x0), 2 * (y1 - y0)), Image.BILINEAR), np.float32)
            reg = S[2 * y0:2 * y1, 2 * x0:2 * x1]
            hh, ww = reg.shape[:2]
            reg += G[:hh, :ww, :3] * (G[:hh, :ww, 3:4] / 255) * 1.2
        return S

    def gracia(dst, cam, t, luz):
        """El haz de espadas clavadas y la columna de la Gracia (luz que SUMA: lo que está detrás se sigue viendo) con
        sus motas: la única luz de la escena."""
        d = ImageDraw.Draw(dst)
        bx, by, bz = (float(v) for v in cam.p(0.0, 0.0, 0.0))
        if bz < 80:                                         # la Gracia queda detrás de la cámara
            return
        kp = F / bz
        for (b, g, e, nv) in sorted(espadas, key=lambda s_: -float(cam.p(*s_[0])[2])):
            P = np.array([b + nv * 2, b - nv * 2, g - nv * 8, g + nv * 8, g + nv * 26, g - nv * 26, e, g])
            xs, ys, _ = cam.p(P[:, 0], P[:, 1], P[:, 2])
            ap = min(1.0, .2 + .8 * luz)                    # al apagarse la Gracia, las espadas se apagan con ella

            def c_(col):
                return tuple(int(v * ap) for v in col) + (255,)
            d.polygon([(xs[j], ys[j]) for j in range(4)], fill=c_(_mezcla((128, 126, 122), (226, 198, 140), .55 * min(1.0, luz))))
            d.line([(xs[0], ys[0]), (xs[3], ys[3])], fill=c_((252, 236, 190)), width=max(1, int(1.6 * kp)))
            d.line([(xs[4], ys[4]), (xs[5], ys[5])], fill=c_((118, 92, 50)), width=max(2, int(7 * kp)))
            d.line([(xs[7], ys[7]), (xs[6], ys[6])], fill=c_((48, 34, 22)), width=max(2, int(7 * kp)))
            rp = max(2.0, 6 * kp)
            d.ellipse((xs[6] - rp, ys[6] - rp, xs[6] + rp, ys[6] + rp), fill=c_((150, 118, 60)))
        _, ty_, _ = cam.p(0.0, 0.0, 1500.0)
        top = max(-60.0, float(ty_))
        wpx = min(80.0, 46 * kp)
        cw, ch = int(9 * wpx) + 8, int(by - top + 2 * wpx)
        if ch > 4 and cw > 4 and luz > .02:
            X0, Y0 = int(bx - cw / 2), int(top)
            x0, y0, x1, y1 = max(0, X0), max(0, Y0), min(dst.width, X0 + cw), min(dst.height, Y0 + ch)
            if x1 > x0 and y1 > y0:
                xs_ = np.arange(x0, x1, dtype=np.float32) - bx
                ys_ = np.arange(y0, y1, dtype=np.float32)
                alto = max(1.0, by - top)
                zr = np.clip((by - ys_) / alto, 0, 1)[:, None]                 # 0 en la base, 1 arriba
                hw = wpx * (1 + 1.5 * np.exp(-(zr / .1) ** 2))
                xo = xs_[None, :] - np.sin(ys_ * .009 + t * 2.6)[:, None] * wpx * .05
                fl = luz * (.92 + .08 * math.sin(t * 9))
                vert = (1 - .5 * zr) * np.clip((alto + wpx - (ys_[:, None] - top)) / wpx, 0, 1)
                A = (np.exp(-(xo / (hw * .55)) ** 2) * .85 + np.exp(-(xo / (hw * 2.4)) ** 2) * .35) * vert * fl
                C = np.exp(-(xo / (hw * .14)) ** 2) * vert * fl
                reg = np.asarray(dst.crop((x0, y0, x1, y1)), np.float32)
                reg[..., :3] += A[..., None] * np.array([255, 178, 84], np.float32) + C[..., None] * np.array([255, 250, 230], np.float32)
                dst.paste(Image.fromarray(np.clip(reg, 0, 255).astype(np.uint8)), (x0, y0))
        for i in range(26):
            ph = (t * .28 + i * .618) % 1
            a_ = 2 * math.pi * ((i * .37) % 1) + t * .6
            rr = 25 + 45 * ph
            x_, y_, z_ = (float(v) for v in cam.p(rr * math.cos(a_), rr * math.sin(a_), 60 + ph * 640))
            if z_ < 80:
                continue
            rp = max(1.0, 1.5 * F / z_)
            d.ellipse((x_ - rp, y_ - rp, x_ + rp, y_ + rp),
                      fill=_mezcla((255, 236, 180), (255, 170, 80), ph) + (int(255 * (1 - ph) * min(1.0, luz)),))

    def ui(im, M, cam, E):
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        du = ImageDraw.Draw(lay)
        for R_ in E["rotulos"]:
            if R_["a"] <= 2 or R_["rev"] <= 0:
                continue
            x, y, zc = (float(v) for v in cam.p(R_["X"], R_["Y"], R_["Z"]))
            if zc < 60:
                continue
            kp = F / zc
            fz = int(np.clip(26 + 9 * kp, 36, 58) * (1.25 if R_["modo"] == "der" else 1))
            fn_, fs_ = fuente("b", fz), fuente("i", int(fz * .8))
            n = R_["n"].upper()
            s = R_["s"]
            tw = max(_ancho(du, n, fn_, 4), du.textlength(s or "", font=fs_))
            if R_["modo"] == "der":
                X0, Y0 = M + x + 52 * kp + tw / 2, M + y - 70 * kp
            elif R_["modo"] == "placa":
                X0, Y0 = M + x, M + y
            else:
                X0, Y0 = M + x, M + y + 20 + 8 * kp
            X0 = min(max(X0, M + tw / 2 + 40), M + w - tw / 2 - 40)
            Y0 = min(max(Y0, M + 30), M + h - fz * (2.3 if s else 1.3) - 16)
            if not (M - 50 < X0 < M + w + 50):
                continue
            a = R_["a"]
            hb = fz * (2.25 if s else 1.25)
            du.rounded_rectangle((X0 - tw / 2 - 20, Y0 - 8, X0 + tw / 2 + 20, Y0 + hb), 12,
                                 fill=(8, 7, 5, int(.72 * a)), outline=ORO_OSC + (int(.5 * a),), width=2)
            k = int(math.ceil(len(n) * min(1.0, R_["rev"])))
            x0 = X0 - _ancho(du, n, fn_, 4) / 2
            if R_["glow"]:
                _txt_brillo(lay, (x0, Y0 + fz * .55), n[:k], fn_, R_["cn"], "lm", a, radio=12, fuerza=1.8, track=4)
            else:
                _texto(du, (x0, Y0 + fz * .55), n[:k], fn_, R_["cn"], "lm", a, track=4)
            if 0 < R_["rev"] < 1:                           # el buril que graba la placa
                xe = x0 + _ancho(du, n[:k], fn_, 4)
                du.ellipse((xe - 5, Y0 + fz * .55 - 5, xe + 5, Y0 + fz * .55 + 5), fill=(255, 236, 180, int(a)))
            if s and R_["rev"] >= 1:
                _texto(du, (X0, Y0 + fz * 1.55), s, fs_, R_["cs"], "mm", a)
        if E["titulo"]:
            s, rev, a = E["titulo"]
            if a > .01 and rev > 0:
                n = s.upper()
                f = fuente("b", 76)
                tw = _ancho(du, n, f, 16)
                yT = M + h - 92
                band = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(band).rounded_rectangle((M + w / 2 - tw / 2 - 50, yT - 58, M + w / 2 + tw / 2 + 50, yT + 62),
                                                       16, fill=(8, 7, 5, int(200 * a)), outline=ORO_OSC + (int(150 * a),),
                                                       width=2)
                lay.alpha_composite(band)
                k = int(math.ceil(len(n) * min(1.0, rev)))
                _txt_brillo(lay, (M + w / 2 - tw / 2, yT - 6), n[:k], f, ORO, "lm", 255 * a, radio=12, fuerza=1.6, track=16)
                _filete(ImageDraw.Draw(lay), M + w / 2, yT + 44, tw * .55, alfa=255 * a)
        im.alpha_composite(lay)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99.0] * 6
        E = estado(dt, dur, mk)
        cam = _CamMesa(*E["cam"], w, h, F)
        luz = E["luz"] * (1 + .03 * math.sin(dt * 9))
        dof = float(np.clip((1150 - E["cam"][3]) / 600, .25, .95))
        _, fys, fzc = (float(v) for v in cam.p(*E["foco"]))
        # 1) las losas, sus sombras y lo que está en el suelo (detrás del canto de la mesa)
        S = cv2.warpPerspective(suelo, cam.homografia(-ALTO_MESA, 2.5, 2000.0), (w, h), flags=cv2.INTER_LINEAR,
                                borderMode=cv2.BORDER_CONSTANT, borderValue=(6, 5, 4)).astype(np.float32)
        en_s = [i for i in E["items"] if i.get("suelo")]
        S *= (1 - .7 * sombras(cam, en_s, -ALTO_MESA, luz))[..., None]
        capa = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        for i in sorted(en_s, key=lambda i: -float(cam.p(i["X"], i["Y"], i["Z"])[2])):
            pieza(capa, cam, i, luz, fzc, dof, en_suelo=True)
        canto(capa, cam)
        _mezclar(S, capa)
        # 2) la mesa y las sombras de las piezas
        T = cv2.warpPerspective(tabla, cam.homografia(0.0, 1.0, 700.0), (w, h), flags=cv2.INTER_LINEAR,
                                borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).astype(np.float32)
        at = T[..., 3:4] / 255
        S = S * (1 - at) + T[..., :3] * at
        en_m = [i for i in E["items"] if not i.get("suelo") and i["k"] != "gracia"]
        S *= 1 - .72 * sombras(cam, en_m, 0.0, luz)[..., None] * at
        S = encima(S, cam, E, dt)
        # 3) foco de cámara (desenfoca lo lejano al plano de foco) y la luz de la Gracia
        if dof > .05:
            B = cv2.GaussianBlur(S, (0, 0), 3.2 + 2.5 * dof)
            m = np.clip((np.abs(np.arange(h, dtype=np.float32) - fys) - 130) / 300, 0, 1) * dof
            S = S + (B - S) * m[:, None, None]
        S *= vin * luz
        esc = Image.fromarray(np.clip(S, 0, 255).astype(np.uint8)).convert("RGBA")
        # 4) piezas y Gracia, de lejos a cerca; el halo de Gideon y su dedo
        resto = [i for i in E["items"] if not i.get("suelo")]
        for i in sorted(resto, key=lambda i: -float(cam.p(i["X"], i["Y"], i["Z"])[2])):
            if i["k"] == "gracia":
                gracia(esc, cam, dt, luz)
            else:
                pieza(esc, cam, i, luz, fzc, dof)
        if E["halo"] > .01:
            x, y, zc = (float(v) for v in cam.p(SILLA[0], SILLA[1], ZMED))
            R = 84 * F / zc
            hal = Image.new("RGBA", (int(4 * R), int(4 * R)), (0, 0, 0, 0))
            ImageDraw.Draw(hal).ellipse((R, R, 3 * R, 3 * R), outline=(255, 210, 120, int(230 * E["halo"])),
                                        width=max(3, int(R * .22)))
            _comp(esc, hal.filter(ImageFilter.GaussianBlur(R * .14)), x - 2 * R, y - 2 * R)
        if E["dedo"]:
            (X, Y, Z), u = E["dedo"]
            x, y, zc = (float(v) for v in cam.p(X, Y, Z))
            off = (1 - u) * h * 1.3
            sa, ca = math.sin(math.radians(35)), math.cos(math.radians(35))
            s_, anc = spr["dedo"]
            _pegar(esc, s_, x + sa * off, y - ca * off, .85 * F / zc / KD, -35.0, 1.0, .55 + .45 * min(1.0, luz), 0.0, 1.0, anc)
        # 5) panel, temblor y rótulos
        im = panel0.copy()
        esc.putalpha(mask_r)
        sx, sy = E["sac"]
        _comp(im, esc, M + sx, M + sy)
        ui(im, M, cam, E)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))

    return fn


# ============================================================ er_midra_atrocidades (10-dic-2026) · R48: 3 formas nuevas
LLAMA_F, LLAMA_F2 = (255, 206, 72), (255, 142, 36)     # amarillo de la llama frenética (ojo de los Tres Dedos)


def _ojo_frenetico(im, cx, cy, r, a, t):
    """Ojo de la llama frenética: halo amarillo, anillo y rayos que giran despacio (a = 0..1)."""
    if a <= 0:
        return
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    for k in range(14):
        ang = t * .35 + k * (2 * math.pi / 14)
        r1 = r * (1.25 + .25 * math.sin(t * 3 + k))
        r2 = r * (2.1 + .5 * math.sin(t * 2.3 + k * 1.7))
        dc.line((cx + r1 * math.cos(ang), cy + r1 * math.sin(ang), cx + r2 * math.cos(ang), cy + r2 * math.sin(ang)),
                fill=LLAMA_F2 + (int(200 * a),), width=7)
    dc.ellipse((cx - r * 1.5, cy - r * 1.5, cx + r * 1.5, cy + r * 1.5), fill=LLAMA_F2 + (int(120 * a),))
    dc.ellipse((cx - r, cy - r, cx + r, cy + r), fill=LLAMA_F + (int(255 * a),))
    dc.ellipse((cx - r * .42, cy - r * .42, cx + r * .42, cy + r * .42), fill=(40, 20, 6, int(255 * a)))
    im.alpha_composite(_brillo(capa, 22, 1.8))


def tres_avisos(avisos=("Márchate", "No te acerques", "La locura brota"), tu="Tú", remate="Y tú sigues caminando",
                titulo="Casa parroquial de Midra", w=1600, h=700):
    """La puerta de la casa al fondo y tus huellas que avanzan SIN parar desde la izquierda. Marca i (< len(avisos)): un aviso
    en rojo sale de la puerta con su número romano (onda roja; los anteriores se apagan a la mitad) y las huellas siguen.
    Marca len(avisos): la puerta se abre y dentro arde el ojo de la llama frenética. Marca len+1: `remate`. Las huellas
    llegan a la puerta justo en la marca de la puerta (si no hay marca, avanzan despacio y nunca llegan)."""
    ftit, fav, fnum, ftu, fr = fuente("r", 38), fuente("i", 66), fuente("b", 44), fuente("b", 36), fuente("i", 54)
    n = len(avisos)
    ROM = ("I", "II", "III", "IV", "V")

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + 70, M + 46), titulo.upper(), ftit, PERGAMINO, "lm", a0, track=5)
        suelo = M + h * .80
        for k, (tx, tw, th) in enumerate(((.07, 26, .78), (.16, 18, .66), (.28, 30, .84), (.39, 16, .60), (.52, 24, .74),
                                         (.63, 20, .68))):   # troncos del Bosque del abismo
            xx = M + w * tx
            d.rectangle((xx - tw / 2, M + 40 + h * (1 - th) * .5, xx + tw / 2, suelo), fill=(38, 34, 28, int(a0)))
            for r in range(3):
                yb = M + 40 + h * (1 - th) * .5 + 60 + r * 70
                d.line((xx, yb, xx + (1 if (k + r) % 2 else -1) * (60 + 20 * r), yb - 50), fill=(38, 34, 28, int(a0)), width=6)
        d.line((M + 60, suelo, M + w - 60, suelo), fill=GRIS + (int(a0 * .5),), width=2)
        # puerta (arco) a la derecha
        px, pw_, ph = M + w * .82, 210, 330
        x0, x1, y0 = px - pw_ / 2, px + pw_ / 2, suelo - ph
        uo = _eo((dt - mk[n]) / .9)
        d.rectangle((x0 - 26, y0 - 40, x1 + 26, suelo), fill=(22, 18, 14, int(a0)), outline=ORO_OSC + (int(a0),), width=3)
        hueco = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(hueco)
        dh.rectangle((x0, y0 + pw_ / 2, x1, suelo), fill=(6, 5, 4, 255))
        dh.pieslice((x0, y0, x1, y0 + pw_), 180, 360, fill=(6, 5, 4, 255))
        if uo > 0:   # dentro arde la llama
            _ojo_frenetico(hueco, px, suelo - ph * .45, 46 * (.4 + .6 * uo), uo, dt)
            m = Image.new("L", im.size, 0)
            dm = ImageDraw.Draw(m)
            dm.rectangle((x0, y0 + pw_ / 2, x1, suelo), fill=255)
            dm.pieslice((x0, y0, x1, y0 + pw_), 180, 360, fill=255)
            hueco.putalpha(Image.fromarray(np.minimum(np.array(hueco.split()[3]), np.array(m))))
        hueco.putalpha(Image.fromarray((np.array(hueco.split()[3]) * (a0 / 255)).astype(np.uint8)))
        im.alpha_composite(hueco)
        d = ImageDraw.Draw(im)
        hoja = pw_ * (1 - .85 * uo)        # la hoja de la puerta se abre hacia dentro
        d.polygon([(x0, y0 + pw_ / 2), (x0 + hoja, y0 + pw_ / 2 + 14 * uo), (x0 + hoja, suelo - 6 * uo), (x0, suelo)],
                  fill=(58, 44, 30, int(a0)), outline=ORO_OSC + (int(a0),))
        if uo > 0:
            luz = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(luz).polygon([(x0, suelo), (x1, suelo), (x1 - 380, suelo + 70), (x0 - 520, suelo + 70)],
                                        fill=LLAMA_F + (int(70 * uo),))
            im.alpha_composite(luz.filter(ImageFilter.GaussianBlur(18)))
            d = ImageDraw.Draw(im)
        # huellas: llegan a la puerta en la marca de la puerta
        xs, xe = M + 110, x0 - 70
        paso = 62
        nmax = int((xe - xs) / paso)
        llega = mk[n] if mk[n] < 90 else dur * 3
        prog = max(0.0, min(1.0, (dt - .3) / max(.5, llega - .3)))
        k_vis = int(prog * nmax) + (1 if dt > .3 else 0)
        for k in range(min(k_vis, nmax + 1)):
            hx = xs + k * paso
            hy = suelo - 26 + (12 if k % 2 else -12)
            edad = (k_vis - k) / 8
            al = int(a0 * max(.25, 1 - .12 * edad))
            d.ellipse((hx - 22, hy - 11, hx + 22, hy + 11), fill=PERGAMINO + (al,))
            d.ellipse((hx + 25, hy - 9, hx + 37, hy + 9), fill=PERGAMINO + (al,))
        if k_vis > 0:
            hx = xs + (min(k_vis, nmax + 1) - 1) * paso
            _texto(d, (hx + 4, suelo - 78), tu, ftu, AMBAR, "mm", a0)
            d.polygon([(hx - 8, suelo - 58), (hx + 16, suelo - 58), (hx + 4, suelo - 46)], fill=AMBAR + (int(a0),))
        # avisos
        for i, av in enumerate(avisos):
            ui = _eo((dt - mk[i]) / .35)
            if ui <= 0:
                continue
            nuevo = i == n - 1 or dt < mk[i + 1]
            al = 255 * ui * (1 if nuevo else .5)
            yy = M + 140 + i * 96
            tb = 5 * math.sin(dt * 46) * max(0, 1 - (dt - mk[i]) / .45)
            _texto(d, (M + w * .36 + tb, yy), ROM[i], fnum, ROJO, "rm", al)
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w * .38 + tb, yy), "«" + av + "»", fav, (226, 86, 64), "lm", al, sombra=False)
            im.alpha_composite(_brillo(t2, 9, 1.3) if nuevo else t2)
            d = ImageDraw.Draw(im)
            uo2 = (dt - mk[i]) / 1.1
            if 0 < uo2 < 1:
                rr = 60 + 420 * uo2
                d.ellipse((px - rr, suelo - ph * .5 - rr * .6, px + rr, suelo - ph * .5 + rr * .6),
                          outline=ROJO + (int(150 * (1 - uo2)),), width=4)
        ur = _eo((dt - mk[n + 1]) / .5)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w * .40, M + h - 36), remate, fr, AMBAR, "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _pagina_quemada(w, h, semilla=7):
    """Pergamino con los bordes quemados (polígono irregular + tizne hacia el borde)."""
    rnd = np.random.RandomState(semilla)
    pts = []
    for lado in range(4):
        for k in range(18):
            u = k / 18
            jit = rnd.uniform(0, 26)
            if lado == 0:
                pts.append((u * w, jit))
            elif lado == 1:
                pts.append((w - jit, u * h))
            elif lado == 2:
                pts.append((w - u * w, h - jit))
            else:
                pts.append((jit, h - u * h))
    pag = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    base = Image.new("RGBA", (w, h), (205, 188, 150, 255))
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)).astype(np.float32)
    tizne = np.clip(1 - dist / 70, 0, 1) ** 1.6
    ruido = rnd.uniform(.85, 1.0, (h // 8 + 1, w // 8 + 1))
    ruido = np.kron(ruido, np.ones((8, 8)))[:h, :w]
    a = np.array(base).astype(np.float32)
    for c, ob in enumerate((38, 22, 12)):
        a[..., c] = (a[..., c] * ruido) * (1 - tizne) + ob * tizne
    pag = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    pag.putalpha(m.filter(ImageFilter.GaussianBlur(1.5)))
    return pag


def receta_ciega(autor="Un artesano que servía a Midra", nota="La llama frenética le quemó los ojos",
                 ingredientes=(("Piedra espiritual", None), ("Uva hinchada", None)), resultado=("Llama frenética emergente", None),
                 remate="Un ojo. Lo pones tú.", titulo="Manual del artesano enloquecido", w=1500, h=720):
    """Página quemada del manual: arriba el autor con DOS agujeros quemados donde irían sus ojos. Marca 0: `nota` en carmín y
    los agujeros arden. Marca 1: casilla 1 (primer ingrediente) se llena. Marca 2: casilla 2 vacía con el contorno de una
    cuenca que late («falta un ojo»). Marca 3: el ojo (icono del 2.º ingrediente) cae en su casilla y parpadea. Marca 4: el
    resultado (icono) se enciende con la llama. Marca 5: `remate`. Iconos = rutas PNG con alfa (None = dibujo esquemático)."""
    ftit, fa, fn_, fi, fr, fq = fuente("b", 46), fuente("i", 40), fuente("i", 42), fuente("b", 36), fuente("i", 54), fuente("b", 56)
    PW, PH = int(w * .90), int(h * .86)
    pag = _pagina_quemada(PW, PH)
    ics = [_icono(r, 150) if r else None for _, r in ingredientes]
    icr = _icono(resultado[1], 190) if resultado[1] else None
    TINTA = (58, 38, 22)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 7
        im, M = _panel(w, h)
        a0 = _eo(dt / .45)
        ox, oy = int(M + (w - PW) / 2), int(M + (h - PH) / 2 + 8 * (1 - a0))
        p = pag.copy()
        dp = ImageDraw.Draw(p)
        _texto(dp, (PW / 2, 56), titulo, ftit, TINTA, "mm", 255, sombra=False)
        _texto(dp, (PW / 2, 104), autor, fa, (88, 62, 40), "mm", 255, sombra=False)
        # los dos agujeros quemados (ojos) junto al autor
        uq = _eo((dt - mk[0]) / .6)
        for s in (-1, 1):
            cx, cy, r = PW / 2 + s * 44, 160, 20 + 6 * uq
            dp.ellipse((cx - r - 8, cy - r * .7 - 8, cx + r + 8, cy + r * .7 + 8), fill=(60, 32, 14, int(200 * (.4 + .6 * uq))))
            dp.ellipse((cx - r, cy - r * .7, cx + r, cy + r * .7), fill=(10, 6, 4, 255))
            if uq > 0:
                dp.ellipse((cx - r - 3, cy - r * .7 - 3, cx + r + 3, cy + r * .7 + 3),
                           outline=LLAMA_F2 + (int(230 * uq * (.7 + .3 * math.sin(dt * 7 + s))),), width=3)
        if uq > 0:
            _texto(dp, (PW / 2, 222), nota, fn_, ROJO, "mm", 255 * uq, sombra=False)
        dp.line((80, 262, PW - 80, 262), fill=TINTA + (150,), width=2)
        # receta: [1] + [2] = [resultado]
        cy = 395
        xs = (PW * .17, PW * .44, PW * .80)
        _texto(dp, ((xs[0] + xs[1]) / 2, cy), "+", fq, TINTA, "mm", 255, sombra=False)
        _texto(dp, ((xs[1] + xs[2]) / 2 - 20, cy), "=", fq, TINTA, "mm", 255, sombra=False)
        for k, x in enumerate(xs):
            dp.rounded_rectangle((x - 95, cy - 95, x + 95, cy + 95), 18, outline=TINTA + (190,), width=3,
                                 fill=(180, 160, 122, 120))
        im.alpha_composite(p, (ox, oy))
        d = ImageDraw.Draw(im)
        # ingrediente 1
        u1 = _eo((dt - mk[1]) / .4)
        if u1 > 0:
            x, y = ox + xs[0], oy + cy
            if ics[0] is not None:
                im.alpha_composite(_con_alfa(ics[0], int(255 * u1)), (int(x - ics[0].width / 2), int(y - ics[0].height / 2)))
            else:
                d.polygon([(x - 50, y + 30), (x - 30, y - 45), (x + 25, y - 55), (x + 55, y + 5), (x + 20, y + 50)],
                          fill=(150, 168, 190, int(255 * u1)), outline=(230, 240, 255, int(255 * u1)))
            d = ImageDraw.Draw(im)
            _texto(d, (x, y + 128), ingredientes[0][0], fi, TINTA, "mm", 255 * u1, sombra=False)
        # ingrediente 2: cuenca vacía que late, luego cae el ojo
        u2 = _eo((dt - mk[2]) / .35)
        u3 = _eo((dt - mk[3]) / .55)
        x, y = ox + xs[1], oy + cy
        if u2 > 0:
            pul = .5 + .5 * math.sin(dt * 6)
            a_c = 255 * u2 * (1 - u3)
            d.ellipse((x - 60, y - 42, x + 60, y + 42), outline=ROJO + (int(a_c * (.5 + .5 * pul)),), width=5)
            d.ellipse((x - 18, y - 18, x + 18, y + 18), outline=ROJO + (int(a_c * .7),), width=3)
            _texto(d, (x, y - 118), "falta un ojo", fn_, ROJO, "mm", a_c, sombra=False)
            _texto(d, (x, y + 128), ingredientes[1][0], fi, TINTA, "mm", 255 * u2, sombra=False)
        if u3 > 0:
            yy = y - 260 * (1 - u3)
            if ics[1] is not None:
                im.alpha_composite(_con_alfa(ics[1], int(255 * min(1, u3 * 2))), (int(x - ics[1].width / 2), int(yy - ics[1].height / 2)))
            else:
                _ojo_frenetico(im, x, yy, 34, u3, dt)
            d = ImageDraw.Draw(im)
            if u3 >= 1:
                parp = max(0, 1 - abs(((dt - mk[3]) % 2.2) - 1.1) / .08)   # parpadeo
                if parp > 0:
                    d.rectangle((x - 70, y - 50 * parp, x + 70, y + 50 * parp), fill=(18, 10, 6, int(200 * parp)))
        # resultado
        u4 = _eo((dt - mk[4]) / .6)
        if u4 > 0:
            x, y = ox + xs[2], oy + cy
            halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(halo).ellipse((x - 120, y - 120, x + 120, y + 120), fill=LLAMA_F + (int(150 * u4),))
            im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(30)))
            if icr is not None:
                im.alpha_composite(_con_alfa(icr, int(255 * u4)), (int(x - icr.width / 2), int(y - icr.height / 2)))
            else:
                _ojo_frenetico(im, x, y, 40, u4, dt)
            d = ImageDraw.Draw(im)
            for k, lin in enumerate(_partir(d, resultado[0], fi, 300)[:2]):
                _texto(d, (x, y + 122 + k * 38), lin, fi, TINTA, "mm", 255 * u4, sombra=False)
        ur = _eo((dt - mk[5]) / .5)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 30), remate, fr, AMBAR, "mm", 255 * ur, sombra=True)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(a0, (dur - dt) / .4))
    return fn


def _ramas_puas(p0, p1, n=7, semilla=3):
    """Ramas de púas a lo largo del segmento p0→p1: [(t_base, ángulo, largo, [sub-ramas (u, áng, largo)])]."""
    rnd = np.random.RandomState(semilla)
    out = []
    ang0 = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for k in range(n):
        t = .14 + .76 * k / max(1, n - 1) + rnd.uniform(-.03, .03)
        lado = 1 if k % 2 else -1
        ang = ang0 + lado * rnd.uniform(.55, 1.15)
        lar = rnd.uniform(120, 210)
        subs = [(rnd.uniform(.35, .75), ang + lado * rnd.uniform(-.7, .7), lar * rnd.uniform(.3, .5)) for _ in range(2)]
        out.append((t, ang, lar, subs))
    return out


def espadon_interior(icono=None, etapas=("Lo atraviesa", "Las púas se abren dentro", "Salen como ramas", "Y lo dejan vivo"),
                     remate="", titulo="Espadón de Maldición", w=1500, h=760):
    """Silueta de un hombre encorvado. Marca 0: el espadón (icono con la empuñadura arriba a la derecha y la punta abajo a la
    izquierda, como el del juego) baja en diagonal y lo atraviesa. Marca 1: desde la hoja crecen púas doradas que se quedan
    DENTRO de la silueta. Marca 2: las púas salen del cuerpo como ramas de un árbol, con las puntas en carmín. Marca 3: la
    estaca le cruza la cabeza y abajo late un pulso (sigue vivo). Una etiqueta de `etapas` por marca; marca 4: `remate`."""
    ftit, fe, fr = fuente("r", 38), fuente("i", 42), fuente("i", 46)
    L = 600
    ic = _icono(icono, L) if icono else None
    D = math.sqrt(.5)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 7
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + 70, M + 46), titulo.upper(), ftit, PERGAMINO, "lm", a0, track=5)
        cx, cy = M + w * .33, M + h * .55
        # silueta encorvada: cabeza baja, espalda curva, brazo colgando
        sil = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ds = ImageDraw.Draw(sil)
        C = (36, 30, 25, 255)
        ds.ellipse((cx - 175, cy - 175, cx + 150, cy + 215), fill=C)
        ds.ellipse((cx - 205, cy - 260, cx - 85, cy - 145), fill=C)
        ds.polygon([(cx - 150, cy - 160), (cx - 105, cy - 200), (cx - 60, cy - 150)], fill=C)
        ds.polygon([(cx + 90, cy - 120), (cx + 200, cy + 40), (cx + 170, cy + 210), (cx + 120, cy + 215), (cx + 135, cy + 40)], fill=C)
        ds.rectangle((cx - 190, cy + 170, cx + 175, cy + 235), fill=C)
        sil.putalpha(Image.fromarray((np.array(sil.split()[3]) * (a0 / 255)).astype(np.uint8)))
        cont = sil.filter(ImageFilter.GaussianBlur(10))
        cont = Image.fromarray((np.array(cont) * np.array([1, .9, .7, .9])).astype(np.uint8))
        im.alpha_composite(cont)
        im.alpha_composite(sil)
        d = ImageDraw.Draw(im)
        # la hoja baja en diagonal (de arriba a la derecha hacia abajo a la izquierda)
        u0 = _eo((dt - mk[0]) / .45)
        cfin = (cx + 70, cy - 70)
        if u0 > 0:
            off = 330 * (1 - u0)
            c = (cfin[0] + off, cfin[1] - off)
            if ic is not None:
                im.alpha_composite(_con_alfa(ic, int(a0)), (int(c[0] - ic.width / 2), int(c[1] - ic.height / 2)))
            else:
                d.line((c[0] + L * D / 2, c[1] - L * D / 2, c[0] - L * D / 2, c[1] + L * D / 2), fill=ORO + (int(a0),), width=12)
            d = ImageDraw.Draw(im)
            if 0 <= dt - mk[0] < .5:
                fl = 1 - (dt - mk[0]) / .5
                d.ellipse((cx - 60 - 120 * (1 - fl), cy - 60 - 120 * (1 - fl), cx + 60 + 120 * (1 - fl), cy + 60 + 120 * (1 - fl)),
                          outline=ORO + (int(220 * fl),), width=5)
        # púas: dentro (marca 1) y fuera (marca 2), a lo largo de la hoja
        u1, u2 = _eo((dt - mk[1]) / 1.2), _eo((dt - mk[2]) / 1.0)
        if u1 > 0:
            a_ = (cx + 125, cy - 125)
            b_ = (cx - 150, cy + 150)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            for t, ang, lar, subs in _ramas_puas(a_, b_, n=8):
                bx, by = a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t
                Lr = lar * (.45 * u1 + .65 * u2)
                ex, ey = bx + Lr * math.cos(ang), by + Lr * math.sin(ang)
                k2 = max(0.0, (u2 - .4) / .6)
                col = tuple(int(ORO[c] * (1 - k2) + ROJO[c] * k2) for c in range(3))
                dc.line((bx, by, ex, ey), fill=ORO + (255,), width=6)
                dc.polygon([(ex + 12 * math.cos(ang), ey + 12 * math.sin(ang)), (ex + 7 * math.cos(ang + 1.6), ey + 7 * math.sin(ang + 1.6)),
                            (ex + 7 * math.cos(ang - 1.6), ey + 7 * math.sin(ang - 1.6))], fill=col + (255,))
                for su, sa, sl in subs:
                    if u2 <= 0:
                        continue
                    sx, sy = bx + Lr * su * math.cos(ang), by + Lr * su * math.sin(ang)
                    sL = sl * u2
                    dc.line((sx, sy, sx + sL * math.cos(sa), sy + sL * math.sin(sa)), fill=col + (255,), width=4)
            capa.putalpha(Image.fromarray((np.array(capa.split()[3]) * (a0 / 255)).astype(np.uint8)))
            if u2 < 1:      # dentro: solo donde está la silueta hasta la marca 2
                ms = np.array(sil.split()[3]).astype(np.float32) / 255
                al = np.array(capa.split()[3]).astype(np.float32)
                capa.putalpha(Image.fromarray((al * (ms + (1 - ms) * u2)).clip(0, 255).astype(np.uint8)))
            im.alpha_composite(_brillo(capa, 8, 1.2))
            d = ImageDraw.Draw(im)
        # estaca en la cabeza y pulso: sigue vivo
        u3 = _eo((dt - mk[3]) / .5)
        if u3 > 0:
            hx, hy = cx - 145, cy - 205
            d.line((hx + 120, hy - 120 * u3 + 0, hx - 70, hy + 70), fill=(120, 96, 62, int(255 * u3)), width=13)
            d.line((hx + 120, hy - 120 * u3, hx - 70, hy + 70), fill=(176, 146, 96, int(200 * u3)), width=4)
            x0, x1, yb = M + 110, M + w * .60, M + h - 52
            pts = []
            for k in range(170):
                x = x0 + (x1 - x0) * k / 169
                fase = ((k / 169) * 3 - dt * .9) % 1
                y = yb - (56 * math.exp(-((fase - .5) / .025) ** 2) - 20 * math.exp(-((fase - .56) / .02) ** 2))
                pts.append((x, y))
            d.line(pts, fill=AMBAR + (int(220 * u3),), width=4)
        # etapas a la derecha
        orden = sorted(range(len(etapas)), key=lambda j: mk[j])
        for fila, i in enumerate(orden):
            et = etapas[i]
            ui = _eo((dt - mk[i]) / .4)
            if ui <= 0:
                continue
            sig = [mk[j] for j in orden[fila + 1:]]
            act = not sig or dt < min(sig)
            col = AMBAR if act else GRIS
            yy = M + 200 + fila * 100
            d.line((M + w * .64, yy, M + w * .64 + 36 * ui, yy), fill=col + (int(255 * ui),), width=4)
            _texto(d, (M + w * .64 + 52, yy), et, fe, col if act else PERGAMINO, "lm", 255 * ui * (1 if act else .6))
        ur = _eo((dt - mk[4]) / .5)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w * .80, M + h - 60), remate, fr, AMBAR, "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def linea_perdida(versiones=(("Español", ("Mientras las púas doradas se le clavaban,", "Midra recordaba la súplica de Nanaya:", "«Resiste».")),
                             ("English", ("As the golden barbs inflicted eternal agony upon him,", "Midra held fast to Nanaya's entreaty:",
                                          "\"Endure.\"", "The word was a curse.")),
                             ("日本語", ("黄金の逆棘のもたらす、永遠の苦痛の中で", "ミドラーは、ナナヤの言葉に縋っていた", "耐えてください",
                                        "それは、呪いの言葉であった"))),
                  falta="No aparece", remate="Si jugaste en español, nunca la leíste", titulo="El mismo Recuerdo, tres idiomas",
                  w=1640, h=640):
    """Tres columnas con el MISMO texto del juego en tres idiomas (la 1.ª es la versión que juega el espectador). Marca 0: se
    escriben las columnas. Marca 1: la ÚLTIMA línea de las demás columnas se enciende en dorado y, en la 1.ª, en su lugar
    late un hueco punteado rojo. Marca 2: cae el sello `falta` sobre el hueco. Marca 3: `remate`. Textos = copia literal del
    juego (cita verificada, nada parafraseado)."""
    ftit, fcab, fr = fuente("r", 38), fuente("b", 36), fuente("i", 48)
    fsel = fuente("b", 46)
    fjp = None
    for nombre in ("YuGothM.ttc", "msgothic.ttc", "meiryo.ttc", "YuGothR.ttc"):
        try:
            fjp = ImageFont.truetype(nombre, 30)
            break
        except OSError:
            continue
    flin = fuente("r", 32)
    n = len(versiones)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 44), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, w * .3, alfa=a0)
        colw = (w - 120) / n
        u1 = _eo((dt - mk[1]) / .5)
        hueco = None
        for c, (idioma, lineas) in enumerate(versiones):
            x0 = M + 60 + c * colw
            uc = _eo((dt - mk[0] - c * .5) / .6)
            if uc <= 0:
                continue
            caja = (x0 + 12, M + 110, x0 + colw - 12, M + h - 110)
            d.rounded_rectangle(caja, 16, fill=(24, 20, 15, int(220 * uc)), outline=(ORO if c == 0 else ORO_OSC) + (int(220 * uc),),
                                width=3 if c == 0 else 2)
            cjk = fjp is not None and any(ord(ch) > 0x3000 for ch in "".join(lineas))
            fc = ImageFont.truetype(fjp.path, 34) if cjk else fcab
            _texto(d, ((caja[0] + caja[2]) / 2, M + 146), idioma, fc, ORO if c == 0 else PERGAMINO, "mm", 255 * uc)
            f = fjp if cjk else flin
            y = M + 196
            total = max(len(v[1]) for v in versiones)
            for i in range(total):
                es_ultima = i == total - 1
                if i < len(lineas):
                    if cjk:      # sin espacios: se parte por caracteres
                        subs, cur = [], ""
                        for ch in lineas[i]:
                            if d.textlength(cur + ch, font=f) > colw - 60 and cur:
                                subs.append(cur)
                                cur = ch
                            else:
                                cur += ch
                        subs.append(cur)
                    else:
                        subs = _partir(d, lineas[i], f, colw - 60)
                    for sub in subs[:3]:
                        col = PERGAMINO
                        if es_ultima and c > 0 and u1 > 0:
                            col = tuple(int(PERGAMINO[k] * (1 - u1) + AMBAR[k] * u1) for k in range(3))
                        if es_ultima and c > 0 and u1 > 0:
                            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
                            _texto(ImageDraw.Draw(t2), ((caja[0] + caja[2]) / 2, y), sub, f, col, "mm", 255 * uc, sombra=False)
                            im.alpha_composite(_brillo(t2, 8, 1.2 * u1))
                            d = ImageDraw.Draw(im)
                        else:
                            _texto(d, ((caja[0] + caja[2]) / 2, y), sub, f, col, "mm", 255 * uc)
                        y += f.size + 12
                    y += 10
                elif es_ultima and c == 0:
                    hueco = ((caja[0] + 40, y - 10, caja[2] - 40, y + 44))
        if hueco and u1 > 0:
            pul = .55 + .45 * math.sin(dt * 6)
            x0h, y0h, x1h, y1h = hueco
            for k in range(int((x1h - x0h) / 22)):
                xx = x0h + k * 22
                d.line((xx, y0h, xx + 12, y0h), fill=ROJO + (int(230 * u1 * pul),), width=3)
                d.line((xx, y1h, xx + 12, y1h), fill=ROJO + (int(230 * u1 * pul),), width=3)
            d.line((x0h, y0h, x0h, y1h), fill=ROJO + (int(230 * u1 * pul),), width=3)
            d.line((x1h, y0h, x1h, y1h), fill=ROJO + (int(230 * u1 * pul),), width=3)
            u2 = _eo((dt - mk[2]) / .3)
            if u2 > 0:
                _sello_txt(im, (x0h + x1h) / 2, (y0h + y1h) / 2 + 10, falta.upper(), fsel, ROJO, 240 * u2, giro=-7,
                           escala=1 + .8 * (1 - u2))
                d = ImageDraw.Draw(im)
        ur = _eo((dt - mk[3]) / .5)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 44), remate, fr, AMBAR, "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ================================================================== er_bayle_atrocidades (16-dic-2026): 4 MG NUEVOS (§R48)
MAGMA, MAGMA2, RAYO_R = (255, 112, 40), (196, 46, 22), (236, 60, 52)


def _num_es(n):
    """280000 -> «280 000» (separador de miles con espacio fino, como en los menús del juego en español)."""
    return f"{int(n):,}".replace(",", " ")


def _runa(d, cx, cy, r, color, a):
    """Glifo de runa (rombo con la marca de Elden) para las pilas del precio."""
    d.polygon([(cx, cy - r), (cx + r * .62, cy), (cx, cy + r), (cx - r * .62, cy)], outline=color + (int(a),), width=3)
    d.line((cx, cy - r * .55, cx, cy + r * .55), fill=color + (int(a),), width=2)
    d.arc((cx - r * .35, cy - r * .45, cx + r * .35, cy + r * .25), 200, 340, fill=color + (int(a),), width=2)


def precio_traicion(izq=("Placidusax", "El rey traicionado", 280000, None), der=("Bayle", "El traidor", 490000, None),
                    remate="El traidor vale casi el doble", titulo="Runas al morir", w=1500, h=780):
    """Dos columnas de runas que suben como mercurio dentro de una probeta de piedra; cada una con su retrato redondo y su
    contador que corre hasta la cifra REAL (de la ficha del jefe). Marca 0: sube la del rey. Marca 1: sube la del traidor y
    rebasa (onda roja). Marca 2: entre las dos aparece la razón «×1,75» y el `remate` en carmín. Sin marcas: todo a 1 s."""
    ftit, fnom, fsub, fnum, frz, fr = fuente("r", 36), fuente("b", 46), fuente("i", 30), fuente("b", 58), fuente("b", 84), \
        fuente("i", 50)
    tope = max(izq[2], der[2])

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        if not marcas:
            mk = [.4, 1.8, 3.4, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 50), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 82, 380, ORO, a0)
        base, alto_max = M + h - 110, h - 370
        for k, (nom, sub, val, ic) in enumerate((izq, der)):
            cx = M + w * (.27 if k == 0 else .73)
            u = _eo((dt - mk[k]) / 1.6)
            # 16-dic (er_bayle, promesa 30): las DOS columnas con su nombre desde que entra el panel (antes la del traidor
            # salía vacía y sin etiqueta hasta su marca) y sin «0 runas»: la cifra aparece cuando empieza a subir.
            vis = a0 / 255
            col = ORO if k == 0 else RAYO_R
            # probeta de piedra
            pw = 150
            d.rounded_rectangle((cx - pw / 2 - 10, base - alto_max - 14, cx + pw / 2 + 10, base + 10), 26,
                                fill=(20, 18, 15, int(220 * vis)), outline=ORO_OSC + (int(255 * vis),), width=3)
            hh = alto_max * (val / tope) * u
            if hh > 2:
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(capa)
                dc.rounded_rectangle((cx - pw / 2, base - hh, cx + pw / 2, base), 18, fill=col + (int(200 * vis),))
                for j in range(int(hh // 46)):               # runas que flotan dentro de la columna
                    yy = base - 26 - j * 46 + 6 * math.sin(dt * 2.4 + j)
                    _runa(dc, cx + 30 * math.sin(j * 1.7), yy, 14, (255, 240, 200), 170 * vis)
                im.alpha_composite(_brillo(capa, 14, 1.2))
                d = ImageDraw.Draw(im)
            # retrato y nombre arriba
            ry = M + 160
            if ic:
                cara = _icono_suave(ic, 120)
                if cara is not None:
                    m = Image.new("L", (120, 120), 0)
                    ImageDraw.Draw(m).ellipse((0, 0, 119, 119), fill=255)
                    c = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
                    c.alpha_composite(cara, ((120 - cara.width) // 2, (120 - cara.height) // 2))
                    c.putalpha(Image.fromarray((np.minimum(np.array(c.split()[3]), np.array(m)) * vis).astype(np.uint8)))
                    im.alpha_composite(c, (int(cx - 60 - 170), int(ry - 60)))
                    d = ImageDraw.Draw(im)
                    d.ellipse((cx - 232, ry - 62, cx - 108, ry + 62), outline=col + (int(255 * vis),), width=3)
            _texto(d, (cx - 90, ry - 18), nom, fnom, col, "lm", 255 * vis)
            _texto(d, (cx - 90, ry + 26), sub, fsub, PERGAMINO, "lm", 230 * vis)
            # contador
            _texto(d, (cx, base + 52), _num_es(round(val * u / 1000) * 1000 if u < 1 else val) + " runas", fnum,
                   PERGAMINO if k == 0 else (255, 210, 190), "mm", 255 * vis * _eo((dt - mk[k]) / .3))
            if k == 1 and 0 < (dt - mk[1] - 1.5) < 1.0:     # rebasa: onda roja
                uo = (dt - mk[1] - 1.5)
                rr = 80 + 300 * uo
                d.ellipse((cx - rr, base - hh - rr * .4, cx + rr, base - hh + rr * .4), outline=RAYO_R + (int(200 * (1 - uo)),),
                          width=4)
        ur = _eo((dt - mk[2]) / .5)
        if ur > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dt2 = ImageDraw.Draw(t2)
            razon = der[2] / izq[2]
            _texto(dt2, (M + w / 2, M + h * .50), "×" + f"{razon:.2f}".replace(".", ","), frz, (240, 90, 70), "mm", 255 * ur,
                   sombra=False)
            for j, ln in enumerate(_partir(dt2, remate, fr, 560)):
                _texto(dt2, (M + w / 2, M + h * .50 + 90 + j * 56), ln, fr, (226, 86, 64), "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _pico(w, h, M, semilla=11):
    """Silueta del pico escarpado (dentada, con la cima humeante) y el sendero en zigzag que sube; devuelve (poligono, ruta)."""
    rng = np.random.default_rng(semilla)
    base = M + h * .92
    xs = np.linspace(M + 40, M + w - 40, 26)
    cima_x = M + w * .62
    ys = []
    for x in xs:
        u = 1 - abs(x - cima_x) / (w * .55)
        ys.append(base - max(0.0, u) ** 1.15 * h * .72 - rng.uniform(0, 26) * (u > 0))
    poli = [(xs[0], base)] + list(zip(xs, ys)) + [(xs[-1], base)]
    ruta = [(M + w * .10, base - 10), (M + w * .30, base - h * .16), (M + w * .20, base - h * .30), (M + w * .42, base - h * .42),
            (M + w * .34, base - h * .55), (M + w * .56, base - h * .66), (cima_x, base - h * .72)]
    return poli, ruta


def _punto_ruta(ruta, u):
    segs = [math.dist(ruta[i], ruta[i + 1]) for i in range(len(ruta) - 1)]
    L = sum(segs) * max(0.0, min(1.0, u))
    for i, s in enumerate(segs):
        if L <= s:
            k = L / s if s else 0
            return ruta[i][0] + (ruta[i + 1][0] - ruta[i][0]) * k, ruta[i][1] + (ruta[i + 1][1] - ruta[i][1]) * k
        L -= s
    return ruta[-1]


def _flor_calida(d, cx, cy, r, a, t, fase=0.0):
    """Flor cálida de dragón dibujada: cinco pétalos naranja-magma con el centro que late."""
    for k in range(5):
        ang = fase + k * 2 * math.pi / 5 + .08 * math.sin(t * 2 + k)
        px, py = cx + math.cos(ang) * r * .62, cy + math.sin(ang) * r * .62
        d.ellipse((px - r * .52, py - r * .38, px + r * .52, py + r * .38), fill=MAGMA + (int(a * .9),))
    late = .5 + .5 * math.sin(t * 5 + fase * 3)
    d.ellipse((cx - r * .32, cy - r * .32, cx + r * .32, cy + r * .32), fill=(255, 226, 150, int(a * (.7 + .3 * late))))


def flores_caidos(n=6, titulo="Pico escarpado", flor="Flor cálida de dragón", lema="Cada flor, un guerrero que no volvió",
                  tu="Tú", recoge="Y tú las arrancas para cocinar", w=1600, h=760, semilla=11):
    """La silueta del pico con la cima echando humo de magma. Marcas 0..n-1: un guerrero (silueta con lanza) sube por el
    sendero, cae y donde cae brota una Flor cálida que late. Marca n: `lema` en carmín. Marca n+1: «Tú» sube el sendero y cada
    flor que alcanza se arranca (vuela hacia la bolsa con un destello) y `recoge` aparece abajo."""
    ftit, fsub, fl, ftu = fuente("r", 36), fuente("i", 30), fuente("i", 52), fuente("b", 34)
    poli, ruta = _pico(w, h, 50, semilla)
    paradas = [(.15 + .75 * k / max(1, n - 1)) for k in range(n)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        cielo = Image.new("RGBA", im.size, (0, 0, 0, 0))                 # resplandor del magma tras la cima
        cx, cy = ruta[-1]
        ImageDraw.Draw(cielo).ellipse((cx - 300, cy - 200, cx + 300, cy + 160), fill=MAGMA2 + (int(90 * a0 / 255),))
        im.alpha_composite(cielo.filter(ImageFilter.GaussianBlur(60)))
        d = ImageDraw.Draw(im)
        d.polygon(poli, fill=(30, 22, 18, int(a0)), outline=ORO_OSC + (int(a0 * .7),))
        for k in range(14):                                               # humo de la cima
            u = ((dt * .25 + k / 14) % 1)
            d.ellipse((cx - 30 - 60 * u + 20 * math.sin(k), cy - 20 - 260 * u - 30, cx + 30 + 60 * u + 20 * math.sin(k),
                       cy - 20 - 260 * u + 30), fill=(60, 50, 46, int(a0 * .35 * (1 - u))))
        for i in range(len(ruta) - 1):                                    # sendero punteado
            for s in np.linspace(0, 1, 9, endpoint=False):
                x = ruta[i][0] + (ruta[i + 1][0] - ruta[i][0]) * s
                y = ruta[i][1] + (ruta[i + 1][1] - ruta[i][1]) * s
                d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=PERGAMINO + (int(a0 * .45),))
        _texto(d, (M + 70, M + 50), titulo.upper(), ftit, PERGAMINO, "lm", a0, track=5)
        _texto(d, (M + 70, M + 92), flor, fsub, MAGMA, "lm", a0 * .9)
        # tú (marca n+1): sube y arranca
        ut = max(0.0, min(1.0, (dt - mk[n + 1]) / max(1.0, dur - mk[n + 1] - .8))) if dt > mk[n + 1] else -1
        cosechadas = 0
        for k, p in enumerate(paradas):
            u = (dt - mk[k])
            if u <= 0:
                continue
            fx, fy = _punto_ruta(ruta, p)
            if u < 1.2:                                                   # el guerrero sube y cae
                sub = _eo(u / .7)
                gx, gy = _punto_ruta(ruta, max(0.0, p - .08 + .08 * sub))
                caida = max(0.0, (u - .7) / .5)
                ang = caida * 1.4
                al = a0 * (1 - .6 * caida)
                hx, hy = gx + 26 * math.sin(ang), gy - 52 * math.cos(ang)
                d.line((gx, gy, hx, hy), fill=GRIS + (int(al),), width=7)
                d.ellipse((hx - 9, hy - 9, hx + 9, hy + 9), fill=GRIS + (int(al),))
                d.line((hx - 20, hy + 6, hx + 30, hy - 40), fill=GRIS + (int(al),), width=3)
            if u > .9:
                br = _eo((u - .9) / .5)
                if ut >= 0 and ut >= p:                                     # arrancada
                    cosechadas += 1
                    v = _eo((ut - p) * 6)
                    if v < 1:
                        tx, ty = _punto_ruta(ruta, ut)
                        x, y = fx + (tx - fx) * v, fy + (ty - fy) * v - 60 * math.sin(v * math.pi)
                        _flor_calida(d, x, y, 18 * (1 - .5 * v), a0 * (1 - v), dt, k)
                    continue
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                _flor_calida(ImageDraw.Draw(capa), fx, fy - 6, 24 * br, a0, dt, k)
                im.alpha_composite(_brillo(capa, 10, 1.3))
                d = ImageDraw.Draw(im)
        if ut >= 0:
            tx, ty = _punto_ruta(ruta, ut)
            d.polygon([(tx - 10, ty - 64), (tx + 10, ty - 64), (tx, ty - 50)], fill=AMBAR + (int(a0),))
            _texto(d, (tx, ty - 86), tu, ftu, AMBAR, "mm", a0)
            d.ellipse((tx - 9, ty - 40, tx + 9, ty - 22), fill=AMBAR + (int(a0),))
            d.line((tx, ty - 22, tx, ty), fill=AMBAR + (int(a0),), width=6)
            _texto(d, (M + w - 70, M + 50), f"{cosechadas} / {n}", fuente("b", 44), MAGMA, "rm", a0)
            uu = _eo((dt - mk[n + 1] - .6) / .5)
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 34), recoge, fl, AMBAR, "mm", 255 * uu, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.4))
        else:
            ul = _eo((dt - mk[n]) / .5)
            if ul > 0:
                t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
                _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 34), lema, fl, (226, 86, 64), "mm", 255 * ul, sombra=False)
                im.alpha_composite(_brillo(t2, 10, 1.4))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def encargo(eslabones, remate="Y tú le dices que sí", sello="SÍ", titulo="El encargo", w=1700, h=640):
    """Cadena de un ENCARGO que pasa de mano en mano: nodos en fila (nombre, papel, retrato opcional, color) unidos por una
    senda; una brasa (el corazón que se pide) viaja de un nodo al siguiente en cada marca y el nodo que la recibe se enciende.
    El nodo «Tú» (el penúltimo) late en ámbar; el último es el blanco (rojo). Marca len(eslabones): el sello `sello` cae
    sobre «Tú» y sale `remate`. eslabones = [(nombre, papel, ruta_png|None, color)]."""
    n = len(eslabones)
    ftit, fnom, fpap, fse, fr = fuente("r", 36), fuente("b", 42), fuente("i", 28), fuente("b", 70), fuente("i", 50)
    caras = [(_icono_suave(e[2], 150) if e[2] else None) for e in eslabones]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 48), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, 340, ORO, a0)
        ys = M + h * .56
        xs = [M + w * (.12 + .76 * k / max(1, n - 1)) for k in range(n)]
        for k in range(n - 1):                                            # senda
            d.line((xs[k] + 90, ys, xs[k + 1] - 90, ys), fill=ORO_OSC + (int(a0 * .6),), width=3)
            d.polygon([(xs[k + 1] - 90, ys), (xs[k + 1] - 106, ys - 9), (xs[k + 1] - 106, ys + 9)], fill=ORO_OSC + (int(a0 * .6),))
        for k, (nom, pap, _, col) in enumerate(eslabones):
            enc = _eo((dt - (mk[k - 1] + .9 if k else mk[0] - .2)) / .4) if k else _eo((dt - mk[0]) / .4)
            vis = a0 / 255
            c = tuple(int(GRIS[i] + (col[i] - GRIS[i]) * enc) for i in range(3))
            if k == n - 2 and enc > 0:                                    # «Tú» late
                c = tuple(int(c[i] * (.85 + .15 * math.sin(dt * 5))) for i in range(3))
            r = 80
            d.ellipse((xs[k] - r, ys - r, xs[k] + r, ys + r), fill=(16, 14, 12, int(230 * vis)), outline=c + (int(255 * vis),),
                      width=4)
            if caras[k] is not None:
                m = Image.new("L", (2 * r - 10, 2 * r - 10), 0)
                ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 11, 2 * r - 11), fill=255)
                cc = Image.new("RGBA", m.size, (0, 0, 0, 0))
                cz = caras[k]
                cc.alpha_composite(cz, ((m.width - cz.width) // 2, max(0, (m.height - cz.height) // 2)))
                cc.putalpha(Image.fromarray((np.minimum(np.array(cc.split()[3]), np.array(m)) * vis * (.45 + .55 * enc))
                                            .astype(np.uint8)))
                im.alpha_composite(cc, (int(xs[k] - r + 5), int(ys - r + 5)))
                d = ImageDraw.Draw(im)
            else:
                _texto(d, (xs[k], ys), nom[:1], fuente("b", 90), c, "mm", 255 * vis)
            _texto(d, (xs[k], ys + r + 38), nom, fnom, c, "mm", 255 * vis)
            for j, ln in enumerate(_partir(d, pap, fpap, 300)):
                _texto(d, (xs[k], ys + r + 80 + j * 32), ln, fpap, PERGAMINO, "mm", 220 * vis)
        for k in range(n - 1):                                            # la brasa viaja
            u = (dt - mk[k]) / .9
            if 0 < u < 1:
                bx = xs[k] + 90 + (xs[k + 1] - 90 - xs[k] - 90) * _eo(u)
                by = ys - 30 * math.sin(u * math.pi)
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(capa)
                dc.ellipse((bx - 16, by - 16, bx + 16, by + 16), fill=MAGMA + (255,))
                for s in range(6):
                    ux = bx - 14 * s - 6
                    dc.ellipse((ux - 6 + s, by - 6 + s, ux + 6 - s, by + 6 - s), fill=MAGMA2 + (int(200 - 30 * s),))
                im.alpha_composite(_brillo(capa, 12, 1.6))
                d = ImageDraw.Draw(im)
        us = (dt - mk[n - 1])
        if us > 0:
            k = n - 2
            esc = 2.2 - 1.2 * _eo(us / .35)
            al = 255 * _eo(us / .2)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            f = fuente("b", int(70 * esc))
            sy = ys - 150
            dc.ellipse((xs[k] - 56 * esc, sy - 56 * esc, xs[k] + 56 * esc, sy + 56 * esc), outline=ROJO + (int(al),), width=6)
            _texto(dc, (xs[k], sy), sello, fuente("b", int(56 * esc)), (226, 86, 64), "mm", al, sombra=False)
            im.alpha_composite(_brillo(capa, 10, 1.4))
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 34), remate, fr, AMBAR, "mm", 255 * _eo((us - .4) / .5), sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.4))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _corazon_bayle(cx, cy, s, t, latido, a, fuego=0.0):
    """El corazón biauricular de Bayle por código: dos aurículas, piedras como cuernos y el licor rojo que brilla dentro.
    `fuego` (0-1) = la llama de su interior que sube. Devuelve una capa RGBA del tamaño (cx*2, cy*2)."""
    W, H = int(cx * 2), int(cy * 2)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    k = s * (1 + .06 * latido)
    for lado in (-1, 1):                                                  # dos aurículas
        d.ellipse((cx + lado * .32 * k - .42 * k, cy - .55 * k, cx + lado * .32 * k + .42 * k, cy + .25 * k),
                  fill=(120, 20, 18, int(a)))
    d.polygon([(cx - .74 * k, cy - .1 * k), (cx + .74 * k, cy - .1 * k), (cx, cy + .95 * k)], fill=(120, 20, 18, int(a)))
    nucleo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(nucleo).ellipse((cx - .45 * k, cy - .3 * k, cx + .45 * k, cy + .5 * k),
                                   fill=(255, 60 + int(60 * latido), 40, int(a * (.55 + .45 * latido))))
    capa.alpha_composite(nucleo.filter(ImageFilter.GaussianBlur(k * .12)))
    d = ImageDraw.Draw(capa)
    for j, (px, py, ang) in enumerate(((-.5, -.5, -2.2), (-.15, -.62, -1.7), (.2, -.6, -1.4), (.55, -.42, -.9), (-.62, .05, -2.8),
                                       (.66, .08, -.3))):                # piedras como cuernos
        bx, by = cx + px * k, cy + py * k
        lx, ly = bx + math.cos(ang) * .3 * k, by + math.sin(ang) * .3 * k
        d.polygon([(bx - .06 * k, by), (bx + .06 * k, by), (lx, ly)], fill=(70, 60, 52, int(a)), outline=(30, 24, 20, int(a)))
    if fuego > 0:
        for j in range(18):
            u = (t * .9 + j / 18) % 1
            fx = cx + (j % 6 - 2.5) * .16 * k + .05 * k * math.sin(t * 6 + j)
            fy = cy + .3 * k - u * k * (.6 + 1.4 * fuego)
            r = .12 * k * (1 - u) * fuego
            d.ellipse((fx - r, fy - r * 1.4, fx + r, fy + r * 1.4), fill=(255, 150 + int(80 * u), 40, int(a * (1 - u) * .9)))
    return capa


def algun_dia(cita=("Algún día, el fuego de su interior", "consumirá el cuerpo y el alma", "del que lo devorase."),
              repite="Algún día.", remate="Sigue esperando", titulo="Corazón de Bayle", aro="Sigue resistiéndose a la subyugación",
              icono=None, w=1500, h=760):
    """El corazón de Bayle late en el centro dentro de un anillo de 12 segmentos (una cuenta atrás de brasas). Marcas
    0..len(cita)-1: cada línea de la cita (del objeto) se escribe a la derecha; con cada una se apagan segmentos del anillo y
    el fuego interior sube. Marca len(cita): `repite` en carmín grande; el anillo llega a UN segmento y se queda temblando
    (nunca llega a cero). Marca len+1: `remate`. Sin marcas: reparte en la duración."""
    ftit, fsub, fc, frep, fr = fuente("r", 36), fuente("i", 28), fuente("i", 44), fuente("b", 88), fuente("i", 48)
    n = len(cita)
    SEG = 12
    ico = _icono_suave(icono, 300) if icono else None

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2) if marcas else [.4 + k * (dur - 2) / (n + 2) for k in range(n + 2)] + [99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + 70, M + 50), titulo.upper(), ftit, PERGAMINO, "lm", a0, track=5)
        _texto(d, (M + 70, M + 90), aro, fsub, ORO, "lm", a0 * .9)
        cx, cy, R = M + w * .28, M + h * .55, 230
        hechas = sum(1 for k in range(n) if dt > mk[k])
        fin = dt > mk[n]
        vivos = 1 if fin else max(1, SEG - round((SEG - 1) * hechas / max(1, n)))
        latido = max(0.0, math.sin(dt * 2 * math.pi * 1.1)) ** 6
        for s in range(SEG):                                              # anillo de brasas
            a1 = -90 + s * 360 / SEG + 3
            a2 = a1 + 360 / SEG - 6
            vivo = s < vivos
            col = MAGMA if vivo else (52, 40, 34)
            al = a0 * (1 if vivo else .7)
            if vivo and fin and s == 0:                                   # el último tiembla
                al = a0 * (.6 + .4 * abs(math.sin(dt * 9)))
            d.arc((cx - R, cy - R, cx + R, cy + R), a1, a2, fill=col + (int(al),), width=18)
        fuego = min(1.0, hechas / max(1, n) + (.3 if fin else 0))
        if ico is None:
            im.alpha_composite(_pegado(im.size, _corazon_bayle(cx, cy, 150, dt, latido, a0, fuego)))
        else:                                                             # el ícono REAL del objeto, latiendo
            halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
            rr = 150 + 30 * latido + 40 * fuego
            ImageDraw.Draw(halo).ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=MAGMA2 + (int(a0 * (.35 + .35 * latido)),))
            im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(40)))
            k = 1 + .07 * latido
            ic = ico.resize((int(ico.width * k), int(ico.height * k)), Image.LANCZOS)
            im.alpha_composite(_con_alfa(ic, int(a0)), (int(cx - ic.width / 2), int(cy - ic.height / 2)))
            if fuego > 0:                                                 # el fuego de su interior sube
                fl = Image.new("RGBA", im.size, (0, 0, 0, 0))
                df = ImageDraw.Draw(fl)
                for j in range(26):
                    u = (dt * .8 + j / 26) % 1
                    fx = cx + 110 * math.sin(j * 2.3) * (1 - u) + 14 * math.sin(dt * 5 + j)
                    fy = cy + 60 - u * (180 + 160 * fuego)
                    r = 16 * (1 - u) * fuego
                    df.ellipse((fx - r, fy - r * 1.6, fx + r, fy + r * 1.6), fill=(255, 150 + int(90 * u), 50, int(a0 * (1 - u) * .45)))
                im.alpha_composite(_brillo(fl.filter(ImageFilter.GaussianBlur(7)), 14, 1.0))
        d = ImageDraw.Draw(im)
        x0 = M + w * .55
        for k, ln in enumerate(cita):
            u = _eo((dt - mk[k]) / .5)
            if u <= 0:
                continue
            vis = int(len(ln) * min(1.0, (dt - mk[k]) / 1.0))
            _texto(d, (x0, M + 220 + k * 70), ln[:vis], fc, PERGAMINO, "lm", 255 * u)
        ur = _eo((dt - mk[n]) / .4)
        if ur > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            tb = 4 * math.sin(dt * 40) * max(0, 1 - (dt - mk[n]) / .5)
            _texto(ImageDraw.Draw(t2), (x0 + tb, M + 220 + n * 70 + 70), repite, frep, (230, 70, 56), "lm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 14, 1.6))
        um = _eo((dt - mk[n + 1]) / .5)
        if um > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (x0, M + h - 50), remate, fr, AMBAR, "lm", 255 * um, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.4))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _pegado(tam, capa):
    """Ajusta una capa RGBA al tamaño `tam` (recorta o rellena con transparente) y le da brillo."""
    out = Image.new("RGBA", tam, (0, 0, 0, 0))
    out.alpha_composite(capa.crop((0, 0, min(tam[0], capa.width), min(tam[1], capa.height))))
    return _brillo(out, 18, 1.1)


# ================================================================ er_zampaheces_atrocidades (18-dic-2026): 3 MG NUEVOS (R48)
CARNE = (122, 30, 34)          # rojo seco del fantasma del Zampaheces en la Mesa Redonda


def _silla(d, cx, suelo, esc, color, a, ancho=3):
    """Silla de madera vista de 3/4 (respaldo alto, asiento, cuatro patas); devuelve (x, y) del asiento."""
    s = esc
    ya = suelo - 120 * s
    c = tuple(color) + (int(a),)
    d.line([(cx - 60 * s, ya), (cx + 46 * s, ya)], fill=c, width=int(ancho * 2))              # asiento
    d.line([(cx - 60 * s, ya + 8 * s), (cx - 74 * s, ya - 10 * s)], fill=c, width=ancho)
    for x0, x1 in ((cx - 56 * s, cx - 60 * s), (cx + 42 * s, cx + 46 * s), (cx - 30 * s, cx - 28 * s), (cx + 22 * s, cx + 26 * s)):
        d.line([(x0, ya), (x1, suelo)], fill=c, width=ancho)                                   # patas
    d.line([(cx - 58 * s, ya), (cx - 66 * s, ya - 150 * s)], fill=c, width=int(ancho * 1.6))  # respaldo
    d.line([(cx - 20 * s, ya), (cx - 26 * s, ya - 150 * s)], fill=c, width=int(ancho * 1.6))
    for k in range(3):
        yy = ya - (44 + 40 * k) * s
        d.line([(cx - 63 * s + k * 1.2 * s, yy), (cx - 23 * s + k * 1.2 * s, yy)], fill=c, width=ancho)
    return cx - 10 * s, ya


def _sentado(d, sx, sy, esc, color, a, caida=0.0):
    """Silueta sentada y vencida (cabeza caída `caida` 0-1) sobre el asiento (sx, sy)."""
    s = esc
    c = tuple(color) + (int(a),)
    cab = (sx - 30 * s + 18 * s * caida, sy - 128 * s + 34 * s * caida)
    d.polygon([(sx - 52 * s, sy - 8 * s), (sx - 46 * s, sy - 104 * s), (sx - 14 * s, sy - 112 * s), (sx + 4 * s, sy - 60 * s),
               (sx + 10 * s, sy - 6 * s)], fill=c)                                              # torso
    d.ellipse((cab[0] - 20 * s, cab[1] - 22 * s, cab[0] + 20 * s, cab[1] + 22 * s), fill=c)   # cabeza
    d.polygon([(sx - 10 * s, sy - 14 * s), (sx + 62 * s, sy - 12 * s), (sx + 64 * s, sy + 4 * s), (sx - 8 * s, sy + 6 * s)], fill=c)
    d.polygon([(sx + 50 * s, sy - 10 * s), (sx + 66 * s, sy - 8 * s), (sx + 70 * s, sy + 112 * s), (sx + 54 * s, sy + 112 * s)], fill=c)
    d.polygon([(sx - 40 * s, sy - 96 * s), (sx - 22 * s, sy - 92 * s), (sx - 4 * s, sy - 30 * s + 40 * s * caida),
               (sx - 18 * s, sy - 26 * s + 40 * s * caida)], fill=c)                           # brazo colgando


def _cuerdas(d, sx, sy, esc, u, a, color=(170, 150, 112)):
    """Vueltas de cuerda que se van cerrando alrededor del torso y las piernas (u 0-1)."""
    s = esc
    for k in range(4):
        uk = _eo(u * 4 - k)
        if uk <= 0:
            continue
        yy = sy - (86 - 22 * k) * s if k < 3 else sy + 60 * s
        x0, x1 = (sx - 62 * s, sx + 16 * s) if k < 3 else (sx + 40 * s, sx + 80 * s)
        d.arc((x0, yy - 10 * s, x0 + (x1 - x0) * uk, yy + 10 * s), 0, 360, fill=tuple(color) + (int(a * uk),), width=max(2, int(4 * s)))


def _semillero(d, cx, cy, r, a, t, fase=0.0):
    """Maldición del semillero dibujada: un nudo carmesí de bultos que late con un halo de brasas."""
    late = .5 + .5 * math.sin(t * 4 + fase)
    for k in range(9):
        ang = fase + k * 2 * math.pi / 9
        rr = r * (.45 + .16 * math.sin(k * 2.3 + t * 1.5))
        px, py = cx + math.cos(ang) * rr, cy + math.sin(ang) * rr
        q = r * (.30 + .06 * math.sin(k))
        d.ellipse((px - q, py - q, px + q, py + q), fill=(150 + int(40 * late), 26, 30, int(a * .92)))
    d.ellipse((cx - r * .34, cy - r * .34, cx + r * .34, cy + r * .34), fill=(236, 80, 64, int(a * (.6 + .4 * late))))
    for k in range(6):
        ang = k * 1.05 + t * .7
        px, py = cx + math.cos(ang) * r * .62, cy + math.sin(ang) * r * .62
        d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=(255, 196, 140, int(a * .8)))


def tregua_rota(icono=None, objeto=None, titulo="La paz de la Mesa Redonda", cadena="Tregua", sub_cadena="Lo único que te salva",
                tu="Tú", sub_tu="con algo en la bolsa", remate="Un respiro breve", w=1500, h=720):
    """p5 de er_zampaheces: el fantasma rojo sentado en su cuarto dentro de un ANILLO DE ESLABONES dorados (la paz de la Mesa
    Redonda) que gira despacio. Marca 0: el anillo se enciende y su rótulo «Tregua · lo único que te salva». Marca 1: entra
    «Tú» por la derecha con la Maldición del semillero latiendo en la bolsa. Marca 2: el fantasma la huele (se yergue, ojos
    encendidos) y los eslabones del lado de «Tú» se agrietan en rojo uno a uno. Marca 3: el anillo estalla (los eslabones
    salen volando) y cae el `remate` en carmín. `icono` = retrato del Zampaheces (círculo), `objeto` = ícono de la maldición."""
    ftit, fcad, fsub, ftu, fr = fuente("r", 38), fuente("b", 60), fuente("i", 42), fuente("b", 50), fuente("i", 58)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5
        if not marcas:
            mk = [.4, 1.6, 2.8, 4.2, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 48), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, 380, ORO, a0)
        cx, cy, R = M + w * .42, M + h * .50, 280
        u0, u1, u2, u3 = (_eo((dt - mk[k]) / .7) for k in range(4))
        # fantasma sentado en el centro del anillo (silla + silueta carmín; se yergue al oler la maldición)
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(capa)
        sx, sy = _silla(dc, cx + 14, cy + 190, 1.3, (90, 70, 50), a0 * .9)
        _sentado(dc, sx, sy, 1.3, CARNE, a0, caida=1 - u2)
        if u2 > 0:
            for ox in (-36, -20):
                ex, ey = sx + ox * 1.3 + 24, sy - 128 * 1.3 + 8
                dc.ellipse((ex - 4, ey - 3, ex + 4, ey + 3), fill=(255, 120, 90, int(255 * u2)))
        im.alpha_composite(_brillo(capa, 16, 1.2 + .6 * u2))
        d = ImageDraw.Draw(im)
        if icono:
            ic = _icono_suave(icono, 120)
            if ic is not None:
                m = Image.new("L", (120, 120), 0)
                ImageDraw.Draw(m).ellipse((0, 0, 119, 119), fill=255)
                c = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
                c.alpha_composite(ic, ((120 - ic.width) // 2, (120 - ic.height) // 2))
                c.putalpha(Image.fromarray((np.minimum(np.array(c.split()[3]), np.array(m)) * (a0 / 255)).astype(np.uint8)))
                im.alpha_composite(c, (int(M + 60), int(M + h - 190)))
                d = ImageDraw.Draw(im)
                d.ellipse((M + 58, M + h - 192, M + 182, M + h - 68), outline=CARNE + (int(a0),), width=3)
                _texto(d, (M + 200, M + h - 150), "Zampaheces", fuente("b", 40), (226, 96, 84), "lm", a0)
                _texto(d, (M + 200, M + h - 104), "no puede tocarte", fsub, PERGAMINO, "lm", a0 * (1 - u3))
        # anillo de eslabones
        n = 22
        rot = dt * .12
        for k in range(n):
            ang = rot + k * 2 * math.pi / n
            lx, ly = cx + math.cos(ang) * R, cy + math.sin(ang) * R * .9
            lado_tu = math.cos(ang) > .2
            orden = (math.sin(ang) + 1) / 2                  # se agrietan de arriba abajo por el lado de «Tú»
            roto = lado_tu and u2 > orden * .9
            col = RAYO_R if roto else ORO
            if u3 > 0:                                       # estalla: cada eslabón sale despedido hacia fuera
                lx += math.cos(ang) * 320 * u3 + math.sin(k * 7.1) * 40 * u3
                ly += math.sin(ang) * 260 * u3 + 180 * u3 * u3
            al = a0 * max(.25, u0) * (1 - u3)
            if al <= 2:
                continue
            ex, ey = 26, 14
            tg = ang + math.pi / 2
            pts = [(lx + math.cos(tg) * ex * s1 - math.sin(tg) * ey * s2, ly + math.sin(tg) * ex * s1 + math.cos(tg) * ey * s2)
                   for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            d.line(pts + [pts[0]], fill=col + (int(al),), width=5 if not roto else 4, joint="curve")
            if roto and u3 <= 0:
                d.line([(lx - 8, ly - 10), (lx + 4, ly + 2), (lx - 2, ly + 12)], fill=(255, 210, 190, int(al)), width=2)
        if u0 > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            d2 = ImageDraw.Draw(t2)
            _texto(d2, (cx, cy + R * .9 + 44), cadena.upper(), fcad, ORO, "mm", 255 * u0 * (1 - u3), track=8, sombra=False)
            _texto(d2, (cx, cy + R * .9 + 92), sub_cadena, fsub, PERGAMINO, "mm", 255 * u0 * (1 - u3), sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.3))
            d = ImageDraw.Draw(im)
        # «Tú» entra por la derecha con la maldición latiendo
        if u1 > 0:
            tx = M + w * (1.02 - .22 * u1)
            ty = cy + 10
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            dc.ellipse((tx - 34, ty - 150, tx + 34, ty - 82), fill=PERGAMINO + (int(230 * u1),))
            dc.polygon([(tx - 50, ty - 70), (tx + 50, ty - 70), (tx + 64, ty + 120), (tx - 64, ty + 120)],
                       fill=PERGAMINO + (int(200 * u1),))
            if objeto:
                ob = _icono_suave(objeto, 96)
                if ob is not None:
                    pul = 1 + .08 * math.sin(dt * 6)
                    ob = ob.resize((int(ob.width * pul), int(ob.height * pul)), Image.LANCZOS)
                    capa.alpha_composite(ob, (int(tx - 120 - ob.width / 2), int(ty + 10 - ob.height / 2)))
            else:
                _semillero(dc, tx - 120, ty + 10, 40, 255 * u1, dt)
            im.alpha_composite(_brillo(capa, 12, 1.1))
            d = ImageDraw.Draw(im)
            _texto(d, (tx, ty + 160), tu, ftu, PERGAMINO, "mm", 255 * u1)
            _texto(d, (tx, ty + 206), sub_tu, fsub, PERGAMINO, "mm", 230 * u1)
            if u2 > 0:                                       # el olor: ondas rojas del objeto al fantasma
                for j in range(3):
                    f = ((dt * .8 + j / 3) % 1)
                    px = tx - 120 + (cx - (tx - 120)) * f
                    d.arc((px - 30, ty - 40 - 30 * f, px + 30, ty + 40 - 30 * f), 120, 240,
                          fill=RAYO_R + (int(200 * u2 * (1 - f)),), width=3)
        if u3 > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w * .74, M + h * .22), remate, fr, (230, 80, 64), "mm", 255 * u3, sombra=False)
            im.alpha_composite(_brillo(t2, 14, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def firma_sillas(sitios, remate="No es un decorado: es una firma", titulo="Dónde dejas cada maldición", w=1700, h=700):
    """p4 de er_zampaheces: una fila de SILLAS que aparecen una por marca, cada una con un cadáver sentado (las cuerdas se
    cierran si `atado`) y la Maldición del semillero latiendo en el pecho; debajo, el lugar REAL y su detalle.
    sitios = [(lugar, detalle, atado)]. Marca n (tras la última silla): una pluma traza una FIRMA cursiva que une las sillas
    por los respaldos y cae el `remate`."""
    ftit, fl, fd, fr = fuente("r", 38), fuente("b", 38), fuente("i", 36), fuente("i", 56)
    n = len(sitios)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        if not marcas:
            mk = [.4 + 1.0 * k for k in range(n)] + [.4 + 1.0 * n, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 48), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, 420, ORO, a0)
        suelo = M + h * .69   # 18-dic: deja sitio entre el detalle (2 líneas) y el remate
        xs = [M + w * (k + .5) / n + 40 for k in range(n)]
        respaldos = []
        for k, (lugar, detalle, atado) in enumerate(sitios):
            u = _eo((dt - mk[k]) / .6)
            respaldos.append((xs[k] - 90, suelo - 120 * 1.25 - 150 * 1.25))
            if u <= 0:
                continue
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            sx, sy = _silla(dc, xs[k], suelo, 1.25, (150, 120, 80), 255 * u)
            _sentado(dc, sx, sy, 1.25, (70, 62, 54), 255 * u, caida=1.0)
            if atado:
                _cuerdas(dc, sx, sy, 1.25, _eo((dt - mk[k] - .3) / .9), 255 * u)
            ub = _eo((dt - mk[k] - .6) / .5)
            if ub > 0:
                _semillero(dc, sx - 30, sy - 82, 34 * ub, 255 * ub, dt, fase=k)
            im.alpha_composite(_brillo(capa, 10, 1.0))
            d = ImageDraw.Draw(im)
            # 18-dic: 5 sillas en 1700 px = 340 px cada una → el lugar largo va en DOS líneas (antes se pegaban los nombres)
            pal = lugar.split()
            if d.textlength(lugar, font=fl) > 300 and len(pal) > 1:
                cut = min(range(1, len(pal)), key=lambda c: abs(len(" ".join(pal[:c])) - len(" ".join(pal[c:]))))
                lineas = [" ".join(pal[:cut]), " ".join(pal[cut:])]
            else:
                lineas = [lugar]
            for q, ln in enumerate(lineas):
                _texto(d, (xs[k], suelo + 46 + 42 * q), ln, fl, PERGAMINO, "mm", 255 * u)
            _texto(d, (xs[k], suelo + 46 + 42 * len(lineas) + 6), detalle, fd, (240, 160, 140) if atado else PERGAMINO, "mm", 245 * u)
        # la firma: curva cursiva que une los respaldos y cierra con un rasgo
        uf = max(0.0, min(1.0, (dt - mk[n]) / 1.6))
        if uf > 0:
            pts = []
            for k in range(n):
                x, y = respaldos[k]
                pts += [(x - 40, y + 30), (x, y - 20), (x + 60, y + 50)]
            pts += [(pts[-1][0] + 120, pts[-1][1] - 60)]
            fino = []
            for i in range(len(pts) - 1):
                (x0, y0), (x1, y1) = pts[i], pts[i + 1]
                for j in range(12):
                    t_ = j / 12
                    fino.append((x0 + (x1 - x0) * t_, y0 + (y1 - y0) * t_ + 10 * math.sin((i * 12 + j) * .5)))
            k_hasta = max(2, int(len(fino) * uf))
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(capa).line(fino[:k_hasta], fill=RAYO_R + (240,), width=6, joint="curve")
            im.alpha_composite(_brillo(capa, 12, 1.4))
            d = ImageDraw.Draw(im)
        ur = _eo((dt - mk[n] - 1.4) / .5)
        if ur > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w / 2, M + h - 26), remate, fr, (230, 80, 64), "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.4))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def ritual_cinco(n=5, quien=("Él", "no puede hacerlo solo"), tu=("Tú", "lo haces por él"), titulo="Profana mi carne",
                 remate="«Tú eres, de hecho, yo»", w=1600, h=760):
    """p1 de er_zampaheces: el cuerpo del Zampaheces sentado y atado en el centro, con `n` huecos en corona a su alrededor.
    Marcas 0..n-1: entra una Maldición del semillero en cada hueco, un contador «k / n» y unas venas rojas trepan por la
    silueta. Marca n: los huecos se unen en un ANILLO maldito y la silueta se desdobla: queda «Él» a la izquierda y «Tú» a la
    derecha con un «=» entre ambos. Marca n+1: el `remate`."""
    ftit, fnum, fn_, fs, fr = fuente("r", 38), fuente("b", 70), fuente("b", 48), fuente("i", 40), fuente("i", 58)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        if not marcas:
            mk = [.5 + .8 * k for k in range(n)] + [.5 + .8 * n, 1.8 + .8 * n, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 48), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, 380, ORO, a0)
        ud = _eo((dt - mk[n]) / 1.0)                       # desdoble
        cx, cy = M + w / 2, M + h * .56
        llenos = sum(1 for k in range(n) if dt >= mk[k])
        for lado, (nom, sub) in ((-1, quien), (1, tu)):
            if lado == 1 and ud <= 0:
                continue
            x = cx + lado * 330 * ud
            col = CARNE if lado == -1 else _mezcla(PERGAMINO, CARNE, .55 * ud)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            sx, sy = _silla(dc, x + 14, cy + 150, 1.25, (120, 94, 62), a0)
            _sentado(dc, sx, sy, 1.25, col, a0 * (ud if lado == 1 else 1), caida=.6)
            if lado == -1:
                _cuerdas(dc, sx, sy, 1.25, 1.0, a0)
            # venas: una por maldición, del pecho hacia fuera
            for k in range(llenos):
                rnd = np.random.default_rng(k * 7 + (lado + 2))
                px, py = sx - 30, sy - 76
                for _ in range(6):
                    qx, qy = px + rnd.uniform(-22, 22), py + rnd.uniform(-26, 14)
                    dc.line([(px, py), (qx, qy)], fill=(214, 44, 44, int(a0 * (ud if lado == 1 else 1))), width=3)
                    px, py = qx, qy
            im.alpha_composite(_brillo(capa, 12, 1.2))
            d = ImageDraw.Draw(im)
            if ud > 0:
                _texto(d, (x, cy + 196), nom, fn_, PERGAMINO if lado == 1 else (226, 96, 84), "mm", 255 * ud)
                _texto(d, (x, cy + 238), sub, fs, PERGAMINO, "mm", 230 * ud)
        if ud > .3:
            _texto(d, (cx, cy - 10), "=", fuente("b", 120), (230, 80, 64), "mm", 255 * _eo((ud - .3) / .7))
        # corona de huecos (se desvanece al desdoblarse, el anillo queda arriba)
        Rr, cyr = 300 * (1 - .35 * ud), cy - 110 - 60 * ud
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(capa)
        huecos = []
        for k in range(n):
            ang = -math.pi / 2 + (k - (n - 1) / 2) * (math.pi * .9 / max(1, n - 1)) * (1 + ud) / 1
            hx, hy = cx + math.cos(ang) * Rr, cyr + math.sin(ang) * Rr * .55
            huecos.append((hx, hy))
            dc.ellipse((hx - 34, hy - 34, hx + 34, hy + 34), outline=ORO_OSC + (int(a0),), width=3)
            u = _eo((dt - mk[k]) / .5)
            if u > 0:
                _semillero(dc, hx, hy - 40 * (1 - u), 30, 255 * u, dt, fase=k)
        if ud > 0:
            dc.line(huecos + [huecos[0]] if n > 2 else huecos, fill=RAYO_R + (int(220 * ud),), width=5, joint="curve")
        im.alpha_composite(_brillo(capa, 12, 1.3))
        d = ImageDraw.Draw(im)
        if llenos and ud < 1:
            _texto(d, (M + 120, M + 150), f"{llenos} / {n}", fnum, (236, 80, 64), "lm", 255 * (1 - ud))
        ur = _eo((dt - mk[n + 1]) / .5)
        if ur > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (cx, M + h - 40), remate, fr, (230, 80, 64), "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 14, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ================================================================ er_rennala_atrocidades (19-dic-2026): 4 MG NUEVOS (R48)
CIAN_LUNA = (120, 196, 255)     # azul de la Luna Llena de Rennala
PLATA = (206, 214, 226)


def _cielo(im, M, w, h, arriba=(10, 16, 40), abajo=(24, 34, 70), a=255):
    """Degradado nocturno dentro del panel (bordes redondeados como _panel)."""
    g = np.zeros((h, w, 4), np.uint8)
    t = np.linspace(0, 1, h)[:, None]
    for c in range(3):
        g[..., c] = (arriba[c] * (1 - t) + abajo[c] * t).astype(np.uint8)
    g[..., 3] = int(a)
    capa = Image.fromarray(g)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=255)
    capa.putalpha(Image.fromarray(np.minimum(np.array(capa.split()[3]), np.array(m))))
    im.alpha_composite(capa, (M, M))


def _academia_silueta(d, x0, base, ancho, color, a, luz=0.0, luz_col=CIAN_LUNA):
    """Silueta de la Academia: cuerpo ancho, torres con agujas y un domo; ventanas que se encienden con `luz` 0-1."""
    c = tuple(color) + (int(a),)
    s = ancho / 900.0
    torres = [(.06, 210, 34), (.20, 300, 40), (.36, 250, 30), (.52, 380, 52), (.68, 270, 34), (.82, 330, 42), (.94, 200, 30)]
    d.rectangle((x0, base - 120 * s, x0 + ancho, base), fill=c)
    for fx, alto, an in torres:
        cx = x0 + fx * ancho
        d.rectangle((cx - an * s / 2, base - alto * s, cx + an * s / 2, base), fill=c)
        d.polygon([(cx - an * s / 2 - 4, base - alto * s), (cx + an * s / 2 + 4, base - alto * s), (cx, base - (alto + 70) * s)], fill=c)
    dx = x0 + .52 * ancho
    d.pieslice((dx - 90 * s, base - 470 * s, dx + 90 * s, base - 290 * s), 180, 360, fill=c)
    if luz > 0:
        for k, (fx, alto, an) in enumerate(torres):
            cx = x0 + fx * ancho
            for j in range(3):
                y = base - (alto - 40 - j * 52) * s
                if y > base - 20:
                    continue
                u = _eo(luz * 3 - (k + j) * .25)
                if u > 0:
                    d.rectangle((cx - 5 * s, y - 12 * s, cx + 5 * s, y + 12 * s), fill=tuple(luz_col) + (int(a * u),))


def _caballero(d, cx, base, esc, color, a, caida=0.0):
    """Caballero cariano de pie (yelmo con cresta, capa, espada). `caida` 0-1 = se desploma hacia un lado."""
    s = esc
    c = tuple(color) + (int(a),)
    if caida > 0:
        base = base + 6 * s * caida
    ang = caida * 1.25
    def r(x, y):
        return (cx + x * s * math.cos(ang) - y * s * math.sin(ang), base + x * s * math.sin(ang) + y * s * math.cos(ang))
    d.polygon([r(-26, 0), r(26, 0), r(20, -90), r(-20, -90)], fill=c)                   # capa y piernas
    d.polygon([r(-22, -88), r(22, -88), r(16, -126), r(-16, -126)], fill=c)            # torso
    d.ellipse([r(-13, -150)[0] - 0, r(-13, -150)[1], r(13, -126)[0], r(13, -126)[1]], fill=c) if caida < .05 else \
        d.polygon([r(-13, -126), r(13, -126), r(13, -150), r(-13, -150)], fill=c)     # yelmo
    d.polygon([r(-3, -150), r(3, -150), r(10, -172), r(-2, -168)], fill=c)             # cresta
    d.line([r(24, -110), r(44, -10)], fill=c, width=max(2, int(5 * s)))                # espada


def luna_hechizo(titulo="Cómo llegó al poder", academia="La Academia", sub_academia="hechizada",
                 caballeros=("Caballeros hechizados", "héroes mientras ella brillaba"), remate="No la eligieron: la luna la hechizó",
                 w=1500, h=720):
    """p5 de er_rennala: una LUNA LLENA sube sobre la silueta de la Academia de Raya Lucaria. Marca 0: la luna asoma y sube.
    Marca 1: hilos azules bajan de la luna a cada torre y las ventanas se encienden («La Academia · hechizada»). Marca 2:
    una fila de caballeros carianos se enciende en azul. Marca 3: la luna se vela y los caballeros se desploman, grises.
    Marca 4: el `remate` en azul pálido. Con caballeros=None no hay fila de caballeros y el remate va en la marca 2."""
    ftit, fl, fs, fr = fuente("r", 38), fuente("b", 50), fuente("i", 38), fuente("i", 52)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        if not marcas:
            mk = [.3, 1.6, 2.8, 4.0, 5.0, 99]
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        _cielo(im, M, w, h, a=a0 * .92)
        d = ImageDraw.Draw(im)
        u0, u1, u2, u3, u4 = (_eo((dt - mk[k]) / .9) for k in range(5))
        if caballeros is None:
            u4, u2, u3 = u2, 0.0, 0.0
        # estrellas
        for k in range(70):
            sx, sy = M + (k * 97.3) % w, M + 20 + (k * 53.1) % (h * .55)
            tw = .5 + .5 * math.sin(dt * 2 + k)
            d.point((sx, sy), fill=(230, 236, 255, int(a0 * .6 * tw)))
        # la luna sube
        lx, ly = M + w * .70, M + h * (.95 - .58 * u0)
        R = 120
        velo = .55 * u3
        halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(halo)
        dh.ellipse((lx - R * 1.7, ly - R * 1.7, lx + R * 1.7, ly + R * 1.7), fill=CIAN_LUNA + (int(90 * u0 * (1 - velo)),))
        im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(40)))
        d = ImageDraw.Draw(im)
        if u0 > 0:
            d.ellipse((lx - R, ly - R, lx + R, ly + R), fill=(214, 230, 255, int(a0 * u0 * (1 - velo))))
            for (ox, oy, rr) in ((-40, -20, 26), (30, 30, 34), (-10, 50, 16), (46, -46, 18)):
                d.ellipse((lx + ox - rr, ly + oy - rr, lx + ox + rr, ly + oy + rr), fill=(170, 196, 236, int(a0 * u0 * (1 - velo) * .8)))
        # la Academia (silueta) con ventanas que se encienden
        base = M + h * .80
        ax0, aan = M + w * .05, w * .55
        # hilos de la luna a las torres
        if u1 > 0:
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            for k, fx in enumerate((.06, .20, .36, .52, .68, .82, .94)):
                tx, ty = ax0 + fx * aan, base - (200 + 40 * (k % 3)) * aan / 900
                uk = _eo(u1 * 2 - k * .14)
                if uk <= 0:
                    continue
                px, py = lx + (tx - lx) * uk, ly + (ty - ly) * uk
                dc.line([(lx, ly), (px, py)], fill=CIAN_LUNA + (int(150 * (1 - u3 * .7)),), width=2)
            im.alpha_composite(_brillo(capa, 6, 1.4))
            d = ImageDraw.Draw(im)
        _academia_silueta(d, ax0, base, aan, (16, 20, 34), a0, luz=u1 * (1 - .6 * u3))
        if u1 > 0:
            _texto(d, (ax0 + aan / 2, base + 46), academia.upper(), fl, CIAN_LUNA, "mm", 255 * u1, track=5)
            _texto(d, (ax0 + aan / 2, base + 92), sub_academia, fs, PERGAMINO, "mm", 255 * u1)
        # caballeros a la derecha, bajo la luna
        if u2 > 0 and caballeros:
            for k in range(5):
                kx = M + w * (.64 + k * .07)
                col = tuple(int(CIAN_LUNA[c] * (1 - u3) + 90 * u3) for c in range(3))
                _caballero(d, kx, base + 4, .95, col, 255 * _eo(u2 * 2 - k * .2), caida=_eo(u3 * 2 - k * .2) * .9)
            _texto(d, (M + w * .78, base + 46), caballeros[0], fuente("b", 40), CIAN_LUNA if u3 < .5 else GRIS, "mm", 255 * u2)
            _texto(d, (M + w * .78, base + 88), caballeros[1] if u3 < .5 else "cayeron con su casa", fs, PERGAMINO, "mm", 255 * u2)
        _texto(d, (M + w / 2, M + 46), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, 380, ORO, a0)
        if u4 > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w * .36, M + h * .24), remate, fr, (200, 224, 255), "mm", 255 * u4, sombra=False)
            im.alpha_composite(_brillo(t2, 14, 1.5))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _huevo_pts(cx, cy, a, b, k=.16, n=120):
    """Contorno de huevo (más ancho abajo): radio horizontal que crece con y."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        y = math.sin(t)
        x = math.cos(t) * (1 + k * y)
        pts.append((cx + a * x, cy + b * y))
    return pts


def _huevo(im, cx, cy, a, b, alfa, brillo=1.0):
    """Huevo de ámbar con degradado radial y reflejo; devuelve la máscara L del interior."""
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).polygon(_huevo_pts(cx, cy, a, b), fill=255)
    yy, xx = np.mgrid[0:im.size[1], 0:im.size[0]]
    r = np.sqrt(((xx - cx) / a) ** 2 + ((yy - cy + b * .25) / b) ** 2)
    g = np.clip(1 - r * .75, 0, 1)
    arr = np.zeros((im.size[1], im.size[0], 4), np.uint8)
    arr[..., 0] = (120 + 135 * g * brillo).clip(0, 255)
    arr[..., 1] = (60 + 120 * g * brillo).clip(0, 255)
    arr[..., 2] = (14 + 40 * g * brillo).clip(0, 255)
    arr[..., 3] = (np.array(m) * (alfa / 255) * .96).astype(np.uint8)
    capa = Image.fromarray(arr)
    halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).polygon(_huevo_pts(cx, cy, a * 1.12, b * 1.1), fill=AMBAR + (int(alfa * .45),))
    im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(30)))
    im.alpha_composite(capa)
    d = ImageDraw.Draw(im)
    d.ellipse((cx - a * .45, cy - b * .72, cx - a * .12, cy - b * .32), fill=(255, 240, 210, int(alfa * .28)))
    return m


def _feto(d, cx, cy, r, ang, color, a, ancho=None):
    """Figura encogida (cabeza + espalda curva + rodillas), girada `ang`. Trazo de luz, sin detalle anatómico."""
    ca, sa = math.cos(ang), math.sin(ang)
    def p(x, y):
        return (cx + (x * ca - y * sa) * r, cy + (x * sa + y * ca) * r)
    c = tuple(color) + (int(a),)
    w = ancho or max(3, int(r * .16))
    espalda = [p(.55 * math.cos(t), .62 * math.sin(t)) for t in np.linspace(-2.3, 1.3, 24)]
    d.line(espalda, fill=c, width=w, joint="curve")
    hx, hy = p(.30, -.62)
    d.ellipse((hx - r * .30, hy - r * .30, hx + r * .30, hy + r * .30), outline=c, width=max(2, w - 1))
    kx, ky = p(.08, .40)
    d.ellipse((kx - r * .22, ky - r * .18, kx + r * .22, ky + r * .18), outline=c, width=max(2, w - 1))
    d.line([p(.18, -.20), p(.05, .22)], fill=c, width=max(2, w - 2))                    # brazos recogidos


def huevo_interior(rotulo="RECREACIÓN · modelo en los archivos del juego", hallado="Hallado en 2022", tres="Tres eruditos juveniles",
                   sub_tres="encogidos como fetos", final="En el juego final: solo mechones de su pelo", w=1500, h=760):
    """p1b de er_rennala: el HUEVO DE ÁMBAR grande; una línea de escáner lo cruza (marca 0) y deja ver, como trazos de luz,
    tres figuras encogidas dentro (recreación propia, nunca el render del dataminero: §R71). Marca 1: rótulos. Marca 2: las
    figuras se apagan y quedan unos mechones de pelo flotando («en el juego final…»)."""
    fr, fb, fs = fuente("r", 34), fuente("b", 52), fuente("b", 42)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        if not marcas:
            mk = [.5, 2.4, 4.4, 99]
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .5)
        cx, cy, A, B = M + w * .36, M + h * .54, 190, 270
        u0, u1, u2 = (_eo((dt - mk[k]) / 1.2) for k in range(3))
        pulso = 1 + .05 * math.sin(dt * 2.2)
        m = _huevo(im, cx, cy, A, B, a0, brillo=pulso)
        # figuras dentro, solo donde ya pasó el escáner
        if u0 > 0:
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            for (fx, fy, rr, ang) in ((-.32, -.30, 82, .4), (.30, -.05, 90, -2.6), (-.18, .40, 86, 1.9)):
                _feto(dc, cx + fx * A, cy + fy * B, rr, ang + .05 * math.sin(dt * .8), (255, 236, 200), 235 * (1 - u2))
            capa = _brillo(capa, 10, 1.3)
            xs = cx - A * 1.2 + 2.4 * A * u0
            corte = np.zeros((im.size[1], im.size[0]), np.uint8)
            corte[:, :max(0, int(xs))] = 255
            al = np.minimum(np.array(capa.split()[3]), np.minimum(np.array(m), corte))
            capa.putalpha(Image.fromarray(al))
            im.alpha_composite(capa)
            d = ImageDraw.Draw(im)
            if u0 < 1:
                d.line([(xs, cy - B * 1.05), (xs, cy + B * 1.05)], fill=(255, 250, 230, int(220 * (1 - u0 * .3))), width=3)
        d = ImageDraw.Draw(im)
        # mechones de pelo que quedan
        if u2 > 0:
            for k in range(7):
                x = cx - A * .4 + k * A * .13 + 6 * math.sin(dt + k)
                y = cy + B * (.1 + .05 * math.sin(k * 2.1))
                pts = [(x + 18 * math.sin(t * 3 + k + dt), y - t * 60) for t in np.linspace(0, 1, 10)]
                d.line(pts, fill=(250, 226, 170, int(200 * u2)), width=2, joint="curve")
        _texto(d, (M + 30, M + 40), rotulo, fr, (255, 214, 150), "la", a0)
        tx = M + w * .70
        sale = 1 - _eo((dt - mk[2]) / .45)              # 20-dic: el texto viejo se va ANTES de que entre el nuevo
        if u1 > 0 and sale > 0:
            _texto(d, (tx, M + h * .30), hallado, fs, PERGAMINO, "mm", 255 * u1 * sale)
            _texto(d, (tx, M + h * .42), tres, fb, AMBAR, "mm", 255 * u1 * sale)
            _texto(d, (tx, M + h * .52), sub_tres, fs, PERGAMINO, "mm", 255 * u1 * sale)
        u2 = _eo((dt - mk[2] - .55) / .7)
        if u2 > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            for i, linea in enumerate(final.split(": ")):
                _texto(ImageDraw.Draw(t2), (tx, M + h * (.40 + .12 * i)), linea + (":" if i == 0 and ": " in final else ""),
                       fb if i else fs, AMBAR if i else PERGAMINO, "mm", 255 * u2)
            im.alpha_composite(_brillo(t2, 12, 1.3))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .5))
    return fn


def _lagrima_plata(d, cx, cy, r, t, a):
    """Lágrima plateada: masa de plata que se deforma (contorno ondulado) con reflejo."""
    pts = []
    for i in range(40):
        ang = 2 * math.pi * i / 40
        rr = r * (1 + .12 * math.sin(ang * 3 + t * 3) + .07 * math.sin(ang * 5 - t * 2))
        pts.append((cx + math.cos(ang) * rr, cy + math.sin(ang) * rr * .86))
    d.polygon(pts, fill=PLATA + (int(a),))
    d.ellipse((cx - r * .5, cy - r * .55, cx - r * .05, cy - r * .2), fill=(255, 255, 255, int(a * .7)))


def precio_renacer(n=4, huevo="Huevo de ámbar", tu=("Tú", "cambias de arma"), contador="Renaceres",
                   remate="Ella ni pregunta de dónde la sacaste", titulo="Lo que cuesta cada renacer", w=1600, h=700):
    """p3b de er_rennala: a la izquierda una fila de LÁGRIMAS PLATEADAS vivas que se deforman; en cada marca una sale volando
    al HUEVO DE ÁMBAR del centro, el huevo destella, la lágrima deja una lápida diminuta en su sitio y a la derecha «Tú»
    reparte de nuevo sus barras de atributos; el contador «Renaceres» sube. Última marca: el `remate`."""
    ftit, fb, fs, fn_ = fuente("r", 38), fuente("b", 46), fuente("i", 38), fuente("b", 64)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 3)
        if not marcas:
            mk = [.6 + 1.1 * k for k in range(n + 1)] + [99, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 46), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, 420, ORO, a0)
        hx, hy = M + w * .50, M + h * .52
        hechos = sum(1 for k in range(n) if dt > mk[k] + .8)
        dest = max([_eo(1 - (dt - mk[k] - .8) / .5) for k in range(n) if dt > mk[k] + .8] + [0])
        _huevo(im, hx, hy, 110, 150, a0, brillo=1 + .5 * dest)
        d = ImageDraw.Draw(im)
        _texto(d, (hx, hy + 196), huevo, fs, AMBAR, "mm", a0)
        for k in range(n):
            x0, y0 = M + 110 + (k % 2) * 150, M + 220 + (k // 2) * 220
            uk = (dt - mk[k]) / .8
            if uk < 0:
                _lagrima_plata(d, x0, y0, 46, dt + k, a0)
            elif uk < 1:
                e = _eo(uk)
                px, py = x0 + (hx - x0) * e, y0 + (hy - y0) * e - 120 * math.sin(math.pi * e)
                _lagrima_plata(d, px, py, 46 * (1 - .7 * e), dt + k, a0 * (1 - .5 * e))
            # lápida en su sitio
            if uk > .5:
                ul = _eo((uk - .5) * 2)
                d.rounded_rectangle((x0 - 22, y0 - 10 - 30 * ul, x0 + 22, y0 + 34), 12, fill=(70, 76, 90, int(220 * ul)))
                d.line([(x0, y0 - 2 - 18 * ul), (x0, y0 + 18)], fill=(150, 156, 170, int(220 * ul)), width=3)
                d.line([(x0 - 9, y0 + 4 - 6 * ul), (x0 + 9, y0 + 4 - 6 * ul)], fill=(150, 156, 170, int(220 * ul)), width=3)
        # tú y tus atributos, que se reparten en cada renacer
        tx, ty = M + w * .80, M + h * .40
        d.ellipse((tx - 30, ty - 120, tx + 30, ty - 60), fill=PERGAMINO + (int(a0 * .9),))
        d.polygon([(tx - 44, ty - 52), (tx + 44, ty - 52), (tx + 56, ty + 90), (tx - 56, ty + 90)], fill=PERGAMINO + (int(a0 * .8),))
        _texto(d, (tx, ty + 126), tu[0], fb, PERGAMINO, "mm", a0)
        _texto(d, (tx, ty + 168), tu[1], fs, PERGAMINO, "mm", a0 * .9)
        for j in range(5):
            val = .35 + .5 * abs(math.sin(hechos * 1.7 + j * 2.3))
            bx, by = tx + 90, ty - 110 + j * 40
            d.rectangle((bx, by, bx + 150, by + 16), outline=GRIS + (int(a0 * .7),), width=2)
            d.rectangle((bx + 2, by + 2, bx + 2 + 146 * val, by + 14), fill=AMBAR + (int(a0 * .85),))
        _texto(d, (tx, M + h - 70), f"{contador}: {hechos}", fn_, AMBAR, "mm", a0)
        ur = _eo((dt - mk[n]) / .6)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (M + w * .30, M + h - 60), remate, fuente("i", 48), (230, 236, 250), "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.4))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def memoria_olvido(recuerdos=("Su nombre", "Su casa", "Su maestro", "Su primera vida"), ciclos=4, quien="Rennala",
                   titulo="Renacer es como dormir", remate="Al despertar, solo está ella", w=1600, h=700):
    """p1 de er_rennala: un PERGAMINO con los recuerdos de un erudito juvenil (líneas escritas) y un ojo encima. En cada
    marca el ojo se cierra (dormir = renacer), una línea de recuerdo se borra en ceniza y el ojo se abre otra vez; contador
    «Despertar N». Última marca: el pergamino queda en blanco salvo un nombre que se escribe solo: `quien`, y el `remate`."""
    ftit, fl, fs, fq = fuente("r", 38), fuente("r", 46), fuente("i", 38), fuente("b", 72)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (ciclos + 3)
        if not marcas:
            mk = [.8 + 1.2 * k for k in range(ciclos + 1)] + [99, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _texto(d, (M + w / 2, M + 46), titulo.upper(), ftit, PERGAMINO, "mm", a0, track=6)
        _filete(d, M + w / 2, M + 80, 420, ORO, a0)
        # pergamino
        px0, py0, px1, py1 = M + w * .14, M + 130, M + w * .58, M + h - 60
        d.rounded_rectangle((px0, py0, px1, py1), 18, fill=(214, 198, 160, int(a0 * .95)))
        d.rounded_rectangle((px0 + 10, py0 + 10, px1 - 10, py1 - 10), 14, outline=(150, 120, 70, int(a0)), width=2)
        borrados = 0
        for i, rec in enumerate(recuerdos):
            y = py0 + 70 + i * 90
            u = _eo((dt - mk[i] - .5) / .9) if i < ciclos else 0
            if u >= 1:
                borrados += 1
                continue
            col = (60, 42, 24)
            _texto(d, (px0 + 60, y), rec, fl, col, "lm", a0 * (1 - u), sombra=False)
            if u > 0:                                     # ceniza que se lleva la línea
                for k in range(26):
                    sx = px0 + 60 + (k * 37) % 360 + 60 * u
                    sy = y - 70 * u * ((k % 5) / 5 + .4)
                    d.ellipse((sx - 3, sy - 3, sx + 3, sy + 3), fill=(90, 80, 70, int(180 * (1 - u))))
        uq = _eo((dt - mk[ciclos]) / .9)
        if uq > 0:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), ((px0 + px1) / 2, (py0 + py1) / 2), quien, fq, (40, 80, 160), "mm", 255 * uq, sombra=False)
            im.alpha_composite(_brillo(t2, 10, 1.2))
            d = ImageDraw.Draw(im)
        # el ojo: se cierra en cada marca y se abre
        ex, ey, ew = M + w * .79, M + h * .40, 150
        cierre = 0.0
        for k in range(ciclos):
            x = (dt - mk[k]) / .9
            if 0 <= x <= 1:
                cierre = max(cierre, math.sin(math.pi * x))
        ab = 70 * (1 - cierre)
        d.chord((ex - ew, ey - ab, ex + ew, ey + ab), 180, 360, fill=(235, 230, 220, int(a0)))
        d.chord((ex - ew, ey - ab, ex + ew, ey + ab), 0, 180, fill=(235, 230, 220, int(a0)))
        if ab > 8:
            d.ellipse((ex - 34, ey - min(34, ab), ex + 34, ey + min(34, ab)), fill=(70, 110, 170, int(a0)))
            d.ellipse((ex - 14, ey - min(14, ab), ex + 14, ey + min(14, ab)), fill=(10, 10, 14, int(a0)))
        d.arc((ex - ew, ey - 72, ex + ew, ey + 72), 180, 360, fill=PERGAMINO + (int(a0),), width=4)
        d.arc((ex - ew, ey - 72 + 2 * (72 - ab) * 0, ex + ew, ey + 72), 0, 180, fill=PERGAMINO + (int(a0 * .6),), width=3)
        n = sum(1 for k in range(ciclos) if dt > mk[k] + .9)
        _texto(d, (ex, ey + 140), "Duerme" if cierre > .5 else f"Despertar {n + 1}", fuente("b", 48),
               AMBAR if cierre <= .5 else GRIS, "mm", a0)
        ur = _eo((dt - mk[ciclos] - .6) / .6)
        if ur > 0 and remate:
            t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _texto(ImageDraw.Draw(t2), (ex, M + h - 70), remate, fuente("i", 50), (230, 236, 250), "mm", 255 * ur, sombra=False)
            im.alpha_composite(_brillo(t2, 12, 1.4))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ================================================================ er_sellen_atrocidades (24-dic-2026): 5 MG NUEVOS (R48)
VIOLETA = (198, 146, 255)       # cristal del Escondrijo de Sellia
SANGRE = (206, 58, 74)


def _spr(ic, k=1.0, ang=0.0, alfa=1.0, gris=0.0):
    """Copia de un icono RGBA escalada, girada, con alfa y desaturada (piedra) 0-1."""
    if k != 1.0:
        ic = ic.resize((max(1, int(ic.width * k)), max(1, int(ic.height * k))), Image.BILINEAR)
    if ang:
        ic = ic.rotate(ang, Image.BICUBIC, expand=True)
    if alfa < 1 or gris > 0:
        a = np.array(ic).astype(np.float32)
        if gris > 0:
            g = a[..., :3].mean(axis=2, keepdims=True)
            a[..., :3] = a[..., :3] * (1 - gris) + g * .55 * gris
        a[..., 3] *= max(0.0, min(1.0, alfa))
        ic = Image.fromarray(a.astype(np.uint8))
    return ic


def _pon(im, ic, cx, cy):
    """Centra `ic` en (cx, cy) aunque se salga del lienzo."""
    x, y = int(cx - ic.width / 2), int(cy - ic.height / 2)
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(im.width, x + ic.width), min(im.height, y + ic.height)
    if x1 > x0 and y1 > y0:
        im.alpha_composite(ic.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


def _halo(im, cx, cy, r, color, a):
    """Luz radial suave (gradiente numérico, sin desenfocar el lienzo entero)."""
    n = 64
    yy, xx = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    g = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2), 0, 1) ** 1.8
    h = np.zeros((n, n, 4), np.uint8)
    h[..., :3] = color
    h[..., 3] = (g * max(0, min(255, a))).astype(np.uint8)
    _pon(im, Image.fromarray(h).resize((int(2 * r), int(2 * r)), Image.BILINEAR), cx, cy)


def _titulo_mg(d, M, w, titulo, a0):
    _texto(d, (M + w / 2, M + 46), titulo.upper(), fuente("r", 40), PERGAMINO, "mm", a0, track=6)
    _filete(d, M + w / 2, M + 82, 430, ORO, a0)


def _remate(im, xy, s, tam, u, color=(240, 230, 250)):
    if u <= 0 or not s:
        return
    t2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
    _texto(ImageDraw.Draw(t2), xy, s, fuente("i", tam), color, "mm", 255 * u, sombra=False)
    caja = t2.getbbox()
    if caja:
        c = (max(0, caja[0] - 30), max(0, caja[1] - 30), min(im.width, caja[2] + 30), min(im.height, caja[3] + 30))
        im.alpha_composite(_brillo(t2.crop(c), 12, 1.4), c[:2])


def nombre_amasijo(mascara, bola, titulo="Un nombre, tres traducciones", remate="No era un apodo: era la acusación", w=1640, h=740):
    """p1 de er_sellen: tres LOSAS talladas caen en su marca (España «Bruja Tallada» · Latinoamérica «Bruja Escultora» · Japón
    塊の魔女). Marca 3: las dos primeras se agrietan y se apagan; la japonesa crece, gira a «la bruja del amasijo» y de ella
    brota la bola de cabezas. Marca 4: `remate`."""
    ic_m, ic_b = _icono(mascara, 210), _icono(bola, 330)
    fp, fn_, fs = fuente("b", 46), fuente("b", 52), fuente("i", 42)
    fj = ImageFont.truetype("C:/Windows/Fonts/YuGothB.ttc", 84)
    datos = (("España", "Bruja Tallada"), ("Latinoamérica", "Bruja Escultora"), ("Japón", None))

    def losa(d, x, y, an, al, a, color, grieta=0.0):
        d.rounded_rectangle((x - an / 2 + 8, y - al / 2 + 12, x + an / 2 + 8, y + al / 2 + 12), 16, fill=(0, 0, 0, int(a * .5)))
        d.rounded_rectangle((x - an / 2, y - al / 2, x + an / 2, y + al / 2), 16, fill=(44, 42, 52, int(a)), outline=color + (int(a),), width=4)
        d.rounded_rectangle((x - an / 2 + 12, y - al / 2 + 12, x + an / 2 - 12, y + al / 2 - 12), 10, outline=(84, 80, 96, int(a)), width=2)
        if grieta > 0:
            for s in (-1, 1):
                px, py = x + s * 30, y - al / 2
                for k in range(int(6 * grieta) + 1):
                    qx, qy = px + s * ((k * 37) % 46 - 14), py + al / 7
                    d.line([(px, py), (qx, qy)], fill=(8, 6, 12, int(a)), width=6)
                    px, py = qx, min(qy, y + al / 2)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6 if marcas else [.4, 1.4, 2.4, 3.6, 5.0, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        g = _eo((dt - mk[3]) / .8)
        for i, (pais, nom) in enumerate(datos):
            e = (dt - mk[i]) / .45
            if e <= 0:
                continue
            u = _eo(e)
            x, y = M + w * (.18, .50, .82)[i], M + 370
            golpe = 10 * math.exp(-max(0, e - 1) * 4) * math.sin(dt * 60) if e > 1 else 0
            y = y - 260 * (1 - u) + golpe
            if i < 2:
                x -= 60 * g * (1 if i == 0 else 1.6)
                losa(d, x, y, 430, 440, a0 * u * (1 - .45 * g), GRIS if g > .3 else ORO, grieta=g)
                _pon(im, _spr(ic_m, .9, 0, u * (1 - .5 * g), .5 + .5 * g), x, y - 24)
                d = ImageDraw.Draw(im)
                _texto(d, (x, y - 170), pais, fp, PERGAMINO, "mm", a0 * u * (1 - .3 * g))
                _texto(d, (x, y + 130), nom, fn_, PERGAMINO if g < .3 else GRIS, "mm", a0 * u)
            else:
                x -= 90 * g
                _halo(im, x, y, 420, VIOLETA, 120 * g)
                d = ImageDraw.Draw(im)
                losa(d, x, y, 430 + 90 * g, 440 + 40 * g, a0 * u, VIOLETA if g > .1 else ORO)
                _texto(d, (x, y - 170 - 22 * g), pais, fp, PERGAMINO, "mm", a0 * u)
                if g < 1:
                    d.text((x, y - 40), "塊の魔女", font=fj, fill=PERGAMINO + (int(a0 * u * (1 - g)),), anchor="mm")
                if g > 0:
                    lat = 1 + .02 * math.sin(dt * 3)
                    _pon(im, _spr(ic_b, (.32 + .54 * g) * lat, 6 * math.sin(dt * .8), g), x, y + 4)
                    d = ImageDraw.Draw(im)
                    _texto(d, (x, y + 188), "La bruja del amasijo", fn_, VIOLETA, "mm", 255 * g)
        _remate(im, (M + w * .5, M + h - 56), remate, 56, _eo((dt - mk[4]) / .6))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def semilla_magos(mascaras, talisman, n=40, titulo="Talismán de amalgama de magos", lema="Semilla estelar",
                  ingles=("Graven", "School", "Escuela tallada"), w=1640, h=740):
    """p1 de er_sellen: máscaras reales de los eruditos llegan volando y se PEGAN una a una hasta formar una bola que late.
    Marca 0: empiezan. Marca 1: la bola se cierra y se enciende («Semilla estelar»). Marca 2: la bola se corre a la izquierda y
    entra el talismán. Marca 3: «Graven School» se escribe a la derecha; School se subraya y se traduce."""
    ics = [_icono(m, 176) for m in mascaras]
    tal = _icono(talisman, 230)
    rng = np.random.RandomState(7)
    puestos = []
    for k in range(n):
        z = 1 - 2 * (k + .5) / n
        f = k * 2.39996
        r = math.sqrt(max(0, 1 - z * z))
        puestos.append((r * math.cos(f), r * math.sin(f), z, rng.uniform(0, 2 * math.pi), rng.uniform(-22, 22), k % len(ics)))
    orden = sorted(range(n), key=lambda k: puestos[k][2])

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5 if marcas else [.4, 3.2, 4.6, 6.0, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        paso = max(.03, min(.16, (min(mk[1], mk[0] + 5) - mk[0] - .7) / n))
        lleno = _eo((dt - mk[1]) / .7)
        corre = _eo((dt - mk[2]) / .8)
        cx, cy = M + w * (.50 - .24 * corre), M + 366
        late = 1 + (.018 + .02 * lleno) * math.sin(dt * 4.2)
        R = 168 * late
        _halo(im, cx, cy, 430, VIOLETA, 60 + 110 * lleno)
        giro = .25 * dt
        for k in orden:
            px, py, z, ang, inc, q = puestos[k]
            t0 = mk[0] + k * paso
            u = (dt - t0) / .6
            if u <= 0:
                continue
            e = _eo(u)
            c, s = math.cos(giro * .3), math.sin(giro * .3)
            X, Z = px * c + z * s, -px * s + z * c
            fx, fy = cx + X * R, cy + py * R
            sx, sy = cx + math.cos(ang) * 900, cy + math.sin(ang) * 480
            x, y = sx + (fx - sx) * e, sy + (fy - sy) * e
            esc = (.62 + .30 * (Z + 1) / 2) * (1 + .5 * (1 - e))
            _pon(im, _spr(ics[q], esc, inc + 200 * (1 - e), min(1, u * 2), .35 * (1 - (Z + 1) / 2) + .25), x, y)
        d = ImageDraw.Draw(im)
        if lleno > 0:
            for k in range(14):                                  # destellos de semilla
                an = k * 2 * math.pi / 14 + dt * .35
                if math.sin(an) > .62:                       # el lema va debajo: ningún rayo lo cruza
                    continue
                r0, r1 = 262 + 8 * math.sin(dt * 3 + k), 262 + 50 * lleno
                d.line([(cx + math.cos(an) * r0, cy + math.sin(an) * r0), (cx + math.cos(an) * r1, cy + math.sin(an) * r1)],
                       fill=VIOLETA + (int(200 * lleno),), width=4)
            _texto(d, (cx, M + h - 44), lema, fuente("b", 58), VIOLETA, "mm", 255 * lleno)
        if corre > 0:
            tx = M + w * .74
            sube = _eo((dt - mk[3]) / .6)
            _pon(im, _spr(tal, 1 - .25 * sube, 3 * math.sin(dt), corre), tx, M + 330 - 120 * sube)
            d = ImageDraw.Draw(im)
            if sube > 0:
                f1, f2 = fuente("r", 84), fuente("b", 104)
                _texto(d, (tx - 26, M + 430), ingles[0], f1, PERGAMINO, "rm", 255 * sube)
                _texto(d, (tx, M + 426), ingles[1], f2, AMBAR, "lm", 255 * sube)
                largo = d.textlength(ingles[1], font=f2)
                u5 = _eo((dt - mk[3] - .4) / .6)
                d.line([(tx, M + 486), (tx + largo * u5, M + 486)], fill=AMBAR + (int(255 * u5),), width=6)
                _texto(d, (tx, M + 560), ingles[2], fuente("i", 62), (240, 230, 250), "mm", 255 * u5)
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def cabeza_corte(cabeza, nombre="Lusat", titulo="Debajo del turbante", pasos=("Cerebro", "Cráneo"), remate="Todavía no",
                 lectura="Prácticamente muerto", w=1640, h=740):
    """p3 de er_sellen: a la izquierda un perfil humano en corte con cerebro y cráneo; en las marcas 0 y 1 cada parte se vuelve
    cristal y se tacha su nombre. Marca 2: la cabeza real del juego sale del cuerpo, que queda vacío. Marca 3: el pulso de la
    derecha cae casi a plano con `lectura`, pero late una vez cada tanto. Marca 4: `remate`."""
    ic = _icono(cabeza, 330)

    def perfil(cx, cy, s):
        p = [(-70, 150), (-78, 60), (-112, 0), (-116, -70), (-80, -138), (-10, -164), (62, -146), (104, -92), (112, -30), (138, 22),
             (112, 36), (116, 66), (100, 84), (92, 112), (40, 118), (34, 150)]
        for _ in range(2):                                           # Chaikin: contorno suave
            q = []
            for i in range(len(p)):
                (x0, y0), (x1, y1) = p[i], p[(i + 1) % len(p)]
                q += [(x0 * .75 + x1 * .25, y0 * .75 + y1 * .25), (x0 * .25 + x1 * .75, y0 * .25 + y1 * .75)]
            p = q
        return [(cx + x * s, cy + y * s) for x, y in p]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6 if marcas else [.8, 1.8, 3.0, 4.2, 5.6, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        u0, u1, u2, u3, u4 = (_eo((dt - mk[k]) / .9) for k in range(5))
        cx, cy = M + 330, M + 340
        d.polygon([(cx - 210, M + h - 40), (cx - 150, cy + 190), (cx - 60, cy + 150), (cx + 40, cy + 150), (cx + 130, cy + 190), (cx + 200, M + h - 40)],
                  fill=(58, 52, 66, int(a0)))
        va = a0 * (1 - u2)
        if va > 2:
            hueso = tuple(int(222 * (1 - u1) + VIOLETA[c] * u1) for c in range(3))
            d.polygon(perfil(cx, cy, 1.0), fill=(112, 92, 86, int(va)))
            d.polygon(perfil(cx, cy - 6, .88), fill=hueso + (int(va),))
            seso = tuple(int((214, 128, 134)[c] * (1 - u0) + (150, 110, 240)[c] * u0) for c in range(3))
            d.ellipse((cx - 92, cy - 134, cx + 82, cy - 12), fill=seso + (int(va),))
            for k in range(6):
                d.arc((cx - 82 + k * 24, cy - 122 + (k % 2) * 26, cx - 34 + k * 24, cy - 62 + (k % 2) * 26), 200, 520,
                      fill=(120, 60, 74, int(va * (1 - u0))), width=4)
            for k in range(12):                                     # facetas de cristal que crecen
                for lado, uu, rr in ((0, u0, 70), (1, u1, 128)):
                    g = _eo(uu * 2 - k * .08)
                    if g > 0:
                        an = k * math.pi / 6 + .3 * lado
                        bx, by = cx - 6 + math.cos(an) * rr * .8, cy - 72 + math.sin(an) * rr * .55
                        L = (26 + 14 * (k % 3)) * g
                        d.polygon([(bx - 9 * g, by), (bx + 9 * g, by), (bx + math.cos(an) * L, by + math.sin(an) * L)],
                                  fill=(214, 190, 255, int(va)), outline=(110, 70, 190, int(va)))
            d.ellipse((cx + 60, cy - 14, cx + 84, cy + 8), fill=(20, 14, 24, int(va)))
        if u2 > 0:                                                   # la cabeza real se va; el cuello queda vacío
            d.ellipse((cx - 66, cy + 128, cx + 46, cy + 172), fill=(14, 10, 18, int(255 * u2)), outline=VIOLETA + (int(255 * u2),), width=3)
            hx, hy = cx + (M + w * .47 - cx) * u2, cy - 20 - 40 * math.sin(math.pi * u2) + 6 * math.sin(dt * 2)
            _halo(im, hx, hy, 300, VIOLETA, 130 * u2)
            _pon(im, _spr(ic, 1, 5 * math.sin(dt * 1.1), u2), hx, hy)
            d = ImageDraw.Draw(im)
            _texto(d, (hx, M + h - 110), nombre, fuente("b", 56), VIOLETA, "mm", 255 * u2)
        else:
            for k, (pt, uu) in enumerate(zip(pasos, (u0, u1))):
                x, y = M + w * .42, M + 270 + 130 * k
                _texto(d, (x, y), pt, fuente("b", 64), PERGAMINO if uu < .5 else GRIS, "lm", a0)
                an = d.textlength(pt, font=fuente("b", 64))
                if uu > 0:
                    d.line([(x - 6, y + 4), (x + (an + 12) * uu, y + 4)], fill=SANGRE + (255,), width=7)
                    _texto(d, (x + an + 40, y), "piedra refulgente", fuente("i", 54), VIOLETA, "lm", 255 * uu)
        if u2 > 0:                                                   # pulso
            x0, x1, y = M + w * .64, M + w - 70, M + 350
            d.rounded_rectangle((x0 - 20, y - 150, x1 + 20, y + 130), 18, outline=GRIS + (int(200 * u2),), width=2)
            pts, amp = [], 90 * (1 - .82 * u3)
            for k in range(161):
                xx = k / 160
                f = ((xx * (3.2 - 2.0 * u3) - dt * (.9 - .55 * u3)) % 1.0)
                v = math.exp(-((f - .5) / .03) ** 2) - .45 * math.exp(-((f - .56) / .025) ** 2)
                pts.append((x0 + (x1 - x0) * xx, y - amp * v))
            d.line(pts, fill=VIOLETA + (int(255 * u2),), width=5, joint="curve")
            _texto(d, ((x0 + x1) / 2, y + 180), lectura, fuente("b", 52), PERGAMINO, "mm", 255 * u3)
        _remate(im, (M + w * .80, M + h - 70), remate, 66, u4, (255, 214, 220))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def piedra_viva(piedra, mascara, titulo="Lo que llevas en el inventario", rotulos=("Está viva", "Tiene vasos sanguíneos", "Es el alma"),
                destino="Otro cuerpo", remate="Y vuelve a la vida", w=1640, h=740):
    """p4 de er_sellen: la piedra atávica real LATE en el centro. Marca 0: empieza el pulso. Marca 1: le crecen venas que se
    ramifican con sangre que corre. Marca 2: dentro asoma la máscara de Sellen. Marca 3: la piedra viaja al pecho de una
    silueta apagada y las venas la encienden entera. Marca 4: `remate`."""
    ic, mk_ic = _icono(piedra, 300), _icono(mascara, 150)
    rng = np.random.RandomState(4)
    venas = []
    for k in range(13):
        an, L, pts = k * 2 * math.pi / 13 + rng.uniform(-.15, .15), 0, [(0.0, 0.0)]
        for j in range(9):
            an += rng.uniform(-.38, .38)
            L = 26 + 5 * j * .4
            pts.append((pts[-1][0] + math.cos(an) * L, pts[-1][1] + math.sin(an) * L * .85))
        venas.append(pts)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6 if marcas else [.5, 1.6, 2.8, 4.2, 5.6, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        u = [_eo((dt - mk[k]) / .9) for k in range(5)]
        fase = (dt * 1.15) % 1
        pul = (math.exp(-((fase - .15) / .06) ** 2) + .6 * math.exp(-((fase - .36) / .07) ** 2)) * u[0]
        ox, oy, bx, by = M + w * .30, M + 390, M + w * .80, M + 350
        v = _eo((dt - mk[3]) / 1.1)
        px, py = ox + (bx - ox) * v, oy + (by - oy) * v - 150 * math.sin(math.pi * v)
        # silueta del otro cuerpo
        s_a = a0 * _eo((dt - mk[3] + .5) / .5)
        if s_a > 0:
            viv = _eo((dt - mk[3] - 1.0) / 1.0)
            col = tuple(int((64, 60, 76)[c] * (1 - viv) + (150, 96, 170)[c] * viv) for c in range(3))
            _halo(im, bx, by, 330, SANGRE, 110 * viv)
            d = ImageDraw.Draw(im)
            d.ellipse((bx - 52, by - 230, bx + 52, by - 112), fill=col + (int(s_a),))
            d.polygon([(bx - 110, by - 76), (bx - 40, by - 112), (bx + 40, by - 112), (bx + 110, by - 76), (bx + 126, by + 120), (bx + 84, by + 128),
                       (bx + 80, by + 270), (bx - 80, by + 270), (bx - 84, by + 128), (bx - 126, by + 120)], fill=col + (int(s_a),))
            _texto(d, (bx, by + 312), destino, fuente("b", 54), PERGAMINO, "mm", s_a)
        largo = max(u[1] * (1 - v), _eo((v - .85) / .15) * _eo((dt - mk[3] - 1.0) / 1.0) * .62)
        if largo > 0:
            for k, pts in enumerate(venas):
                m = largo * (len(pts) - 1)
                q = [(px + x, py + y) for i, (x, y) in enumerate(pts) if i <= m]
                if len(q) > 1:
                    d.line(q, fill=(120, 24, 40, 255), width=9, joint="curve")
                    d.line(q, fill=SANGRE + (255,), width=4, joint="curve")
                    gota = q[int((dt * 9 + k * 3) % len(q))]
                    d.ellipse((gota[0] - 6, gota[1] - 6, gota[0] + 6, gota[1] + 6), fill=(255, 170, 170, 255))
        _halo(im, px, py, 210 + 60 * pul, SANGRE if u[1] > .5 else VIOLETA, 90 + 110 * pul)
        _pon(im, _spr(ic, (1 + .07 * pul) * (1 - .55 * v), 0, a0 / 255), px, py)
        if u[2] > 0 and v < 1:
            _pon(im, _spr(mk_ic, .9 + .05 * pul, 0, .72 * u[2] * (1 - v)), px, py)
        d = ImageDraw.Draw(im)
        for k, r in enumerate(rotulos):
            if v < .5:
                _texto(d, (M + w * .56, M + 260 + 120 * k), r, fuente("b", 62), (PERGAMINO, SANGRE, VIOLETA)[k] if k != 1 else (255, 140, 150),
                       "lm", 255 * u[k] * (1 - 2 * v))
        _remate(im, (M + w * .36, M + 390), remate, 74, u[4])
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def dos_senales(izq=("Jerren", "avisa"), der=("Sellen", "regala hechizos"), fotos=(None, None), voto="Tocaste esta", w=1640, h=740,
                titulo="Ante la Gran Biblioteca"):
    """p2 de er_sellen: el suelo de la Academia en perspectiva con las DOS señales (roja y dorada) que se encienden en sus
    marcas 0 y 1, cada una con su retrato encima. Marca 2: una huella de pasos camina hasta la dorada, que estalla en luz, y
    la roja se apaga. Marca 3: `voto`."""
    f = [_icono(x, 210) if x else None for x in fotos]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5 if marcas else [.5, 1.4, 2.8, 4.2, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        hz, pie, mx = M + 380, M + h - 20, M + w / 2
        for k in range(-9, 10):
            d.line([(mx + k * 44, hz), (mx + k * 84, pie)], fill=(72, 70, 88, int(a0 * .8)), width=2)
        for k in range(7):
            y = hz + (pie - hz) * (k / 6) ** 1.6
            d.line([(mx - 396 - (y - hz) * 1.06, y), (mx + 396 + (y - hz) * 1.06, y)], fill=(72, 70, 88, int(a0 * .8)), width=2)
        elige = _eo((dt - mk[2]) / 1.6)
        for i, (x, col, dat) in enumerate(((M + w * .35, SANGRE, izq), (M + w * .65, (255, 202, 96), der))):
            u = _eo((dt - mk[i]) / .7)
            if u <= 0:
                continue
            ap = _eo((elige - .8) / .2)
            fz = u * ((1 - .75 * ap) if i == 0 else 1 + .5 * ap)
            y = M + 560
            _halo(im, x, y, 270 + 60 * (i and ap), col, 150 * fz)
            d = ImageDraw.Draw(im)
            al = int(min(255, 255 * fz))
            for r, an in ((170, 7), (138, 3)):
                d.ellipse((x - r, y - r * .34, x + r, y + r * .34), outline=col + (al,), width=an)
            for k in range(9):                                   # runas del aro, giran
                an = k * 2 * math.pi / 9 + dt * (.5 if i else -.5)
                rx, ry = x + math.cos(an) * 154, y + math.sin(an) * 154 * .34
                d.line([(rx - 7, ry - 6), (rx + 7, ry + 6)], fill=col + (al,), width=4)
            for k in range(8):                                   # chispas que suben
                f0 = (dt * .5 + k * .13) % 1
                d.ellipse((x - 130 + k * 36 - 3, y - 190 * f0 - 3, x - 130 + k * 36 + 3, y - 190 * f0 + 3), fill=col + (int(al * (1 - f0)),))
            if f[i] is not None:
                _pon(im, _spr(f[i], .7 + .3 * u, 0, min(1, fz), .7 * ap if i == 0 else 0), x, M + 310 + 5 * math.sin(dt * 2 + i))
                d = ImageDraw.Draw(im)
            lado = x + (-190 if i == 0 else 190)
            _texto(d, (lado, M + 280), dat[0], fuente("b", 58), col if i else (255, 130, 130), "rm" if i == 0 else "lm", al)
            _texto(d, (lado, M + 340), dat[1], fuente("i", 50), PERGAMINO, "rm" if i == 0 else "lm", al)
        if elige > 0:
            gx, gy = M + w * .65, M + 560
            for k in range(8):
                t = k / 7
                if elige * 1.1 < t:
                    break
                x, y = mx + (gx - mx) * t + (10 if k % 2 else -10), pie - 12 + (gy + 20 - pie) * t
                e = 1.25 - .5 * t
                d.ellipse((x - 9 * e, y - 15 * e, x + 9 * e, y + 7 * e), fill=PERGAMINO + (235,))
                d.ellipse((x - 7 * e, y + 9 * e, x + 7 * e, y + 19 * e), fill=PERGAMINO + (235,))
        _remate(im, (M + w * .8, M + h - 48), voto, 60, _eo((dt - mk[3]) / .6), (255, 226, 160))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


# ================================================================ er_fia_atrocidades (28-dic-2026): 5 MG NUEVOS (R48)
MUERTE = (196, 164, 92)         # oro enfermo de la Muerte que camina
CENIZA = (112, 104, 96)


def precio_abrazo(icono, foto, titulo="Lo que cuesta un abrazo", etiqueta="Vida", bocado=.05, rotulos=("Te abraza", "Lo guardas", "Lo gastas"),
                  remate="No era un regalo", w=1640, h=740):
    """Barra de vida del juego que pierde un BOCADO mientras la bendición sigue en la bolsa. Marca 0: la foto de ella se acerca y dos
    mangas de sombra envuelven la barra. Marca 1: el ícono cae en su casilla, la barra pierde `bocado` (el hueco late) y sale la
    cifra. Marca 2: el ícono se gasta y el trozo vuelve. Marca 3: `remate`."""
    ic, ft = _icono(icono, 230), _icono(foto, 460)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5 if marcas else [.5, 2.0, 4.2, 5.6, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        u = [_eo((dt - mk[k]) / .8) for k in range(4)]
        x0, x1, y = M + 600, M + w - 90, M + 262
        _pon(im, _spr(ft, 1, 0, a0 / 255), M + 290, M + 400)
        d = ImageDraw.Draw(im)
        d.rectangle((M + 60, M + 170, M + 520, M + 630), outline=ORO_OSC + (int(a0),), width=3)
        d.rounded_rectangle((x0 - 8, y - 34, x1 + 8, y + 34), 8, fill=(20, 16, 14, int(a0)), outline=ORO + (int(a0),), width=4)
        falta = bocado * u[1] * (1 - u[2])
        lat = .5 + .5 * math.sin(dt * 7)
        xl = x0 + (x1 - x0) * (1 - falta * 2.2)                     # el bocado se dibuja ampliado para que se vea; la cifra es la real
        for k in range(26):                                          # barra con volumen
            c = 1 - abs(k - 9) / 26
            d.line([(x0, y - 26 + 2 * k), (xl, y - 26 + 2 * k)], fill=(int(178 * c + 30), int(34 * c), int(30 * c), int(a0)), width=2)
        if falta > .001:
            d.rectangle((xl, y - 26, x1, y + 26), fill=(70, 60, 60, 255), outline=(255, 120, 100, int(120 + 135 * lat)), width=4)
            _halo(im, (xl + x1) / 2, y, 170, (255, 90, 70), 120 * lat * u[1])
            d = ImageDraw.Draw(im)
        _texto(d, (x0, y - 112), etiqueta, fuente("b", 46), PERGAMINO, "lm", a0)
        if u[1] > 0:
            _texto(d, (x1, y - 96), f"−{int(round(bocado * 100))} %" if u[2] < .5 else "Completa", fuente("b", 74),
                   (255, 132, 110) if u[2] < .5 else (255, 214, 130), "rm", 255 * u[1])
        if u[0] > 0 and u[2] < 1:                                    # mangas de sombra que abrazan la barra
            for s in (-1, 1):                                        # mangas anchas que salen de ella y se cierran sobre la barra
                fin, viv = u[0], 1 - u[2]
                eje = []
                for k in range(34):
                    t = k / 33 * fin
                    eje.append((M + 500 + (x0 + (x1 - x0) * .44 - M - 500) * t, y + 70 - 70 * t + s * (30 + 34 * math.sin(math.pi * t)) * (1 - .35 * t) + 3 * math.sin(dt * 2 + 5 * t)))
                for g, c in ((1.0, (12, 10, 14)), (.72, (30, 26, 34)), (.34, (52, 46, 56))):
                    arr = [(x_, y_ - (34 - 16 * k / 33) * g) for k, (x_, y_) in enumerate(eje)]
                    aba = [(x_, y_ + (34 - 16 * k / 33) * g) for k, (x_, y_) in enumerate(eje)]
                    d.polygon(arr + aba[::-1], fill=c + (int(238 * viv),))
                hx, hy = eje[-1]
                piel = (214, 202, 190, int(245 * viv * _eo((fin - .5) / .3)))
                d.ellipse((hx - 12, hy - 15, hx + 26, hy + 15), fill=piel)
                for q in range(4):                                   # dedos cerrados sobre la barra
                    d.line([(hx + 14 - 2 * q, hy - s * (10 - 6 * q)), (hx + 52 - 5 * q, hy - s * (22 - 7 * q))], fill=piel, width=9)
        cx, cy = x0 + 130, M + 530
        d.rounded_rectangle((cx - 120, cy - 120, cx + 120, cy + 120), 14, fill=(24, 21, 17, int(a0)), outline=ORO + (int(a0),), width=4)
        if u[1] > 0:
            cae = _eo((dt - mk[1]) / .35)
            _halo(im, cx, cy, 190, (190, 200, 255), 90 * u[1] * (1 - u[2]))
            _pon(im, _spr(ic, 1 + .5 * (1 - cae), 0, cae * (1 - u[2])), cx, cy - 120 * (1 - cae))
            d = ImageDraw.Draw(im)
            for k in range(14):                                      # se deshace en motas al gastarlo
                f = _eo((dt - mk[2]) / 1.1)
                if 0 < f < 1:
                    an = k * 2.4
                    d.ellipse((cx + math.cos(an) * 200 * f - 5, cy + math.sin(an) * 170 * f - 60 * f - 5, cx + math.cos(an) * 200 * f + 5,
                               cy + math.sin(an) * 170 * f - 60 * f + 5), fill=(210, 214, 255, int(255 * (1 - f))))
        for k, r in enumerate(rotulos):
            act = u[k] * (1 if k == 2 or u[k + 1] < .5 else .55)
            _texto(d, (cx + 170, cy - 88 + 88 * k), r, fuente("b", 64), PERGAMINO if act > .6 else GRIS, "lm", 255 * u[k])
        _remate(im, (x1 - 185, cy + 88), remate, 60, u[3], (255, 214, 206))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def _ciempies(d, cx, cy, r, a0_, a1_, color, alfa, fase=0.0, an=20):
    """Arco de la marca maldita (media rueda con patas de ciempiés) entre los ángulos a0_ y a1_ (rad)."""
    n = 34
    pts = [(cx + math.cos(a0_ + (a1_ - a0_) * k / n) * r, cy + math.sin(a0_ + (a1_ - a0_) * k / n) * r) for k in range(n + 1)]
    osc = tuple(int(c * .45) for c in color)
    d.line(pts, fill=osc + (int(alfa),), width=an + 10, joint="curve")
    d.line(pts, fill=color + (int(alfa),), width=an, joint="curve")
    for k in range(1, n, 1):
        a = a0_ + (a1_ - a0_) * k / n
        m = .12 * math.sin(fase + k * .9)
        for s, L in ((1, 58), (-1, 34)):
            p = (cx + math.cos(a) * (r + s * an * .5), cy + math.sin(a) * (r + s * an * .5))
            q = (cx + math.cos(a + m) * (r + s * L), cy + math.sin(a + m) * (r + s * L))
            d.line([p, q], fill=color + (int(alfa),), width=6)


def marca_partida(izq, der, titulo="Una muerte partida en dos", rotulos=(("Godwyn", "murió su alma"), ("Ranni", "murió su cuerpo")),
                  centro="La marca entera", remate="Y tú le llevaste la mitad", w=1640, h=740, fotos_en=None):
    """La marca maldita de la Muerte en dos medias ruedas de ciempiés, cada una sobre su muerto (marcas 0 y 1). Marca 2: las
    mitades se desprenden, viajan y se cierran en el centro con un golpe de luz; la rueda gira. Marca 3: `remate`.
    `fotos_en`=(s, s): los retratos entran antes que las mitades (si la voz los nombra antes; sin él, el panel esperaba vacío)."""
    f = [_icono(izq, 380), _icono(der, 380)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5 if marcas else [.5, 1.6, 3.0, 4.8, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        v = _eo((dt - mk[2]) / 1.2)
        cxx, cy = M + w / 2, M + 380
        gol = math.exp(-((dt - mk[2] - 1.05) / .22) ** 2)
        giro = max(0.0, dt - mk[2] - 1.1) * .35
        for i, (x, col) in enumerate(((M + 270, MUERTE), (M + w - 270, (150, 176, 226)))):
            u = _eo((dt - (fotos_en[i] if fotos_en else mk[i])) / .7)
            if u <= 0:
                continue
            _halo(im, x, cy - 30, 300, col, 90 * u * (1 - .6 * v))
            _pon(im, _spr(f[i], .85 + .15 * u, 0, u, .55 * v), x, cy - 30)
            d = ImageDraw.Draw(im)
            _texto(d, (x, cy + 198), rotulos[i][0], fuente("b", 62), PERGAMINO, "mm", 255 * u)
            _texto(d, (x, cy + 250), rotulos[i][1], fuente("i", 46), col, "mm", 255 * u)
        if v >= 1:
            _halo(im, cxx, cy, 330 + 160 * gol, MUERTE, 130 + 110 * gol)
            d = ImageDraw.Draw(im)
        for i, x in enumerate((M + 270, M + w - 270)):
            u = _eo((dt - mk[i] - .3) / .8)
            if u <= 0:
                continue
            px = x + (cxx - x) * v
            ini = (math.pi / 2 if i == 0 else -math.pi / 2) + giro
            col = tuple(int(((198, 60, 50)[c]) * (1 - v) + MUERTE[c] * v) for c in range(3))
            _ciempies(d, px, cy - 30 * (1 - v) - 60 * math.sin(math.pi * v), 150 + 26 * v, ini, ini + math.pi * u, col, 255 * u, dt * 5, 18)
        _texto(d, (cxx, M + 660), centro, fuente("b", 56), (255, 226, 160), "mm", 255 * _eo((v - .9) / .1) * (1 - _eo((dt - mk[3]) / .4)))
        _remate(im, (cxx, M + 668), remate, 66, _eo((dt - mk[3] - .2) / .6), (255, 226, 190))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def alma_compartida(foto_a, foto_b, titulo="Dos cuerpos, un alma", nombres=("D", "Su hermano"), estado=("Despierto", "Dormido"),
                    corte="Un hermano muere", remate="El otro despierta", w=1640, h=740):
    """Dos retratos unidos por UNA sola llama. Marca 0: la llama vive en el primero. Marca 1: cruza al segundo y el primero se vuelve
    gris (nunca despiertos los dos). Marca 2 (`corte`): un tajo parte el primer retrato. Marca 3: la llama entera se queda en el
    segundo, que se enciende en rojo: `remate`."""
    f = [_icono(foto_a, 390), _icono(foto_b, 390)]

    def llama(im, x, y, t, k, col):
        _halo(im, x, y, 150 * k, col, 170)
        d = ImageDraw.Draw(im)
        for r, c, al in ((46, col, 150), (30, (255, 226, 170), 210), (15, (255, 252, 240), 255)):
            pts = []
            for q in range(22):
                a = q * 2 * math.pi / 22
                up = max(0.0, -math.sin(a))
                pts.append((x + math.cos(a) * r * k * (1 - .45 * up) + 5 * up * math.sin(t * 9 + r), y + math.sin(a) * r * k * (1 + 1.1 * up ** 2)))
            d.polygon(pts, fill=tuple(col if c is col else c) + (al,))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5 if marcas else [.5, 1.9, 3.6, 5.0, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        u = [_eo((dt - mk[k]) / .9) for k in range(4)]
        xa, xb, y = M + 300, M + w - 300, M + 320
        q = dt - mk[1]
        pos = 0.0 if q < 0 else _eo(q / .9)                          # 0 = en A, 1 = en B
        if q > 1.0 and u[2] <= 0:                                     # va y viene hasta el tajo
            pos = .5 + .5 * math.cos((q - 1.0) * 1.7)
        if u[2] > 0:
            pos = max(pos, u[3]) if u[3] > 0 else pos * (1 - u[2])
        for i, x in enumerate((xa, xb)):
            viv = (1 - pos) if i == 0 else pos
            if i == 0:
                viv *= 1 - u[3]
            _halo(im, x, y, 280, SANGRE if i and u[3] > .5 else ORO, 110 * viv)
            sp = _spr(f[i], .94 + .06 * viv, 0, a0 / 255, 1 - viv)
            if i == 0 and u[2] > 0:                                   # tajo: las dos mitades resbalan
                des = 26 * u[2]
                for s in (-1, 1):
                    mm = Image.new("L", sp.size, 0)
                    W_, H_ = sp.size
                    ImageDraw.Draw(mm).polygon([(0, 0), (W_, 0), (W_, H_ * .32), (0, H_ * .68)] if s < 0 else [(0, H_ * .68), (W_, H_ * .32), (W_, H_), (0, H_)], fill=255)
                    t_ = sp.copy()
                    t_.putalpha(Image.fromarray(np.minimum(np.array(sp.split()[3]), np.array(mm))))
                    _pon(im, t_, x + s * des * .7, y + s * des * .25)
                d = ImageDraw.Draw(im)
                fl = math.exp(-max(0, dt - mk[2]) * 5)
                d.line([(x - 220, y + 62 * 1.2), (x + 220, y - 62 * 1.2)], fill=(255, 226 - int(120 * (1 - fl)), 210 - int(150 * (1 - fl)), 235), width=int(5 + 12 * fl))
            else:
                _pon(im, sp, x, y)
            d = ImageDraw.Draw(im)
            _texto(d, (x, y + 238), nombres[i], fuente("b", 62), PERGAMINO, "mm", a0)
            txt = estado[0] if viv > .5 else estado[1]
            if i == 0 and u[2] > .3:
                txt = "Muerto"
            _texto(d, (x, y + 296), txt, fuente("i", 48), (255, 150, 130) if (i and u[3] > .5) or txt == "Muerto" else (ORO if viv > .5 else GRIS), "mm", a0)
        for x_ in (xa, xb):
            d.rectangle((x_ - 197, y - 197, x_ + 197, y + 197), outline=ORO_OSC + (int(a0 * (1 - u[2] if x_ == xa else 1)),), width=3)
        for k in range(28):                                           # hilo entre los dos cuerpos
            t = k / 27
            px, py = xa + 270 + (xb - xa - 540) * t, y - 70 * math.sin(math.pi * t) + 4 * math.sin(dt * 3 + k * .6)
            d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=ORO + (int(a0 * (.8 - .6 * u[2])),))
        t = pos
        lx, ly = xa + 262 + (xb - xa - 524) * t, y - 20 - 120 * math.sin(math.pi * t)
        llama(im, lx, ly, dt, _eo((dt - mk[0] + .3) / .6) * (1 + .3 * u[3]), (255, 150, 60) if u[3] < .5 else (236, 60, 50))
        _remate(im, (M + w / 2, y + 110), corte, 62, u[2] * (1 - _eo((dt - mk[3]) / .3)), (255, 200, 190))
        _remate(im, (M + w / 2, y + 110), remate, 66, u[3], (255, 200, 180))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def capas_sueno(fotos, rotulos, titulo="Dentro del sueño", remate="Alguien sigue muriendo", w=1640, h=740):
    """Marcos concéntricos en perspectiva, uno dentro de otro: cada marca CRUZA el marco y entra al siguiente (zoom continuo).
    `fotos`/`rotulos` = de fuera a dentro (la cama, el sueño, el dragón, el príncipe). La última marca: `remate`."""
    fs = []
    for r in fotos:
        i = Image.open(r).convert("RGB")
        k = max(900 / i.width, 506 / i.height)
        i = i.resize((int(i.width * k) + 1, int(i.height * k) + 1), Image.LANCZOS)
        x, y = (i.width - 900) // 2, int((i.height - 506) * .35)
        fs.append(i.crop((x, y, x + 900, y + 506)).convert("RGBA"))
    n = len(fs)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2) if marcas else [.4 + 1.6 * k for k in range(n + 1)] + [99, 99]
        im, M = _panel(w, h)
        a0 = 255 * _eo(dt / .4)
        prof = sum(_eo((dt - mk[k]) / 1.1) for k in range(1, n))       # 0 = primer marco a pantalla; k = dentro del k-ésimo
        cx, cy = M + w / 2, M + 390
        act = min(n - 1, int(prof + .5))
        lien = Image.new("RGBA", im.size, (0, 0, 0, 0))
        for k in range(n):
            e = (.36 ** (k - prof)) if k >= prof else 1 + (prof - k) * 1.5
            al = 1.0 if k >= prof else max(0.0, 1 - (prof - k) * 1.6)
            if e < .03 or al <= 0:
                continue
            W_, H_ = int(900 * e), int(506 * e)
            f = fs[k].resize((max(2, W_), max(2, H_)), Image.BILINEAR)
            if al < 1:
                f.putalpha(int(255 * al))
            _pon(lien, f, cx, cy + 14 * math.sin(dt * .9 + k) * (e < .9))
            d = ImageDraw.Draw(lien)
            y_ = cy + 14 * math.sin(dt * .9 + k) * (e < .9)
            d.rectangle((cx - W_ / 2, y_ - H_ / 2, cx + W_ / 2, y_ + H_ / 2), outline=(20, 16, 12, int(255 * al)), width=max(2, int(14 * min(1.4, e))))
            d.rectangle((cx - W_ / 2, y_ - H_ / 2, cx + W_ / 2, y_ + H_ / 2), outline=(ORO if k <= act else ORO_OSC) + (int(255 * al),), width=max(1, int(5 * min(1.4, e))))
        rec = Image.new("L", im.size, 0)
        ImageDraw.Draw(rec).rounded_rectangle((M + 10, M + 100, M + w - 10, M + h - 10), 20, fill=255)
        lien.putalpha(Image.fromarray(np.minimum(np.array(lien.split()[3]), np.array(rec))))
        im.alpha_composite(_spr(lien, 1, 0, a0 / 255))
        d = ImageDraw.Draw(im)
        for k in range(26):                                            # polvo de sueño que cae hacia dentro
            f = (dt * .22 + k * .137) % 1
            an = k * 2.399
            r = 760 * (1 - f)
            x, y = cx + math.cos(an) * r, cy + math.sin(an) * r * .42
            if M + 110 < y < M + h - 14 and M + 14 < x < M + w - 14:
                d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(236, 214, 160, int(190 * math.sin(math.pi * f) * a0 / 255)))
        _titulo_mg(d, M, w, titulo, a0)
        ul = _eo((dt - mk[n]) / .6)
        s = rotulos[act]
        lat = _eo((dt - mk[act] - .35) / .5)
        if lat > 0 and ul < 1:
            f_ = fuente("b", 58)
            an = d.textlength(s, font=f_)
            y = M + h - 66
            d.rounded_rectangle((cx - an / 2 - 34, y - 42, cx + an / 2 + 34, y + 42), 10, fill=(8, 7, 6, int(225 * lat * (1 - ul))), outline=ORO + (int(255 * lat * (1 - ul)),), width=3)
            _texto(d, (cx, y), s, f_, PERGAMINO, "mm", 255 * lat * (1 - ul))
        if ul > 0:
            y = M + h - 66
            d.rounded_rectangle((cx - 520, y - 46, cx + 520, y + 46), 10, fill=(8, 7, 6, int(230 * ul)))
            _remate(im, (cx, y), remate, 62, ul, (255, 214, 190))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn


def orden_corregido(icono, titulo="Lo que Fia le añade al mundo", rotulos=("El Anillo, roto", "Su runa", "La muerte vuelve"),
                    paleta=((246, 206, 120), (128, 108, 82)), remate="Para todos", w=1640, h=740):
    """El Anillo de Elden (arcos entrelazados) con una pieza que falta. Marca 0: se dibuja roto, dorado. Marca 1: baja la runa
    reparadora (ícono real) y encaja en el hueco. Marca 2: desde ahí una onda tiñe los arcos y el paisaje de abajo del oro al
    gris enfermo, y brotan raíces. Marca 3: `remate`."""
    ic = _icono(icono, 230)
    rng = np.random.RandomState(9)
    gente = [(-705 + k * 83 + rng.uniform(-18, 18), rng.uniform(.8, 1.12), rng.choice((-1, 1)), rng.uniform(0, 6)) for k in range(18)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 5 if marcas else [.5, 1.9, 3.4, 5.0, 99]
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .4)
        _titulo_mg(d, M, w, titulo, a0)
        u = [_eo((dt - mk[k]) / .9) for k in range(4)]
        cx, cy = M + w * .33, M + 340
        onda = _eo((dt - mk[2]) / 2.2) * 1500 if u[2] > 0 else 0
        def tono(x, y):
            m = max(0.0, min(1.0, (onda - math.hypot(x - cx, y - (cy + 60))) / 160 + .0))
            return tuple(int(paleta[0][c] * (1 - m) + paleta[1][c] * m) for c in range(3))
        _halo(im, cx, cy, 420, tono(cx, cy), 95 * u[0])
        d = ImageDraw.Draw(im)
        arcos = [(cx, cy - 92, 150, 0, 360), (cx - 82, cy + 40, 150, 0, 360), (cx + 82, cy + 40, 150, 0, 360), (cx, cy - 10, 232, 200, 520)]
        for ax, ay, r, g0, g1 in arcos:
            N = 90
            for k in range(int(N * u[0])):
                a, b = (math.radians(g0 + (g1 - g0) * q / N) for q in (k, k + 1))
                p, q_ = (ax + math.cos(a) * r, ay + math.sin(a) * r), (ax + math.cos(b) * r, ay + math.sin(b) * r)
                hueco = math.hypot(p[0] - cx, p[1] - (cy + 60)) < 96
                if hueco:
                    continue
                c = tono(*p)
                d.line([p, q_], fill=tuple(int(v * .45) for v in c) + (255,), width=17)
                d.line([p, q_], fill=c + (255,), width=9)
        tr = tono(cx, cy + 200)
        d.line([(cx, cy + 156), (cx, cy + 156 + 130 * u[0])], fill=tr + (int(255 * u[0]),), width=11)
        if u[0] > 0 and u[1] < 1:                                       # el hueco late
            la = .5 + .5 * math.sin(dt * 6)
            d.ellipse((cx - 92, cy - 32, cx + 92, cy + 152), outline=(255, 120, 96, int((90 + 150 * la) * (1 - u[1]) * u[0])), width=5)
        if u[1] > 0:
            y = cy + 60 - 330 * (1 - u[1])
            _halo(im, cx, y, 190, (226, 220, 206), 120 * u[1])
            _pon(im, _spr(ic, 1.5 - .5 * u[1], 60 * (1 - u[1]) + dt * 6, u[1]), cx, y)
            d = ImageDraw.Draw(im)
        hor = M + h - 22                                                 # los muertos tendidos se ponen de pie al paso de la onda
        for gx, ge, lado, fa in gente:
            bx = M + w / 2 + gx
            b = _eo((onda - abs(bx - cx) - 260) / 420)
            an = math.radians(86 * (1 - b)) * lado + (.05 * math.sin(dt * 1.6 + fa) if b >= 1 else 0)
            ca, sa = math.cos(an), math.sin(an)
            c_ = tuple(int((52, 46, 40)[j] * (1 - b) + (150, 128, 98)[j] * b) for j in range(3)) + (int(255 * u[0]),)
            gir = lambda q: (bx + (q[0] * ca - q[1] * sa) * ge, hor - 8 * (1 - b) + (q[0] * sa + q[1] * ca) * ge)
            d.polygon([gir(q) for q in ((-15, 0), (-8, -40), (-19, -78), (-10, -92), (10, -92), (19, -78), (8, -40), (15, 0), (4, 0), (0, -34), (-4, 0))], fill=c_)
            hx, hy = gir((0, -106))
            d.ellipse((hx - 12 * ge, hy - 13 * ge, hx + 12 * ge, hy + 13 * ge), fill=c_)
            if b > .8:                                                   # brasa en los ojos
                for o in (-4, 4):
                    ex, ey = gir((o, -107))
                    d.ellipse((ex - 2.4, ey - 2.4, ex + 2.4, ey + 2.4), fill=(255, 190, 90, int(255 * (b - .8) * 5)))
        for k, r in enumerate(rotulos):
            _texto(d, (M + w * .60, M + 190 + 96 * k), r, fuente("b", 62), (PERGAMINO, (255, 226, 160), (206, 180, 140))[k], "lm", 255 * u[k])
        _remate(im, (M + w * .74, M + 520), remate, 82, u[3], (255, 214, 190))
        return _bgra(im, min(_eo(dt / .35), (dur - dt) / .4))
    return fn
