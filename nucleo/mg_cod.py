# -*- coding: utf-8 -*-
"""MOTION GRAPHICS TRANSLÚCIDOS con la interfaz de CALL OF DUTY: MODERN WARFARE (Expediente 141; primer uso `cod_mw4_secretos`,
2-nov-2026). Regla de canal: fichas translúcidas con la interfaz de CADA juego, nunca carteles opacos que tapen el video.
La interfaz aquí es la del reboot de Modern Warfare (2019-2026):
  - texto TÁCTICO en condensada (Bahnschrift) blanca, acentos ÁMBAR (marcadores de objetivo) y verde de visión nocturna;
  - paneles de cristal oscuro con esquinas en ESCUADRA (no cajas cerradas), líneas finas y retícula de escaneo;
  - la ENTRADA DE MISIÓN de la saga: líneas que se escriben letra a letra en monoespaciada con el cursor que parpadea
    (lugar, hora, nombre) — aquí es el rótulo de cada puesto con su número de expediente;
  - el sello rojo CLASIFICADO del canal (Expediente 141).
    import mg_cod as C
  ficha(titulo, texto, tipo)          panel táctico: cabecera ámbar en mono, título, texto que se escribe; *x* = ámbar
  puesto(num, titulo, sub)            entrada de misión: «EXPEDIENTE 25/25», título y misión/lugar con cursor
  fallida(titulo, motivo)             pantalla de MISIÓN FALLIDA: viñeta roja, título y el motivo del juego
  logro(nombre, desc)                 aviso de LOGRO DESBLOQUEADO (arriba, compacto)
  radio(indicativo, texto, origen)    transmisión de radio con onda que vibra
  codigo(digitos, titulo)             teclado de la caja fuerte: los dígitos entran uno por marca (o solos)
  sello(texto, sub)                   sello rojo CLASIFICADO que cae y se estampa
  linea(titulo, hitos)                línea de tiempo con años; un hito por marca; el último en ámbar
  espejo(titulo, izq, der, centro)    dos columnas enfrentadas (2007 | 2026) con un vínculo al centro; una columna por marca
  balanza(titulo, filas)              «lo que se permite / lo que se castiga»: filas con ✓ verde o ✗ rojo; una por marca
  fusion(izq, der, resultado)         (13-nov-2026, cod_mandela2) DOS RECUERDOS REALES que se funden en uno FALSO: dos tarjetas
                                      con su imagen se acercan (marca 0, marca 1), chocan con un fallo de señal (marca 2) y queda
                                      una sola tarjeta «TU MEMORIA» con el recuerdo mezclado tachado en rojo
  pegatina(ruta, titulo, tam)         imagen REAL con borde blanco; nombre en placa táctica con filo ámbar
  acta(nombre, foto, filas, estado)   (17-nov-2026, cod_villanos) ACTA DE DEFUNCIÓN: retrato con la cara visible + filas
                                      (CAUSA/AUTOR/LUGAR…) una por marca; la marca n+1 estampa «MUERTE CONFIRMADA» (X roja, retrato
                                      a B/N) | «SOBREVIVIÓ» | «DEPENDE DEL FINAL» | «SIN CUERPO»
  bajas(sagas, tachados, foco)        (17-nov-2026) TABLERO DE BAJAS por saga: retratos en columnas; los ya muertos en B/N con
                                      X; el `foco` en ámbar recibe su X en la marca 0 (abre cada puesto de una lista de villanos)
  placa(nombre, lineas, estado)       (24-nov-2026, cod_protagonistas) PLACA DE IDENTIFICACIÓN metálica con cadena: el nombre y
                                      las `lineas` se graban una por marca; la marca n+1 estampa el estado (vivo | kia | mia |
                                      depende | retcon | vuelve | desconocido | retirado | preso)
  servicio(nombre, foto, filas)       (24-nov-2026) HOJA DE SERVICIO: retrato + una fila por juego (juego, año, estado, nota) con
                                      píldora de color; la última fila (el destino final) en ámbar
  borrado(nombre, foto, juego, motivo, estado)  (29-nov-2026, cod_zombies_eliminado) ARCHIVO RECUPERADO: imagen real con
                                      fallo de senal, nombre/juego escritos; marca 0 = SELLO (eliminado | cancelado | vetado |
                                      recortado | sin_usar | cambiado | rescatado | custom; rojo -> imagen a B/N), marca 1 = motivo
  carpeta(ruta, archivos, resalta)    (29-nov-2026) EXPLORADOR DE ARCHIVOS del juego: filas (nombre, tamano, etiqueta) con icono
                                      de extension, una por marca; las resaltadas en ambar con etiqueta roja; `nota` al final
  --- 3-dic-2026, cod_villanos_zombies (R48; cuadros de prueba en videos/cod_villanos_zombies/previews/anim_nueva_*.jpg):
  misteriosa(tiradas, thundergun, oso) LA CAJA MISTERIOSA REPARTE FINALES (panel de esquina): la Caja cae y abre, haz blanco
                                      frío, ruleta de 4 siluetas y la tarjeta de cada villano cae en su marca; efectos eter |
                                      chip | traga | bufanda; el osito se ríe y la Caja se va
  bobina(atrapados, quien, dueno, modo) BOBINA DE CINE Y FRASCO DE ALMAS: los retratos entran como fotogramas en la tira y el
                                      frasco se llena; sello «ATRAPADOS N»; modo="banda" = tira horizontal baja (y≈.80)
  remitente(carta, firma, firma_real, autor, foto, de, para, …) CARTA EN BOLSA DE PRUEBAS: la firma de quien «escribe» se
                                      tacha y se revela el AUTOR REAL (retrato), línea al retrato verdadero, noches que pasan
                                      (`horas`) y remate; pastilla RECREACIÓN siempre visible
  rastreo(cuerpos, salvas, testigo, cuenta) PANEL DE TRAYECTORIAS: salvas de cohetes entre dos cuerpos (Luna ⇄ Tierra) con
                                      su juego/portada y caras; la 2.ª salva es el REFLEJO invertido; testigo con piloto
                                      «● AL AIRE» y cuenta atrás congelada; rebobinado VHS; acaba en minimapa sobre el clip
  operador(nombre, foto, restos_cuadro, resto, …) DE RESTOS A OPERADOR: escuadras ámbar sobre lo que queda (sombrero, gafas)
                                      en el cuadro real, sello gris de ARCHIVO, fundición hacia abajo con gotas, tarjeta del
                                      cameo, menú de OPERADORES con la tile NUEVA, barra de vida de jefe y línea de desbloqueo
  sensor(titulo, sujetos, pasos, modo, inicio) SENSOR DE LATIDOS CON PORTAL: abanico de fósforo con barrido, portal ámbar y
                                      franja «al otro lado»; camafeos con cara; interruptor del PROYECTOR; pasos aparece/entra/
                                      sale/queda/objeto/cruza/aviso/apaga/cara/rotulo/destella; modos vivo | registro |
                                      emergencia; el ÚNICO con apagón CRT + clic + «SEÑAL PERDIDA» (velo .65 a cuadro entero)
  --- 9-dic-2026, cod_bo3_cortado (R48; hoja de prueba videos/cod_bo3_cortado/previews/anim_nueva_hoja.jpg):
  nota_dev(titulo, lineas, dlc, resalta, sello) DOCUMENTO INTERNO FILTRADO rehecho: hoja de papel que sube, líneas a máquina
                                      una por marca, MARCADOR amarillo en las `resalta`, sello rojo CORTADO en la marca n
  calendario(total, cats, juego_final) CALENDARIO MAYA de piedra: anillo de gemas que se enciende por categoría (una por marca)
                                      con contador; la última marca lo apaga con grietas y «EN EL JUEGO: 0»
  ensamblaje(piezas, combustible)     EL TRAJE SE ARMA SOBRE TI: silueta en una estación con haz; casco/peto/brazo/hombro caen
                                      del cielo uno por marca y encajan; barra de combustible; pastilla RECREACIÓN
  afinidad(foto, nombres)             DOS ARMAS VIVAS: canto de apareamiento (ondas), ataque combinado (haces + estallido) y
                                      LUTO (portador tachado a B/N, corazón gris que late)
  --- 12-dic-2026, cod_mitos_zombies (R48):
  poligrafo(afirmacion, veredicto)    POLÍGRAFO DEL MITO: el mito se escribe arriba; tira de papel que corre con 3 plumillas;
                                      marca 1 = pico rojo con sacudida; marca 2 = sello FALSO | CIERTO | A MEDIAS
  rumor(versiones, remate)            EL RUMOR DE BOCA EN BOCA: globos (emisor, texto) en zigzag, cada uno más grande y torcido,
                                      líneas discontinuas, contador «VECES CONTADO»; la marca n estampa MITO
  pruebas(titulo, intentos, exitos)   BANCO DE PRUEBAS: rejilla de casillas ✗/✓ que se llena a toda prisa, contadores
                                      INTENTOS/ÉXITOS; marca 1 = «RESULTADO: x DE n» + nota
  meta_subs(actual, meta, boton)      META DE SUSCRIPTORES: barra que se llena con contador, «FALTAN N» latiendo en ámbar y
                                      botón SUSCRIBIRSE que se pulsa en la marca 1 (+1)
  --- 18-dic-2026, cod_cambios_zombies (R48):
  comparador(antes, despues, ea, ed, titulo, circulos, cambio, foco_a, foco_d) ANTES · DESPUÉS: dos cuadros REALES del juego
                                      con cortinilla que barre; marca 1 = cambio a la versión nueva; círculos rojos sobre lo que
                                      cambió y píldora `cambio`; etiquetas de versión en cada lado
  parche(juego, lineas, version, titulo, sello) NOTAS DEL PARCHE: hoja de changelog con versión a → b, líneas en diff
                                      (− tachado rojo, + verde) una por marca y sello NADIE LO ANUNCIÓ
  onda(audio_antes, desde, dura, ...) LO QUE SE OYE vs LO QUE CALLA: forma de onda real del audio citado que se dibuja, y la
                                      versión muda como línea plana; para citas de audio (los personajes que hablan / callan)
  --- 22-dic-2026, cod_easter_eggs (R48):
  dias(n, juego, titulo, record, sello) CACERÍA EN DÍAS: casillas-día que se tachan en rojo con contador «DÍA k»; la n se
                                      pone verde y cae `sello`; `record` = bandera ámbar del récord anterior sobre su casilla
  escuadra(obligatorios, titulo, nota) LA ESCUADRA OBLIGATORIA: 4 siluetas que se encienden una por marca, «k/4» y un
                                      soldado SOLO tachado («SOLO: NO»)
  rondas(meta, cuelgue, ...)          LA RONDA IMPOSIBLE: número rojo sangre que sube, se cuelga en `cuelgue` (imagen rajada +
                                      ventana ERROR), marca 1 = reintento hasta `meta` y sello verde
  anulado(titulo, frase, sub)         EL TROFEO QUE SE DEVUELVE: banda dorada «PRIMERO DEL MUNDO» con laurel; marca 1 = tachón
                                      rojo, el oro se apaga a gris y se escribe la frase
  --- 25-dic-2026, cod_perturbadores (R48):
  linterna(ruta, foco, etiqueta, sub, recorrido) LA LINTERNA (1920x1080, x=.5 y=.5): captura real casi negra, un haz la barre y en la
                                      marca 1 se clava en `foco`, con corchete y placa
  cinta(titulo, lineas, origen)       MAGNETÓFONO de bobinas que giran, vúmetros y onda; `lineas` = (original, traducción) por marca
  censurado(titulo, campos, foto, sello) INFORME a máquina con barras negras que se ARRANCAN una por marca
  ciclo(pasos, titulo, remate)        RUEDA que enciende un paso por marca y en la marca n da la vuelta y vuelve a empezar
  pulso(titulo, estado_vivo, estado_fin, sub) MONITOR CARDIACO; marca 1 = línea plana roja
  --- 29-dic-2026, cod_prohibidos (R48):
  limite(titulo, cuenta, orden, sub)  FUERA DEL ÁREA DE COMBATE (1920x1080 sobre el clip): borde rojo con estática, banda con cuenta
                                      atrás; marca 1 = cero → `titulo`
  atraviesa(delante, detras, etiqueta, sub) ATRAVESAR LA PARED (1920x1080): lo que ves jugando se vuelve malla (marca 0) y la cámara
                                      la cruza (marca 1) hasta lo que hay detrás; las dos imágenes REALES del mismo sitio
  corte(capas, titulo, foco, sello)   CORTE DEL SUELO: una sonda baja una capa por marca hasta la prohibida (en rojo) y cae el sello
  acceso(lugar, motivo, intentos, concedido) LECTOR DE TARJETA: ACCESO DENEGADO por marca; con `concedido`, la última en verde
  --- 31-dic-2026, cod_armas_secretas (R48): en `mg_cod_armas.py` (forja, banco, leet, coordenadas, microondas)
Probar SIEMPRE con una hoja de cuadros antes de `fx`.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import mg_gaming as G

BLANCO, HUESO = (244, 244, 238), (214, 210, 196)
AMBAR, VERDE, ROJO = (246, 190, 52), (130, 255, 150), (226, 54, 46)
GRIS, OSCURO = (150, 156, 160), (8, 11, 12)
_fc = {}
_eo, _reb, _escala = G._eo, G._reb, G._escala
_D = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
_F = {"b": "C:/Windows/Fonts/bahnschrift.ttf", "m": "C:/Windows/Fonts/consola.ttf", "mb": "C:/Windows/Fonts/consolab.ttf",
      "i": "C:/Windows/Fonts/impact.ttf"}


def fuente(estilo, tam, peso=None):
    """«b» Bahnschrift (variable: peso 'Bold'/'SemiBold'/'Condensed Bold'), «m» Consolas, «mb» Consolas negrita, «i» Impact."""
    k = (estilo, int(tam), peso)
    if k not in _fc:
        f = ImageFont.truetype(_F[estilo], int(tam))
        if estilo == "b":
            try:
                f.set_variation_by_name(peso or "SemiBold Condensed")
            except Exception:
                pass
        _fc[k] = f
    return _fc[k]


def _bgra(im, alfa=1.0):
    return G._bgra(im, max(0.0, min(1.0, alfa)))


def _ancho(s, f):
    return _D.textlength(s.replace("*", ""), font=f)


def _txt(d, xy, s, f, color, ancla="la", alfa=255, track=0):
    a = int(max(0, min(255, alfa)))
    if a <= 0 or not s:
        return
    if track:
        x = xy[0]
        tot = sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1)
        if ancla[0] == "m":
            x -= tot / 2
        elif ancla[0] == "r":
            x -= tot
        for c in s:
            _txt(d, (x, xy[1]), c, f, color, "l" + ancla[1], alfa)
            x += d.textlength(c, font=f) + track
        return
    d.text((xy[0] + 2, xy[1] + 2), s, font=f, fill=(0, 0, 0, int(a * .6)), anchor=ancla)
    d.text(xy, s, font=f, fill=tuple(color) + (a,), anchor=ancla)


def ajustar(s, estilo, tam, ancho, minimo=14, peso=None):
    while tam > minimo and _ancho(s, fuente(estilo, tam, peso)) > ancho:
        tam -= 1
    return fuente(estilo, tam, peso)


def caja(s, estilo, tam, ancho, alto=10_000, interlinea=1.3, minimo=16, max_lineas=7, peso=None):
    while True:
        f = fuente(estilo, tam, peso)
        ls = G._partir(_D, s, f, ancho)
        lh = tam * interlinea
        if (len(ls) * lh <= alto and len(ls) <= max_lineas and max(_ancho(x, f) for x in ls) <= ancho) or tam <= minimo:
            return f, ls, lh
        tam -= 1


def _cristal(w, h, M=40, alfa=.62):
    """Panel de cristal oscuro (borde difuminado) con retícula de escaneo muy tenue."""
    im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    alfa = max(alfa, .86)                                 # §R72 (23-dic): placa casi opaca, se lee sobre cualquier clip
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rectangle((M, M, M + w, M + h), fill=int(255 * alfa))
    m = m.filter(ImageFilter.GaussianBlur(9))
    capa = Image.new("RGBA", im.size, OSCURO + (255,))
    capa.putalpha(m)
    im.alpha_composite(capa)
    d = ImageDraw.Draw(im)
    for y in range(M + 4, M + h, 4):                       # líneas de escaneo
        d.line([(M, y), (M + w, y)], fill=(255, 255, 255, 7))
    return im, M


def _escuadras(d, x0, y0, x1, y1, alfa=255, L=34, color=BLANCO, ancho=3):
    """Las cuatro esquinas en escuadra (marco de retícula), sin cerrar la caja."""
    a = int(alfa)
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line([(x, y), (x + sx * L, y)], fill=color + (a,), width=ancho)
        d.line([(x, y), (x, y + sy * L)], fill=color + (a,), width=ancho)


def _rica(d, x, y, s, f, color, resalte, alfa, ancla="l", hasta=None):
    """Línea con *resaltado*; `hasta` = caracteres visibles (máquina de escribir)."""
    trozos = s.split("*")
    tot = sum(d.textlength(t, font=f) for t in trozos)
    if ancla == "m":
        x -= tot / 2
    vis = 10 ** 9 if hasta is None else hasta
    for k, t in enumerate(trozos):
        if vis <= 0:
            break
        t2 = t[:max(0, int(vis))]
        if t2:
            _txt(d, (x, y), t2, f, resalte if k % 2 else color, "lm", alfa)
        x += d.textlength(t, font=f)
        vis -= len(t)


def _salida(im, dt, dur, abre=.28):
    """Entrada táctica: el panel se despliega en horizontal desde el centro con un parpadeo; salida con fundido."""
    u = _eo(dt / abre)
    if u < 1:
        W, H = im.size
        w = max(2, int(W * (.08 + .92 * u)))
        p = im.resize((w, H), Image.BICUBIC)
        out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        out.alpha_composite(p, ((W - w) // 2, 0))
        im = out
    parp = .55 if .12 < dt < .17 else 1.0
    return _bgra(im, min(_eo(dt / .15), (dur - dt) / .35) * parp)


def _cursor(dt):
    return (dt * 2.2) % 1 < .55


# ------------------------------------------------------------------ ficha = panel táctico de intel
def ficha(titulo, texto, tipo=None, ancho=880, vel=60):
    """Panel táctico: cabecera ámbar en monoespaciada (`tipo`, p. ej. «INTEL / CAMPAÑA»), título en condensada blanca
    con barra ámbar, y el texto que se ESCRIBE letra a letra. *x* = ámbar."""
    in_w = ancho - 2 * 44
    fcab = fuente("mb", 24)
    ft = ajustar(titulo.upper(), "b", 46, in_w, peso="Bold Condensed")
    fx, ls, lh = caja(texto, "b", 34, in_w, max_lineas=7, peso="SemiLight Condensed")
    h = int(30 + 34 + 56 + 22 + lh * len(ls) + 34)
    base, M = _cristal(ancho, h)
    letras = [len(x.replace("*", "")) for x in ls]
    cab = (tipo or "INTEL / EXPEDIENTE 141").upper()

    def fn(dt, dur, marcas):
        im = base.copy()
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + ancho, M + h, 230 * _eo(dt / .3))
        x = M + 44
        y = M + 34
        d.rectangle((x, y - 12, x + 10, y + 12), fill=AMBAR + (int(255 * _eo((dt - .1) / .2)),))
        cab_vis = cab[:int(max(0, (dt - .15) * 70))]
        _txt(d, (x + 22, y), cab_vis + ("_" if _cursor(dt) and len(cab_vis) < len(cab) else ""), fcab, AMBAR, "lm", 255)
        y += 52
        _txt(d, (x, y), titulo.upper(), ft, BLANCO, "lm", 255 * _eo((dt - .25) / .3), track=1)
        y += 36
        k = _eo((dt - .3) / .4)
        d.line([(x, y), (x + in_w * k, y)], fill=AMBAR + (200,), width=2)
        y += 22 + lh / 2
        quedan = max(0.0, (dt - .45) * vel)
        for ln, n in zip(ls, letras):
            _rica(d, x, y, ln, fx, HUESO, AMBAR, 255, "l", hasta=quedan)
            quedan -= n
            y += lh
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ puesto = entrada de misión
def puesto(num, titulo, sub=None, total=25):
    """Entrada de misión de Modern Warfare: tres líneas que se escriben en monoespaciada con el cursor que parpadea
    («EXPEDIENTE 25/25», el título grande en condensada, y `sub` = misión / lugar), sobre una franja de cristal."""
    w = 1300
    l1 = f"EXPEDIENTE {num:02d}/{total}"
    f1 = fuente("mb", 34)
    f2 = ajustar(titulo.upper(), "b", 92, w - 120, peso="Bold Condensed")
    f3 = ajustar(sub or "", "m", 32, w - 120)
    h = 250 if sub else 200

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.55)
        d = ImageDraw.Draw(im)
        x = M + 60
        d.rectangle((M + 24, M + 34, M + 30, M + h - 34), fill=AMBAR + (int(255 * _eo(dt / .3)),))
        v1 = l1[:int(max(0, dt * 40))]
        _txt(d, (x, M + 52), v1, f1, AMBAR, "lm", 255, track=3)
        t2 = max(0.0, dt - .35)
        v2 = titulo.upper()[:int(t2 * 34)]
        _txt(d, (x, M + 128), v2, f2, BLANCO, "lm", 255, track=2)
        fin = len(v2) >= len(titulo)
        if sub:
            t3 = max(0.0, dt - .35 - len(titulo) / 34 - .1)
            v3 = sub[:int(t3 * 45)]
            _txt(d, (x, M + 206), v3, f3, HUESO, "lm", 235)
            yc, fc, vv = M + 206, f3, v3
            fin = len(v3) >= len(sub)
        else:
            yc, fc, vv = M + 128, f2, v2
        if _cursor(dt) and dt < dur - .5:
            cx = x + d.textlength(vv, font=fc) + (6 if fc is f3 else 2 * len(vv) + 10)
            d.rectangle((cx, yc - fc.size * .38, cx + fc.size * .45, yc + fc.size * .38), fill=AMBAR + (220 if fin else 255,))
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .45))
    return fn


# ------------------------------------------------------------------ misión fallida
def fallida(titulo="MISIÓN FALLIDA", motivo="", w=1920, h=1080):
    """Pantalla de MISIÓN FALLIDA a cuadro entero: viñeta roja que late, el título que entra con desenfoque y el motivo del
    juego que se escribe debajo. Se usa con x=.5, y=.5 (tipo mg) o como pantalla."""
    vig = Image.new("L", (w, h), 0)
    dv = ImageDraw.Draw(vig)
    for i in range(24):
        k = i / 24
        dv.rectangle((w * k * .32, h * k * .32, w * (1 - k * .32), h * (1 - k * .32)), fill=int(210 * (1 - k) ** 1.6))
    vig = vig.filter(ImageFilter.GaussianBlur(60))
    ft = ajustar(titulo.upper(), "b", 150, w - 300, peso="Bold Condensed")
    fm, ls, lh = caja(motivo.upper(), "m", 40, w - 520, max_lineas=3)

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        lat = .8 + .2 * math.sin(dt * 5)
        capa = Image.new("RGBA", (w, h), (120, 0, 0, 255))
        capa.putalpha(vig.point(lambda p: int(p * lat * _eo(dt / .5))))
        im.alpha_composite(capa)
        fondo = Image.new("RGBA", (w, h), (0, 0, 0, int(95 * _eo(dt / .5))))
        im.alpha_composite(fondo)
        t = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(t)
        u = _eo((dt - .15) / .5)
        _txt(d, (w / 2, h * .44), titulo.upper(), ft, BLANCO, "mm", 255 * u, track=int(30 * (1 - u)) + 4)
        d.line([(w / 2 - 360 * u, h * .44 + 92), (w / 2 + 360 * u, h * .44 + 92)], fill=ROJO + (230,), width=3)
        quedan = max(0.0, (dt - .8) * 55)
        y = h * .44 + 150
        for ln in ls:
            vis = ln[:int(quedan)]
            _txt(d, (w / 2, y), vis, fm, HUESO, "mm", 240)
            quedan -= len(ln)
            y += lh
        if u < 1:
            t = t.filter(ImageFilter.GaussianBlur(10 * (1 - u)))
        im.alpha_composite(t)
        return _bgra(im, min(1.0, (dur - dt) / .4))
    return fn


# ------------------------------------------------------------------ logro desbloqueado
def logro(nombre, desc="", icono=None, w=760):
    """Aviso de LOGRO DESBLOQUEADO: placa compacta con un trofeo (o `icono` = ruta de imagen), que entra deslizando."""
    h = 150
    fl = fuente("mb", 24)
    fn_ = ajustar(nombre.upper(), "b", 48, w - 210, peso="Bold Condensed")
    fd = ajustar(desc, "b", 34, w - 210, peso="SemiBold Condensed") if desc else None
    ico = None
    if icono:
        ico = Image.open(icono).convert("RGBA")
        ico.thumbnail((104, 104))

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, M=30, alfa=.72)
        d = ImageDraw.Draw(im)
        d.rectangle((M, M, M + 8, M + h), fill=AMBAR + (255,))
        cx, cy = M + 90, M + h / 2
        if ico is not None:
            im.alpha_composite(ico, (int(cx - ico.width / 2), int(cy - ico.height / 2)))
        else:                                                          # copa de trofeo dibujada
            g = _reb((dt - .2) / .5)
            r = 34 * g
            d.pieslice((cx - r, cy - r * 1.2, cx + r, cy + r * .8), 0, 180, fill=AMBAR + (255,))
            d.rectangle((cx - r, cy - r * 1.2, cx + r, cy - r * .2), fill=AMBAR + (255,))
            d.rectangle((cx - 5 * g, cy + r * .7, cx + 5 * g, cy + r * 1.1), fill=AMBAR + (255,))
            d.rectangle((cx - 20 * g, cy + r * 1.1, cx + 20 * g, cy + r * 1.3), fill=AMBAR + (255,))
        x = M + 170
        _txt(d, (x, M + 34), "LOGRO DESBLOQUEADO", fl, AMBAR, "lm", 255 * _eo((dt - .2) / .3), track=2)
        _txt(d, (x, M + 82), nombre.upper(), fn_, BLANCO, "lm", 255 * _eo((dt - .35) / .3))
        if fd:
            _txt(d, (x, M + 122), desc, fd, HUESO, "lm", 230 * _eo((dt - .5) / .3))
        u = _eo(dt / .35)
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        out.alpha_composite(im, (int(-120 * (1 - u)), 0))
        return _bgra(out, min(u, (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ radio
def radio(indicativo, texto="", origen="RADIO / CANAL TÁCTICO", w=900):
    """Transmisión de radio: indicativo grande en verde de visión nocturna, onda que vibra mientras «habla», texto debajo."""
    h = 220 if texto else 170
    fo = fuente("mb", 22)
    fi = ajustar(indicativo.upper(), "b", 68, w - 420 - 3 * len(indicativo), peso="Bold Condensed")   # deja sitio a la onda
    # (29-nov-2026; 3-dic: descuenta también el track=2 de cada letra, que `ajustar` no mide y hacía tocar la onda)
    ft = ajustar(texto, "b", 32, w - 120, peso="Light Condensed") if texto else None
    rng = np.random.default_rng(len(indicativo))
    fases = rng.uniform(0, 6.28, 64)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.64)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 200, L=26, color=VERDE, ancho=2)
        x = M + 48
        on = (dt * 3) % 1 < .6
        d.ellipse((x, M + 30, x + 14, M + 44), fill=(ROJO if on else GRIS) + (255,))
        _txt(d, (x + 28, M + 37), origen, fo, VERDE, "lm", 230)
        _txt(d, (x, M + 100), indicativo.upper(), fi, VERDE, "lm", 255 * _eo((dt - .15) / .3), track=2)
        x0, x1, yc = M + w - 330, M + w - 50, M + 100
        n = 48
        for i in range(n):
            amp = (8 + 30 * abs(math.sin(dt * 9 + fases[i]))) * _eo((dt - .2) / .3) * (.25 + .75 * math.sin(math.pi * i / n))
            xx = x0 + (x1 - x0) * i / n
            d.line([(xx, yc - amp), (xx, yc + amp)], fill=VERDE + (210,), width=3)
        if ft:
            _txt(d, (x, M + 168), texto, ft, HUESO, "lm", 240 * _eo((dt - .4) / .3))
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ código de la caja fuerte
def codigo(digitos, titulo="CÓDIGO", sub=None, w=None):
    """Teclado de caja fuerte: casillas vacías; cada dígito entra en su marca (o cada 0,45 s) con destello ámbar; al
    completarse, «ACCESO CONCEDIDO» en verde."""
    n = len(digitos)
    L = 140
    w = w or max(620, n * (L + 26) + 120)
    h = 380 if sub else 330
    ft = ajustar(titulo.upper(), "mb", 30, w - 80)
    fdg = fuente("b", 110, "Bold Condensed")
    fs = fuente("mb", 26)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.66)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + w / 2, M + 44), titulo.upper(), ft, AMBAR, "mm", 255, track=3)
        mk = list(marcas or [.5 + .45 * i for i in range(n)])
        while len(mk) < n:
            mk.append(mk[-1] + .45)
        x0 = M + (w - (n * L + (n - 1) * 26)) / 2
        for i, c in enumerate(digitos):
            bx, by = x0 + i * (L + 26), M + 84
            entra = dt >= mk[i]
            d.rectangle((bx, by, bx + L, by + L + 20), outline=(AMBAR if entra else GRIS) + (255,), width=3,
                        fill=(255, 255, 255, 14))
            if entra:
                k = _eo((dt - mk[i]) / .25)
                _txt(d, (bx + L / 2, by + (L + 20) / 2), c, fdg, BLANCO, "mm", 255 * k)
                if dt - mk[i] < .2:
                    d.rectangle((bx, by, bx + L, by + L + 20), fill=AMBAR + (int(110 * (1 - (dt - mk[i]) / .2)),))
        if dt > mk[-1] + .5:
            _txt(d, (M + w / 2, M + h - 52 - (34 if sub else 0)), "ACCESO CONCEDIDO", fs, VERDE, "mm",
                 255 * _eo((dt - mk[-1] - .5) / .3), track=4)
        if sub:
            _txt(d, (M + w / 2, M + h - 40), sub, fs, HUESO, "mm", 220)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ sello CLASIFICADO
def sello(texto="CLASIFICADO", sub="EXPEDIENTE 141", giro=-8, placa=False):
    """Sello rojo que cae grande y se estampa (rebote + sacudida); textura gastada.
    `placa=True` (26-dic, §R72): fondo oscuro casi opaco, subtítulo claro y ancho que respeta el subtítulo: se lee sobre cualquier clip."""
    f1 = fuente("i", 150)
    f2 = fuente("mb", 50 if placa else 46)
    W = int(max(_ancho(texto, f1) + 140, _ancho(sub, f2) + 110 if placa and sub else 0))
    H = 300
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    if placa:
        d.rectangle((4, 4, W - 4, H - 4), fill=(14, 12, 12, 236))
    d.rectangle((10, 10, W - 10, H - 10), outline=ROJO + (255,), width=12)
    d.rectangle((28, 28, W - 28, H - 28), outline=ROJO + (255,), width=4)
    d.text((W / 2, H * .42), texto, font=f1, fill=ROJO + (255,), anchor="mm")
    d.text((W / 2, H * .80), sub, font=f2, fill=((240, 234, 220) if placa else ROJO) + (255,), anchor="mm")
    a = np.array(base)
    rng = np.random.default_rng(141)
    ruido = rng.random(a.shape[:2])
    a[..., 3] = (a[..., 3] * np.where(ruido < (.03 if placa else .10), .35, 1.0)).astype(np.uint8)        # tinta gastada
    base = Image.fromarray(a).rotate(giro, resample=Image.BICUBIC, expand=True)

    def fn(dt, dur, marcas):
        u = _eo(dt / .22)
        s = 2.4 - 1.4 * u
        if dt > .22:
            s = 1 + .04 * math.exp(-(dt - .22) * 10) * math.sin((dt - .22) * 40)
        im = base.resize((max(2, int(base.width * s)), max(2, int(base.height * s))), Image.BICUBIC)
        return _bgra(im, min(u, (dur - dt) / .4) * .92)
    return fn


# ------------------------------------------------------------------ línea de tiempo
def linea(titulo, hitos, w=1700, h=430):
    """hitos = [(año, juego, frase)]; marca k = el hito k: punto que se enciende y su texto; el último en ámbar."""
    n = len(hitos)
    ft = ajustar(titulo.upper(), "b", 46, w - 120, peso="Bold Condensed")
    fa = fuente("b", 56, "Bold Condensed")
    fj = fuente("mb", 24)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.62)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + 60, M + 50), titulo.upper(), ft, BLANCO, "lm", 255, track=2)
        mk = list(marcas or [.5 + 1.0 * i for i in range(n)])
        while len(mk) < n:
            mk.append(mk[-1] + 1.0)
        y = M + 190
        x0, x1 = M + 120, M + w - 120
        fin = max(0.0, min(1.0, (dt - mk[0] + .3) / max(.3, mk[-1] - mk[0] + .3)))
        d.line([(x0, y), (x0 + (x1 - x0) * fin, y)], fill=GRIS + (200,), width=3)
        paso = (x1 - x0) / max(1, n - 1)
        for i, ((anio, juego, frase), m) in enumerate(zip(hitos, mk)):
            if dt < m:
                continue
            x = x0 + paso * i if n > 1 else (x0 + x1) / 2
            u = _reb((dt - m) / .4)
            col = AMBAR if i == n - 1 else BLANCO
            r = 14 * u
            d.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,))
            _txt(d, (x, y - 58), str(anio), fa, col, "mm", 255 * _eo((dt - m) / .3))
            _txt(d, (x, y + 46), juego.upper(), ajustar(juego.upper(), "mb", 24, paso - 20), BLANCO, "mm", 255 * _eo((dt - m - .1) / .3))
            if frase:
                fff, ls, lh = caja(frase, "b", 30, paso - 30, 100, max_lineas=3, peso="SemiLight Condensed")
                for k, l_ in enumerate(ls):
                    _txt(d, (x, y + 92 + k * lh), l_, fff, HUESO, "mm", 255 * _eo((dt - m - .2) / .3))
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ espejo 2007 | 2026
def espejo(titulo, izq, der, centro="", w=1640, h=None):
    """izq/der = (año, juego, [líneas], ruta_imagen|None); marca 0 = izquierda, marca 1 = derecha, marca 2 = el vínculo
    del centro (`centro`, p. ej. «MISMO COMPOSITOR») que se enciende en ámbar."""
    ft = ajustar(titulo.upper(), "b", 48, w - 120, peso="Bold Condensed")
    fa = fuente("b", 80, "Bold Condensed")
    fj = fuente("mb", 26)
    fl = fuente("b", 32, "SemiLight Condensed")
    fc = ajustar(centro.upper(), "mb", 28, 300) if centro else None
    imgs = []
    for lado in (izq, der):
        r = lado[3] if len(lado) > 3 else None
        if r:
            p = Image.open(r).convert("RGBA")
            p.thumbnail((240, 240))
            imgs.append(p)
        else:
            imgs.append(None)
    h = h or (360 + max(len(izq[2]), len(der[2])) * 40 + max((i.height for i in imgs if i is not None), default=0))

    def col(d, im, M, cx, lado, img, u, dt0):
        anio, juego, lineas = lado[0], lado[1], lado[2]
        y = M + 110
        if img is not None:
            im.alpha_composite(img, (int(cx - img.width / 2), int(y)))
            y += img.height
        _txt(d, (cx, y + 40), str(anio), fa, BLANCO, "mm", 255 * u)
        _txt(d, (cx, y + 100), juego.upper(), fj, AMBAR, "mm", 255 * u, track=2)
        for k, l_ in enumerate(lineas):
            _txt(d, (cx, y + 150 + k * 40), l_, fl, HUESO, "mm", 255 * _eo((dt0 - .2 - .15 * k) / .3))

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.62)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + w / 2, M + 56), titulo.upper(), ft, BLANCO, "mm", 255, track=2)
        mk = list(marcas or [.4, 1.6, 2.8])
        while len(mk) < 3:
            mk.append(mk[-1] + 1.2)
        if dt >= mk[0]:
            col(d, im, M, M + w * .25, izq, imgs[0], _eo((dt - mk[0]) / .35), dt - mk[0])
        if dt >= mk[1]:
            col(d, im, M, M + w * .75, der, imgs[1], _eo((dt - mk[1]) / .35), dt - mk[1])
        if dt >= mk[2]:
            u = _eo((dt - mk[2]) / .4)
            cy = M + 110 + max((i.height for i in imgs if i is not None), default=0) + 105
            d.line([(M + w * .40, cy), (M + w * .40 + (w * .2) * u, cy)], fill=AMBAR + (255,), width=4)
            if fc:
                _txt(d, (M + w / 2, cy - 30), centro.upper(), fc, AMBAR, "mm", 255 * u, track=2)
        else:
            d.line([(M + w / 2, M + 110), (M + w / 2, M + h - 40)], fill=GRIS + (90,), width=2)
        return _salida(im, dt, dur)
    return fn



# ------------------------------------------------------------------ balanza: lo permitido vs lo castigado
def balanza(titulo, filas, w=1200):
    """filas = [(texto, bien: bool, nota)]; marca k = fila k: ✓ verde (se permite) o ✗ rojo (se castiga) que se estampa."""
    n = len(filas)
    fila_h = 96
    h = 120 + n * fila_h + 30
    ft = ajustar(titulo.upper(), "b", 48, w - 120, peso="Bold Condensed")
    fx = fuente("b", 40, "SemiBold Condensed")
    fno = fuente("mb", 26)

    def fn(dt, dur, marcas):
        im, M_ = _cristal(w, h, alfa=.64)
        d = ImageDraw.Draw(im)
        _escuadras(d, M_, M_, M_ + w, M_ + h, 220)
        _txt(d, (M_ + 50, M_ + 56), titulo.upper(), ft, BLANCO, "lm", 255, track=2)
        mk = list(marcas or [.5 + .9 * i for i in range(n)])
        while len(mk) < n:
            mk.append(mk[-1] + .9)
        for i, ((texto, bien, nota), m) in enumerate(zip(filas, mk)):
            if dt < m:
                continue
            y = M_ + 140 + i * fila_h
            u = _eo((dt - m) / .3)
            _txt(d, (M_ + 150, y), texto, fx, BLANCO, "lm", 255 * u)
            if nota:
                _txt(d, (M_ + w - 50, y), nota.upper(), fno, VERDE if bien else ROJO, "rm", 255 * _eo((dt - m - .25) / .3), track=2)
            s = _reb((dt - m - .1) / .35)
            cx, cy, r = M_ + 85, y, 26 * s
            if r > 1:
                c = VERDE if bien else ROJO
                if bien:
                    d.line([(cx - r, cy), (cx - r * .3, cy + r * .7), (cx + r, cy - r * .8)], fill=c + (255,), width=8)
                else:
                    d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=c + (255,), width=8)
                    d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=c + (255,), width=8)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ pegatina
def pegatina(ruta, titulo=None, tam=360, giro=-5.0):
    """Imagen REAL recortada con borde blanco (mg_tes) que entra con rebote, se balancea y flota; el nombre en una placa
    táctica negra con filo ámbar a la izquierda y letra condensada."""
    import mg_tes as T
    base = T._base_pegatina(ruta, tam)
    if titulo:
        tit = titulo.upper()
        f = ajustar(tit, "b", 34, max(260, base.width + 40), peso="Bold Condensed")
        pw, ph = int(_ancho(tit, f) + 64), 60
        pil = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        dp = ImageDraw.Draw(pil)
        dp.rectangle((0, 0, pw - 1, ph - 1), fill=(8, 11, 12, 200))
        dp.rectangle((0, 0, 9, ph - 1), fill=AMBAR + (255,))
        _txt(dp, (pw / 2 + 5, ph / 2 + 1), tit, f, BLANCO, "mm", 255, track=1)
        lien = Image.new("RGBA", (max(base.width, pw), base.height + ph // 2), (0, 0, 0, 0))
        lien.alpha_composite(base, ((lien.width - base.width) // 2, 0))
        lien.alpha_composite(pil, ((lien.width - pw) // 2, base.height - ph // 2))
        base = lien

    def fn(dt, dur, marcas):
        s = T._pop(dt, .42)
        if s <= 0.02:
            return np.zeros((2, 2, 4), np.uint8)
        ang = giro * min(1.0, dt / .5) + (1 - min(1.0, dt / .5)) * -18 + 1.8 * math.sin(dt * 2.1)
        im = base.rotate(ang, resample=Image.BICUBIC, expand=True)
        k = s * (1 + .02 * math.sin(dt * 3.0))
        im = im.resize((max(2, int(im.width * k)), max(2, int(im.height * k))), Image.BILINEAR)
        a = np.array(im)[..., [2, 1, 0, 3]]
        fl = int(round(6 * math.sin(dt * 1.7)))
        out = np.zeros((a.shape[0] + 16, a.shape[1], 4), np.uint8)
        out[8 + fl:8 + fl + a.shape[0]] = a
        return out
    return fn


# ------------------------------------------------------------------ 3-nov-2026: MG nuevos (el usuario: «faltan animaciones»)
def objetivo(texto, sub=None, cabecera="OBJETIVO ACTUALIZADO", completo=False, w=820):
    """Aviso de OBJETIVO de la campaña: rombo ámbar que late, cabecera en mono, el objetivo en condensada y una casilla
    que se MARCA en la primera marca (o a los 70 % si no hay marcas) y pasa a «OBJETIVO COMPLETADO»."""
    h = 150 if sub else 118
    fc = fuente("mb", 22)
    ft = ajustar(texto.upper(), "b", 44, w - 170, peso="Bold Condensed")
    fs = ajustar(sub, "b", 34, w - 170, peso="SemiBold Condensed") if sub else None

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, M=30, alfa=.66)
        d = ImageDraw.Draw(im)
        hecho = completo or dt >= (marcas[0] if marcas else dur * .7)
        cx, cy = M + 56, M + 58
        r = 24 * _reb((dt - .05) / .4) * (1 + .08 * math.sin(dt * 7))
        col = VERDE if hecho else AMBAR
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], outline=col + (255,), width=4)
        d.polygon([(cx, cy - r * .45), (cx + r * .45, cy), (cx, cy + r * .45), (cx - r * .45, cy)], fill=col + (255,))
        x = M + 110
        cab = "OBJETIVO COMPLETADO" if hecho and not completo else cabecera
        vis = cab[:int(max(0, (dt - .1) * 60))]
        _txt(d, (x, M + 28), vis, fc, col, "lm", 255, track=2)
        _txt(d, (x, M + 70), texto.upper(), ft, BLANCO, "lm", 255 * _eo((dt - .25) / .3))
        if fs:
            _txt(d, (x, M + 114), sub, fs, HUESO, "lm", 230 * _eo((dt - .4) / .3))
        bx = M + w - 60                                           # casilla que se marca
        d.rectangle((bx - 18, cy - 18, bx + 18, cy + 18), outline=BLANCO + (220,), width=3)
        if hecho:
            k = _eo(((dt - (marcas[0] if marcas else dur * .7)) if not completo else dt) / .25)
            pts = [(bx - 12, cy), (bx - 3, cy + 10), (bx + 14, cy - 12)]
            d.line(pts[:2] if k < .5 else pts, fill=VERDE + (255,), width=5)
        u = _eo(dt / .3)
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        out.alpha_composite(im, (int(-90 * (1 - u)), 0))
        return _bgra(out, min(u, (dur - dt) / .35))
    return fn


def marcador(nombre, metros=40, sub=None):
    """Marcador de objetivo flotando SOBRE algo del clip (la tele, la impresora, la caja): rombo ámbar con halo que sube
    y baja, nombre encima y la distancia que BAJA hasta llegar («12 m» → «0 m»). Ponerlo con x/y sobre el objeto."""
    fn_ = ajustar(nombre.upper(), "b", 40, 520, peso="Bold Condensed")
    fd = fuente("mb", 28)
    fs = ajustar(sub, "b", 34, 560, peso="SemiBold Condensed") if sub else None   # 3-dic: antes 26 Light (no se leía)
    W, H = 600, 330

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        a = 255 * min(_eo(dt / .25), max(0.0, (dur - dt) / .3))
        cx, cy = W / 2, 200 + 8 * math.sin(dt * 3.2)
        r = 30 * _reb(dt / .45)
        for k in range(4, 0, -1):                                # halo
            rr = r + k * 7 + 6 * ((dt * 1.6) % 1)
            d.polygon([(cx, cy - rr), (cx + rr, cy), (cx, cy + rr), (cx - rr, cy)], outline=AMBAR + (int(a * .12 * k),), width=2)
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=AMBAR + (int(a),))
        d.polygon([(cx, cy - r * .5), (cx + r * .5, cy), (cx, cy + r * .5), (cx - r * .5, cy)], fill=OSCURO + (int(a),))
        _txt(d, (cx, cy - 78), nombre.upper(), fn_, BLANCO, "mm", a, track=1)
        m = max(0, int(round(metros * (1 - _eo(dt / max(.5, dur * .75))))))
        _txt(d, (cx, cy + 58), f"{m} m", fd, AMBAR, "mm", a)
        if fs:
            _txt(d, (cx + 2, cy + 102), sub, fs, OSCURO, "mm", a * .85)              # sombra: el clip se mueve debajo
            _txt(d, (cx, cy + 100), sub, fs, HUESO, "mm", a)
        return _bgra(im, 1.0)
    return fn


def contador(valor, unidad="", titulo="", desde=0, decimales=0, w=760):
    """Cifra GRANDE que rueda de `desde` a `valor` (19 AÑOS, 0,5 S, 2007…) con el título en mono encima y la unidad en
    ámbar; panel de cristal con escuadras. La cifra se asienta con un pequeño rebote."""
    h = 250
    ft = fuente("mb", 26)
    fv = fuente("b", 150, "Bold Condensed")
    fu = fuente("b", 64, "SemiBold Condensed")

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.6)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220 * _eo(dt / .3))
        if titulo:
            vis = titulo.upper()[:int(max(0, (dt - .05) * 60))]
            _txt(d, (M + w / 2, M + 36), vis, ft, AMBAR, "mm", 255, track=3)
        k = _eo((dt - .15) / .9)
        v = desde + (valor - desde) * k
        s = f"{v:.{decimales}f}".replace(".", ",")
        sc = 1 + .12 * max(0.0, 1 - abs(dt - 1.05) / .18) if k >= 1 else 1.0
        f = fuente("b", int(150 * sc), "Bold Condensed")
        anchov = d.textlength(s, font=f)
        anchou = d.textlength(" " + unidad, font=fu) if unidad else 0
        x0 = M + (w - anchov - anchou) / 2
        _txt(d, (x0, M + 150), s, f, BLANCO, "lm", 255)
        if unidad:
            _txt(d, (x0 + anchov + d.textlength(" ", font=fu), M + 168), unidad, fu, AMBAR, "lm", 255 * _eo((dt - .3) / .3))
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ MG nuevos de `cod_misterios` (9-nov-2026)
def caso(estado, titulo, sub=None, w=900):
    """Estado del CASO de un misterio: la barra de escaneo recorre el panel («ANALIZANDO…») y se estampa el veredicto.
    estado = "resuelto" (verde) | "sin_resolver" (ámbar) | "falso" (rojo) | "verdad" (verde) | "a_medias" (ámbar, 13-nov-2026);
    `sub` = p. ej. «Tardaron 4 años»."""
    col, rot = {"resuelto": (VERDE, "RESUELTO"), "sin_resolver": (AMBAR, "SIN RESOLVER"), "falso": (ROJO, "FALSO"),
                "verdad": (VERDE, "ERA VERDAD"), "a_medias": (AMBAR, "A MEDIAS")}[estado]
    h = 300 if sub else 250
    ft = ajustar(titulo.upper(), "mb", 28, w - 90)
    fv = fuente("b", 108, "Bold Condensed")
    fs = fuente("mb", 26)
    fa = fuente("mb", 22)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.64)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + 40, M + 38), "EXPEDIENTE / ESTADO DEL CASO", fa, GRIS, "lm", 230, track=2)
        _txt(d, (M + w / 2, M + 82), titulo.upper(), ft, BLANCO, "mm", 255, track=2)
        t_scan = .9
        if dt < t_scan:                                       # escaneo
            x = M + 30 + (w - 60) * _eo(dt / t_scan)
            d.rectangle((x - 3, M + 112, x + 3, M + h - 26), fill=col + (220,))
            d.rectangle((M + 30, M + 112, x, M + h - 26), fill=col + (26,))
            pts = "." * (1 + int(dt * 6) % 3)
            _txt(d, (M + w / 2, M + 172), "ANALIZANDO" + pts, fs, HUESO, "mm", 220, track=4)
        else:
            u = dt - t_scan
            s = 1.6 - .6 * _eo(u / .18)
            f = fuente("b", int(108 * s), "Bold Condensed")
            _txt(d, (M + w / 2, M + 170), rot, f, col, "mm", 255 * _eo(u / .12), track=3)
            if u < .25:
                d.rectangle((M + 6, M + 6, M + w - 6, M + h - 6), outline=col + (int(200 * (1 - u / .25)),), width=6)
            if sub:
                vis = sub[:int(max(0, (u - .3) * 55))]
                _txt(d, (M + w / 2, M + h - 48), vis, fs, HUESO, "mm", 235)
        return _salida(im, dt, dur)
    return fn


def descifra(cifrado, claro, titulo="DESCIFRANDO", sub=None, w=None):
    """El texto CIFRADO (Morse, números, símbolos) se convierte letra a letra en el texto CLARO: cada letra baraja caracteres
    al azar y se fija en ámbar → blanco. Con marcas, cada marca suelta un tramo; sin ellas, ~14 letras por segundo."""
    n = len(claro)
    fm = fuente("mb", 46)
    w = w or int(min(1700, max(760, _ancho(claro.upper(), fm) + 160, _ancho(cifrado, fm) + 160)))
    h = 330 if sub else 280
    ft = ajustar(titulo.upper(), "mb", 28, w - 90)
    fs = fuente("mb", 24)
    abc = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#@%&*/-.:"
    rng = np.random.default_rng(len(claro) * 31 + 7)
    tabla = rng.integers(0, len(abc), size=(400, n))
    cla = claro.upper()

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.66)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + w / 2, M + 42), titulo.upper(), ft, AMBAR, "mm", 255, track=3)
        _txt(d, (M + w / 2, M + 110), cifrado, fuente("mb", 34), GRIS, "mm", 230)
        t0 = (marcas[0] if marcas else .4)
        k = int(max(0, (dt - t0) * 14))                       # letras ya fijadas
        out, cols = [], []
        for i in range(n):
            if cla[i] == " ":
                out.append(" "); cols.append(BLANCO)
            elif i < k:
                out.append(cla[i]); cols.append(AMBAR if i >= k - 2 else BLANCO)
            elif dt >= t0:
                out.append(abc[tabla[int(dt * 24) % 400, i]]); cols.append(GRIS)
            else:
                out.append("_"); cols.append(GRIS)
        x = M + (w - _ancho("".join(out), fm)) / 2
        for c, col in zip(out, cols):
            _txt(d, (x, M + 180), c, fm, col, "lm", 255)
            x += _ancho(c, fm)
        if k >= n and sub:
            _txt(d, (M + w / 2, M + h - 44), sub, fs, VERDE, "mm", 255 * _eo((dt - t0 - n / 14) / .3), track=2)
        return _salida(im, dt, dur)
    return fn



# ------------------------------------------------------------------ fusión: dos recuerdos reales → un recuerdo falso (13-nov-2026)
def fusion(izq, der, resultado, titulo="ASÍ SE FABRICA UN EFECTO MANDELA", w=1500, h=640):
    """izq/der = (ruta_imagen, rótulo, sub) = dos cosas REALES (p. ej. Weaver + cuchillo · Pyle + cigarro); resultado = el recuerdo
    FALSO que sale de juntarlas («Weaver + puro»). Marca 0: entra la izquierda · marca 1: entra la derecha · marca 2: se acercan,
    chocan con un fallo de señal (franjas RGB) y aparece la tarjeta central «TU MEMORIA» con el resultado tachado en rojo."""
    fT = ajustar(titulo.upper(), "b", 40, w - 140, peso="Bold Condensed")
    fR = fuente("b", 36, "Bold Condensed")
    fS = fuente("mb", 22)
    fM = fuente("mb", 24)
    fX = ajustar(resultado.upper(), "b", 54, 520, peso="Bold Condensed")
    imgs = []
    for lado in (izq, der):
        p_ = Image.open(lado[0]).convert("RGBA")
        p_.thumbnail((330, 300))
        imgs.append(p_)

    def tarjeta(im, d, img, rot, sub, cx, cy, alfa):
        a = int(255 * alfa)
        if a <= 0:
            return
        bw, bh = 380, 420
        x0, y0 = int(cx - bw / 2), int(cy - bh / 2)
        d.rectangle((x0, y0, x0 + bw, y0 + bh), fill=OSCURO + (int(150 * alfa),))
        _escuadras(d, x0, y0, x0 + bw, y0 + bh, a, L=26)
        t = img.copy()
        if alfa < 1:
            t.putalpha(t.getchannel("A").point(lambda v: int(v * alfa)))
        im.alpha_composite(t, (int(cx - t.width / 2), y0 + 20))
        _txt(d, (cx, y0 + bh - 74), rot.upper(), fR, BLANCO, "mm", a, track=2)
        _txt(d, (cx, y0 + bh - 34), sub.upper(), fS, AMBAR, "mm", a, track=2)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.60)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + w / 2, M + 52), titulo.upper(), fT, BLANCO, "mm", 255, track=2)
        mk = list(marcas or [.3, 1.4, 2.8])
        while len(mk) < 3:
            mk.append(mk[-1] + 1.3)
        cy = M + h / 2 + 30
        junta = _eo((dt - mk[2]) / .45) if dt >= mk[2] else 0.0
        sep = (w * .30) * (1 - junta)
        for k, (lado, img) in enumerate(zip((izq, der), imgs)):
            if dt < mk[k]:
                continue
            u = _eo((dt - mk[k]) / .35)
            cx = M + w / 2 + (-1 if k == 0 else 1) * (sep + 40 * (1 - u))
            tarjeta(im, d, img, lado[1], lado[2], cx, cy, u * (1 - junta))
        if dt >= mk[1] and junta < 1:
            _txt(d, (M + w / 2, cy), "+", fuente("b", 110, "Bold Condensed"), AMBAR, "mm", 255 * (1 - junta))
        if dt >= mk[2]:
            u = dt - mk[2]
            if .35 < u < .75:                                       # fallo de señal al chocar
                rng = np.random.default_rng(int(u * 40))
                for _ in range(7):
                    yy = int(M + 100 + rng.random() * (h - 160))
                    c = (ROJO, VERDE, (80, 160, 255))[int(rng.random() * 3)]
                    d.rectangle((M + 20, yy, M + w - 20, yy + int(4 + rng.random() * 14)), fill=c + (110,))
            if u > .55:
                v = _eo((u - .55) / .35)
                bw, bh = 640, 300
                x0, y0 = int(M + w / 2 - bw / 2), int(cy - bh / 2)
                d.rectangle((x0, y0, x0 + bw, y0 + bh), fill=OSCURO + (int(200 * v),))
                d.rectangle((x0, y0, x0 + bw, y0 + bh), outline=ROJO + (int(230 * v),), width=4)
                _txt(d, (x0 + bw / 2, y0 + 48), "TU MEMORIA", fM, ROJO, "mm", 255 * v, track=6)
                _txt(d, (x0 + bw / 2, y0 + 150), resultado.upper(), fX, BLANCO, "mm", 255 * v, track=2)
                if u > 1.1:                                         # tachón rojo
                    z = _eo((u - 1.1) / .3)
                    x1 = x0 + 50 + (bw - 100) * z
                    d.line([(x0 + 50, y0 + 172), (x1, y0 + 128)], fill=ROJO + (240,), width=9)
                    if z >= 1:
                        _txt(d, (x0 + bw / 2, y0 + bh - 44), "NUNCA PASÓ", fM, ROJO, "mm", 255, track=6)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 17-nov-2026 (cod_villanos): MG de VILLANOS
def _retrato(ruta, lado, bn=False):
    """Retrato cuadrado con la CARA visible: recorta por arriba (las fichas de la wiki son de cuerpo entero)."""
    im = Image.open(ruta).convert("RGBA")
    w, h = im.size
    if h > w * 1.05:
        im = im.crop((0, 0, w, int(w * 1.05)))
    elif w > h * 1.3:
        c = (w - int(h * 1.2)) // 2
        im = im.crop((c, 0, c + int(h * 1.2), h))
    fondo = Image.new("RGBA", im.size, OSCURO + (255,))
    fondo.alpha_composite(im)
    fondo = fondo.resize((lado, max(1, int(lado * fondo.height / fondo.width))), Image.LANCZOS)
    if fondo.height > lado:
        fondo = fondo.crop((0, 0, lado, lado))
    elif fondo.height < lado:
        lien = Image.new("RGBA", (lado, lado), OSCURO + (255,))
        lien.alpha_composite(fondo, (0, (lado - fondo.height) // 2))
        fondo = lien
    if bn:
        g = fondo.convert("L").convert("RGBA")
        fondo = Image.blend(fondo, g, .85)
    return fondo


def acta(nombre, foto, filas, estado="confirmado", sub=None, cabecera="INFORME FORENSE / EXPEDIENTE 141", w=1180):
    """ACTA DE DEFUNCIÓN del villano: retrato a la izquierda (cara visible) y filas de datos que se escriben una por marca
    (`filas` = [(«CAUSA», «Disparo a la cabeza»), («AUTOR», «Soap MacTavish»), …]). La marca n+1 (tras la última fila)
    estampa el sello: estado = "confirmado" (rojo, «MUERTE CONFIRMADA», X sobre el retrato, que pasa a B/N) |
    "sobrevivio" (ámbar, «SOBREVIVIÓ») | "depende" (ámbar, «DEPENDE DEL FINAL») | "sin_cuerpo" (gris, «SIN CUERPO»).
    `sub` sale bajo el retrato tras el sello. Sin marcas: una fila cada 0,6 s desde 0,5 s."""
    col, rot = {"confirmado": (ROJO, "MUERTE CONFIRMADA"), "sobrevivio": (AMBAR, "SOBREVIVIÓ"),
                "depende": (AMBAR, "DEPENDE DEL FINAL"), "sin_cuerpo": (GRIS, "SIN CUERPO")}[estado]
    R = 330
    ret_bn = _retrato(foto, R, bn=True)
    ret = _retrato(foto, R)
    in_x = R + 90
    in_w = w - in_x - 50
    filas = [(k.upper(), v) for k, v in filas]
    fK = fuente("mb", 22)
    fV = [ajustar(v, "b", 38, in_w - 10, minimo=20, peso="SemiBold Condensed") for _, v in filas]
    fN = ajustar(nombre.upper(), "b", 62, in_w, peso="Bold Condensed")
    fC = fuente("mb", 22)
    fs2 = ajustar(sub or "", "mb", 24, R + 40, minimo=14)
    filah = 74
    h = max(R + 150, 170 + filah * len(filas) + 110)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.66)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + 40, M + 36), cabecera, fC, GRIS, "lm", 230, track=2)
        n = len(filas)
        mk = list(marcas or [])
        while len(mk) < n + 1:
            mk.append((mk[-1] + .6) if mk else .5)
        t_sello = mk[n]
        sellado = dt >= t_sello
        u = _eo(dt / .35)
        rx, ry = M + 40, M + 74
        if u > 0:
            rr = (ret_bn if (sellado and estado == "confirmado") else ret).copy()
            rr.putalpha(rr.getchannel("A").point(lambda v: int(v * u)))
            im.alpha_composite(rr, (rx, ry))
            d.rectangle((rx, ry, rx + R, ry + R), outline=BLANCO + (int(200 * u),), width=3)
        _txt(d, (M + in_x, M + 100), nombre.upper(), fN, BLANCO, "lm", 255 * _eo((dt - .15) / .3), track=1)
        k = _eo((dt - .3) / .4)
        d.line([(M + in_x, M + 142), (M + in_x + in_w * k, M + 142)], fill=AMBAR + (200,), width=2)
        y = M + 160 + filah / 2
        for i, ((clave, val), fv) in enumerate(zip(filas, fV)):
            t0 = mk[i]
            if dt >= t0:
                a = _eo((dt - t0) / .25)
                _txt(d, (M + in_x, y - 18), clave, fK, AMBAR, "lm", 255 * a, track=3)
                vis = val[:int(max(0, (dt - t0) * 60))]
                _txt(d, (M + in_x, y + 14), vis + ("_" if _cursor(dt) and len(vis) < len(val) else ""), fv, HUESO, "lm", 255)
            y += filah
        if sellado:
            u = dt - t_sello
            if estado == "confirmado":                       # X roja sobre el retrato
                for j, t_ in enumerate((0.0, .12)):
                    z = _eo((u - t_) / .25)
                    if z <= 0:
                        continue
                    if j == 0:
                        d.line([(rx + 20, ry + 20), (rx + 20 + (R - 40) * z, ry + 20 + (R - 40) * z)], fill=ROJO + (235,), width=14)
                    else:
                        d.line([(rx + R - 20, ry + 20), (rx + R - 20 - (R - 40) * z, ry + 20 + (R - 40) * z)],
                               fill=ROJO + (235,), width=14)
            s = 1.5 - .5 * _eo(u / .18)
            f = fuente("b", int(60 * s), "Bold Condensed")
            f1 = fuente("b", 60, "Bold Condensed")
            tw = _ancho(rot, f1) + 70
            sy = M + h - 66
            sx = min(M + in_x + tw / 2, M + w - 30 - tw / 2)
            a = 255 * _eo(u / .12)
            d.rectangle((sx - tw / 2, sy - 42, sx + tw / 2, sy + 42), outline=col + (int(a),), width=5)
            _txt(d, (sx, sy), rot, f, col, "mm", a, track=3)
            if sub and u > .3:
                vis = sub[:int((u - .3) * 55)]
                _txt(d, (rx + R / 2, ry + R + 32), vis, fs2, col, "mm", 240)
        return _salida(im, dt, dur)
    return fn


def bajas(sagas, tachados=(), foco=None, titulo="LISTA DE OBJETIVOS", w=1700, lado=150):
    """TABLERO DE BAJAS por saga (el «árbol» de villanos): columnas = sagas [(«MODERN WARFARE», [(ruta, nombre), …]), …],
    retratos en B/N con X roja los ya `tachados`, a color los vivos. `foco` = nombre resaltado en ámbar que, en la
    marca 0 (o a los 1,2 s), recibe su X roja con un golpe. Sirve para el gancho (foco=None) y para abrir cada puesto."""
    tach = set(tachados)
    fT = ajustar(titulo.upper(), "b", 46, w - 120, peso="Bold Condensed")
    fS = fuente("mb", 22)
    cols = []
    for nom_saga, fotos in sagas:
        cols.append((nom_saga, [(n, _retrato(r, lado), _retrato(r, lado, bn=True)) for r, n in fotos]))
    gap = 22
    colw = (w - 80) / len(cols)
    per_fila = max(1, int((colw - 10) // (lado + gap)))
    filas = max(-(-len(c[1]) // per_fila) for c in cols)
    fnom = ajustar("X" * 13, "b", 24, lado + gap - 4, minimo=14, peso="SemiBold Condensed")
    h = int(130 + filas * (lado + 56) + 30)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.62)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + w / 2, M + 44), titulo.upper(), fT, BLANCO, "mm", 255, track=3)
        t_foco = (list(marcas)[0] if marcas else 1.2)
        k_ent = 0
        for ci, (nom_saga, fotos) in enumerate(cols):
            x0 = M + 40 + ci * colw
            _txt(d, (x0 + colw / 2, M + 98), nom_saga.upper(), fS, AMBAR, "mm", 255, track=3)
            if ci:
                d.line([(x0, M + 90), (x0, M + h - 30)], fill=(255, 255, 255, 40), width=1)
            for j, (nom, rc, rb) in enumerate(fotos):
                fi, cj = divmod(j, per_fila)
                en_fila = min(per_fila, len(fotos) - fi * per_fila)
                cx = x0 + colw / 2 + (cj - (en_fila - 1) / 2) * (lado + gap)
                y = int(M + 125 + fi * (lado + 56))
                u = _eo((dt - .06 * k_ent) / .3)
                k_ent += 1
                if u <= 0:
                    continue
                es_foco = (nom == foco)
                muerto = nom in tach or (es_foco and dt >= t_foco)
                r = (rb if muerto else rc).copy()
                r.putalpha(r.getchannel("A").point(lambda v: int(v * u)))
                xx = int(cx - lado / 2)
                im.alpha_composite(r, (xx, y))
                colm = AMBAR if es_foco else (GRIS if muerto else BLANCO)
                d.rectangle((xx, y, xx + lado, y + lado), outline=colm + (int(230 * u),), width=5 if es_foco else 2)
                fN = ajustar(nom.upper(), "b", 24, lado + gap - 4, minimo=14, peso="SemiBold Condensed")
                _txt(d, (cx, y + lado + 20), nom.upper(), fN, colm, "mm", 255 * u)
                if muerto:
                    z = 1.0 if nom in tach else _eo((dt - t_foco) / .22)
                    m = 14
                    d.line([(xx + m, y + m), (xx + m + (lado - 2 * m) * z, y + m + (lado - 2 * m) * z)], fill=ROJO + (235,), width=9)
                    d.line([(xx + lado - m, y + m), (xx + lado - m - (lado - 2 * m) * z, y + m + (lado - 2 * m) * z)],
                           fill=ROJO + (235,), width=9)
                    if es_foco and nom not in tach and dt - t_foco < .2:
                        d.rectangle((xx - 8, y - 8, xx + lado + 8, y + lado + 8), outline=ROJO + (200,), width=6)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ MG nuevo de `cod_mandela3` (19-nov-2026)
def rachas(titulo, filas, fantasma=None, nota="NO EXISTE EN ESTE JUEGO", w=760):
    """Escalera de RACHAS DE BAJAS del multijugador: filas (bajas, nombre) que se encienden una a una (una por marca, o
    repartidas en el 60 % del tiempo) y, si hay `fantasma` = (bajas, nombre), una última fila que aparece en gris,
    PARPADEA como un recuerdo y se tacha en rojo con `nota` (la nuke en CoD 4). Marcas: una por fila + la del fantasma."""
    n = len(filas) + (1 if fantasma else 0)
    fila_h = 74
    h = 96 + n * fila_h + (54 if fantasma else 0)
    ft = fuente("mb", 24)
    fnum = fuente("b", 46, "Bold Condensed")
    fnom = fuente("b", 40, "SemiBold Condensed")
    fno = fuente("mb", 22)

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.66)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220 * _eo(dt / .3))
        _txt(d, (M + 34, M + 44), titulo.upper()[:int(max(0, (dt - .05) * 60))], ft, AMBAR, "lm", 255, track=3)
        ts = list(marcas) if marcas else [dur * .6 * (k + 1) / n for k in range(n)]
        while len(ts) < n:
            ts.append(ts[-1] + .5 if ts else .3)
        for k, (bajas, nombre) in enumerate(filas):
            y = M + 96 + k * fila_h + fila_h / 2
            u = _eo((dt - ts[k]) / .3)
            if u <= 0:
                d.rectangle((M + 30, y - 26, M + w - 30, y + 26), outline=GRIS + (90,), width=2)
                continue
            d.rectangle((M + 30, y - 26, M + w - 30, y + 26), fill=AMBAR + (int(40 * u),), outline=AMBAR + (int(220 * u),), width=3)
            _txt(d, (M + 90, y), str(bajas), fnum, AMBAR, "mm", 255 * u)
            _txt(d, (M + 150, y), nombre.upper(), fnom, BLANCO, "lm", 255 * u, track=1)
        if fantasma:
            k = len(filas)
            y = M + 96 + k * fila_h + fila_h / 2
            t0 = ts[k]
            u = _eo((dt - t0) / .3)
            if u > 0:
                parp = .55 + .45 * math.sin((dt - t0) * 14) if dt - t0 < .9 else .75
                a = 255 * u * parp
                d.rectangle((M + 30, y - 26, M + w - 30, y + 26), outline=HUESO + (int(a * .7),), width=2)
                _txt(d, (M + 90, y), str(fantasma[0]), fnum, HUESO, "mm", a)
                _txt(d, (M + 150, y), fantasma[1].upper(), fnom, HUESO, "lm", a, track=1)
                c = _eo((dt - t0 - .9) / .35)                      # tachón rojo + nota
                if c > 0:
                    x1 = M + 40 + (w - 80) * c
                    d.line((M + 40, y + 4, x1, y - 4), fill=ROJO + (255,), width=7)
                    _txt(d, (M + w / 2, y + 58), nota, fno, ROJO, "mm", 255 * c, track=2)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ consola = el CÓDIGO del juego (22-nov-2026, cod_mandela_zombies)
def consola(titulo, lineas, resalta=(), nota=None, w=1180):
    """Ventana de CÓDIGO FUENTE (script .gsc): las `lineas` se escriben en monoespaciada verde, una por marca (o repartidas
    en el 60 % del tiempo); las de índice en `resalta` se iluminan con barra ámbar al aparecer. `nota` (opcional) sale abajo
    en rojo con la última marca extra. Para demostrar un mito con el propio código (el desangrado de BO2)."""
    n = len(lineas)
    lh = 50
    h = 110 + n * lh + (70 if nota else 30)
    ft = fuente("mb", 24)
    fc = fuente("m", 30)
    fno = fuente("b", 34, "Bold Condensed")

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.74)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220 * _eo(dt / .3))
        _txt(d, (M + 34, M + 44), titulo[:int(max(0, (dt - .05) * 60))], ft, AMBAR, "lm", 255, track=2)
        d.line((M + 30, M + 76, M + w - 30, M + 76), fill=GRIS + (110,), width=1)
        k = n + (1 if nota else 0)
        ts = list(marcas) if marcas else [dur * .6 * (i + 1) / k for i in range(k)]
        while len(ts) < k:
            ts.append(ts[-1] + .6 if ts else .3)
        for i, ln in enumerate(lineas):
            y = M + 110 + i * lh
            vis = ln[:int(max(0, (dt - ts[i]) * 55))]
            if not vis:
                continue
            if i in resalta:
                u = _eo((dt - ts[i] - len(ln) / 55) / .3)
                d.rectangle((M + 24, y - 22, M + w - 24, y + 22), fill=AMBAR + (int(46 * u),), outline=AMBAR + (int(200 * u),), width=2)
            _txt(d, (M + 40, y), f"{i + 1:>2}", fc, GRIS, "lm", 200)
            escribiendo = len(vis) < len(ln)
            _txt(d, (M + 100, y), vis + ("_" if escribiendo and _cursor(dt) else ""), fc, VERDE, "lm", 255)
        if nota:
            u = _eo((dt - ts[n]) / .35)
            if u > 0:
                _txt(d, (M + w / 2, M + h - 40), nota.upper(), fno, ROJO, "mm", 255 * u, track=2)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ golpes = cuántos golpes aguantas (22-nov-2026)
def golpes(titulo, aguanta, sub=None, w=1000):
    """Contador de GOLPES: casillas que se tiñen de rojo una por marca (o repartidas); la casilla aguanta+1 cae con una
    calavera y el rótulo «CAES». `aguanta` = golpes que resistes (Juggernog = 4, caes con el 5.º)."""
    n = aguanta + 1
    lado, gap = 120, 26
    h = 230 + (40 if sub else 0)
    ft = fuente("mb", 24)
    fnum = fuente("b", 64, "Bold Condensed")
    fsub = fuente("b", 30, "SemiLight Condensed")
    x0 = (w - (n * lado + (n - 1) * gap)) / 2

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.66)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220 * _eo(dt / .3))
        _txt(d, (M + 34, M + 44), titulo.upper()[:int(max(0, (dt - .05) * 60))], ft, AMBAR, "lm", 255, track=3)
        ts = list(marcas) if marcas else [dur * .65 * (k + 1) / n for k in range(n)]
        while len(ts) < n:
            ts.append(ts[-1] + .5 if ts else .3)
        for k in range(n):
            x = M + x0 + k * (lado + gap)
            y = M + 86
            u = _eo((dt - ts[k]) / .25)
            ultimo = k == n - 1
            col = ROJO if ultimo else AMBAR
            d.rectangle((x, y, x + lado, y + lado), outline=(col if u > 0 else GRIS) + (int(110 + 140 * u),), width=4,
                        fill=col + (int((120 if ultimo else 60) * u),))
            txt = "✕" if ultimo and u > .5 else str(k + 1)
            _txt(d, (x + lado / 2, y + lado / 2), txt if u > 0 else str(k + 1), fnum, BLANCO if u > 0 else GRIS, "mm",
                 255 if u > 0 else 120)
            if ultimo and u > 0:
                _txt(d, (x + lado / 2, y + lado + 24), "CAES", fuente("mb", 26), ROJO, "mm", 255 * u, track=3)
        if sub:
            _txt(d, (M + w / 2, M + h - 30), sub, fsub, HUESO, "mm", 230 * _eo((dt - .4) / .4))
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 24-nov-2026 (cod_protagonistas): placa y hoja de servicio
_ESTADOS = {"vivo": (VERDE, "VIVO"), "kia": (ROJO, "K.I.A."), "mia": (GRIS, "M.I.A."), "depende": (AMBAR, "DEPENDE DE TI"),
            "retcon": (AMBAR, "RETCON"), "vuelve": (VERDE, "REGRESA"), "desconocido": (GRIS, "DESCONOCIDO"),
            "retirado": (HUESO, "RETIRADO"), "preso": (AMBAR, "PRESO")}


def placa(nombre, lineas, estado="vivo", sub=None, w=640):
    """PLACA DE IDENTIFICACIÓN (dog tag) del protagonista: chapa metálica con la cadena, el NOMBRE grabado y `lineas`
    (rango, unidad, juego…) que se graban una por marca; la marca n+1 estampa el ESTADO (vivo | kia | mia | depende | retcon |
    vuelve | desconocido | retirado | preso). `sub` sale bajo la placa tras el sello. Sin marcas: una línea cada 0,5 s."""
    col, rot = _ESTADOS[estado]
    pw = w - 60
    ph = 250 + 46 * max(0, len(lineas) - 2)
    h = ph + 170 + (50 if sub else 0)
    fN = ajustar(nombre.upper(), "mb", 48, pw - 140)
    fL = [ajustar(s.upper(), "mb", 28, pw - 140, minimo=15) for s in lineas]
    fS = fuente("b", 76, "Bold Condensed")
    fs2 = ajustar(sub or "", "mb", 26, w - 20, minimo=14)
    chapa = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    grad = np.linspace(0, 1, ph)[:, None] * np.ones((1, pw)) + np.linspace(0, .35, pw)[None, :]
    base = (150 + 70 * np.cos(grad * 3.1 + .6)).clip(0, 255)
    arr = np.dstack([base * .96, base, base * 1.02, np.full_like(base, 235)]).clip(0, 255).astype(np.uint8)
    met = Image.fromarray(arr, "RGBA")
    m = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=58, fill=255)
    ImageDraw.Draw(m).ellipse((30, ph / 2 - 20, 70, ph / 2 + 20), fill=0)        # agujero de la cadena
    chapa.paste(met, (0, 0), m)
    ImageDraw.Draw(chapa).rounded_rectangle((8, 8, pw - 9, ph - 9), radius=52, outline=(255, 255, 255, 90), width=3)
    W_, H_ = w + 80, h + 80

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        n = len(lineas)
        mk = list(marcas or [])
        while len(mk) < n + 1:
            mk.append((mk[-1] + .5) if mk else .55)
        u = _eo(dt / .4)
        x0, y0 = 40 + (w - pw) / 2, 40 + 60 - 50 * (1 - u)
        for k in range(16):                                    # cadena de bolitas
            cx = x0 + 50 - 6 * k
            cy = y0 + ph / 2 - 8 - 5.5 * k
            d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=(205, 205, 210, int(220 * u)), outline=(90, 90, 95, int(200 * u)))
        cc = chapa.copy()
        cc.putalpha(cc.getchannel("A").point(lambda v: int(v * u)))
        im.alpha_composite(cc, (int(x0), int(y0)))
        tx = x0 + 100
        grab = (34, 36, 38)
        vis = nombre.upper()[:int(max(0, (dt - .2) * 40))]
        d.text((tx + 2, y0 + 62 + 2), vis, font=fN, fill=(255, 255, 255, 120), anchor="lm")
        d.text((tx, y0 + 62), vis, font=fN, fill=grab + (255,), anchor="lm")
        for i, (s, f) in enumerate(zip(lineas, fL)):
            if dt < mk[i]:
                continue
            vs = s.upper()[:int((dt - mk[i]) * 45)]
            yy = y0 + 126 + i * 46
            d.text((tx + 2, yy + 2), vs, font=f, fill=(255, 255, 255, 110), anchor="lm")
            d.text((tx, yy), vs, font=f, fill=grab + (255,), anchor="lm")
        t_s = mk[n]
        if dt >= t_s:
            v = dt - t_s
            s = 1.5 - .5 * _eo(v / .18)
            f = fuente("b", int(76 * s), "Bold Condensed")
            tw = _ancho(rot, fS) + 60
            sx, sy = x0 + pw - tw / 2 - 10, y0 + ph + 8
            a = 255 * _eo(v / .12)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            dc.rectangle((sx - tw / 2, sy - 46, sx + tw / 2, sy + 46), outline=col + (int(a),), width=6,
                         fill=(0, 0, 0, int(a * .55)))
            _txt(dc, (sx, sy), rot, f, col, "mm", a, track=3)
            capa = capa.rotate(5, center=(sx, sy), resample=Image.BICUBIC)
            im.alpha_composite(capa)
            if sub and v > .3:
                _txt(d, (W_ / 2, y0 + ph + 92), sub[:int((v - .3) * 55)], fs2, col, "mm", 240)
        return _bgra(im, min(1.0, (dur - dt) / .35))
    return fn


def servicio(nombre, foto, filas, titulo="HOJA DE SERVICIO", w=1240):
    """HOJA DE SERVICIO: retrato (cara visible) y una fila por JUEGO que entra por marca: (juego, año, estado, nota), con el
    estado como píldora de color (claves de `placa`: vivo | kia | mia | depende | retcon | vuelve | desconocido | retirado | preso).
    La última fila queda resaltada en ámbar: el destino final. Sin marcas: una fila cada 0,7 s desde 0,5 s."""
    R = 300
    ret = _retrato(foto, R)
    in_x = R + 80
    in_w = w - in_x - 50
    filah = 78
    h = max(R + 110, 150 + filah * len(filas) + 30)
    fT = fuente("mb", 22)
    fN = ajustar(nombre.upper(), "b", 58, in_w, peso="Bold Condensed")
    fJ = [ajustar(j.upper(), "b", 34, in_w - 330, minimo=18, peso="SemiBold Condensed") for j, _, _, _ in filas]
    fA = fuente("mb", 22)
    fE = fuente("b", 28, "Bold Condensed")
    fNo = [ajustar(no or "", "mb", 20, in_w - 330, minimo=12) for _, _, _, no in filas]

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.66)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220)
        _txt(d, (M + 40, M + 36), titulo + " / EXPEDIENTE 141", fT, GRIS, "lm", 230, track=2)
        u = _eo(dt / .35)
        rx, ry = M + 40, M + 70
        rr = ret.copy()
        rr.putalpha(rr.getchannel("A").point(lambda v: int(v * u)))
        im.alpha_composite(rr, (rx, ry))
        d.rectangle((rx, ry, rx + R, ry + R), outline=BLANCO + (int(200 * u),), width=3)
        _txt(d, (M + in_x, M + 96), nombre.upper(), fN, BLANCO, "lm", 255 * _eo((dt - .15) / .3), track=1)
        d.line([(M + in_x, M + 134), (M + in_x + in_w * _eo((dt - .3) / .4), M + 134)], fill=AMBAR + (200,), width=2)
        mk = list(marcas or [])
        while len(mk) < len(filas):
            mk.append((mk[-1] + .7) if mk else .5)
        y = M + 150 + filah / 2
        for i, ((jg, an, est, no), fj, fno) in enumerate(zip(filas, fJ, fNo)):
            if dt >= mk[i]:
                a = _eo((dt - mk[i]) / .25)
                ult = i == len(filas) - 1
                if ult:
                    d.rectangle((M + in_x - 14, y - filah / 2 + 4, M + w - 30, y + filah / 2 - 4), fill=AMBAR + (int(34 * a),),
                                outline=AMBAR + (int(150 * a),), width=2)
                _txt(d, (M + in_x, y - (12 if no else 0)), jg.upper(), fj, AMBAR if ult else BLANCO, "lm", 255 * a)
                if no:
                    _txt(d, (M + in_x, y + 22), no, fno, HUESO, "lm", 220 * a)
                _txt(d, (M + w - 270, y), str(an), fA, GRIS, "mm", 230 * a)
                col, rot = _ESTADOS[est]
                pw_ = _ancho(rot, fE) + 34
                px = M + w - 40 - pw_ / 2
                d.rounded_rectangle((px - pw_ / 2, y - 22, px + pw_ / 2, y + 22), radius=8, fill=col + (int(60 * a),),
                                    outline=col + (int(240 * a),), width=3)
                _txt(d, (px, y), rot, fE, col, "mm", 255 * a, track=1)
            y += filah
        return _salida(im, dt, dur)
    return fn



# ------------------------------------------------------------------ 29-nov-2026 (cod_zombies_eliminado): borrado y carpeta
_BORR = {"eliminado": (ROJO, "ELIMINADO"), "cancelado": (ROJO, "CANCELADO"), "vetado": (ROJO, "VETADO"),
         "recortado": (AMBAR, "RECORTADO"), "sin_usar": (AMBAR, "SIN USAR"), "cambiado": (AMBAR, "SE CAMBIÓ"),
         "rescatado": (VERDE, "VOLVIÓ"), "custom": (VERDE, "SOLO EN MODS")}


def _parte(texto, f, ancho, maxl=3):
    out, cur = [], ""
    for p in texto.split():
        if cur and _ancho(cur + " " + p, f) > ancho:
            out.append(cur)
            cur = p
        else:
            cur = (cur + " " + p).strip()
    if cur:
        out.append(cur)
    return out[:maxl]


def borrado(nombre, foto, juego, motivo=None, estado="eliminado", cabecera="ARCHIVO RECUPERADO / EXPEDIENTE 141", w=980):
    """ARCHIVO RECUPERADO: la imagen REAL entra con fallo de señal (franjas desplazadas que se asientan), el nombre y el
    juego se escriben, y en la marca 0 (o al 55 % del tiempo) cae el SELLO del estado (eliminado | cancelado | vetado |
    recortado | sin_usar | cambiado | rescatado | custom); con sello rojo la imagen pasa a B/N. `motivo` sale con la marca 1
    (o 0,5 s después del sello). Cierra cada puesto de una lista de cosas eliminadas."""
    col, rot = _BORR[estado]
    lado = 300
    h = lado + 110
    img = _retrato(foto, lado)
    img_bn = _retrato(foto, lado, bn=True)
    ancho_t = w - lado - 110
    ft = fuente("mb", 22)
    fN = ajustar(nombre.upper(), "b", 58, ancho_t, peso="Bold Condensed")
    fJ = ajustar(juego.upper(), "mb", 24, ancho_t, minimo=14)
    fM = fuente("b", 32, "SemiLight Condensed")
    fS = fuente("b", 64, "Bold Condensed")
    lin = _parte(motivo, fM, ancho_t) if motivo else []

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.82)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220 * _eo(dt / .3))
        _txt(d, (M + 30, M + 34), cabecera[:int(max(0, (dt - .05) * 70))], ft, AMBAR, "lm", 255, track=2)
        mk = list(marcas or [])
        if not mk:
            mk = [dur * .55]
        if len(mk) < 2:
            mk.append(mk[0] + .5)
        t_s, t_m = mk[0], mk[1]
        sellado = dt >= t_s
        base = img_bn if (sellado and col == ROJO) else img
        x0, y0 = M + 30, M + 70
        g = 1 - _eo((dt - .1) / .55)                        # fallo de señal que se asienta
        if g > 0:
            capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
            for k in range(0, lado, 12):
                off = int(g * 60 * math.sin(k * 1.7 + dt * 40))
                capa.alpha_composite(base.crop((0, k, lado, min(lado, k + 12))), (max(0, min(lado - 1, off)), k))
        else:
            capa = base
        a = _eo((dt - .05) / .25)
        if a > 0:
            c2 = capa.copy()
            c2.putalpha(c2.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(c2, (int(x0), int(y0)))
            d.rectangle((x0 - 2, y0 - 2, x0 + lado + 1, y0 + lado + 1), outline=(col if sellado else BLANCO) + (int(200 * a),), width=3)
        tx = x0 + lado + 40
        _txt(d, (tx, y0 + 36), nombre.upper()[:int(max(0, (dt - .25) * 45))], fN, BLANCO, "lm", 255)
        _txt(d, (tx, y0 + 94), juego.upper()[:int(max(0, (dt - .45) * 50))], fJ, GRIS, "lm", 240, track=1)
        if dt >= t_m:
            n_vis = int((dt - t_m) * 60)
            for i, s in enumerate(lin):
                _txt(d, (tx, y0 + 156 + i * 42), s[:max(0, n_vis - i * 25)], fM, HUESO, "lm", 240)
        if sellado:
            v = dt - t_s
            s = 1.6 - .6 * _eo(v / .18)
            f = fuente("b", int(64 * s), "Bold Condensed")
            tw = _ancho(rot, fS) + 60
            sx, sy = x0 + lado / 2, y0 + lado - 50
            al = 255 * _eo(v / .12)
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            dc.rectangle((sx - tw / 2, sy - 40, sx + tw / 2, sy + 40), outline=col + (int(al),), width=6, fill=(0, 0, 0, int(al * .55)))
            _txt(dc, (sx, sy), rot, f, col, "mm", al, track=3)
            capa = capa.rotate(-7, center=(sx, sy), resample=Image.BICUBIC)
            im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


def carpeta(ruta, archivos, resalta=(), nota=None, w=1120, cols=("NOMBRE", "TAMAÑO", "ESTADO")):
    """EXPLORADOR DE ARCHIVOS del juego (lo que encontraron los mineros de datos): la `ruta` se escribe arriba y cada
    archivo (nombre, tamaño, etiqueta) entra como fila con su icono de extensión, una por marca (o repartidas en el 60 %).
    Las filas en `resalta` se iluminan en ámbar con la etiqueta en rojo (SIN USAR, BORRADO…). `nota` abajo con la marca extra.
    `cols` = cabeceras de las tres columnas (la segunda puede ser el mapa o el juego: nunca inventar tamaños)."""
    n = len(archivos)
    fh = 58
    h = 120 + n * fh + (64 if nota else 26)
    ft = fuente("mb", 24)
    fe = fuente("mb", 16)
    fq = fuente("mb", 22)
    fno = fuente("b", 32, "Bold Condensed")
    fa = [ajustar(a[0], "m", 28, w - 480, minimo=16) for a in archivos]

    def fn(dt, dur, marcas):
        im, M = _cristal(w, h, alfa=.88)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220 * _eo(dt / .3))
        _txt(d, (M + 30, M + 40), "> " + ruta[:int(max(0, (dt - .05) * 60))], ft, AMBAR, "lm", 255, track=1)
        d.line((M + 26, M + 70, M + w - 26, M + 70), fill=GRIS + (110,), width=1)
        _txt(d, (M + 110, M + 92), cols[0], fe, GRIS, "lm", 200, track=2)
        _txt(d, (M + w - 340, M + 92), cols[1], fe, GRIS, "lm", 200, track=2)
        _txt(d, (M + w - 200, M + 92), cols[2], fe, GRIS, "lm", 200, track=2)
        k = n + (1 if nota else 0)
        ts = list(marcas) if marcas else [dur * .6 * (i + 1) / k for i in range(k)]
        while len(ts) < k:
            ts.append(ts[-1] + .6 if ts else .3)
        for i, (nom, tam, eti) in enumerate(archivos):
            u = _eo((dt - ts[i]) / .25)
            if u <= 0:
                continue
            y = M + 136 + i * fh
            hi = i in resalta
            if hi:
                d.rectangle((M + 20, y - 25, M + w - 20, y + 25), fill=AMBAR + (int(40 * u),), outline=AMBAR + (int(190 * u),), width=2)
            ext = nom.rsplit(".", 1)[-1].upper()[:4] if "." in nom else "DIR"
            d.rectangle((M + 34, y - 20, M + 88, y + 20), outline=(AMBAR if hi else GRIS) + (int(230 * u),), width=2)
            _txt(d, (M + 61, y), ext, fe, AMBAR if hi else BLANCO, "mm", 255 * u)
            _txt(d, (M + 110, y), nom[:int(max(0, (dt - ts[i]) * 70))], fa[i], BLANCO if hi else HUESO, "lm", 255 * u)
            _txt(d, (M + w - 340, y), tam, fq, GRIS, "lm", 220 * u)
            if eti:
                _txt(d, (M + w - 200, y), eti.upper(), fq, ROJO if hi else VERDE, "lm", 255 * u, track=1)
        if nota:
            u = _eo((dt - ts[n]) / .35)
            if u > 0:
                _txt(d, (M + w / 2, M + h - 36), nota.upper(), fno, ROJO, "mm", 255 * u, track=2)
        return _salida(im, dt, dur)
    return fn


# ================================================================== 3-dic-2026 (cod_villanos_zombies): MG nuevos (R48)
# Ayudas comunes de las seis piezas de este bloque (misteriosa, bobina, remitente, rastreo, operador, sensor).
FRIO = (226, 238, 255)          # haz de la Caja Misteriosa: SIEMPRE blanco frío (el cono cálido es del proyector)
SEPIA = (222, 196, 150)


def _llena(marcas, n, t0=.5, paso=.8):
    """Completa la lista de marcas hasta n (si faltan, una cada `paso` s desde la última o desde `t0`)."""
    mk = [float(m) for m in (marcas or [])]
    while len(mk) < n:
        mk.append((mk[-1] + paso) if mk else t0)
    return mk


def _desde(dt, t):
    """Segundos desde la marca t (negativo si aún no llega)."""
    return dt - t


def _gamma(im, g=.7, ganancia=1.0):
    """Aclara un retrato oscuro (g < 1 sube las sombras) sin quemar las luces."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    a[..., :3] = np.clip(255 * ((a[..., :3] / 255) ** g) * ganancia, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _tono(im, modo="bn", k=1.0):
    """«bn» blanco y negro · «sepia» película vieja · «nv» fósforo verde de visión nocturna. k = cuánto."""
    im = im.convert("RGBA")
    g = np.asarray(im.convert("L")).astype(np.float32) / 255
    a = np.asarray(im).astype(np.float32)
    if modo == "bn":
        t = np.stack([g * 255] * 3, -1)
    elif modo == "sepia":
        t = np.stack([g * SEPIA[0] * 1.08, g * SEPIA[1] * 1.0, g * SEPIA[2] * .86], -1) + 10
    else:
        t = np.stack([g * 90, g * 255, g * 120], -1)
    a[..., :3] = a[..., :3] * (1 - k) + np.clip(t, 0, 255) * k
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def _alfa(im, k):
    """Copia con la opacidad multiplicada por k."""
    if k >= .999:
        return im
    im = im.copy()
    im.putalpha(im.getchannel("A").point(lambda v: int(v * max(0.0, k))))
    return im


def _cuadrada(ruta, lado, arriba=.0, gamma=None, caja=None):
    """Retrato cuadrado para una casilla: como `_retrato` (cara visible, recorte por arriba) y, si se pide, aclarado.
    `arriba` = fracción del alto que se salta antes de recortar (p. ej. para dejar fuera una gorra con insignia).
    `caja` = (x0, y0, x1, y1) en fracciones de la imagen: recorte previo (p. ej. bajar el cuadro para que entre la bufanda)."""
    im = Image.open(ruta).convert("RGBA")
    if caja:
        w, h = im.size
        im = im.crop((int(caja[0] * w), int(caja[1] * h), int(caja[2] * w), int(caja[3] * h)))
    if arriba:
        w, h = im.size
        im = im.crop((0, int(h * arriba), w, h))
    w, h = im.size
    if h > w * 1.05:
        im = im.crop((0, 0, w, int(w * 1.05)))
    elif w > h * 1.05:
        c = (w - h) // 2
        im = im.crop((c, 0, c + h, h))
    fondo = Image.new("RGBA", im.size, OSCURO + (255,))
    fondo.alpha_composite(im)
    fondo = fondo.resize((lado, max(1, int(lado * fondo.height / fondo.width))), Image.LANCZOS).crop((0, 0, lado, lado))
    return _gamma(fondo, gamma) if gamma else fondo


def _bezier(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        a, b, c, e = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
    return out


def _brillo(im, radio=8, k=1.0):
    """Halo suave del propio dibujo (para siluetas que brillan)."""
    h = im.filter(ImageFilter.GaussianBlur(radio))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.alpha_composite(_alfa(h, k))
    out.alpha_composite(im)
    return out


def _pizza(lado, trazo=None, k=1.0, ancho=4):
    """Porción de pizza dibujada (no hay foto que la enseñe): a color, o solo el TRAZO de un color (fósforo del sensor)
    que se dibuja hasta la fracción k."""
    im = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    L = lado
    punta, iz, de = (L * .5, L * .94), (L * .08, L * .22), (L * .92, L * .22)
    arco = [(L * .5 + L * .46 * math.cos(math.radians(a)), L * .26 - L * .12 * math.sin(math.radians(a)))
            for a in range(180, -1, -10)]
    pep = [(L * .38, L * .36, L * .07), (L * .6, L * .34, L * .065), (L * .5, L * .55, L * .06), (L * .44, L * .73, L * .045)]
    if trazo is None:
        d.polygon([iz] + arco + [de, punta], fill=(246, 196, 84, 255))
        d.line(arco, fill=(196, 128, 58, 255), width=int(L * .09), joint="curve")
        for x, y, r in pep:
            d.ellipse((x - r, y - r, x + r, y + r), fill=(186, 52, 40, 255))
            d.ellipse((x - r * .45, y - r * .55, x - r * .05, y - r * .15), fill=(220, 100, 80, 255))
        return im
    camino = [punta, iz] + arco + [de, punta]
    tot = sum(math.dist(camino[i], camino[i + 1]) for i in range(len(camino) - 1))
    queda = tot * max(0.0, min(1.0, k))
    for i in range(len(camino) - 1):
        a, b = camino[i], camino[i + 1]
        s = math.dist(a, b)
        if queda <= 0:
            break
        f = min(1.0, queda / s)
        d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=trazo + (255,), width=ancho)
        queda -= s
    if k >= .7:
        for x, y, r in pep:
            d.ellipse((x - r, y - r, x + r, y + r), outline=trazo + (int(255 * min(1, (k - .7) / .3)),), width=max(2, ancho - 1))
    return im


# ------------------------------------------------------------------ C.misteriosa: la Caja Misteriosa reparte finales
def _arma(tipo, w, h, thundergun=None):
    """Silueta BLANCA (sin nombre) de lo que sale en la ruleta de la Caja: raygun | thundergun | wunderwaffe | mono."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = FRIO + (255,)
    if tipo == "thundergun" and thundergun:
        try:
            src = Image.open(thundergun).convert("L")
            src.thumbnail((w, h))
            a = src.point(lambda v: 0 if v < 34 else min(255, (v - 34) * 6))
            sil = Image.new("RGBA", src.size, c)
            sil.putalpha(a.filter(ImageFilter.MedianFilter(3)))
            im.alpha_composite(sil, ((w - src.width) // 2, (h - src.height) // 2))
            return im
        except Exception:
            tipo = "raygun"
    if tipo == "raygun":
        d.rounded_rectangle((w * .14, h * .30, w * .70, h * .56), radius=int(h * .12), fill=c)
        d.ellipse((w * .64, h * .22, w * .86, h * .64), fill=c)
        d.rectangle((w * .84, h * .38, w * .96, h * .48), fill=c)
        d.polygon([(w * .30, h * .54), (w * .46, h * .54), (w * .40, h * .94), (w * .26, h * .94)], fill=c)
        for k in range(3):
            x = w * (.22 + k * .13)
            d.polygon([(x, h * .30), (x + w * .07, h * .30), (x + w * .035, h * .14)], fill=c)
    elif tipo == "wunderwaffe":
        d.polygon([(w * .02, h * .52), (w * .24, h * .44), (w * .24, h * .66), (w * .06, h * .78)], fill=c)
        d.rectangle((w * .22, h * .46, w * .96, h * .58), fill=c)
        d.polygon([(w * .34, h * .58), (w * .44, h * .58), (w * .40, h * .86), (w * .31, h * .86)], fill=c)
        for k in range(3):
            x = w * (.46 + k * .14)
            d.ellipse((x - h * .11, h * .18, x + h * .11, h * .44), fill=c)
            d.rectangle((x - h * .04, h * .40, x + h * .04, h * .48), fill=c)
    else:                                                   # mono con platillos
        cx = w * .5
        d.ellipse((cx - h * .16, h * .10, cx + h * .16, h * .40), fill=c)
        d.ellipse((cx - h * .25, h * .16, cx - h * .12, h * .30), fill=c)
        d.ellipse((cx + h * .12, h * .16, cx + h * .25, h * .30), fill=c)
        d.polygon([(cx - h * .07, h * .02), (cx + h * .07, h * .02), (cx + h * .09, h * .12), (cx - h * .09, h * .12)], fill=c)
        d.ellipse((cx - h * .20, h * .38, cx + h * .20, h * .86), fill=c)
        for s in (-1, 1):
            d.line([(cx + s * h * .16, h * .50), (cx + s * h * .42, h * .44)], fill=c, width=int(h * .07))
            d.ellipse((cx + s * h * .42 - h * .14, h * .26, cx + s * h * .42 + h * .14, h * .62), outline=c, width=int(h * .05))
    return im


def _oso(lado):
    """El osito de peluche de la Caja (cuando se va): silueta hueso con sombra."""
    im = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    L = lado
    piel, osc = (196, 150, 96, 255), (120, 84, 50, 255)
    for (x, y, r) in ((.30, .14, .10), (.70, .14, .10)):
        d.ellipse((L * (x - r), L * (y - r), L * (x + r), L * (y + r)), fill=piel, outline=osc, width=3)
    d.ellipse((L * .18, L * .48, L * .82, L * .98), fill=piel, outline=osc, width=3)
    for (x, y, r) in ((.16, .62, .11), (.84, .62, .11), (.28, .90, .12), (.72, .90, .12)):
        d.ellipse((L * (x - r), L * (y - r), L * (x + r), L * (y + r)), fill=piel, outline=osc, width=3)
    d.ellipse((L * .22, L * .08, L * .78, L * .56), fill=piel, outline=osc, width=3)
    d.ellipse((L * .38, L * .30, L * .62, L * .48), fill=(226, 196, 150, 255))
    d.ellipse((L * .46, L * .31, L * .54, L * .37), fill=(30, 20, 14, 255))
    for x in (.38, .62):
        d.ellipse((L * (x - .035), L * .22, L * (x + .035), L * .29), fill=(20, 14, 10, 255))
    d.ellipse((L * .36, L * .62, L * .64, L * .84), fill=(226, 196, 150, 255))
    return im


def _caja_misteriosa(bw):
    """La Caja Misteriosa de frente: tablones de madera, esquinas de metal y las «?» que brillan en blanco frío.
    Devuelve (cuerpo, tapa_cerrada, tapa_abierta)."""
    bh = int(bw * .40)
    cuerpo = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(cuerpo)
    tonos = [(104, 68, 40), (122, 82, 48), (96, 62, 36)]
    for i in range(3):
        y0, y1 = i * bh / 3, (i + 1) * bh / 3
        d.rectangle((0, y0, bw, y1 - 3), fill=tonos[i] + (255,))
        d.line([(0, y1 - 2), (bw, y1 - 2)], fill=(40, 24, 14, 255), width=3)
        for k in range(5):
            x = (k * 53 + i * 31) % bw
            d.line([(x, y0 + 6), (x + 30, y0 + 9)], fill=(84, 54, 30, 160), width=1)
    for x in (0, bw - 18):
        d.rectangle((x, 0, x + 18, bh), fill=(70, 72, 74, 255))
        for y in (10, bh - 14):
            d.ellipse((x + 5, y, x + 12, y + 7), fill=(150, 156, 160, 255))
    f = fuente("i", int(bh * .62))
    glifos = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glifos)
    for x in (.28, .72):
        dg.text((bw * x, bh * .52), "?", font=f, fill=FRIO + (255,), anchor="mm")
    cuerpo.alpha_composite(_brillo(glifos, 7, 1.4))
    tap = Image.new("RGBA", (bw + 16, 30), (0, 0, 0, 0))
    dt_ = ImageDraw.Draw(tap)
    dt_.polygon([(14, 0), (bw + 2, 0), (bw + 16, 30), (0, 30)], fill=(128, 86, 52, 255), outline=(50, 30, 18, 255))
    dt_.line([(8, 15), (bw + 8, 15)], fill=(70, 44, 26, 255), width=2)
    abierta = Image.new("RGBA", (bw - 12, 64), (0, 0, 0, 0))
    da = ImageDraw.Draw(abierta)
    da.polygon([(10, 0), (bw - 22, 0), (bw - 12, 64), (0, 64)], fill=(70, 46, 28, 255), outline=(40, 24, 14, 255))
    for y in (21, 42):
        da.line([(4, y), (bw - 16, y)], fill=(48, 30, 18, 255), width=2)
    return cuerpo, tap, abierta


def misteriosa(tiradas, titulo="CAJA MISTERIOSA", w=900, h=460, thundergun=None, oso=True):
    """LA CAJA MISTERIOSA REPARTE FINALES (gancho de `cod_villanos_zombies`, 3-dic-2026). Panel translúcido de esquina:
    la Caja cae y abre la tapa (marca 0); su haz BLANCO FRÍO sube y, en cada tirada, la ruleta enseña 4 siluetas sin
    nombre (Ray Gun, Thundergun, Wunderwaffe, Mono) hasta que la tarjeta del villano CAE en la ranura justo en su marca;
    el rótulo se escribe a la derecha y la tarjeta anterior pasa a la fila de «repartidos». Cada tirada:
      dict(foto=ruta | "pizza", cab="MOTIVO", rotulo="UNA PIZZA", efecto=None | "eter" | "chip" | "traga" | "bufanda",
           rotulo2="…" (tras el efecto), chip=(ruta, "VIALES DE UN HÉROE MUERTO") para «chip», caja=(x0,y0,x1,y1) recorte
           relativo de la foto (la CARA, R44), gamma=…, bufanda_y=.64 (desde qué altura se busca lo rojo))
    efectos: «eter» el haz se desvanece (sin clic) y la viñeta del Éter oscurece la tarjeta · «chip» entra una ficha
    pequeña con la cara en gris · «traga» un tentáculo sale de la Caja y se traga la tarjeta · «bufanda» la tarjeta se
    deshace en polvo que SUBE hacia el haz y solo queda lo rojo (la bufanda, por tono). `oso`: marca final = el osito y
    la Caja se va: la risa/sacudida dura 0,6 s (poner la marca del oso ≥ 0,6 s antes de que acabe el tramo; en este video,
    risa terminada antes de 22,5 s). Marcas: [abre] + por tirada [cae] (+ [efecto]) + ([oso]). `thundergun` = imagen para
    su silueta."""
    tir = [dict(t) for t in tiradas]
    R = 168
    for t in tir:
        if t.get("foto") == "pizza":
            base = Image.new("RGBA", (R, R), OSCURO + (255,))
            base.alpha_composite(_pizza(int(R * .86)), (int(R * .07), int(R * .07)))
            t["img"] = base
        else:
            t["img"] = _cuadrada(t["foto"], R, gamma=t.get("gamma"), caja=t.get("caja"))
        if t.get("chip"):
            t["chip_img"] = _tono(_cuadrada(t["chip"][0], 84), "bn")
        if t.get("efecto") == "bufanda":                     # máscara de la bufanda por TONO (granate, bajo la barbilla)
            a = np.asarray(t["img"]).astype(np.int32)
            r, g, b = a[..., 0], a[..., 1], a[..., 2]
            yy = np.arange(R)[:, None] * np.ones((1, R))
            m = (r > g * 1.3) & (b > g * .8) & (r > 35) & (yy > R * t.get("bufanda_y", .64))   # b > g: fuera el fuego naranja
            mi = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
            mk = np.asarray(mi.filter(ImageFilter.MedianFilter(3))) > 128
            roja = a.copy()
            roja[..., 0] = np.clip(a[..., 0] * 1.6 + 40, 0, 255)
            roja[..., 1] = np.clip(a[..., 1] * 1.1 + 6, 0, 255)
            roja[..., 2] = np.clip(a[..., 2] * 1.0 + 8, 0, 255)
            roja[..., 3] = np.where(mk, 255, 0)
            t["bufanda_img"] = _brillo(Image.fromarray(roja.astype(np.uint8), "RGBA"), 5, 1.1)
            rng = np.random.default_rng(7)
            parts = []
            for y in range(0, R, 4):
                for x in range(0, R, 4):
                    if mk[y:y + 4, x:x + 4].mean() > .5:
                        continue
                    col = tuple(int(v) for v in a[y:y + 4, x:x + 4, :3].reshape(-1, 3).mean(0))
                    parts.append((x, y, col, rng.uniform(45, 115), rng.uniform(-20, 20),
                                  (1 - y / R) * .25 + rng.uniform(0, .35)))
            t["polvo"] = parts
    bw = 250
    cuerpo, tapa_c, tapa_a = _caja_misteriosa(bw)
    bh = cuerpo.height
    armas = [_brillo(_arma(k, 170, 96, thundergun), 6, 1.2) for k in ("raygun", "thundergun", "wunderwaffe", "mono")]
    oso_img = _oso(130)
    haz_h = h - 80
    haz = Image.new("RGBA", (bw + 120, haz_h), (0, 0, 0, 0))
    dh = ImageDraw.Draw(haz)
    for i in range(haz_h):
        k = 1 - i / haz_h                                     # i = 0 arriba (transparente) … abajo (fuerte)
        a = int(150 * k ** 1.6)
        half = (bw * .36) + (bw * .14) * (1 - k)
        cx = (bw + 120) / 2
        dh.line([(cx - half, i), (cx + half, i)], fill=FRIO + (a,))
    haz = haz.filter(ImageFilter.GaussianBlur(10))
    nucleo_ = Image.new("RGBA", haz.size, (0, 0, 0, 0))
    ImageDraw.Draw(nucleo_).rectangle(((bw + 120) / 2 - 18, 0, (bw + 120) / 2 + 18, haz_h), fill=(255, 255, 255, 60))
    haz.alpha_composite(nucleo_.filter(ImageFilter.GaussianBlur(14)))
    fcab = fuente("mb", 24)
    fcont = fuente("mb", 20)
    fT = fuente("mb", 24)
    fr = [ajustar(t.get("rotulo", "").upper(), "b", 64, w - 450, peso="Bold Condensed") for t in tir]
    fr2 = [ajustar((t.get("rotulo2") or "").upper(), "b", 40, w - 450, peso="SemiBold Condensed") for t in tir]
    fchip = [ajustar(t["chip"][1].upper(), "b", 30, w - 560, peso="SemiBold Condensed") if t.get("chip") else None for t in tir]
    n_m = 1 + sum(2 if t.get("efecto") else 1 for t in tir) + (1 if oso else 0)
    BX, BY = 190, h - 34                                       # centro-abajo de la Caja (coordenadas del panel)
    CY = 168                                                   # centro de la tarjeta en el haz
    fila_x0, fila_y, mini, gap = 410, h - 66, 74, 14

    def _tarjeta(img, borde=BLANCO, a=1.0):
        c = Image.new("RGBA", (R + 8, R + 8), (0, 0, 0, 0))
        c.alpha_composite(img, (4, 4))
        ImageDraw.Draw(c).rectangle((1, 1, R + 6, R + 6), outline=borde + (int(235 * a),), width=4)
        return _alfa(c, a)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n_m, .4, 1.2)
        # reparte las marcas: ev[i] = (t_cae, t_efecto | None)
        ev, j = [], 1
        for t in tir:
            if t.get("efecto"):
                ev.append((mk[j], mk[j + 1]))
                j += 2
            else:
                ev.append((mk[j], None))
                j += 1
        t_oso = mk[j] if oso else None
        im, M = _cristal(w, h, alfa=.58)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + w, M + h, 220 * _eo(dt / .3))
        _txt(d, (M + 30, M + 32), titulo[:int(max(0, dt * 50))], fcab, AMBAR, "lm", 255, track=3)
        actual = max([i for i, (tc, _) in enumerate(ev) if dt >= tc - .95] or [-1])
        if actual >= 0:
            _txt(d, (M + w - 30, M + 32), f"TIRADA {min(actual + 1, len(tir))}/{len(tir)}", fcont, GRIS, "rm", 220, track=2)
        # ---- la Caja cae y abre (marca 0) y, con el oso, se sacude y se va
        u0 = dt - mk[0]
        caida = (1 - _reb(u0 / .35)) * -160 if u0 < .35 else 0
        sube = 0.0
        sac = 0.0
        if t_oso is not None and dt >= t_oso:
            v = dt - t_oso
            sac = 5 * math.sin(v * 40) * max(0.0, 1 - v / .6) if v < .6 else 0      # risa corta: acaba antes de la marca +0,6
            sube = -90 * _eo((v - .6) / .4) if v > .6 else 0
        a_caja = _eo((u0 + .1) / .2) * (1 - _eo((dt - t_oso - .65) / .35) if t_oso is not None and dt > t_oso + .65 else 1)
        bx0 = M + BX - bw / 2 + sac
        by0 = M + BY - bh + caida + sube
        abre = _eo((u0 - .12) / .3)
        # ---- el haz (se desvanece con el efecto «eter» de la tirada en curso; vuelve con la siguiente tirada)
        a_haz = abre * a_caja
        if actual >= 0 and tir[actual].get("efecto") == "eter" and ev[actual][1] is not None and dt >= ev[actual][1]:
            nxt = ev[actual + 1][0] - .95 if actual + 1 < len(ev) else 1e9
            if dt < nxt:
                a_haz *= 1 - _eo((dt - ev[actual][1]) / .8)
        if a_haz > .01:
            hz = _alfa(haz, a_haz * (.85 + .15 * math.sin(dt * 9)))
            im.alpha_composite(hz, (int(M + BX - haz.width / 2 + sac), int(by0 - haz_h + 14)))
        # ---- fila de repartidos (las tiradas ya superadas)
        for i, (tc, te) in enumerate(ev):
            sx = M + fila_x0 + i * (mini + gap)
            d.rectangle((sx, M + fila_y - mini / 2, sx + mini, M + fila_y + mini / 2), outline=GRIS + (int(90 * _eo(dt / .4)),), width=1)
        for i, (tc, te) in enumerate(ev):
            sig = ev[i + 1][0] - .95 if i + 1 < len(ev) else (t_oso - .35 if t_oso is not None else 1e9)
            if dt < sig:
                continue
            v = _eo((dt - sig) / .45)
            t = tir[i]
            efe, te_ = t.get("efecto"), te
            if efe == "traga":
                sx = M + fila_x0 + i * (mini + gap)
                for k in range(0, mini, 10):
                    d.line([(sx + k, M + fila_y - mini / 2), (sx + min(mini, k + 5), M + fila_y - mini / 2)], fill=ROJO + (int(200 * v),), width=2)
                    d.line([(sx + k, M + fila_y + mini / 2), (sx + min(mini, k + 5), M + fila_y + mini / 2)], fill=ROJO + (int(200 * v),), width=2)
                _txt(d, (sx + mini / 2, M + fila_y), "—", fcont, ROJO, "mm", 220 * v)
                continue
            img = t.get("bufanda_img") if efe == "bufanda" else t["img"]
            if efe == "bufanda":
                base = Image.new("RGBA", (R, R), OSCURO + (255,))
                base.alpha_composite(img)
                img = base
            if efe == "eter":
                img = Image.blend(img, Image.new("RGBA", img.size, (12, 6, 20, 255)), .5)
            sz = int(R + (mini - R) * v)
            x0 = (M + BX - R / 2) + ((M + fila_x0 + i * (mini + gap)) - (M + BX - R / 2)) * v
            y0 = (M + CY - R / 2) + ((M + fila_y - mini / 2) - (M + CY - R / 2)) * v
            p = img.resize((sz, sz), Image.LANCZOS)
            im.alpha_composite(p, (int(x0), int(y0)))
            d.rectangle((x0, y0, x0 + sz, y0 + sz), outline=HUESO + (200,), width=2)
        # ---- la tirada en curso: ruleta → tarjeta → efecto
        if actual >= 0 and actual < len(tir):
            t = tir[actual]
            tc, te = ev[actual]
            sig = ev[actual + 1][0] - .95 if actual + 1 < len(ev) else (t_oso - .35 if t_oso is not None else 1e9)
            vivo = dt < sig
            if dt < tc and vivo:                                 # ruleta: 4 siluetas sin nombre, 0,2 s cada una
                k = int((dt - (tc - .95)) / .2) % 4
                a = armas[(k + actual) % 4]
                im.alpha_composite(_alfa(a, .95 * abre), (int(M + BX - a.width / 2 + sac), int(M + CY - a.height / 2 + 8 * math.sin(dt * 20))))
            elif vivo:
                u = dt - tc
                s = _reb(u / .32)
                img = t["img"]
                cx, cy, esc, a_t = M + BX + sac, M + CY, s, 1.0
                if t.get("efecto") == "traga" and te is not None and dt >= te:
                    v = dt - te
                    tir_k = _eo((v - .35) / .55)                     # la tarjeta baja hacia la Caja
                    cx += (M + BX - cx) * tir_k
                    cy += ((by0 + 10) - cy) * tir_k
                    esc *= 1 - .7 * tir_k
                    a_t = 1 - _eo((v - .7) / .2)
                if t.get("efecto") == "bufanda" and te is not None and dt >= te:
                    img = None                                      # se dibuja aparte (polvo + bufanda)
                if img is not None and a_t > 0:
                    if t.get("efecto") == "eter" and te is not None and dt >= te:
                        kk = _eo((dt - te) / .8)
                        img = Image.blend(img, Image.new("RGBA", img.size, (12, 6, 22, 255)), .5 * kk)
                    c = _tarjeta(img, AMBAR if u < .25 else BLANCO, a_t)
                    sz = max(4, int(c.width * esc))
                    c = c.resize((sz, sz), Image.LANCZOS)
                    im.alpha_composite(c, (int(cx - sz / 2), int(cy - sz / 2)))
                if t.get("efecto") == "eter" and te is not None and dt >= te:      # viñeta del Éter que se cierra
                    kk = _eo((dt - te) / 1.0)
                    V = R + 150
                    yy, xx = np.mgrid[0:V, 0:V]
                    rr = np.hypot(xx - V / 2, yy - V / 2) / (R * .72)        # 1 = esquina de la tarjeta
                    r0 = 1.0 - .62 * kk
                    al = np.clip((rr - r0) / .3, 0, 1) * np.clip((1.45 - rr) / .4, 0, 1) * 215 * kk   # se cierra y se apaga fuera
                    vg = np.zeros((V, V, 4), np.uint8)
                    vg[..., 0], vg[..., 1], vg[..., 2] = 14, 6, 26
                    vg[..., 3] = al.astype(np.uint8)
                    vim = Image.fromarray(vg, "RGBA").filter(ImageFilter.GaussianBlur(10))
                    im.alpha_composite(vim, (int(M + BX - V / 2), int(M + CY - V / 2)))
                if t.get("efecto") == "traga" and te is not None and dt >= te:     # tentáculo sencillo con ventosas
                    v = dt - te
                    crece = _eo(v / .35)
                    tipx, tipy = cx - 70 * (1 - _eo((v - .35) / .3)), cy + 20
                    p0 = (M + BX - 50 + sac, by0 + 6)
                    pts = _bezier(p0, (p0[0] - 150, p0[1] - 60), (tipx - 150, tipy + 90), (tipx, tipy), 46)
                    nvis = max(2, int(len(pts) * crece))
                    a_tt = 1 - _eo((v - 1.0) / .3)
                    for q in range(nvis):
                        rq = 17 - 12 * q / len(pts)
                        x_, y_ = pts[q]
                        d.ellipse((x_ - rq, y_ - rq, x_ + rq, y_ + rq), fill=(62, 70, 52, int(255 * a_tt)))
                    for q in range(3, nvis, 5):
                        rq = 5 - 3 * q / len(pts)
                        x_, y_ = pts[q]
                        d.ellipse((x_ - rq, y_ - rq - 6, x_ + rq, y_ + rq - 6), fill=HUESO + (int(255 * a_tt),))
                if t.get("efecto") == "bufanda" and te is not None and dt >= te:   # polvo que SUBE hacia el haz
                    v = dt - te
                    x0, y0 = int(cx - R / 2), int(cy - R / 2)
                    for (px, py, col, vy, vx, dl) in t["polvo"]:
                        if v < dl:
                            d.rectangle((x0 + px, y0 + py, x0 + px + 3, y0 + py + 3), fill=col + (255,))
                            continue
                        q = v - dl
                        al = 1 - q / .9
                        if al <= 0:
                            continue
                        X, Y = x0 + px + vx * q, y0 + py - vy * q - 30 * q * q
                        al *= min(1.0, max(0.0, (Y - (M + 58)) / 40))       # se apaga antes de tocar la cabecera
                        if al > 0:
                            d.rectangle((X, Y, X + 3, Y + 3), fill=tuple(min(255, int(c_ + 90 * q)) for c_ in col) + (int(255 * al),))
                    im.alpha_composite(t["bufanda_img"], (x0, y0))
                    d.rectangle((x0, y0, x0 + R, y0 + R), outline=HUESO + (int(160 * (1 - _eo(v / .6))),), width=3)
                # ---- rótulos de la derecha
                x = M + 410
                a_txt = _eo(u / .25)
                if t.get("cab"):
                    _txt(d, (x, M + 112), t["cab"].upper()[:int(max(0, u * 60))], fuente("b", 36, "Bold Condensed"), AMBAR, "lm",
                         255 * a_txt, track=3)                    # 3-dic: el nombre se lee en celular (antes 24 px)
                rot = t.get("rotulo", "").upper()
                _txt(d, (x, M + 166), rot[:int(max(0, (u - .1) * 40))], fr[actual], BLANCO, "lm", 255, track=1)
                if te is not None and dt >= te and t.get("rotulo2"):
                    v = dt - te
                    _txt(d, (x, M + 224), t["rotulo2"].upper()[:int(max(0, v * 45))], fr2[actual],
                         ROJO if t.get("efecto") in ("traga", "eter") else AMBAR, "lm", 255, track=1)
                if t.get("efecto") == "chip" and te is not None and dt >= te:
                    v = _eo((dt - te) / .35)
                    cx_ = x + 60 * (1 - v)
                    ch = t["chip_img"]
                    im.alpha_composite(_alfa(ch, v), (int(cx_), int(M + 258)))
                    d.rectangle((cx_, M + 258, cx_ + 84, M + 342), outline=GRIS + (int(230 * v),), width=2)
                    _txt(d, (cx_ + 104, M + 300), t["chip"][1].upper(), fchip[actual], HUESO, "lm", 255 * v, track=1)
        # ---- el osito: la Caja se va
        if t_oso is not None and dt >= t_oso - .35:
            if dt < t_oso:
                k = int((dt - (t_oso - .35)) / .12) % 4
                a = armas[k]
                im.alpha_composite(_alfa(a, .9 * a_caja), (int(M + BX - a.width / 2 + sac), int(M + CY - a.height / 2)))
            else:
                v = dt - t_oso
                s = _reb(v / .3)
                o = oso_img.resize((max(4, int(130 * s)), max(4, int(130 * s))), Image.LANCZOS)
                im.alpha_composite(_alfa(o, a_caja), (int(M + BX - o.width / 2 + sac), int(M + CY - o.height / 2 + sube)))
        # ---- la Caja (encima del haz y de la tarjeta que se traga)
        if a_caja > .01:
            im.alpha_composite(_alfa(cuerpo, a_caja), (int(bx0), int(by0)))
            if abre < 1:
                tc_ = _alfa(tapa_c, a_caja * (1 - abre))
                im.alpha_composite(tc_, (int(bx0 - 8), int(by0 - 30 + 8 * abre)))
            if abre > 0:
                ta = tapa_a.resize((tapa_a.width, max(2, int(tapa_a.height * abre))), Image.BICUBIC)
                im.alpha_composite(_alfa(ta, a_caja * abre), (int(bx0 + 6), int(by0 - ta.height)))
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ ayudas compartidas (estampa, agujeros, tirones)
def _estampa(im, texto, cx, cy, v, col=ROJO, tam=64, giro=-6, sub=None, tam_sub=.3, fondo=.55):
    """Sello que cae y se estampa (movimiento de `sello`: escala 1,6 → 1, giro y microsacudida). v = s desde la marca."""
    if v < 0:
        return
    s = 1.6 - .6 * _eo(v / .18)
    sac = 3 * math.sin(v * 70) * max(0.0, 1 - v / .25) if v < .25 else 0
    f = fuente("b", max(8, int(tam * s)), "Bold Condensed")
    tw = _ancho(texto, f) + tam * .9 + 3 * max(0, len(texto) - 1)   # 18-dic: el `track=3` también ocupa
    th = tam * s * 1.25
    al = 255 * _eo(v / .12)
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    dc.rectangle((cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2), outline=col + (int(al),), width=max(3, int(6 * s)),
                 fill=(0, 0, 0, int(al * fondo)))
    _txt(dc, (cx + sac, cy - (th * .12 if sub else 0)), texto, f, col, "mm", al, track=3)
    if sub:
        _txt(dc, (cx, cy + th * .32), sub, fuente("mb", max(8, int(tam * tam_sub * s))), col, "mm", al, track=2)
    im.alpha_composite(capa.rotate(-giro, center=(cx, cy), resample=Image.BICUBIC))


def _agujeros(im, formas):
    """Perfora el panel (alfa 0) para que se vea el clip de debajo: formas = [("rect"|"elipse", caja, alfa_que_queda)]."""
    if not formas:
        return im
    m = Image.new("L", im.size, 255)
    dm = ImageDraw.Draw(m)
    for tipo, caja, queda in formas:
        (dm.rectangle if tipo == "rect" else dm.ellipse)(caja, fill=int(255 * queda))
    im.putalpha(Image.fromarray((np.asarray(im.getchannel("A"), np.float32) * np.asarray(m, np.float32) / 255).astype(np.uint8)))
    return im


def _tirones(dt, t0, n, paso=.3, tiron=.14):
    """Avance INTERMITENTE de proyector: n tirones de un fotograma (cada uno dura `tiron` con rebote) cada `paso` s."""
    if dt < t0:
        return 0.0
    u = dt - t0
    k = int(u / paso)
    if k >= n:
        return float(n)
    return k + _reb((u - k * paso) / tiron)


def _grano(lado, semilla, k=26):
    """Grano de película + una raya vertical tenue (capa RGBA para encima de un fotograma)."""
    rng = np.random.default_rng(semilla)
    g = rng.normal(0, k, (lado, lado)).clip(-60, 60)
    a = np.zeros((lado, lado, 4), np.uint8)
    a[..., :3] = np.where(g[..., None] > 0, 255, 0)
    a[..., 3] = np.abs(g).astype(np.uint8)
    x = int(rng.uniform(.15, .85) * lado)
    a[:, x:x + 1, :3] = 230
    a[:, x:x + 1, 3] = 70
    return Image.fromarray(a, "RGBA")


# ------------------------------------------------------------------ C.bobina: dentro de la película = atrapado
def bobina(atrapados, quien=None, dueno=None, titulo="BOBINA 17 / EXPEDIENTE 141", frasco="FRASCO DE ALMAS · CINE ORIGINAL",
           saldo=("SALIÓ", "ATRAPADOS"), modo="grande", escala_banda=.62):
    """LA BOBINA DE 35 mm DE LOS ATRAPADOS (p17 de `cod_villanos_zombies`, 3-dic-2026). Quién quedó DENTRO de la película
    (en la tira, en SEPIA) y quién salió (en «la sala», a COLOR). Una tira de celuloide cruza el panel con perforaciones de
    verdad (huecos por los que se ve el clip); la VENTANILLA del proyector (escuadras ámbar, lámpara que parpadea) lanza su
    haz cálido hacia arriba. El estado sale SOLO de las marcas, así varias llamadas con las MISMAS anclas (grande → banda →
    grande) quedan continuas; `modo="banda"` = el mismo dibujo a `escala_banda` para el tercio inferior sobre un clip.
      atrapados = [(nombre, ruta_cara)]  ·  quien = (nombre, ruta) a color en la sala  ·  dueno = (nombre, ruta) fotograma ROJO
    Marcas: 0 entran los atrapados (tirones de proyector, cada uno se enciende al pasar por la ventanilla) · 1 el fotograma del
    dueño entra en ROJO, haz rojo 1 s, «ALMA: VENDIDA» · 2 `quien` es succionado por el haz y EMPALMADO en la tira · 3 se QUEMA
    el fotograma del dueño · 4 dos tijeretazos: `quien` salta FUERA, recupera el color, escuadras VERDES «FUERA» (queda el hueco)
    · 5 «DENTRO» en rojo sobre los atrapados y las perforaciones parpadean en rojo · 6 la tira se ENROLLA en el carrete (sin ◄◄)
    y a +1,25 s aterriza el FRASCO con sus caras · 7 saldo verde «SALIÓ n» · 8 la cola de la tira se suelta y aletea en el
    carrete («FIN DE BOBINA») y el frasco brilla · 9 (o 8 + 0,9 s) sello rojo «ATRAPADOS n». Sin clic ni apagón: el único
    apagón del video es el de `sensor`."""
    W0, H0 = 1560, 600
    LF, SP = 150, 190                                   # lado de la cara del fotograma · paso entre fotogramas
    SY0, SY1 = 318, 568                                 # la tira (coordenadas del panel)
    GX = 1060                                           # centro de la ventanilla
    n = len(atrapados)
    sep = []
    for i, (nom, ruta) in enumerate(atrapados):
        c = _cuadrada(ruta, LF)
        s = _tono(c, "sepia")
        s.alpha_composite(_grano(LF, 11 + i))
        sep.append((nom, c, s))
    q_col = _cuadrada(quien[1], LF) if quien else None
    q_sep = None
    if quien:
        q_sep = _tono(q_col, "sepia")
        q_sep.alpha_composite(_grano(LF, 5))
    d_img = None
    if dueno:
        dc = _cuadrada(dueno[1], LF)
        g = np.asarray(dc.convert("L")).astype(np.float32) / 255
        a = np.zeros((LF, LF, 4), np.uint8)
        a[..., 0] = np.clip(40 + g * 230, 0, 255)
        a[..., 1] = np.clip(g * 60, 0, 255)
        a[..., 2] = np.clip(g * 50, 0, 255)
        a[..., 3] = 255
        d_img = Image.fromarray(a, "RGBA")
        d_img.alpha_composite(_grano(LF, 3))
    # contenido de la tira por índice: L = guía, A = atrapado i, D = dueño, E = vacío para `quien`
    cont = ["L"] * 3 + [("A", i) for i in range(n)] + (["D"] if dueno else []) + (["E"] if quien else []) + ["L"] * 6
    iA0 = 3
    iD = iA0 + n if dueno else None
    iE = iA0 + n + (1 if dueno else 0) if quien else None
    off0 = -1.0                                         # antes de la marca 0 solo se ven guías: los atrapados entran por la derecha
    n_tir = int(iA0 + n - 1 - off0)                     # tirones hasta que el último atrapado queda en la ventanilla
    _kb = modo == "banda"                               # 3-dic: en banda todo se encoge a `escala_banda`: letra mayor
    fcab = fuente("mb", 34 if _kb else 24)
    fmini = fuente("mb", 18)
    fnom = fuente("b", 46 if _kb else 26, "Bold Condensed")
    fden = fuente("mb", 32) if _kb else fmini
    hden = 42 if _kb else 26
    fq = ajustar(quien[0].upper() if quien else "", "b", 26, 230, peso="Bold Condensed")
    fsal = fuente("b", 92, "Bold Condensed")
    fband = ajustar(frasco.upper(), "mb", 18, 270)
    WX, WY = 330, 96                                    # tarjeta de `quien` en la sala
    FX, FY = 760, 316                                   # centro del frasco
    RX, RY, RR = 1330, 430, 112                         # carrete

    def _foto(dt, mk, j):
        """Imagen del fotograma j (o None)."""
        t = cont[j] if 0 <= j < len(cont) else "L"
        if t == "L":
            return None, "L"
        if t == "D":
            return (d_img, "D") if dt >= mk[1] else (None, "L")
        if t == "E":
            return (q_sep if dt >= mk[2] + .9 else None), "E"
        return sep[t[1]][2], "A"

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 10, .6, 1.4)
        if len(marcas or []) < 10:
            mk[9] = mk[8] + .9
        im, M = _cristal(W0, H0, alfa=.74)
        d = ImageDraw.Draw(im)
        _escuadras(d, M, M, M + W0, M + H0, 220 * _eo(dt / .3))
        agu = []
        _txt(d, (M + 30, M + 34), titulo[:int(max(0, dt * 50))], fcab, AMBAR, "lm", 255, track=3)
        _txt(d, (M + W0 - 30, M + 34), "VENTANILLA · 24 FPS", fmini, GRIS, "rm", 200, track=2)
        # ---- desplazamiento de la tira (fotogramas avanzados)
        off = off0 + _tirones(dt, mk[0], n_tir, .3) + (_tirones(dt, mk[1], 1) if dueno else 0) + \
            (_tirones(dt, mk[2], 1) if quien else 0)
        enrolla = _eo((dt - mk[6]) / 1.1) if dt >= mk[6] else 0.0          # la tira se va al carrete
        en_ventana = int(round(off))
        # ---- haz del proyector (color según el momento) y lámpara
        lampara = .9 + .1 * math.sin(dt * 2 * math.pi * 24 / 4)
        col_haz = AMBAR
        if dueno and mk[1] <= dt < mk[1] + 1.0:
            col_haz = ROJO
        if quien and mk[2] <= dt < mk[2] + 1.0:
            col_haz = BLANCO
        haz = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(haz)
        top = M + 58
        for i in range(0, SY0 - 58, 3):
            y = M + SY0 - i
            k = i / (SY0 - 58)
            half = 80 + 150 * k
            dh.line([(M + GX - half, y), (M + GX + half, y)], fill=col_haz + (int(52 * (1 - k) ** .7 * lampara * (1 - .6 * enrolla)),),
                    width=3)
        im.alpha_composite(haz.filter(ImageFilter.GaussianBlur(6)))
        rng = np.random.default_rng(int(dt * 8))                                   # motas que suben por el haz
        for _ in range(14):
            yy = top + rng.uniform(0, SY0 - 70)
            xx = M + GX + rng.uniform(-1, 1) * (80 + 150 * (1 - (yy - top) / (SY0 - 58)))
            d.ellipse((xx - 1.5, yy - 1.5, xx + 1.5, yy + 1.5), fill=HUESO + (90,))
        # ---- la sala: tarjeta de `quien` (a color) y su estado
        if quien:
            a_q = _eo((dt - .2) / .3)
            fuera = dt >= mk[4]
            dentro = mk[2] <= dt < mk[4] + .7
            if not dentro or dt < mk[2] + .3:
                img = q_col
                x0, y0 = M + WX, M + WY
                if a_q > 0:
                    im.alpha_composite(_alfa(img, a_q), (x0, y0))
                    _escuadras(d, x0 - 10, y0 - 10, x0 + LF + 10, y0 + LF + 10, 230 * a_q, L=22,
                               color=VERDE if fuera else BLANCO, ancho=3)
                    _txt(d, (x0 + LF / 2, y0 + LF + 30), quien[0].upper(), fq, BLANCO, "mm", 255 * a_q, track=1)
                    _txt(d, (x0 + LF / 2, y0 + LF + 58), "FUERA" if fuera else "DIRECTOR", fmini,
                         VERDE if fuera else GRIS, "mm", 230 * a_q, track=3)
                if dueno and mk[1] + .3 <= dt and not fuera:                         # etiqueta roja colgada
                    v = _eo((dt - mk[1] - .3) / .3)
                    tx, ty = x0 + LF + 8, y0 + 18 + 8 * math.sin((dt - mk[1]) * 5) * max(0, 1 - (dt - mk[1]) / 2)
                    d.line([(x0 + LF - 6, y0 + 8), (tx + 10, ty)], fill=ROJO + (int(220 * v),), width=2)
                    d.rectangle((tx, ty, tx + 150, ty + 30), fill=ROJO + (int(215 * v),))
                    _txt(d, (tx + 75, ty + 15), "ALMA: VENDIDA", fmini, BLANCO, "mm", 255 * v, track=1)
        # ---- la tira (se dibuja en su capa; las perforaciones se perforan al final)
        a_tira = 1 - enrolla
        if a_tira > .01:
            tira = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dt_ = ImageDraw.Draw(tira)
            dx_enr = enrolla * 700
            dt_.rectangle((M + 4, M + SY0, M + W0 - 4, M + SY1), fill=(22, 17, 12, 238))
            px0 = (-(off * SP) % 38)
            alarma = (mk[5] <= dt < mk[5] + .9) and int((dt - mk[5]) / .22) % 2 == 0
            for x in np.arange(M + 10 + px0, M + W0 - 20, 38):
                for (ya, yb) in ((SY0 + 9, SY0 + 25), (SY1 - 25, SY1 - 9)):
                    if alarma:
                        dt_.rounded_rectangle((x - 1, M + ya - 1, x + 15, M + yb + 1), radius=4, outline=ROJO + (255,), width=2)
                    agu.append(("rect", (x, M + ya, x + 14, M + yb), 0.0))
            for j in range(len(cont)):
                cx = M + GX + (j - off) * SP + dx_enr
                if cx < M - 60 or cx > M + W0 + 60:
                    continue
                x0, y0 = cx - 84, M + SY0 + 32
                dt_.rectangle((x0, y0, x0 + 168, M + SY1 - 32), fill=(8, 6, 4, 255))
                img, tipo = _foto(dt, mk, j)
                en_vent = j == en_ventana and enrolla == 0
                luz = 1.0 if en_vent else .78
                if tipo == "D" and dt >= mk[3]:                                     # quemado
                    v = dt - mk[3]
                    r = 115 * _eo(v / .8)
                    cxy = (cx, y0 + 90)
                    if img is not None:
                        tira.alpha_composite(img, (int(x0 + 9), int(y0 + 4)))
                    for (rr_, c_) in ((r + 14, (120, 30, 20)), (r + 7, ROJO), (r + 3, AMBAR), (r, BLANCO)):
                        dt_.ellipse((cxy[0] - rr_, cxy[1] - rr_ * .9, cxy[0] + rr_, cxy[1] + rr_ * .9),
                                    fill=c_ + (int(255 * (1 if v < 1.2 else .7)),))
                    agu.append(("elipse", (cxy[0] - r, cxy[1] - r * .9, cxy[0] + r, cxy[1] + r * .9), 0.0))
                    continue
                if tipo == "E" and dt >= mk[4] + .15:                                # hueco limpio: `quien` se fue
                    agu.append(("rect", (x0 + 2, M + SY0 + 30, x0 + 166, M + SY1 - 30), 0.0))
                    dt_.line([(x0 + 1, M + SY0 + 26), (x0 + 1, M + SY1 - 26)], fill=BLANCO + (200,), width=2)
                    dt_.line([(x0 + 167, M + SY0 + 26), (x0 + 167, M + SY1 - 26)], fill=BLANCO + (200,), width=2)
                    continue
                if img is not None:
                    p = img if luz >= 1 else Image.blend(img, Image.new("RGBA", img.size, (0, 0, 0, 255)), 1 - luz)
                    tira.alpha_composite(p, (int(x0 + 9), int(y0 + 4)))
                    nom = None
                    if tipo == "A":
                        nom = sep[cont[j][1]][0].upper()
                    elif tipo == "D":
                        nom = dueno[0].upper()
                    elif tipo == "E":
                        nom = quien[0].upper()
                    if nom and j <= off + .5:
                        _txt(dt_, (cx, M + SY1 - 52), nom, fnom, ROJO if tipo == "D" else HUESO, "mm", 255)
                    if tipo == "E":                                                    # cinta de empalme
                        cint = Image.new("RGBA", (150, 30), AMBAR + (225,))
                        _txt(ImageDraw.Draw(cint), (75, 15), "EMPALME", fmini, OSCURO, "mm", 255, track=2)
                        cint = cint.rotate(-8, expand=True, resample=Image.BICUBIC)
                        tira.alpha_composite(cint, (int(cx - cint.width / 2), int(y0 - 6)))
                    if tipo == "A" and dt >= mk[5]:                                    # DENTRO
                        v = _eo((dt - mk[5]) / .3)
                        dt_.rectangle((x0 + 9, y0 + 4, x0 + 9 + LF, y0 + 4 + LF), outline=ROJO + (int(255 * v),), width=4)
                        dt_.rectangle((x0 + 9, y0 + 4, x0 + 9 + LF, y0 + 4 + hden), fill=ROJO + (int(225 * v),))
                        _txt(dt_, (cx, y0 + 4 + hden / 2), "DENTRO"[:int(max(0, (dt - mk[5]) * 30))], fden, BLANCO, "mm", 255 * v,
                             track=3)
                else:                                                                  # cola de guía: círculo y cruz
                    gy = y0 + 4 + LF / 2
                    dt_.ellipse((cx - 52, gy - 52, cx + 52, gy + 52), outline=(70, 60, 46, 200), width=3)
                    dt_.line([(cx - 70, gy), (cx + 70, gy)], fill=(70, 60, 46, 170), width=2)
                    dt_.line([(cx, gy - 70), (cx, gy + 70)], fill=(70, 60, 46, 170), width=2)
                if en_vent and img is not None:
                    dt_.rectangle((x0 + 9, y0 + 4, x0 + 9 + LF, y0 + 4 + LF), outline=AMBAR + (int(120 * lampara),), width=2)
            im.alpha_composite(_alfa(tira, a_tira))
            if dt >= mk[6]:                                                            # las perforaciones se van con la tira
                agu = [a_ for a_ in agu if a_[0] != "rect" or a_tira > .5]
        # ---- `quien` succionado por el haz (marca 2) y saltando fuera (marca 4)
        if quien and mk[2] + .3 <= dt < mk[2] + .9:
            u = _eo((dt - mk[2] - .3) / .6)
            x = (M + WX + LF / 2) + ((M + GX) - (M + WX + LF / 2)) * u
            y = (M + WY + LF / 2) + ((M + SY0 + 36 + LF / 2) - (M + WY + LF / 2)) * u
            img = Image.blend(q_col, q_sep, u)
            img = img.resize((LF, int(LF * (1 + .5 * math.sin(u * math.pi)))), Image.BICUBIC).rotate(-14 * math.sin(u * math.pi),
                                                                                                    expand=True, resample=Image.BICUBIC)
            im.alpha_composite(img, (int(x - img.width / 2), int(y - img.height / 2)))
        if quien and mk[4] <= dt < mk[4] + .7:
            v = dt - mk[4]
            if v < .25:                                                                # tijeretazos
                for sx in (-84, 84):
                    x = M + GX + sx
                    d.line([(x - 22, M + SY0 + 20), (x + 22, M + SY1 - 20)], fill=BLANCO + (int(255 * (1 - v / .25)),), width=5)
            u = _reb((v - .1) / .6) if v > .1 else 0
            x = (M + GX) + ((M + WX + LF / 2) - (M + GX)) * u
            y = (M + SY0 + 36 + LF / 2) + ((M + WY + LF / 2) - (M + SY0 + 36 + LF / 2)) * u
            img = Image.blend(q_sep, q_col, _eo((v - .1) / .4))
            im.alpha_composite(img, (int(x - LF / 2), int(y - LF / 2)))
        # ---- la ventanilla (escuadras ámbar y lámpara)
        if enrolla < 1:
            a_v = 255 * (1 - enrolla) * _eo((dt - .1) / .3)
            _escuadras(d, M + GX - 96, M + SY0 + 20, M + GX + 96, M + SY1 - 20, a_v * lampara, L=26, color=AMBAR, ancho=4)
        # ---- el carrete (marca 6) con la cola que aletea (marca 8)
        if dt >= mk[6]:
            v = dt - mk[6]
            a_r = _eo(v / .35)
            giro = v * (900 if v < 1.1 else 300)
            rad = RR * (.55 + .45 * enrolla)
            d.ellipse((M + RX - RR, M + RY - RR, M + RX + RR, M + RY + RR), outline=GRIS + (int(200 * a_r),), width=4,
                      fill=(16, 18, 20, int(200 * a_r)))
            d.ellipse((M + RX - rad, M + RY - rad, M + RX + rad, M + RY + rad), fill=(46, 36, 26, int(235 * a_r)))
            for k in range(3):
                ang = math.radians(giro + k * 120)
                d.ellipse((M + RX + math.cos(ang) * RR * .5 - 18, M + RY + math.sin(ang) * RR * .5 - 18,
                           M + RX + math.cos(ang) * RR * .5 + 18, M + RY + math.sin(ang) * RR * .5 + 18), fill=(10, 10, 12, int(255 * a_r)))
            d.ellipse((M + RX - 12, M + RY - 12, M + RX + 12, M + RY + 12), fill=GRIS + (int(255 * a_r),))
            if enrolla < 1:                                                            # la tira entra al carrete
                d.line([(M + GX + 100, M + (SY0 + SY1) / 2), (M + RX, M + RY - rad)], fill=(40, 30, 22, int(230 * (1 - enrolla))), width=34)
            if dt >= mk[8]:                                                            # la cola suelta aletea
                w_ = dt - mk[8]
                base = (M + RX + rad * .2, M + RY - rad + 4)
                pts = []
                for q in range(9):
                    s_ = q / 8
                    pts.append((base[0] + 70 * s_, base[1] - 10 * s_ + 26 * s_ * math.sin(w_ * 22 - q * .9)))
                d.line(pts, fill=(60, 46, 32, 240), width=26, joint="curve")
                _txt(d, (M + RX, M + RY + RR + 26), "FIN DE BOBINA"[:int(w_ * 30)], fuente("mb", 26), GRIS, "mm", 230, track=3)
        # ---- el frasco de almas (cae a +1,25 s de la marca 6)
        if dt >= mk[6] + .5:
            v = dt - mk[6] - .5
            caida = (1 - _reb(v / .75)) * -420 if v < .75 else 0
            fx, fy = M + FX, M + FY + caida
            fw, fh = 330, 300
            brilla = .55 + .45 * (_eo((dt - mk[8]) / .4) if dt >= mk[8] else 0) * (.85 + .15 * math.sin(dt * 7))
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            dc.rounded_rectangle((fx - fw / 2, fy - fh / 2, fx + fw / 2, fy + fh / 2), radius=46, fill=(220, 230, 235, 26))
            aura = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(aura).ellipse((fx - fw * .42, fy - fh * .36, fx + fw * .42, fy + fh * .4), fill=HUESO + (int(110 * brilla),))
            capa.alpha_composite(aura.filter(ImageFilter.GaussianBlur(28)))
            for i, (nom, c, s) in enumerate(sep):                                     # las caras: 2 x 2, flotando
                ang = dt * 1.3 + i * math.pi / 2
                ox = (-1 if i % 2 == 0 else 1) * 62 + 6 * math.cos(ang)
                oy = (-1 if i < 2 else 1) * 62 + 6 * math.sin(ang) + 8
                fc = s.resize((96, 96), Image.LANCZOS)
                fc = _alfa(_brillo(fc, 6, .5), .92)
                capa.alpha_composite(fc, (int(fx + ox - 48), int(fy + oy - 48)))
            dc.rounded_rectangle((fx - fw / 2, fy - fh / 2, fx + fw / 2, fy + fh / 2), radius=46, outline=BLANCO + (170,), width=4)
            dc.line([(fx - fw / 2 + 26, fy - fh / 2 + 40), (fx - fw / 2 + 26, fy + fh / 2 - 60)], fill=(255, 255, 255, 120), width=6)
            dc.line([(fx + fw / 2 - 30, fy - fh / 2 + 60), (fx + fw / 2 - 30, fy - fh / 2 + 120)], fill=(255, 255, 255, 90), width=4)
            dc.rounded_rectangle((fx - fw / 2 + 18, fy - fh / 2 - 26, fx + fw / 2 - 18, fy - fh / 2 + 4), radius=8,
                                 fill=(70, 72, 74, 245), outline=(30, 30, 32, 255), width=2)
            dc.rectangle((fx - 150, fy + fh / 2 - 46, fx + 150, fy + fh / 2 - 14), fill=(16, 12, 10, 225))
            _txt(dc, (fx, fy + fh / 2 - 30), frasco.upper()[:int(max(0, (v - .7) * 40))], fband, AMBAR, "mm", 255, track=1)
            im.alpha_composite(_alfa(capa, _eo(v / .15)))
        # ---- saldo verde (marca 7) y sello rojo (marca 9)
        if quien and dt >= mk[7]:
            v = dt - mk[7]
            s = _reb(v / .35)
            f = fuente("b", max(8, int(92 * s)), "Bold Condensed")
            _txt(d, (M + WX + LF / 2, M + WY + LF + 132), f"{saldo[0]} 1", f, VERDE, "mm", 255 * _eo(v / .15), track=2)
        if dt >= mk[9]:
            _estampa(im, f"{saldo[1]} {n}", M + FX, M + FY + 196, dt - mk[9], ROJO, 58)
        im = _agujeros(im, agu)
        if modo == "banda":
            im = im.resize((int(im.width * escala_banda), int(im.height * escala_banda)), Image.LANCZOS)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ C.remitente: la carta de dos manos
_FMANO = {"lucida": "C:/Windows/Fonts/LHANDW.TTF", "kunstler": "C:/Windows/Fonts/KUNSTLER.TTF",
          "mistral": "C:/Windows/Fonts/MISTRAL.TTF", "segoe": "C:/Windows/Fonts/segoesc.ttf", "ink": "C:/Windows/Fonts/Inkfree.ttf"}


def _fmano(nombre, tam):
    """Letra manuscrita (si falta la fuente, Segoe Script o Ink Free)."""
    k = ("mano", nombre, int(tam))
    if k not in _fc:
        for r in (_FMANO.get(nombre), _FMANO["segoe"], _FMANO["ink"]):
            try:
                _fc[k] = ImageFont.truetype(r, int(tam))
                break
            except Exception:
                continue
    return _fc[k]


def _mano_ajusta(s, nombre, tam, ancho):
    while tam > 14 and _D.textlength(s, font=_fmano(nombre, tam)) > ancho:
        tam -= 1
    return _fmano(nombre, tam)


def _bolsa(w, h, cinta="EXPEDIENTE 141 · PRUEBA"):
    """Bolsa de pruebas de plástico TERMOSELLADO: cuerpo transparente con reflejos, el sello estriado arriba, la cinta roja
    y el recuadro blanco para escribir. Devuelve (fondo, brillo) para poner la carta en medio."""
    fondo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(fondo)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=14, fill=(214, 224, 232, 38), outline=(235, 242, 248, 150), width=3)
    d.rectangle((0, 0, w - 1, 46), fill=(226, 232, 238, 120))                           # sello termosellado estriado
    for x in range(4, w - 4, 7):
        d.line([(x, 6), (x, 40)], fill=(255, 255, 255, 95), width=2)
    d.line([(0, 48), (w, 48)], fill=(255, 255, 255, 170), width=2)
    d.rectangle((0, 56, w - 1, 92), fill=ROJO + (235,))                                  # cinta de pruebas
    f = fuente("b", 24, "Bold Condensed")
    _txt(d, (w / 2, 74), (cinta + "   ·   " + cinta).upper(), f, BLANCO, "mm", 255, track=2)
    brillo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    db = ImageDraw.Draw(brillo)
    db.polygon([(w * .08, h), (w * .30, h), (w * .78, 100), (w * .58, 100)], fill=(255, 255, 255, 34))   # reflejo diagonal
    db.polygon([(w * .62, h), (w * .68, h), (w * .98, h * .45), (w * .94, h * .42)], fill=(255, 255, 255, 26))
    for y in (h * .38, h * .71):                                                         # arrugas del plástico
        db.line([(8, y), (w * .3, y + 14), (w * .55, y - 6), (w - 8, y + 10)], fill=(255, 255, 255, 40), width=2)
    return fondo, brillo.filter(ImageFilter.GaussianBlur(2))


def remitente(carta, firma, firma_real, autor, foto, de, para, nota_de=None, prueba="PRUEBA", foto_caja=None, horas=None,
              remate=None, flecha_para=None, dock=(.50, .19, .46), recreacion="RECREACIÓN", velo_abajo=None, w=1920,
              h=1080):
    """LA CARTA DE DOS MANOS (p14 de `cod_villanos_zombies`, 3-dic-2026; Von List escribía las cartas de «Sasha»). Lienzo
    transparente de w×h (va con x=.5, y=.5): una carta dentro de una BOLSA DE PRUEBAS de plástico termosellado (sello
    estriado, cinta roja, reflejos) y debajo una ficha de cristal con DE / PARA (por encima de y≈870: deja libres los
    subtítulos del clip). La carta lleva SIEMPRE la pastilla «RECREACIÓN» (R36).
      carta = renglones (2-3 cortos) · firma = firma falsa (Kunstler Script) · firma_real = la verdadera (Mistral)
      autor + foto = cara del autor real (`foto_caja` = recorte previo en fracciones, p. ej. sin la insignia del cuello)
      horas + remate = segundo acto (ciclos de día y noche = horas/24 y la palabra final); None = termina en el acto 1
      flecha_para = (x, y) del retrato del destinatario EN EL CLIP (fracciones; solo si su identidad está comprobada, R32)
      dock = (x, y, escala) de reposo durante la cita (pequeño, arriba: no tapa subtítulos ni retratos del intel)
      velo_abajo = y (fracción) desde donde un velo oscuro tapa los subtítulos en inglés del clip (3-dic-2026), o None
    Marcas: 0 cae la bolsa + ficha · 1 nota roja junto al remitente · 2 la carta se escribe sola (plumín ámbar) y asoman 2
    sobres · 3 PARA late (+ línea al retrato) · 4 un VISOR NOCTURNO (lente circular con aro, retícula y grano) recorre los
    renglones a mano y bajo él la carta está escrita con OTRA letra · 5 el visor se abre (iris): toda la carta con la mano
    real; DE tachado → autor en ámbar; su cara se engancha con un clip, «AUTOR REAL» · 6 reposo pequeño (dock) · 7 ★ la
    carta se ARRUGA en la bolsa · 8 vuelve al centro · 9 BALAZO en la firma real (destello, sacudida, agujero que deja ver el
    clip, briznas) · 10 ciclos de día y noche con luz de ventana (la noche baja a ~.5, nunca a negro), ENCERRADO 00 → n H ·
    11 remate rojo («3 DÍAS» / «CON EL CADÁVER»)."""
    BW, BH = 560, 620
    LW, LH = 480, 480
    LX, LY = (BW - LW) // 2, 108                                       # la carta dentro de la bolsa
    LAY = 820                                                           # lado de la capa bolsa + foto
    BX, BY = (LAY - BW) // 2, 70                                        # la bolsa dentro de la capa
    bolsa_f, bolsa_b = _bolsa(BW, BH)
    papel = Image.new("RGBA", (LW, LH), (236, 226, 204, 255))
    dp = ImageDraw.Draw(papel)
    for y in range(132, LH - 40, 72):
        dp.line([(24, y), (LW - 24, y)], fill=(170, 160, 140, 110), width=1)
    dp.rectangle((0, 0, LW - 1, LH - 1), outline=(190, 178, 150, 255), width=2)

    def _texto_carta(mano, firma_, tinta, tam_firma):
        capa = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        dc = ImageDraw.Draw(capa)
        cajas = []
        for i, ln in enumerate(carta):
            f = _mano_ajusta(ln, mano, 52, LW - 56)
            y = 124 + i * 72
            dc.text((28, y), ln, font=f, fill=tinta + (255,), anchor="ls")
            cajas.append((28, y - 52, 28 + dc.textlength(ln, font=f), y + 12))
        ff = _mano_ajusta(firma_, "kunstler" if mano == "lucida" else "mistral", tam_firma, LW - 70)
        yf = LH - 96
        xf = LW - 34 - dc.textlength(firma_, font=ff)
        dc.text((xf, yf), firma_, font=ff, fill=tinta + (255,), anchor="ls")
        cajas.append((xf, yf - tam_firma * .8, LW - 34, yf + tam_firma * .3))
        return capa, cajas, (xf + (LW - 34 - xf) / 2, yf - tam_firma * .25)

    tA, cajasA, firmaA = _texto_carta("lucida", firma, (40, 44, 90), 124)
    tB, cajasB, firmaB = _texto_carta("mistral", firma_real, (30, 30, 34), 92)
    corazon = Image.new("RGBA", (46, 42), (0, 0, 0, 0))
    ImageDraw.Draw(corazon).polygon([(23, 40), (2, 16), (9, 3), (23, 12), (37, 3), (44, 16)], fill=(150, 40, 50, 230))
    nv_fondo = Image.new("RGBA", (LW, LH), (12, 40, 20, 255))
    for y in range(0, LH, 3):
        ImageDraw.Draw(nv_fondo).line([(0, y), (LW, y)], fill=(0, 0, 0, 60))
    tB_nv = Image.new("RGBA", (LW, LH), (170, 255, 180, 0))
    tB_nv.putalpha(tB.getchannel("A"))
    tB_nv = _brillo(tB_nv, 4, 1.0)
    pastilla = Image.new("RGBA", (190, 40), (0, 0, 0, 0))                    # RECREACIÓN, siempre a la vista
    dpa = ImageDraw.Draw(pastilla)
    dpa.rounded_rectangle((0, 0, 189, 39), radius=8, fill=(20, 22, 24, 215))
    _txt(dpa, (95, 21), recreacion, ajustar(recreacion, "b", 26, 170, peso="Bold Condensed"), HUESO, "mm", 255, track=2)
    lado_f = 220
    cara = _cuadrada(foto, lado_f, caja=foto_caja)
    fcab = fuente("mb", 26)
    fdat = fuente("b", 42, "SemiBold Condensed")
    fdat_b = fuente("b", 42, "Bold Condensed")
    fre = fuente("b", 128, "Bold Condensed")
    fre2 = fuente("mb", 34)
    FW, FH = 640, 196
    FXc, FYc = w / 2, 752
    rng = np.random.default_rng(14)
    briznas = [(rng.uniform(0, 2 * math.pi), rng.uniform(160, 380), rng.uniform(4, 9)) for _ in range(16)]
    ciclos = max(1, int(round((horas or 0) / 24)))
    pliegues = [[(0, LH * .30), (LW * .4, LH * .36), (LW, LH * .26)], [(LW * .62, 0), (LW * .55, LH * .5), (LW * .7, LH)],
                [(0, LH * .72), (LW * .5, LH * .66), (LW, LH * .78)]]

    def _carta(dt, mk):
        """La carta en su estado (sin bolsa)."""
        c = papel.copy()
        u = (dt - mk[2]) if dt >= mk[2] else -1
        if dt < mk[5] + .45:                                                 # la mano falsa se escribe (marca 2)
            vis = Image.new("L", (LW, LH), 0)
            dv = ImageDraw.Draw(vis)
            pluma = None
            t_acc = 0.0
            for i, bx in enumerate(cajasA):
                larga = .5
                f_ = max(0.0, min(1.0, (u - t_acc) / larga)) if u >= 0 else 0
                if f_ > 0:
                    dv.rectangle((0, bx[1] - 24, bx[0] + (bx[2] - bx[0]) * f_ + 4, bx[3] + 26), fill=255)
                    if f_ < 1:
                        pluma = (bx[0] + (bx[2] - bx[0]) * f_, (bx[1] + bx[3]) / 2)
                t_acc += larga
            capa = tA.copy()
            capa.putalpha(Image.fromarray((np.asarray(tA.getchannel("A"), np.float32) * np.asarray(vis, np.float32) / 255).astype(np.uint8)))
            c.alpha_composite(capa)
            if u >= t_acc:
                c.alpha_composite(corazon, (int(LW - 62), int(LH - 84)))
            if pluma is not None:
                dc = ImageDraw.Draw(c)
                dc.ellipse((pluma[0] - 11, pluma[1] - 11, pluma[0] + 11, pluma[1] + 11), fill=AMBAR + (110,))
                dc.line([(pluma[0], pluma[1]), (pluma[0] + 40, pluma[1] - 62)], fill=(60, 50, 40, 255), width=6)
                dc.ellipse((pluma[0] - 4, pluma[1] - 4, pluma[0] + 4, pluma[1] + 4), fill=AMBAR + (255,))
        else:
            c.alpha_composite(tB)
        if mk[4] <= dt < mk[6] + 1.0:                                        # el visor nocturno (4) y el iris (5)
            nv = nv_fondo.copy()
            nv.alpha_composite(tB_nv)
            g = Image.effect_noise((LW, LH), 40).point(lambda v: max(0, v - 128) * 2)
            gr = Image.new("RGBA", (LW, LH), (180, 255, 190, 0))
            gr.putalpha(g.point(lambda v: v // 3))
            nv.alpha_composite(gr)
            v = dt - mk[4]
            r0 = 132
            if dt < mk[5]:
                camino = [(110, 80), (330, 92), (120, 150), (360, 160), (260, 290), (firmaB[0], firmaB[1])]
                k = min(1.0, v / max(.2, (mk[5] - mk[4]) * .85)) * (len(camino) - 1)
                i_ = min(int(k), len(camino) - 2)
                fr = k - i_
                cx = camino[i_][0] + (camino[i_ + 1][0] - camino[i_][0]) * _eo(fr) + 5 * math.sin(dt * 13)
                cy = camino[i_][1] + (camino[i_ + 1][1] - camino[i_][1]) * _eo(fr) + 4 * math.cos(dt * 11)
                r = r0 * _eo(v / .15)
            else:
                cx, cy = firmaB[0], firmaB[1]
                r = r0 + 560 * _eo((dt - mk[5]) / .45)
            a_nv = 1.0 if dt < mk[6] + .2 else 1 - _eo((dt - mk[6] - .2) / .8)
            m = Image.new("L", (LW, LH), 0)
            ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=int(255 * a_nv))
            nv.putalpha(m)
            c.alpha_composite(nv)
            if dt < mk[5] + .45:                                              # aro y retícula de la lente
                dc = ImageDraw.Draw(c)
                dc.ellipse((cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7), outline=(18, 22, 20, 255), width=14)
                dc.ellipse((cx - r, cy - r, cx + r, cy + r), outline=VERDE + (200,), width=2)
                for a_ in range(0, 360, 90):
                    ca, sa = math.cos(math.radians(a_)), math.sin(math.radians(a_))
                    dc.line([(cx + ca * r * .55, cy + sa * r * .55), (cx + ca * r * .9, cy + sa * r * .9)], fill=VERDE + (170,), width=2)
        if dt >= mk[7]:                                                      # ★ la arruga (7): pliegues que se quedan
            v = _eo((dt - mk[7]) / .35)
            dc = ImageDraw.Draw(c)
            for pl in pliegues:
                dc.line(pl, fill=(255, 255, 255, int(150 * v)), width=7)
                dc.line([(x + 6, y + 6) for x, y in pl], fill=(60, 50, 40, int(170 * v)), width=7)
        c.alpha_composite(pastilla, (14, LH - 54))
        return c

    velo = None
    if velo_abajo is not None:                                            # degradado de 60 px y luego opaco (255: a 252 aún se leía)
        y0v = int(h * velo_abajo)
        al = np.zeros((h, w), np.float32)
        al[y0v:] = 255
        al[max(0, y0v - 60):y0v] = np.linspace(0, 255, min(60, y0v))[:, None]
        velo = np.dstack([np.full((h, w), c, np.float32) for c in (8, 9, 10)] + [al]).astype(np.uint8)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 12, .3, .9)
        im = Image.fromarray(velo, "RGBA") if velo is not None else Image.new("RGBA", (w, h), (0, 0, 0, 0))
        agu = []
        pose_c, pose_d = (w / 2, 368, 1.0), (dock[0] * w, dock[1] * h, dock[2])
        if dt < mk[6]:
            pose = pose_c
        elif dt < mk[8] - .35:
            k = _eo((dt - mk[6]) / .5)
            pose = tuple(pose_c[i] + (pose_d[i] - pose_c[i]) * k for i in range(3))
        else:
            k = _eo((dt - mk[8] + .35) / .45)
            pose = tuple(pose_d[i] + (pose_c[i] - pose_d[i]) * k for i in range(3))
        noche, ventana = 1.0, None                                            # día y noche (marca 10)
        if horas and dt >= mk[10]:
            T = max(.6, (mk[11] - mk[10]) / ciclos)
            v = dt - mk[10]
            ci = min(ciclos - 1, int(v / T))
            fr = (v - ci * T) / T
            if v >= ciclos * T:
                noche = .5
            else:
                noche = .5 + .5 * math.sin(math.pi * fr)
                ventana = fr
        u0 = dt - mk[0]
        if u0 > -.05:
            capa = Image.new("RGBA", (LAY, LAY), (0, 0, 0, 0))
            car = _carta(dt, mk)
            if mk[7] <= dt < mk[7] + .45:                                    # la arruga: aprieta y suelta
                s_ = 1 - .08 * math.sin(math.pi * (dt - mk[7]) / .45)
                car = car.resize((int(LW * s_), int(LH * (2 - s_))), Image.BICUBIC).resize((LW, LH), Image.BICUBIC)
            b = bolsa_f.copy()
            if dt >= mk[2]:                                                  # dos sobres más detrás
                v = _eo((dt - mk[2]) / .4)
                for ox, oy, g_ in ((-40, -14, -6), (34, -26, 5)):
                    sob = Image.new("RGBA", (LW - 40, LH - 140), (226, 214, 188, int(255 * v)))
                    ImageDraw.Draw(sob).line([(0, 0), ((LW - 40) / 2, (LH - 140) * .45), (LW - 40, 0)], fill=(170, 156, 130, int(255 * v)), width=3)
                    sob = sob.rotate(g_, expand=True, resample=Image.BICUBIC)
                    b.alpha_composite(sob, (int(LX + 20 + ox), int(LY + 90 + oy)))
            b.alpha_composite(car, (LX, LY))
            b.alpha_composite(bolsa_b)
            if mk[7] <= dt < mk[7] + .7:                                     # latido verde de la arruga
                gl = Image.new("RGBA", b.size, (0, 0, 0, 0))
                ImageDraw.Draw(gl).rounded_rectangle((LX - 10, LY - 10, LX + LW + 10, LY + LH + 10), radius=10,
                                                     outline=VERDE + (int(200 * (1 - (dt - mk[7]) / .7)),), width=8)
                b.alpha_composite(gl.filter(ImageFilter.GaussianBlur(6)))
            if ventana is not None:                                          # luz de ventana (la noche, abajo)
                if True:
                    k_ = math.sin(math.pi * ventana)
                    luz = Image.new("RGBA", b.size, (0, 0, 0, 0))
                    dl = ImageDraw.Draw(luz)
                    ox = -BW + ventana * (BW * 2.4)
                    dl.polygon([(ox, 120), (ox + 280, 60), (ox + 450, BH), (ox + 170, BH + 40)], fill=(255, 220, 150, int(80 * k_)))
                    mx, my = ox + 225, (BH + 60) / 2
                    dl.line([(mx - 20, 90), (mx + 60, BH)], fill=(0, 0, 0, int(90 * k_)), width=16)
                    dl.line([(ox + 30, my), (ox + 400, my - 40)], fill=(0, 0, 0, int(90 * k_)), width=16)
                    luz = luz.filter(ImageFilter.GaussianBlur(8))
                    luz.putalpha(Image.fromarray((np.asarray(luz.getchannel("A"), np.float32) * (np.asarray(b.getchannel("A")) > 0)).astype(np.uint8)))
                    b.alpha_composite(luz)
            caida = (1 - _reb(u0 / .4)) * -280 if u0 < .4 else 0
            capa.alpha_composite(_alfa(b, _eo((u0 + .05) / .2)), (BX, int(BY + caida)))
            if 0 <= u0 < .9:                                                 # brillo que cruza el plástico al caer
                bx_ = BX - 120 + (BW + 240) * (u0 / .9)
                br = Image.new("RGBA", (LAY, LAY), (0, 0, 0, 0))
                ImageDraw.Draw(br).polygon([(bx_, BY), (bx_ + 70, BY), (bx_ - 90, BY + BH), (bx_ - 160, BY + BH)], fill=(255, 255, 255, 60))
                capa.alpha_composite(br.filter(ImageFilter.GaussianBlur(10)))
            if dt >= mk[5]:                                                  # la cara del autor real, con un clip (5)
                v = dt - mk[5]
                s_ = _reb(v / .35)
                ft = Image.new("RGBA", (lado_f + 16, lado_f + 62), (240, 238, 230, 255))
                ft.alpha_composite(cara, (8, 8))
                _txt(ImageDraw.Draw(ft), ((lado_f + 16) / 2, lado_f + 36), autor.upper(),
                     ajustar(autor.upper(), "b", 34, lado_f, peso="Bold Condensed"), OSCURO, "mm", 255)
                ft = ft.resize((max(4, int(ft.width * s_)), max(4, int(ft.height * s_))), Image.BICUBIC).rotate(7, expand=True, resample=Image.BICUBIC)
                fx_, fy_ = BX + BW - 150, BY + 30
                capa.alpha_composite(ft, (int(fx_), int(fy_)))
                dcap = ImageDraw.Draw(capa)
                dcap.rounded_rectangle((fx_ + 60, fy_ - 24, fx_ + 88, fy_ + 52), radius=12, outline=(170, 176, 182, 255), width=5)
                if v > .25:
                    va = _eo((v - .25) / .25)
                    fa = fuente("b", 30, "Bold Condensed")
                    dcap.rectangle((fx_ + 14, fy_ + ft.height - 4, fx_ + 214, fy_ + ft.height + 40), fill=ROJO + (int(235 * va),))
                    _txt(dcap, (fx_ + 114, fy_ + ft.height + 18), "AUTOR REAL", fa, BLANCO, "mm", 255 * va, track=3)
            hx, hy = BX + LX + firmaB[0], BY + LY + firmaB[1]
            if dt >= mk[9]:                                                  # balazo en la firma real (9)
                v = dt - mk[9]
                dcap = ImageDraw.Draw(capa)
                for (r_, c_) in ((34, (40, 26, 16)), (25, (90, 50, 24)), (19, (20, 12, 8))):
                    dcap.ellipse((hx - r_, hy - r_, hx + r_, hy + r_), fill=c_ + (255,))
                for k in range(9):
                    a_ = k * 40 + 13
                    L_ = 30 + (k * 7) % 18
                    dcap.line([(hx, hy), (hx + math.cos(math.radians(a_)) * L_, hy + math.sin(math.radians(a_)) * L_)],
                              fill=(30, 20, 12, 255), width=3)
                for (a_, vel, tam_) in briznas:
                    if v < .8:
                        px_ = hx + math.cos(a_) * vel * v
                        py_ = hy + math.sin(a_) * vel * v + 320 * v * v
                        dcap.rectangle((px_, py_, px_ + tam_, py_ + tam_ * .6), fill=(236, 226, 204, int(255 * (1 - v / .8))))
            if noche < 1:                                                    # la noche oscurece bolsa y foto
                arr = np.asarray(capa).astype(np.float32)
                arr[..., :3] *= noche
                capa = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA")
            sac = (10 * math.sin((dt - mk[9]) * 60) * math.exp(-(dt - mk[9]) * 7)) if dt >= mk[9] else 0
            cx, cy, sc = pose
            L2 = int(LAY * sc)
            cap2 = capa.resize((L2, L2), Image.LANCZOS) if sc < .999 else capa
            ox, oy = int(cx - L2 / 2 + sac), int(cy - L2 / 2)
            im.alpha_composite(cap2, (ox, oy))
            if dt >= mk[9]:
                agu.append(("elipse", (ox + (hx - 17) * sc, oy + (hy - 17) * sc, ox + (hx + 17) * sc, oy + (hy + 17) * sc), 0.0))
        a_f = _eo((dt - mk[0] - .25) / .3)                                   # la ficha (se va en el reposo)
        if mk[6] <= dt < mk[8]:
            a_f *= 1 - _eo((dt - mk[6]) / .3)
        elif dt >= mk[8]:
            a_f = _eo((dt - mk[8]) / .3)
        if horas and remate and dt >= mk[11]:
            a_f *= 1 - _eo((dt - mk[11]) / .25)
        if a_f > .01:
            fi, M = _cristal(FW, FH, M=20, alfa=.82)
            df = ImageDraw.Draw(fi)
            _escuadras(df, M, M, M + FW, M + FH, 220, L=26)
            x0 = M + 24
            vis = max(0.0, (dt - mk[0] - .3) * 60)
            _txt(df, (x0, M + 30), prueba.upper()[:int(vis)], fcab, AMBAR, "lm", 255, track=2)
            yD, yP, yE = M + 78, M + 124, M + 170
            _txt(df, (x0, yD), "DE:", fcab, GRIS, "lm", 230)
            _txt(df, (x0 + 96, yD), de.upper()[:int(max(0, vis - 10))], fdat_b, BLANCO, "lm", 255, track=1)
            wde = _ancho(de.upper(), fdat_b) + len(de)
            if nota_de and dt >= mk[1]:
                a_n = 1 - _eo((dt - mk[5]) / .25) if dt >= mk[5] else 1
                _txt(df, (x0 + 120 + wde, yD), nota_de.upper()[:int((dt - mk[1]) * 40)], fdat, ROJO, "lm", 255 * a_n, track=1)
            if dt >= mk[5]:
                v = _eo((dt - mk[5]) / .25)
                df.line([(x0 + 90, yD + 2), (x0 + 90 + (wde + 12) * v, yD - 2)], fill=ROJO + (255,), width=5)
                _txt(df, (x0 + 120 + wde, yD), autor.upper()[:int(max(0, dt - mk[5] - .2) * 36)], fdat_b, AMBAR, "lm", 255, track=1)
            _txt(df, (x0, yP), "PARA:", fcab, GRIS, "lm", 230)
            late = AMBAR if (mk[3] <= dt < mk[3] + 1.2 and int((dt - mk[3]) / .2) % 2 == 0) else BLANCO
            _txt(df, (x0 + 96, yP), para.upper()[:int(max(0, vis - 16))], fdat_b, late, "lm", 255, track=1)
            if horas and dt >= mk[8]:
                hh = 0
                if dt >= mk[10]:
                    T = max(.6, (mk[11] - mk[10]) / ciclos)
                    hh = min(horas, 24 * (int((dt - mk[10]) / T) + 1))
                _txt(df, (x0, yE), "ENCERRADO", fcab, GRIS, "lm", 230)
                _txt(df, (x0 + 176, yE), f"{hh:02d} H", fdat_b, ROJO if hh else BLANCO, "lm", 255, track=2)
                for k in range(ciclos):
                    on = dt >= mk[10] and hh >= 24 * (k + 1)
                    _txt(df, (x0 + 300 + k * 100, yE), f"DÍA {k + 1}", fcab, AMBAR if on else (80, 84, 86), "lm", 255)
            fi = _alfa(fi, a_f)
            im.alpha_composite(fi, (int(FXc - fi.width / 2), int(FYc - fi.height / 2)))
            if flecha_para and mk[3] <= dt < mk[6]:                          # línea al retrato del destinatario
                v = _eo((dt - mk[3]) / .4)
                p0 = (FXc + FW / 2 + 6, FYc - FH / 2 + 124)
                p1 = (flecha_para[0] * w, flecha_para[1] * h)
                d = ImageDraw.Draw(im)
                n_ = 12
                for k in range(n_):
                    if k % 2 or k / n_ > v:
                        continue
                    a0, a1 = k / n_, (k + 1) / n_
                    d.line([(p0[0] + (p1[0] - p0[0]) * a0, p0[1] + (p1[1] - p0[1]) * a0),
                            (p0[0] + (p1[0] - p0[0]) * a1, p0[1] + (p1[1] - p0[1]) * a1)], fill=AMBAR + (int(235 * a_f),), width=4)
                if v >= 1:
                    d.ellipse((p1[0] - 14, p1[1] - 14, p1[0] + 14, p1[1] + 14), outline=AMBAR + (int(235 * a_f),), width=4)
        if horas and remate and dt >= mk[11]:                               # remate (11): despliegue horizontal
            v = dt - mk[11]
            rw, rh = 640, 196
            re, M = _cristal(rw, rh, M=20, alfa=.86)
            dr = ImageDraw.Draw(re)
            _escuadras(dr, M, M, M + rw, M + rh, 230, L=26, color=ROJO)
            _txt(dr, (M + rw / 2, M + 78), remate[0].upper(), fre, ROJO, "mm", 255, track=4)
            _txt(dr, (M + rw / 2, M + 162), remate[1].upper()[:int(max(0, (v - .2) * 40))], fre2, HUESO, "mm", 255, track=3)
            k = _eo(v / .28)
            ww = max(2, int(re.width * (.08 + .92 * k)))
            re = re.resize((ww, re.height), Image.BICUBIC)
            im.alpha_composite(re, (int(FXc - ww / 2), int(FYc - re.height / 2)))
        if mk[9] <= dt < mk[9] + .08:                                       # destello del disparo (2 cuadros)
            im.alpha_composite(Image.new("RGBA", (w, h), (255, 255, 255, 150)))
        im = _agujeros(im, agu)
        return _bgra(im, min(_eo(dt / .15), (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ C.rastreo: rastreo balístico en espejo
def _alambre(d, cx, cy, r, giro, col, alfa=255, ancho=3):
    """Esfera de ALAMBRE (visión nocturna): contorno, 5 meridianos que giran con `giro` y 3 paralelos."""
    a = int(alfa)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col + (a,), width=ancho)
    for i in range(5):
        rx = abs(math.cos(giro + i * math.pi / 5)) * r
        if rx > 2:
            d.ellipse((cx - rx, cy - r, cx + rx, cy + r), outline=col + (int(a * .55),), width=max(1, ancho - 1))
    for f in (-.5, 0, .5):
        y = cy + f * r
        rx = r * math.sqrt(1 - f * f)
        d.ellipse((cx - rx, y - r * .09, cx + rx, y + r * .09), outline=col + (int(a * .55),), width=max(1, ancho - 1))


def _curva(p0, p3, lado, bomba):
    """Bézier de p0 a p3 arqueada hacia `lado` (±1) con flecha `bomba` (px)."""
    dx, dy = p3[0] - p0[0], p3[1] - p0[1]
    D = math.hypot(dx, dy) or 1
    nx, ny = -dy / D * lado, dx / D * lado
    c1 = (p0[0] + dx * .25 + nx * bomba, p0[1] + dy * .25 + ny * bomba)
    c2 = (p0[0] + dx * .75 + nx * bomba, p0[1] + dy * .75 + ny * bomba)
    return _bezier(p0, c1, c2, p3, 60)


def _tramo(pts, u0, u1):
    """Sub-polilínea entre las fracciones u0 y u1 de la curva."""
    n = len(pts) - 1
    a, b = max(0, int(u0 * n)), min(n, int(math.ceil(u1 * n)))
    return pts[a:b + 1]


def _punto(pts, u):
    n = len(pts) - 1
    k = max(0.0, min(1.0, u)) * n
    i = min(int(k), n - 1)
    f = k - i
    p = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
    ang = math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0])
    return p, ang


def _discontinua(d, pts, col, alfa, ancho=3, paso=2):
    for i in range(0, len(pts) - 1, paso * 2):
        seg = pts[i:i + paso + 1]
        if len(seg) > 1:
            d.line(seg, fill=col + (int(alfa),), width=ancho)


def _cabeza(d, p, ang, col, r=8, alfa=255):
    """Cabeza caliente de una traza: punto con halo + chevrón orientado por la tangente."""
    a = int(alfa)
    d.ellipse((p[0] - r * 2.2, p[1] - r * 2.2, p[0] + r * 2.2, p[1] + r * 2.2), fill=col + (int(a * .22),))
    d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=(255, 255, 255, a))
    ca, sa = math.cos(ang), math.sin(ang)
    q = [(p[0] + ca * r * 3.2, p[1] + sa * r * 3.2), (p[0] + ca * r * 1.4 - sa * r * 1.7, p[1] + sa * r * 1.4 + ca * r * 1.7),
         (p[0] + ca * r * 1.4 + sa * r * 1.7, p[1] + sa * r * 1.4 - ca * r * 1.7)]
    d.polygon(q, fill=col + (a,))


def _vhs(im, dt, k=1.0):
    """Rebobinado VHS: franjas de filas desplazadas ±6 px y separación R/B. Solo para C.rastreo."""
    a = np.asarray(im).copy()
    rng = np.random.default_rng(int(dt * 30) + 7)
    h = a.shape[0]
    y = 0
    while y < h:
        alto = int(rng.integers(6, 26))
        if rng.random() < .55:
            a[y:y + alto] = np.roll(a[y:y + alto], int(rng.integers(-6, 7) * k), axis=1)
        y += alto
    s = max(1, int(4 * k))
    a[..., 0] = np.roll(a[..., 0], s, axis=1)
    a[..., 2] = np.roll(a[..., 2], -s, axis=1)
    return Image.fromarray(a, "RGBA")


def rastreo(cuerpos, salvas, testigo=None, cuenta=30, eje="VECTOR INVERTIDO", ventanas=((7, 8), (12, None)),
            minimapa=(40, 40, 300), titulo="RASTREO BALÍSTICO / EXPEDIENTE 141", w=1920, h=1080):
    """RASTREO BALÍSTICO EN ESPEJO (p10 de `cod_villanos_zombies`, 3-dic-2026: Moon al revés en Der Eisendrache). Lienzo
    transparente de w×h (va con x=.5, y=.5). Panel de cristal 1320×720 con dos cuerpos de ALAMBRE verde (visión nocturna)
    y las trazas de una salva de cohetes que va de uno a otro; la 2.ª salva hace el MISMO camino reflejado, al revés.
      cuerpos = {"a": dict(pos=(x, y) en fracciones del panel, r, nombre="LUNA", pin="LUGAR", pin_en=<marca>, foto=None|ruta)}
                (2 cuerpos; el rótulo pasa de `nombre` a `pin` en la marca `pin_en`; `foto` = miniatura clavada en la marca 4)
      salvas = [dict(de, a, n, lado=±1, juego="BLACK OPS · MOON", portada=ruta, cara=(ruta, "NOMBRE", "sub")|None,
                     equipo=[rutas]|None, rotulo_equipo="PRIMIS", arriba=[fracción por foto del equipo])] (2 salvas)
      testigo = dict(foto, nombre, lugar, en=<cuerpo>, cita=(renglones), gamma=.72, brillo=1.15): la tarjeta del que está
                DENTRO del blanco, con piloto «● AL AIRE» y cuenta T-`cuenta`; al impacto la cara pasa a B/N con estática y
                el piloto SIGUE encendido (la cuenta se congela en 00:00)
      ventanas = pares de marcas (i, j): entre i y j el panel se encoge al MINIMAPA (x, y, alto) y deja ver el clip real;
                 j=None = hasta el final (termina en minimapa). La tarjeta del testigo se queda a su lado.
    Marcas (14): 0 chip de la cara (quién dispara) · 1 despega la salva 1 · 2 impacta (cráteres, «IMPACTO ×n») · 3 REBOBINADO
    VHS (las cabezas desandan; quedan fantasmas grises) + etiqueta del 2.º juego · 4 pin del lugar 2 · 5 equipo · 6 ESPEJO:
    el eje se enciende, las trazas se reflejan, doble chevrón gira 180° («VECTOR INVERTIDO») · 7 despega la salva 2 (traza
    gruesa) · 8 testigo · 9 enlace de radio (paquetes que BAJAN, contra los cohetes) + cita + T-30 · 10 corre la cuenta ·
    11 impacto: el cuerpo se parte en 6 fragmentos, X gris, cara B/N, cuenta 00:00 · 12 minimapa final · 13 el piloto da un
    último latido y se queda encendido."""
    PW, PH = 1320, 720
    nombres = list(cuerpos)
    C_ = {k: dict(dict(r=100), **cuerpos[k], c=(cuerpos[k]["pos"][0] * PW, cuerpos[k]["pos"][1] * PH)) for k in nombres}
    s1, s2 = salvas[0], salvas[1]

    def _caminos(s, reflejo=False):
        A, B = C_[s["de"]], C_[s["a"]]
        dx, dy = B["c"][0] - A["c"][0], B["c"][1] - A["c"][1]
        D = math.hypot(dx, dy)
        ux, uy = dx / D, dy / D
        n = s.get("n", 1)
        out = []
        for i in range(n):
            o = (i - (n - 1) / 2) * .22
            p0 = (A["c"][0] + (ux * math.cos(o) - uy * math.sin(o)) * A["r"], A["c"][1] + (uy * math.cos(o) + ux * math.sin(o)) * A["r"])
            p3 = (B["c"][0] - (ux * math.cos(-o) - uy * math.sin(-o)) * B["r"], B["c"][1] - (uy * math.cos(-o) + ux * math.sin(-o)) * B["r"])
            out.append(_curva(p0, p3, s.get("lado", 1), D * (.40 + i * .09)))
        return out

    cam1 = _caminos(s1)
    refl = []                                                                     # reflejo de cada traza de la salva 1
    A1, B1 = C_[s1["de"]]["c"], C_[s1["a"]]["c"]
    ax, ay = B1[0] - A1[0], B1[1] - A1[1]
    La = math.hypot(ax, ay)
    ex, ey = ax / La, ay / La

    def _refleja(p):
        vx, vy = p[0] - A1[0], p[1] - A1[1]
        t = vx * ex + vy * ey
        px, py = A1[0] + ex * t, A1[1] + ey * t
        return (2 * px - p[0], 2 * py - p[1])
    for c in cam1:
        refl.append([_refleja(p) for p in c])
    n2 = max(1, min(len(refl), s2.get("n", 1)))                                    # la salva 2 = el reflejo, AL REVÉS
    i0 = (len(refl) - n2) // 2
    cam2 = [list(reversed(rc)) for rc in refl[i0:i0 + n2]]
    fh = fuente("mb", 26)
    fchip = fuente("b", 40, "Bold Condensed")
    fsub = fuente("mb", 22)
    fjuego = fuente("b", 40, "Bold Condensed")
    fimp = fuente("b", 56, "Bold Condensed")
    fpin = fuente("b", 30, "Bold Condensed")
    portadas = [Image.open(s["portada"]).convert("RGBA").resize((76, 104), Image.LANCZOS) if s.get("portada") else None for s in salvas]
    cara1 = _cuadrada(s1["cara"][0], 128) if s1.get("cara") else None
    equipo = [_cuadrada(r, 96, arriba=(s2.get("arriba") or [0] * 9)[i]) for i, r in enumerate(s2.get("equipo") or [])]
    pins = {}
    for k in nombres:
        if C_[k].get("foto"):
            f = Image.open(C_[k]["foto"]).convert("RGBA")
            f.thumbnail((300, 150), Image.LANCZOS)
            pins[k] = f
    T = testigo or {}
    if testigo:
        cara_t = _cuadrada(T["foto"], 240, gamma=T.get("gamma", .72))
        if T.get("brillo", 1) != 1:
            cara_t = _gamma(cara_t, 1.0, T["brillo"])
        cara_bn = _tono(cara_t, "bn", 1.0)
    vent = [(i, j) for i, j in ventanas]
    rng0 = np.random.default_rng(3)
    estatica = [(int(rng0.integers(0, 240)), int(rng0.integers(3, 9))) for _ in range(9)]

    def _panel(dt, mk, mini=0.0):
        """El panel entero (PW×PH, sin despliegue). `mini` = cuánto va hacia el minimapa (apaga los rótulos)."""
        tx = 1 - mini
        im, M = _cristal(PW, PH, M=0, alfa=.58)
        d = ImageDraw.Draw(im)
        for y in range(0, PH, 4):
            d.line([(0, y), (PW, y)], fill=(0, 0, 0, 28))
        _escuadras(d, 6, 6, PW - 6, PH - 6, 230, L=34, color=VERDE)
        _txt(d, (30, 36), titulo.upper()[:int(dt * 50)], fh, AMBAR, "lm", 255 * tx, track=2)
        _txt(d, (PW - 30, 36), "SIN ESCALA", fh, GRIS, "rm", 230 * tx, track=2)
        capa = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        dc = ImageDraw.Draw(capa)
        # -- eje / espejo
        if dt >= mk[6]:
            v = _eo((dt - mk[6]) / .4)
            dc.line([A1, (A1[0] + ax * v, A1[1] + ay * v)], fill=AMBAR + (230,), width=4)
        else:
            _discontinua(dc, [(A1[0] + ax * t / 40, A1[1] + ay * t / 40) for t in range(41)], GRIS, 120, 2, 1)
        # -- cuerpos (el blanco de la salva 2 se parte en la marca 11)
        for j, k in enumerate(nombres):
            c, r = C_[k]["c"], C_[k]["r"]
            e = _reb((dt - .25 - j * .12) / .45)
            if e <= 0:
                continue
            roto = dt >= mk[11] and k == s2["a"]
            if not roto:
                _alambre(dc, c[0], c[1], r * e, dt * .5 + j, VERDE, 235, 3)
            else:
                v = dt - mk[11]
                sub = Image.new("RGBA", (int(r * 2 + 20), int(r * 2 + 20)), (0, 0, 0, 0))
                _alambre(ImageDraw.Draw(sub), r + 10, r + 10, r, mk[11] * .5 + j, VERDE, 235, 3)
                for q in range(6):
                    a0, a1 = q * 60 + 15, (q + 1) * 60 + 15
                    m = Image.new("L", sub.size, 0)
                    ImageDraw.Draw(m).pieslice((0, 0, sub.width, sub.height), a0, a1, fill=255)
                    fr = Image.new("RGBA", sub.size, (0, 0, 0, 0))
                    fr.paste(sub, (0, 0), m)
                    dmf = ImageDraw.Draw(fr)
                    for a_ in (a0, a1):
                        dmf.line([(r + 10, r + 10), (r + 10 + math.cos(math.radians(a_)) * r, r + 10 + math.sin(math.radians(a_)) * r)],
                                 fill=(ROJO if q % 2 else AMBAR) + (230,), width=3)
                    fr = fr.rotate(-(q - 2.5) * 6 * min(v, 2), resample=Image.BICUBIC)
                    am = math.radians((a0 + a1) / 2)
                    dd = 46 * _eo(min(1.0, v / 1.2)) + 8 * v
                    capa.alpha_composite(fr, (int(c[0] - r - 10 + math.cos(am) * dd), int(c[1] - r - 10 + math.sin(am) * dd)))
            rot = C_[k].get("nombre", "")
            pe = C_[k].get("pin_en")
            if C_[k].get("pin") and (pe is None or dt >= mk[pe]):
                rot = C_[k]["pin"]
            if rot:
                _txt(dc, (c[0], c[1] + r + 32), rot.upper(), fpin, VERDE, "mm", 235 * min(1, e) * tx, track=2)
        # -- salva 1: trazas, impacto, rebobinado y fantasmas
        reb = mk[3] <= dt < mk[3] + 1.1
        for i, cam in enumerate(cam1):
            t0 = mk[1] + i * .18
            if dt < t0:
                continue
            if dt < mk[2]:
                u = _eo((dt - t0) / max(.3, mk[2] - t0))
            elif dt < mk[3]:
                u = 1.0
            elif reb:
                u = 1 - _eo((dt - mk[3]) / 1.0)
            else:
                u = -1
            if u >= 0:
                tr = _tramo(cam, max(0, u - .4), u)
                for q in range(len(tr) - 1):
                    if q % 2 == 0:
                        dc.line([tr[q], tr[q + 1]], fill=BLANCO + (int(220 * (q + 1) / len(tr)),), width=4)
                if u < 1:
                    p, ang = _punto(cam, u)
                    if reb:
                        ang += math.pi
                    _cabeza(dc, p, ang, HUESO, 8)
            if dt >= mk[3] + .9:                                                   # fantasma gris
                v = _eo((dt - mk[3] - .9) / .3)
                _discontinua(dc, cam, GRIS, 170 * v, 3, 1)
                if i == len(cam1) - 1:
                    p, _ = _punto(cam, .5)
                    _txt(dc, (p[0] - 30, p[1] - 26), s1.get("fantasma", "BO1"), fsub, GRIS, "mm", 230 * v, track=2)
        if mk[2] <= dt < mk[3] + 1.0:                                              # impacto 1: cráteres
            v = dt - mk[2]
            ka = 1 - _eo((dt - mk[3]) / 1.0) if dt >= mk[3] else 1
            for cam in cam1:
                p = cam[-1]
                if v < .6:
                    rr = 70 * _eo(v / .6)
                    dc.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), outline=ROJO + (int(255 * (1 - v / .6)),), width=4)
                if v < .2:
                    dc.ellipse((p[0] - 26, p[1] - 26, p[0] + 26, p[1] + 26), fill=(255, 255, 255, int(255 * (1 - v / .2))))
                dc.ellipse((p[0] - 11, p[1] - 11, p[0] + 11, p[1] + 11), fill=ROJO + (int(240 * ka),))
            if v < 1.6 and dt < mk[3]:
                s_ = _reb(v / .3)
                fi = fuente("b", max(8, int(56 * s_)), "Bold Condensed")
                p = cam1[len(cam1) // 2][-1]
                _txt(dc, (p[0] - 40, p[1] + 90), f"IMPACTO ×{len(cam1)}", fi, ROJO, "mm", 255 * min(1, (1.6 - v) / .3), track=3)
        # -- espejo: reflejos punteados, barrido y doble chevrón
        if dt >= mk[6]:
            v = dt - mk[6]
            for q, rc in enumerate(refl):
                k_ = _eo((v - .15) / .45)
                if k_ > 0:
                    _discontinua(dc, _tramo(rc, 0, k_), AMBAR, 210, 3, 1)
            if v < .6:                                                             # barrido de luz perpendicular al eje
                nx, ny = -ey, ex
                off = (-260 + 520 * _eo(v / .6))
                mx, my = A1[0] + ax / 2 + nx * off, A1[1] + ay / 2 + ny * off
                L_ = La * .7
                bar = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
                ImageDraw.Draw(bar).line([(mx - ex * L_, my - ey * L_), (mx + ex * L_, my + ey * L_)], fill=(255, 236, 170, 110), width=26)
                capa.alpha_composite(bar.filter(ImageFilter.GaussianBlur(10)))
            mx, my = A1[0] + ax / 2, A1[1] + ay / 2
            base = math.atan2(ay, ax)                                              # empieza apuntando como la salva 1 y gira 180°
            giro = base + math.pi * min(1.08, _reb((v - .2) / .45)) if v > .2 else base
            e_ = _reb(v / .3)
            for j in (0, 1):
                off = (j - .5) * 30 * e_
                cx_, cy_ = mx + math.cos(giro) * off, my + math.sin(giro) * off
                ca, sa = math.cos(giro), math.sin(giro)
                L2 = 30 * e_
                dc.line([(cx_ - ca * L2 - sa * L2, cy_ - sa * L2 + ca * L2), (cx_, cy_),
                         (cx_ - ca * L2 + sa * L2, cy_ - sa * L2 - ca * L2)], fill=AMBAR + (255,), width=7, joint="curve")
            if v > .35 and dt < mk[8] + .3:
                ae = _eo((v - .35) / .25) * (1 - _eo((dt - mk[8]) / .3) if dt >= mk[8] else 1)
                _txt(dc, (mx + 10, my + 66), eje, fuente("b", 40, "Bold Condensed"), AMBAR, "mm", 255 * ae * tx, track=3)
        # -- salva 2 (traza gruesa ámbar)
        if dt >= mk[7]:
            for i, cam in enumerate(cam2):
                u = max(0.0, (dt - mk[7] - i * .18) / max(.5, mk[11] - mk[7] - i * .18)) ** 1.25 if dt < mk[11] else 1.0
                if u <= 0:
                    continue
                tr = _tramo(cam, 0, u)
                if len(tr) > 1:
                    dc.line(tr, fill=AMBAR + (200,), width=8, joint="curve")
                if u < 1:
                    p, ang = _punto(cam, u)
                    _cabeza(dc, p, ang, AMBAR, 12)
        # -- impacto 2
        if dt >= mk[11]:
            v = dt - mk[11]
            for cam in cam2:
                p = cam[-1]
                if v < .8:
                    rr = 130 * _eo(v / .8)
                    dc.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), outline=ROJO + (int(255 * (1 - v / .8)),), width=6)
                if v < .25:
                    dc.ellipse((p[0] - 60, p[1] - 60, p[0] + 60, p[1] + 60), fill=(255, 255, 255, int(255 * (1 - v / .25))))
        # -- radio: punto en el lugar del testigo + enlace con paquetes que bajan
        if testigo and dt >= mk[8]:
            k = T.get("en", s2["a"])
            c, r = C_[k]["c"], C_[k]["r"]
            rp = (c[0] + r * .25, c[1] - r * .2)
            if dt < mk[11]:
                for q in range(2):
                    ph = ((dt - mk[8]) * 1.2 + q * .5) % 1
                    rr = 8 + 34 * ph
                    dc.ellipse((rp[0] - rr, rp[1] - rr, rp[0] + rr, rp[1] + rr), outline=VERDE + (int(220 * (1 - ph)),), width=3)
                dc.ellipse((rp[0] - 8, rp[1] - 8, rp[0] + 8, rp[1] + 8), fill=VERDE + (255,))
            else:
                dc.line([(rp[0] - 12, rp[1] - 12), (rp[0] + 12, rp[1] + 12)], fill=GRIS + (255,), width=5)
                dc.line([(rp[0] - 12, rp[1] + 12), (rp[0] + 12, rp[1] - 12)], fill=GRIS + (255,), width=5)
            if dt >= mk[9]:
                dest = C_[s2["de"]]["c"]
                q0 = (dest[0] + C_[s2["de"]]["r"] * .1, dest[1] - C_[s2["de"]]["r"] * .3)
                linea = [(rp[0] + (q0[0] - rp[0]) * t / 40, rp[1] + (q0[1] - rp[1]) * t / 40) for t in range(41)]
                kv = _eo((dt - mk[9]) / .4)
                _discontinua(dc, linea[:max(2, int(41 * kv))], VERDE, 170, 2, 1)
                fin_emision = mk[11]
                for q in range(40):
                    te = mk[9] + .2 + q * .32                                     # cada paquete sale de la Luna y BAJA
                    if te > fin_emision or dt < te:
                        continue
                    u = (dt - te) / 1.5
                    if u > 1:
                        continue
                    p = (rp[0] + (q0[0] - rp[0]) * u, rp[1] + (q0[1] - rp[1]) * u)
                    dc.rectangle((p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6), fill=VERDE + (240,))
        # -- etiqueta de juego (abajo-izq.)
        idx = 1 if dt >= mk[3] + .3 else 0
        s_ = salvas[idx]
        tj = mk[3] + .3 if idx else .4
        vis = int(max(0, dt - tj) * 40)
        if portadas[idx] is not None and dt >= tj:
            capa.alpha_composite(_alfa(portadas[idx], _eo((dt - tj) / .2) * tx), (30, PH - 134))
        _txt(dc, (122, PH - 82), s_.get("juego", "").upper()[:vis], fjuego, AMBAR, "lm", 255 * tx, track=1)
        # -- chip de la cara de la salva 1 (marca 0)
        if cara1 is not None and mk[0] <= dt < mk[0] + 2.6:
            v = dt - mk[0]
            e = _reb(v / .35) if v < 2.3 else 1 - _eo((v - 2.3) / .3)
            B = C_[s1["de"]]
            x0, y0 = B["c"][0] + B["r"] + 40, B["c"][1] - 64
            ch = Image.new("RGBA", (380, 150), (0, 0, 0, 0))
            dch = ImageDraw.Draw(ch)
            dch.rounded_rectangle((0, 0, 379, 149), radius=10, fill=(8, 11, 12, 200), outline=VERDE + (200,), width=2)
            ch.alpha_composite(cara1, (11, 11))
            _txt(dch, (156, 52), s1["cara"][1].upper(), fchip, BLANCO, "lm", 255, track=1)
            _txt(dch, (156, 100), s1["cara"][2].upper() if len(s1["cara"]) > 2 else "", fsub, VERDE, "lm", 255, track=2)
            ch = ch.resize((max(2, int(ch.width * e)), max(2, int(ch.height * e))), Image.BICUBIC)
            dc.line([(B["c"][0] + B["r"], B["c"][1]), (x0, y0 + 75)], fill=VERDE + (int(200 * min(1, e)),), width=2)
            capa.alpha_composite(ch, (int(x0), int(y0 + 75 - ch.height / 2)))
        # -- pin del lugar de la salva 2 (marca 4) y equipo (marca 5)
        k2 = s2["de"]
        if k2 in pins and mk[4] <= dt < mk[4] + 2.8:
            v = dt - mk[4]
            e = _reb(v / .35) if v < 2.5 else 1 - _eo((v - 2.5) / .3)
            f = pins[k2]
            c, r = C_[k2]["c"], C_[k2]["r"]
            px_, py_ = c[0] + r + 70, c[1] + 40
            ph = Image.new("RGBA", (f.width + 12, f.height + 12), VERDE + (220,))
            ph.alpha_composite(f, (6, 6))
            ImageDraw.Draw(ph).line([(ph.width / 2, 14), (ph.width / 2, ph.height - 14)], fill=VERDE + (120,), width=1)
            ImageDraw.Draw(ph).line([(14, ph.height / 2), (ph.width - 14, ph.height / 2)], fill=VERDE + (120,), width=1)
            ph = ph.resize((max(2, int(ph.width * e)), max(2, int(ph.height * e))), Image.BICUBIC)
            dc.line([(c[0] + r * .7, c[1] + r * .2), (px_, py_ + ph.height / 2)], fill=VERDE + (int(200 * min(1, e)),), width=2)
            capa.alpha_composite(ph, (int(px_), int(py_)))
        if equipo and mk[5] <= dt < mk[5] + 2.8:
            v = dt - mk[5]
            x0, y0 = 40, 92
            for i, fc in enumerate(equipo):
                e = _reb((v - i * .1) / .3) if v < 2.5 else 1 - _eo((v - 2.5) / .3)
                if e <= 0:
                    continue
                f2 = Image.new("RGBA", (104, 104), VERDE + (220,))
                f2.alpha_composite(fc, (4, 4))
                f2 = f2.resize((max(2, int(104 * e)), max(2, int(104 * e))), Image.BICUBIC)
                capa.alpha_composite(f2, (int(x0 + i * 116 + 52 - f2.width / 2), int(y0 + 52 - f2.height / 2)))
            _txt(dc, (x0, y0 + 136), s2.get("rotulo_equipo", "EQUIPO"), fchip, VERDE, "lm", 255 * min(1, max(0, (2.8 - v) / .3)), track=4)
        im.alpha_composite(capa)
        if reb:                                                                    # rebobinado VHS (solo aquí)
            im = _vhs(im, dt, 1 - .5 * _eo((dt - mk[3]) / 1.1))
        return im

    def _tarjeta(dt, mk):
        """La tarjeta del testigo (fuera del panel: se queda al ir al minimapa)."""
        TW, TH = 330, 560
        tj = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
        d = ImageDraw.Draw(tj)
        d.rounded_rectangle((0, 0, TW - 1, TH - 1), radius=12, fill=(8, 11, 12, 215), outline=VERDE + (210,), width=2)
        muerto = dt >= mk[11]
        foto = cara_bn if muerto else cara_t
        tj.alpha_composite(foto, (45, 20))
        if muerto:                                                                 # estática que se queda
            v = dt - mk[11]
            for (y, al) in estatica:
                yy = (y + int(v * 90)) % 240
                d.rectangle((45, 20 + yy, 285, 20 + yy + al), fill=(220, 220, 220, int(70 + 80 * max(0, 1 - v / .8))))
        _txt(d, (TW / 2, 290), T["nombre"].upper(), fuente("b", 46, "Bold Condensed"), BLANCO, "mm", 255, track=2)
        _txt(d, (TW / 2, 328), T["lugar"].upper(), fuente("mb", 20), VERDE, "mm", 235, track=1)
        # piloto AL AIRE: parpadea mientras transmite; al morir se queda encendido
        on = muerto or int((dt - mk[8]) / .45) % 2 == 0
        pulso = 0
        if dt >= mk[13]:
            v = dt - mk[13]
            pulso = max(0.0, 1 - v / .8)
        px_, py_ = 45, 360
        d.rounded_rectangle((px_, py_, px_ + 240, py_ + 52), radius=10, fill=(ROJO if on else (70, 26, 24)) + (255,))
        if on:
            halo = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
            ImageDraw.Draw(halo).rounded_rectangle((px_ - 6, py_ - 6, px_ + 246, py_ + 58), radius=14, fill=ROJO + (int(120 + 120 * pulso),))
            tj.alpha_composite(halo.filter(ImageFilter.GaussianBlur(10 + 10 * pulso)))
            d.rounded_rectangle((px_, py_, px_ + 240, py_ + 52), radius=10, fill=ROJO + (255,))
        d.ellipse((px_ + 20, py_ + 16, px_ + 40, py_ + 36), fill=(BLANCO if on else (120, 60, 56)) + (255,))
        _txt(d, (px_ + 140, py_ + 27), "AL AIRE", fuente("b", 36, "Bold Condensed"), BLANCO if on else (150, 90, 86), "mm", 255, track=3)
        if dt >= mk[9]:                                                            # cita + cuenta
            cita = T.get("cita") or ()
            fcita = fuente("mb", 22)
            vis = int((dt - mk[9]) * 36)
            yy = 438
            for ln in cita:
                _txt(d, (TW / 2, yy), ln[:max(0, vis)], fcita, GRIS if muerto else AMBAR, "mm", 255, track=1)
                vis -= len(ln)
                yy += 30
            if dt < mk[10]:
                n = cuenta
            elif dt < mk[11]:
                n = max(0, int(math.ceil(cuenta * (1 - (dt - mk[10]) / max(.2, mk[11] - mk[10])))))
            else:
                n = 0
            col = ROJO if n < 10 else BLANCO
            _txt(d, (TW / 2, TH - 38), f"T-00:{n:02d}", fuente("mb", 48), col, "mm", 255, track=2)
        return tj

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 14, .5, .9)
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        k = 0.0                                                                    # 0 panel entero · 1 minimapa
        for i, j in vent:
            ti = mk[i]
            tf = mk[j] if j is not None else 1e9
            if ti <= dt < tf:
                k = max(k, _eo((dt - ti) / .35) * (1 - _eo((dt - tf + .3) / .3) if j is not None else 1))
        pan = _panel(dt, mk, k)
        mx, my, mh = minimapa
        cw = PW - (PW - 900) * k                                                   # recorte: 1320 → 900 de ancho
        cx0 = PW / 2 - 40 * k
        crop = pan.crop((int(cx0 - cw / 2), 0, int(cx0 + cw / 2), PH))
        s = 1 - (1 - mh / PH) * k
        tw, th = max(2, int(crop.width * s)), max(2, int(PH * s))
        crop = crop.resize((tw, th), Image.LANCZOS)
        if k > .5:                                                                  # marco de minimapa (brújula N)
            dm = ImageDraw.Draw(crop)
            a_ = int(255 * _eo((k - .5) / .5))
            dm.rectangle((0, 0, tw - 1, th - 1), outline=VERDE + (a_,), width=3)
            dm.polygon([(tw / 2 - 12, 4), (tw / 2 + 12, 4), (tw / 2, 22)], fill=VERDE + (a_,))
            _txt(dm, (tw / 2, 36), "N", fuente("b", 26, "Bold Condensed"), VERDE, "mm", a_)
        # sacudida de los impactos
        sac = 0
        for m_ in (mk[2], mk[11]):
            if dt >= m_:
                sac += 6 * math.sin((dt - m_) * 55) * math.exp(-(dt - m_) * 6)
        ccx = w / 2 + (mx + tw / 2 - w / 2) * k if k else w / 2
        ccy = h / 2 + (my + th / 2 - h / 2) * k if k else h / 2
        # despliegue horizontal de entrada (como `_salida`)
        if dt < .3:
            e = _eo(dt / .3)
            crop = crop.resize((max(2, int(tw * (.05 + .95 * e))), th), Image.BICUBIC)
        out.alpha_composite(crop, (int(ccx - crop.width / 2 + sac), int(ccy - th / 2)))
        if testigo and dt >= mk[8]:
            tj = _tarjeta(dt, mk)
            e = _reb((dt - mk[8]) / .35)
            sc = e * (1 - .15 * k)                                              # 3-dic: la tarjeta se lee en el minimapa
            tj2 = tj.resize((max(2, int(tj.width * sc)), max(2, int(tj.height * sc))), Image.BICUBIC)
            fx_ = (w / 2 + PW / 2 - 360) * (1 - k) + (mx + 900 * mh / PH + 24) * k
            fy_ = (h / 2 - PH / 2 + 80) * (1 - k) + my * k
            out.alpha_composite(tj2, (int(fx_ + sac), int(fy_)))
            if k < .5:                                                              # línea del punto de radio a la tarjeta
                kk = T.get("en", s2["a"])
                c, r = C_[kk]["c"], C_[kk]["r"]
                rp = (w / 2 - PW / 2 + c[0] + r * .25, h / 2 - PH / 2 + c[1] - r * .2)
                ImageDraw.Draw(out).line([rp, (fx_, fy_ + 140)], fill=VERDE + (int(200 * (1 - 2 * k)),), width=2)
        fin = (dur - dt) / .35
        return _bgra(out, min(_eo(dt / .12), fin))
    return fn


# ------------------------------------------------------------------ C.operador: de objetivo a operador
def _persp(im, quad, size):
    """Proyecta `im` sobre el cuadrilátero `quad` = [(x,y) sup-izq, sup-der, inf-der, inf-izq] de un lienzo `size`."""
    w, h = im.size
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    A, B = [], []
    for (x, y), (u, v) in zip(quad, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y])
        B += [u, v]
    c = np.linalg.solve(np.array(A, float), np.array(B, float))
    return im.transform(size, Image.PERSPECTIVE, tuple(c), Image.BICUBIC)


def _funde(im, v, semilla=5, filo=True):
    """FUNDICIÓN hacia ABAJO: cada columna de 6 px baja a su ritmo (ruido suave) y deja ver lo de detrás; el borde de
    arriba de lo que queda brilla incandescente (ámbar → rojo). v = 0..1 (1 = ya no queda nada)."""
    a = np.asarray(im).astype(np.float32)
    h, w = a.shape[:2]
    rng = np.random.default_rng(semilla)
    n = w // 6 + 2
    r = np.convolve(rng.uniform(.55, 1.45, n), np.ones(5) / 5, mode="same")
    vel = np.repeat(r, 6)[:w]
    off = np.clip((v * 1.25 * vel) ** 1.6, 0, 1.2) * h                   # px que ha bajado cada columna
    ys = np.arange(h)[:, None] - off[None, :]
    ok = ys >= 0
    yi = np.clip(ys, 0, h - 1).astype(int)
    xi = np.broadcast_to(np.arange(w)[None, :], (h, w))
    out = a[yi, xi]
    out[~ok] = 0
    if filo:
        d = (np.arange(h)[:, None] - off[None, :])
        k = np.clip(1 - d / 10, 0, 1) * ok * (off[None, :] > 1)
        col = np.array([246, 150, 40], np.float32) * (1 - np.clip(d / 10, 0, 1))[..., None] + np.array(ROJO, np.float32) * np.clip(d / 10, 0, 1)[..., None]
        out[..., :3] = out[..., :3] * (1 - k[..., None]) + col * k[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA"), off


def _candado(d, cx, cy, s, col, alfa=255):
    a = int(alfa)
    d.arc((cx - s * .35, cy - s * .62, cx + s * .35, cy + s * .08), 180, 360, fill=col + (a,), width=max(2, int(s * .11)))
    d.rounded_rectangle((cx - s * .5, cy - s * .2, cx + s * .5, cy + s * .55), radius=int(s * .1), fill=col + (a,))
    d.ellipse((cx - s * .08, cy + s * .05, cx + s * .08, cy + s * .21), fill=OSCURO + (a,))


def operador(nombre, foto, restos_cuadro, resto, ventana=(.352, .667, .302, .333), archivo="ARCHIVO · MODERN WARFARE III",
             sello=("DOS AÑOS ANTES", "ARCHIVO · MWIII"), cameo="CAMEO · MWIII", cameo_caja=(.60, .18, .98, .98),
             cabecera="OBJETIVO DE ALTO VALOR · REX INFERNUS", menu="OPERADORES · ZOMBIES",
             jugable="EL ALCAIDE · OPERADOR JUGABLE · BLACK OPS 7", desbloqueo=(), bloqueados=3, w=1920, h=1080):
    """DE OBJETIVO A OPERADOR (p05 de `cod_villanos_zombies`, 3-dic-2026: el Alcaide). Lienzo w×h (va con x=.5, y=.5). UNA
    sola tarjeta que nunca sale de cuadro y pasa por tres estados: OBJETIVO enemigo (escuadras rojas, barra de vida de jefe)
    → DESHECHO (se FUNDE hacia abajo y por su ventana se ven los restos reales) → OPERADOR elegible (marco verde en el menú).
      foto = retrato con la CARA (recorte apaisado del ancho entero) · restos_cuadro = cuadro REAL a 1920×1080 del clip que va
      después (lo que queda); se ve por la ventana sin reescalar, así el empuje le pasa el relevo al clip sin corte
      resto = [(rótulo, (x, y), (ancho, alto))] en fracciones del cuadro: lo que se FIJA con escuadras ámbar
      ventana = (cx, cy, ancho, alto) en fracciones del cuadro (encima de los restos)
      archivo/sello/cameo = el estado ARCHIVO (sello gris; si no hay clip del cameo, su cara en B/N con la etiqueta `cameo`
      fijada; `cameo_caja` = dónde está la cara dentro de la ventana) · desbloqueo = renglones (de la wiki)
    Marcas (13): 0 la barra de jefe se vacía en 3 golpes · 1 el marco se pone al rojo · 2 FUNDICIÓN + «ESTADO: DESHECHO» ·
    3 fija resto[0] · 4 fija resto[1] · 5 EMPUJE a través de la ventana (0,35 s; luego la capa no dibuja: va el clip real) ·
    6 CONTRA-EMPUJE en estado ARCHIVO · 7 sello gris · 8 fija la cara del cameo · 9 la ventana se vuelve a fundir ·
    10 VOLTEO 180° → tile de operador VERDE · 11 retroceso a la fila del menú (+ candados, «NUEVO») · 12 la selección se
    desliza a su tile + `jugable` y `desbloqueo`."""
    WX, WY = int((ventana[0] - ventana[2] / 2) * w), int((ventana[1] - ventana[3] / 2) * h)
    WW, WH = int(ventana[2] * w), int(ventana[3] * h)
    CX0, CY0 = WX - 30, WY - 100                                         # la tarjeta en el lienzo
    CW, CH = WW + 60, WH + 190
    wcx, wcy = WX + WW / 2, WY + WH / 2
    src = Image.open(foto).convert("RGBA")
    sw, sh = src.size
    ch_ = int(sw * WH / WW)
    y0 = max(0, min(sh - ch_, int(sh * .065)))
    retrato = src.crop((0, y0, sw, y0 + ch_)).resize((WW, WH), Image.LANCZOS)
    arch = _tono(retrato, "bn", 1.0)
    arch = _gamma(arch, .9, .92)
    for y in range(0, WH, 3):
        ImageDraw.Draw(arch).line([(0, y), (WW, y)], fill=(0, 0, 0, 50))
    arch.alpha_composite(_grano(max(WW, WH), 11, 18).crop((0, 0, WW, WH)))
    tile_cara = _cuadrada(foto, 400, arriba=.04)
    restos = Image.open(restos_cuadro).convert("RGBA").resize((w, h), Image.LANCZOS)
    fcab = fuente("mb", 26)
    fnom = fuente("b", 50, "Bold Condensed")
    fest = fuente("mb", 28)
    frot = fuente("mb", 26)
    rng = np.random.default_rng(8)
    gotas = [(rng.uniform(.05, .95), rng.uniform(.0, .55), rng.uniform(5, 11)) for _ in range(14)]
    trozos = [(k, j, rng.uniform(-80, 80), rng.uniform(-260, -120)) for k in range(3) for j in range(3)]
    SEG = 12

    def _tarjeta(dt, mk, modo):
        """modo: 'obj' | 'arch' — el frente (sin el contenido de la ventana)."""
        im, M = _cristal(CW, CH, M=0, alfa=.80)
        d = ImageDraw.Draw(im)
        col = ROJO if modo == "obj" else GRIS
        _escuadras(d, 6, 6, CW - 6, CH - 6, 240, L=36, color=col, ancho=4)
        cab = cabecera if modo == "obj" else archivo
        _txt(d, (30, 34), cab.upper()[:int(max(0, dt - (0 if modo == "obj" else mk[6])) * 50)], fcab, col, "lm", 255, track=2)
        _txt(d, (30, 74), nombre.upper(), fnom, BLANCO, "lm", 255, track=2)
        if modo == "obj":
            if dt >= mk[2] + .2:
                est = "ESTADO: DESHECHO"[:int((dt - mk[2] - .2) * 30)]
                _txt(d, (CW - 30, 74), est, fest, ROJO, "rm", 255, track=2)
            else:
                _txt(d, (CW - 30, 74), "ESTADO: ACTIVO", fest, GRIS, "rm", 230, track=2)
        else:
            _txt(d, (CW - 30, 74), "ESTADO: CAMEO", fest, GRIS, "rm", 230, track=2)
        # -- barra de vida de jefe (segmentada)
        bx0, by0, bx1, by1 = 30, CH - 68, CW - 30, CH - 36
        d.rectangle((bx0 - 3, by0 - 3, bx1 + 3, by1 + 3), fill=(0, 0, 0, 200), outline=(200, 200, 196, 200), width=2)
        if modo == "obj":
            golpes = [mk[0], mk[0] + .22, mk[0] + .44]
            fr = 1.0
            for g_, f_ in zip(golpes, (.62, .28, 0.0)):
                if dt >= g_:
                    fr = f_
            xf = bx0 + (bx1 - bx0) * fr
            if fr > 0:
                d.rectangle((bx0, by0, xf, by1), fill=ROJO + (255,))
                d.rectangle((bx0, by0, xf, by0 + 8), fill=(255, 120, 100, 255))
            for s in range(1, SEG):
                xs = bx0 + (bx1 - bx0) * s / SEG
                d.line([(xs, by0), (xs, by1)], fill=(0, 0, 0, 230), width=3)
            for g_ in golpes:
                if g_ <= dt < g_ + .1:
                    d.rectangle((bx0, by0 - 2, bx1, by1 + 2), outline=(255, 255, 255, 255), width=4)
        return im

    def _ventana_tarjeta(im_card):
        """Abre el hueco de la ventana en la tarjeta."""
        return _agujeros(im_card, [("rect", (30, 100, 30 + WW, 100 + WH), 0.0)])

    def _fijado(d, cx, cy, bw, bh, v, rot, col=AMBAR):
        if v < 0:
            return
        e = _reb(v / .35)
        m = (1 - min(1.0, e)) * 60 + 6
        x0, y0, x1, y1 = cx - bw / 2 - m, cy - bh / 2 - m, cx + bw / 2 + m, cy + bh / 2 + m
        _escuadras(d, x0, y0, x1, y1, 255 * min(1, v / .15), L=28, color=col, ancho=5)
        if v > .2:
            a = 255 * _eo((v - .2) / .2)
            tw = _ancho(rot, frot) + 26
            d.rectangle((x0, y0 - 44, x0 + tw, y0 - 8), fill=(8, 11, 12, int(a * .85)))
            _txt(d, (x0 + 13, y0 - 26), rot, frot, col, "lm", a, track=2)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 13, .6, 1.0)
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        if mk[5] + .35 <= dt < mk[6]:                                         # va el clip real (el pisotón)
            return _bgra(out, 0)
        # ---------------- estado 3: volteo + menú de operadores
        if dt >= mk[10]:
            v = dt - mk[10]
            out.alpha_composite(Image.new("RGBA", (w, h), (4, 6, 8, 125)))               # velo suave bajo el menú
            th = math.pi * _eo(min(1.0, v / .8))
            frente = th < math.pi / 2
            if frente:
                cara = _tarjeta(dt, mk, "arch")
                cara = _ventana_tarjeta(cara)
                dc = ImageDraw.Draw(cara)
                dc.rectangle((30, 100, 30 + WW, 100 + WH), fill=(8, 11, 12, 235))
            else:
                cara, _ = _cristal(CW, CH, M=0, alfa=.86)
                dc = ImageDraw.Draw(cara)
                _escuadras(dc, 6, 6, CW - 6, CH - 6, 255, L=36, color=VERDE, ancho=4)
                _txt(dc, (CW / 2, 40), menu.upper(), fcab, BLANCO, "mm", 255, track=3)
                tc = tile_cara.resize((330, 330), Image.LANCZOS)
                dc.rectangle((CW / 2 - 171, 74, CW / 2 + 171, 416), outline=VERDE + (255,), width=6)
                cara.alpha_composite(tc, (int(CW / 2 - 165), 80))
                _txt(dc, (CW / 2, 470), nombre.upper(), fuente("b", 64, "Bold Condensed"), BLANCO, "mm", 255, track=3)
                dc.rectangle((CW / 2 - 120, 512, CW / 2 + 120, 516), fill=VERDE + (255,))
            # pose: en su sitio, o retrocede a la fila del menú (marca 11)
            k = _eo((dt - mk[11]) / .45) if dt >= mk[11] else 0.0
            esc = 1 - .56 * k
            filax = w / 2 - (bloqueados + 1) * CW * .44 / 2 - bloqueados * 15 + CW * .44 / 2
            cxp = (CX0 + CW / 2) * (1 - k) + filax * k
            cyp = (CY0 + CH / 2) * (1 - k) + 440 * k
            # bloqueados + selección + textos (detrás de la tile principal)
            d = ImageDraw.Draw(out)
            if k > 0:
                for i in range(bloqueados):
                    e = _reb((dt - mk[11] - .12 - i * .08) / .35)
                    if e <= 0:
                        continue
                    tx = filax + (i + 1) * (CW * .44 + 30)
                    tw_, th_ = CW * .44 * min(1, e), CH * .44 * min(1, e)
                    d.rounded_rectangle((tx - tw_ / 2, 440 - th_ / 2, tx + tw_ / 2, 440 + th_ / 2), radius=8, fill=(14, 18, 20, 225),
                                        outline=(70, 76, 78, 255), width=3)
                    _candado(d, tx, 440, 70 * min(1, e), (110, 116, 118))
            # la tile (con perspectiva durante el volteo)
            cw2, ch2 = int(CW * esc), int(CH * esc)
            c2 = cara.resize((cw2, ch2), Image.LANCZOS) if esc < .999 else cara
            sx = abs(math.cos(th))
            if v < .8:
                p = .14 * math.sin(th) * (1 if frente else -1)
                hw = cw2 / 2 * max(.02, sx)
                quad = [(cxp - hw, cyp - ch2 / 2 * (1 - p)), (cxp + hw, cyp - ch2 / 2 * (1 + p)),
                        (cxp + hw, cyp + ch2 / 2 * (1 + p)), (cxp - hw, cyp + ch2 / 2 * (1 - p))]
                capa = _persp(c2, quad, (w, h))
                out.alpha_composite(capa)
                if abs(th - math.pi / 2) < .5:                                  # brillo especular a los 90°
                    a = 1 - abs(th - math.pi / 2) / .5
                    out.alpha_composite(Image.new("RGBA", (w, h), (0, 0, 0, 0)))
                    ImageDraw.Draw(out).rectangle((cxp - hw - 4, cyp - ch2 / 2 * 1.14, cxp + hw + 4, cyp + ch2 / 2 * 1.14),
                                                  fill=(255, 255, 255, int(140 * a)))
            else:
                out.alpha_composite(c2, (int(cxp - cw2 / 2), int(cyp - ch2 / 2)))
            if dt >= mk[11] + .3:                                               # «NUEVO»
                e = _reb((dt - mk[11] - .3) / .3)
                nx, ny = cxp + cw2 / 2 - 18, cyp - ch2 / 2 + 18
                r = 16 * min(1.2, e)
                halo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                ImageDraw.Draw(halo).ellipse((nx - r * 2, ny - r * 2, nx + r * 2, ny + r * 2), fill=AMBAR + (120,))
                out.alpha_composite(halo.filter(ImageFilter.GaussianBlur(8)))
                d = ImageDraw.Draw(out)
                d.ellipse((nx - r, ny - r, nx + r, ny + r), fill=AMBAR + (255,))
                _txt(d, (nx + r, ny - 44), "NUEVO", fuente("b", 34, "Bold Condensed"), AMBAR, "rm", 255 * min(1, e), track=3)
            if dt >= mk[12]:                                                    # la selección se desliza a su tile
                v2 = dt - mk[12]
                k2 = _eo(v2 / .35)
                x_desde = filax + bloqueados * (CW * .44 + 30)
                sxc = x_desde + (cxp - x_desde) * k2
                lat = 1 + .04 * math.sin(v2 * 9) if v2 > .35 else 1
                bw_, bh_ = cw2 / 2 * lat + 12, ch2 / 2 * lat + 12
                d = ImageDraw.Draw(out)
                d.rectangle((sxc - bw_, cyp - bh_, sxc + bw_, cyp + bh_), outline=AMBAR + (255,), width=6)
                if v2 > .2:
                    a = 255 * _eo((v2 - .2) / .2)
                    _txt(d, (w / 2, 640), jugable.upper()[:int((v2 - .2) * 110)], fuente("b", 52, "Bold Condensed"), BLANCO, "mm", a, track=2)
                    for i, ln in enumerate(desbloqueo):
                        _txt(d, (w / 2, 704 + i * 40), ln.upper()[:int(max(0, v2 - .35) * 110)], fuente("mb", 28), AMBAR, "mm", a, track=2)
            return _bgra(out, min(_eo(dt / .2), (dur - dt) / .35))
        # ---------------- estados 1 y 2: objetivo → deshecho / archivo
        modo = "arch" if dt >= mk[6] else "obj"
        S = 1.0
        if mk[5] <= dt < mk[5] + .35:
            S = 1 + 7 * _eo((dt - mk[5]) / .35) ** 2
        elif mk[6] <= dt < mk[6] + .4:
            S = 1 + 7 * (1 - _eo((dt - mk[6]) / .4))
        # velo (iris al fundirse)
        a_v = .45
        if modo == "obj" and dt >= mk[2]:
            a_v = .45 + .35 * _eo((dt - mk[2]) / .6)
        if mk[5] <= dt < mk[5] + .35:
            a_v *= 1 - _eo((dt - mk[5]) / .35)
        # contenido de la ventana (coordenadas del lienzo; el rect crece con S alrededor del centro de la ventana)
        vx0, vy0 = wcx - WW / 2 * S, wcy - WH / 2 * S
        vx1, vy1 = wcx + WW / 2 * S, wcy + WH / 2 * S
        cont = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        if modo == "obj":
            if dt >= mk[2]:
                cont.alpha_composite(restos)
            if dt < mk[2] + 2.2:
                vf = _eo((dt - mk[2]) / 2.0) if dt >= mk[2] else 0.0
                rt, off = _funde(retrato, vf) if vf > 0 else (retrato, None)
                cont.alpha_composite(rt, (WX, WY))
                if off is not None:                                             # gotas incandescentes
                    dg = ImageDraw.Draw(cont)
                    for (gx, gt, gr) in gotas:
                        t_ = (dt - mk[2]) - gt
                        if t_ <= 0:
                            continue
                        xi = int(gx * (WW - 1))
                        yb = WY + min(WH, off[xi] + 4) + 900 * t_ * t_
                        if yb > WY + WH + 40:
                            continue
                        xx = WX + xi
                        dg.ellipse((xx - gr, yb - gr * 1.5, xx + gr, yb + gr * 1.5), fill=ROJO + (200,))
                        dg.ellipse((xx - gr * .5, yb - gr * .8, xx + gr * .5, yb + gr * .8), fill=(255, 210, 110, 255))
        else:
            vf = _eo((dt - mk[9]) / 1.2) if dt >= mk[9] else 0.0
            fondo_v = Image.new("RGBA", (WW, WH), (8, 11, 12, 235))
            cont.alpha_composite(fondo_v, (WX, WY))
            if vf < 1:
                rt = _funde(arch, vf, semilla=9)[0] if vf > 0 else arch
                cont.alpha_composite(rt, (WX, WY))
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rectangle((vx0, vy0, vx1, vy1), fill=255)
        cont.putalpha(Image.fromarray((np.asarray(cont.getchannel("A"), np.float32) * np.asarray(m, np.float32) / 255).astype(np.uint8)))
        # velo fuera de la tarjeta
        velo = Image.new("RGBA", (w, h), (4, 6, 8, int(255 * a_v)))
        tar = _ventana_tarjeta(_tarjeta(dt, mk, modo))
        # el marco al rojo (marca 1 → 2): halo que sube por el borde de la ventana
        if modo == "obj" and mk[1] <= dt < mk[2] + 1.4:
            v = dt - mk[1]
            kk = _eo(v / max(.3, mk[2] - mk[1]))
            fade = 1 - _eo((dt - mk[2] - .6) / .8) if dt > mk[2] + .6 else 1
            hl = Image.new("RGBA", tar.size, (0, 0, 0, 0))
            dh = ImageDraw.Draw(hl)
            ytop = 100 + WH * (1 - kk)
            colh = tuple(int(AMBAR[i] + (ROJO[i] - AMBAR[i]) * kk) for i in range(3))
            for wl, al in ((18, 90), (6, 255)):
                dh.line([(30, 100 + WH), (30, ytop)], fill=colh + (int(al * fade),), width=wl)
                dh.line([(30 + WW, 100 + WH), (30 + WW, ytop)], fill=colh + (int(al * fade),), width=wl)
                dh.line([(30, 100 + WH), (30 + WW, 100 + WH)], fill=colh + (int(al * fade),), width=wl)
                if kk > .98:
                    dh.line([(30, 100), (30 + WW, 100)], fill=colh + (int(al * fade),), width=wl)
            tar.alpha_composite(hl.filter(ImageFilter.GaussianBlur(4)))
            tar.alpha_composite(hl)
        # trozos de la barra que caen
        if modo == "obj" and dt >= mk[0]:
            dtar = ImageDraw.Draw(tar)
            cortes = (1.0, .62, .28, 0.0)
            for (kz, j, vx_, vy_) in trozos:
                t_ = dt - (mk[0] + kz * .22)
                if t_ <= 0 or t_ > 1.0:
                    continue
                a0, a1 = cortes[kz + 1], cortes[kz]
                xa = 30 + (CW - 60) * (a0 + (a1 - a0) * j / 3)
                xb = 30 + (CW - 60) * (a0 + (a1 - a0) * (j + 1) / 3)
                px_ = xa + vx_ * t_
                py_ = CH - 68 + vy_ * t_ + 1400 * t_ * t_
                dtar.rectangle((px_, py_, px_ + (xb - xa) - 4, py_ + 30), fill=ROJO + (int(255 * (1 - t_)),))
        # composición con el empuje
        if S > 1.001:
            tw_, th_ = int(CW * S), int(CH * S)
            tar = tar.resize((tw_, th_), Image.BILINEAR).filter(ImageFilter.BoxBlur(min(6, (S - 1) * 1.5)))
            tx, ty = wcx - (wcx - CX0) * S, wcy - (wcy - CY0) * S
            mv = Image.new("L", (w, h), 255)
            ImageDraw.Draw(mv).rectangle((tx, ty, tx + tw_, ty + th_), fill=0)
            velo.putalpha(Image.fromarray((np.asarray(velo.getchannel("A"), np.float32) * np.asarray(mv, np.float32) / 255).astype(np.uint8)))
            out.alpha_composite(velo)
            out.alpha_composite(cont)
            capa = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            capa.paste(tar, (int(tx), int(ty)))
            out.alpha_composite(capa)
        else:
            mv = Image.new("L", (w, h), 255)
            ImageDraw.Draw(mv).rectangle((CX0, CY0, CX0 + CW, CY0 + CH), fill=0)
            velo.putalpha(Image.fromarray((np.asarray(velo.getchannel("A"), np.float32) * np.asarray(mv, np.float32) / 255).astype(np.uint8)))
            out.alpha_composite(velo)
            out.alpha_composite(cont)
            out.alpha_composite(tar, (CX0, CY0))
        d = ImageDraw.Draw(out)
        if modo == "obj":                                                       # fijados sobre los restos reales
            for i, (rot, (rx, ry), (rw, rh)) in enumerate(resto[:2]):
                if dt >= mk[3 + i] and S < 1.3:
                    _fijado(d, rx * w, ry * h, rw * w, rh * h, dt - mk[3 + i], rot)
        else:
            if mk[7] <= dt < mk[8] + .3:                                       # sello gris del archivo (se va al fijar)
                sl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                _estampa(sl, sello[0], wcx, WY + 92, dt - mk[7], col=(196, 200, 202), tam=64, giro=-5, sub=sello[1], tam_sub=.48)
                out.alpha_composite(_alfa(sl, 1 - _eo((dt - mk[8] + .05) / .3) if dt > mk[8] - .05 else 1))
            if mk[8] <= dt < mk[9]:
                cx_ = WX + (cameo_caja[0] + cameo_caja[2]) / 2 * WW
                cy_ = WY + (cameo_caja[1] + cameo_caja[3]) / 2 * WH
                _fijado(ImageDraw.Draw(out), cx_, cy_, (cameo_caja[2] - cameo_caja[0]) * WW - 20, (cameo_caja[3] - cameo_caja[1]) * WH - 20,
                        dt - mk[8], cameo)
        return _bgra(out, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ C.sensor: sensor de latidos con portal
def _pildora(d, x, y, texto, col, f, alfa=255, ancla="lm", marca=None, fondo=None):
    """Píldora redondeada (relleno tenue, borde y texto del color). marca = 'ok' dibuja una palomita a la izquierda.
    fondo = (r, g, b, opacidad 0-1): base opaca debajo para que se lea sobre clips claros (19-dic, comparador sobre niebla)."""
    texto = texto.replace("→", "A")      # 21-dic: Bahnschrift no trae la flecha y salía un cuadrito
    a = int(alfa)
    tw = _ancho(texto, f) + 28 + (26 if marca else 0)
    th = f.size + 16
    x0 = x if ancla[0] == "l" else (x - tw / 2 if ancla[0] == "m" else x - tw)
    y0 = y - th / 2
    if fondo:
        d.rounded_rectangle((x0, y0, x0 + tw, y0 + th), radius=th / 2, fill=tuple(fondo[:3]) + (int(a * fondo[3]),))
    d.rounded_rectangle((x0, y0, x0 + tw, y0 + th), radius=th / 2, fill=col + (int(a * .28),), outline=col + (int(a * .86),), width=2)
    tx = x0 + 14
    if marca == "ok":
        d.line([(tx, y), (tx + 7, y + 7), (tx + 19, y - 7)], fill=col + (a,), width=4)
        tx += 26
    _txt(d, (tx, y), texto, f, col, "lm", a, track=1)
    return tw


def sensor(titulo, sujetos, pasos, sub=None, zona="ÉTER OSCURO", interruptor="PROYECTOR", inicio=(), modo="vivo",
           pos=(.62, .50), pw=1240, ph=680, apagon=1.3, w=1920, h=1080):
    """SENSOR DE LATIDOS CON PORTAL (p02 de `cod_villanos_zombies`, 3-dic-2026: Peck se pierde en el Éter). Lienzo w×h a
    cuadro entero (va con x=.5, y=.5); el panel de pw×ph va en `pos`. Abanico de fósforo VERDE de Modern Warfare con un
    barrido que refresca las señales cada 1,1 s; a media distancia, el PORTAL (anillo ámbar) y, más allá, la franja
    `zona`: lo que cruza se sigue viendo TENUE al otro lado. Cada sujeto es una señal con el camafeo de su CARA (R44) y su
    nombre. Interruptor `interruptor` (ON verde / OFF rojo) arriba a la derecha.
      sujetos = [(NOMBRE, ruta_cara|None)] (máx. 2: el 1.º a la izquierda, el 2.º a la derecha)
      inicio  = pasos ya cumplidos (sin animar): para partir el MISMO sensor en varias apariciones
      modo    = "vivo" | "registro" (prueba anterior: cabecera «REGISTRO · sub» y fósforo atenuado) |
                "emergencia" (fósforo ROJO, portal cerrado con «?», interruptor en OFF; se enciende abriendo la línea CRT)
    Pasos (una marca cada uno; «rotulo» usa 2):
      ("aparece", N) · ("entra", N1, N2…) cruzan el portal · ("sale", N, "REGRESÓ") palomita verde ·
      ("queda", N, "SIN RETORNO…") pastilla ámbar que parpadea · ("objeto", "pizza", ETIQ) pizza en trazo del fósforo
      (`_pizza(trazo=VERDE)`) · ("cruza", "pizza", ETIQ2) la pizza entra al otro lado · ("fila", "TEXTO con *resalte*") ·
      ("aviso",) halo ámbar en el interruptor · ("apaga",) CLIC: interruptor a OFF con rebote, sacudida de 3 px, el portal se
      cierra en un destello, la señal de quien quedó dentro pasa a «?» + SEÑAL PERDIDA y, a +`apagon` s, APAGÓN CRT del
      panel (parpadeo, se aplasta a una línea, la línea a un punto) con VELO .65 a cuadro entero hasta el final (el clip
      se adivina; no se dibuja nada más encima) · ("perdido", N) ya perdido (para `inicio`) · ("cara", N, sub) ficha de
      la cara grande · ("rotulo", "DESTINO OFICIAL:", "DESCONOCIDO") · ("destella", "ÚLTIMO REGISTRO: *…*") el
      interruptor destella en rojo y se escribe la línea.
    Es la ÚNICA pieza del kit con apagón + clic + «SEÑAL PERDIDA» (no repetirlos en el mismo video)."""
    FOS = ROJO if modo == "emergencia" else VERDE
    atenua = .55 if modo == "registro" else 1.0
    LC, LG = 124, 210                                                   # camafeo / cara grande
    caras = {n: (_cuadrada(r, LC) if r else None) for n, r in sujetos}
    caras_g = {n: (_cuadrada(r, LG) if r else None) for n, r in sujetos}
    OX, OY = pw * .40, ph - 62                                          # vértice del abanico (laboratorio)
    R = ph - 150
    RX, RY = OX, OY - R * .50                                           # el portal
    RR = 62
    ANG = math.radians(36)
    lados = {n: (-1 if i == 0 else 1) for i, (n, _) in enumerate(sujetos)}
    casa = {n: (OX + s * 92, OY - 172) for n, s in lados.items()}
    lejos = {n: (OX + s * 132, OY - R * .80) for n, s in lados.items()}
    fh = fuente("mb", 30)
    fn_ = fuente("b", 40, "Bold Condensed")
    fp = fuente("mb", 27)
    fbt = fuente("b", 34, "Bold Condensed")
    n_m = sum(2 if p[0] == "rotulo" else 1 for p in pasos)
    todos = list(inicio) + list(pasos)
    n0 = len(inicio)

    def _brillo_barrido(dt, r):
        u = (dt - r / R * .5) % 1.1
        return math.exp(-u / .8)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n_m, .5, .9)
        T, T2, j = [-99.0] * n0, {}, 0
        for i, p in enumerate(pasos):
            T.append(mk[j])
            if p[0] == "rotulo":
                T2[n0 + i] = mk[j + 1] if j + 1 < len(mk) else mk[j] + .8
            j += 2 if p[0] == "rotulo" else 1
        # ---- estado acumulado de los pasos
        sit = {n: None for n, _ in sujetos}                              # None | 'casa' | 'lejos'
        pos_s, ap_t, pild = {}, {}, {}
        objeto, filas, perdido = None, [], set()
        anillo = 0.0 if modo == "emergencia" else 1.0
        off_t, aviso_t, destella_t, cara_g, rotulo = None, None, None, None, None
        for i, p in enumerate(todos):
            t0 = T[i]
            if dt < t0:
                break
            v = dt - t0
            if p[0] == "aparece":
                sit[p[1]], pos_s[p[1]], ap_t[p[1]] = "casa", casa[p[1]], t0
            elif p[0] == "entra":
                k = _eo(v / 1.0)
                for nn in p[1:]:
                    if sit[nn] is None:
                        ap_t[nn] = -99
                    a0, a1 = casa[nn], lejos[nn]
                    if k < .5:
                        q = k / .5
                        pos_s[nn] = (a0[0] + (RX - a0[0]) * q, a0[1] + (RY - a0[1]) * q)
                    else:
                        q = (k - .5) / .5
                        pos_s[nn] = (RX + (a1[0] - RX) * q, RY + (a1[1] - RY) * q)
                    sit[nn] = "lejos" if k >= .5 else "casa"
            elif p[0] == "sale":
                k = _eo(v / 1.0)
                a0, a1 = lejos[p[1]], casa[p[1]]
                if k < .5:
                    q = k / .5
                    pos_s[p[1]] = (a0[0] + (RX - a0[0]) * q, a0[1] + (RY - a0[1]) * q)
                else:
                    q = (k - .5) / .5
                    pos_s[p[1]] = (RX + (a1[0] - RX) * q, RY + (a1[1] - RY) * q)
                sit[p[1]] = "casa" if k >= .5 else "lejos"
                if v > .9:
                    pild[p[1]] = (p[2], VERDE, "ok", t0 + .9, False)
            elif p[0] == "queda":
                pild[p[1]] = (p[2], AMBAR, None, t0, True)
            elif p[0] == "objeto":
                objeto = dict(etiq=p[2], t=t0, cruza=None, etiq2=None)
            elif p[0] == "cruza" and objeto:
                objeto["cruza"], objeto["etiq2"] = t0, p[2]
            elif p[0] == "fila":
                filas.append((p[1], t0))
            elif p[0] == "aviso":
                aviso_t = t0
            elif p[0] == "apaga":
                off_t = t0
                anillo = 1 - _eo(v / .35)
                if v > .3:
                    perdido |= {nn for nn in sit if sit[nn] == "lejos"}
            elif p[0] == "perdido":
                perdido.add(p[1])
                sit[p[1]], pos_s[p[1]], ap_t[p[1]] = "lejos", lejos[p[1]], -99
                anillo = 0.0
            elif p[0] == "cara":
                cara_g = (p[1], p[2], t0)
            elif p[0] == "rotulo":
                rotulo = (p[1], p[2], t0, T2.get(i, t0 + .8))
            elif p[0] == "destella":
                destella_t = t0
                filas.append((p[1], t0 + .3))
        apagado = off_t is not None and dt >= off_t + apagon
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        im, _ = _cristal(pw, ph, M=0, alfa=.60)
        d = ImageDraw.Draw(im)
        _escuadras(d, 6, 6, pw - 6, ph - 6, 230, L=38, color=FOS)
        cab = ("REGISTRO · " + (sub or "").upper()) if modo == "registro" else titulo.upper() + (" / " + sub.upper() if sub else "")
        _txt(d, (30, 38), cab[:int(dt * 70) + 1], fh, ROJO if modo == "emergencia" else AMBAR, "lm", 255, track=2)
        sen = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))                  # capa de fósforo (con brillo)
        ds = ImageDraw.Draw(sen)
        af = 255 * atenua
        a0g, a1g = -90 - math.degrees(ANG), -90 + math.degrees(ANG)
        zona_im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))              # franja del otro lado (tinte ámbar)
        dz = ImageDraw.Draw(zona_im)
        dz.pieslice((OX - R, OY - R, OX + R, OY + R), a0g, a1g, fill=(AMBAR if modo != "emergencia" else ROJO) + (int(34 * atenua),))
        r_in = R * .64
        dz.pieslice((OX - r_in, OY - r_in, OX + r_in, OY + r_in), a0g, a1g, fill=(0, 0, 0, 0))
        im.alpha_composite(zona_im)
        for k in (.25, .5, .64, .82, 1.0):
            rr = R * k
            ds.arc((OX - rr, OY - rr, OX + rr, OY + rr), a0g, a1g, fill=FOS + (int(af * .55),), width=2)
        for s in (-1, 1):
            ds.line([(OX, OY), (OX + math.sin(ANG) * s * R, OY - math.cos(ANG) * R)], fill=FOS + (int(af * .6),), width=2)
        if modo != "emergencia" or dt > .4:
            u = (dt % 1.1) / 1.1                                         # barrido que se expande
            for q in range(6):
                rr = R * max(0, u - q * .03)
                if rr > 4:
                    ds.arc((OX - rr, OY - rr, OX + rr, OY + rr), a0g, a1g, fill=FOS + (int(af * .9 * (1 - q / 6)),),
                           width=5 if q == 0 else 2)
        ds.ellipse((OX - 8, OY - 8, OX + 8, OY + 8), fill=FOS + (int(af),))
        _txt(d, (OX, OY + 34), "LABORATORIO", fp, FOS, "mm", 220 * atenua, track=3)
        _txt(d, (OX, OY - R * (.84 if rotulo else .93)), zona, fp, AMBAR if modo != "emergencia" else ROJO, "mm", 235 * atenua,
             track=3)                                            # con rótulo, las filas van arriba: la zona baja (3-dic)
        late = 1.0                                                       # latido del «?» al caer el rótulo
        if rotulo and dt >= rotulo[3]:
            late = 1 + .25 * math.exp(-((dt - rotulo[3]) % 1.6) * 4)
        # ---- el portal
        if anillo > 0:
            rr = RR * anillo
            halo = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
            dh = ImageDraw.Draw(halo)
            dh.ellipse((RX - rr, RY - rr, RX + rr, RY + rr), fill=(8, 11, 12, 235))
            lat = 1 + .06 * math.sin(dt * 7) if any(v_[4] for v_ in pild.values()) else 1.0
            dh.ellipse((RX - rr * lat, RY - rr * lat, RX + rr * lat, RY + rr * lat), outline=AMBAR + (int(255 * atenua),), width=6)
            for q, vel in enumerate((.9, -1.4, 2.1)):
                r2 = rr * (.78 - q * .2)
                ag = (dt * vel * 120) % 360
                for s in range(0, 360, 60):
                    dh.arc((RX - r2, RY - r2, RX + r2, RY + r2), ag + s, ag + s + 32, fill=AMBAR + (int(190 * atenua),), width=3)
            im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(7)))
            im.alpha_composite(halo)
        else:
            ds.ellipse((RX - 30, RY - 30, RX + 30, RY + 30), outline=GRIS + (170,), width=3)     # portal cerrado
            ds.line([(RX - 22, RY), (RX + 22, RY)], fill=GRIS + (190,), width=4)
        if off_t is not None and 0 <= dt - off_t - .3 < .25:             # destello del cierre
            ImageDraw.Draw(im).ellipse((RX - 36, RY - 36, RX + 36, RY + 36),
                                       fill=(255, 250, 230, int(255 * (1 - (dt - off_t - .3) / .25))))
        # ---- señales de los sujetos (punto, camafeo, nombre, pastilla)
        for nn, _r in sujetos:
            if not sit.get(nn):
                continue
            x, y = pos_s[nn]
            e = _reb((dt - ap_t.get(nn, -99)) / .35)
            al = 1.0 if sit[nn] == "casa" else .62
            lado_ = lados[nn]
            if nn in perdido:
                ds.ellipse((x - 18, y - 18, x + 18, y + 18), outline=GRIS + (210,), width=2)
                _txt(d, (x, y + 1), "?", fuente("b", int(34 * late), "Bold Condensed"), GRIS, "mm", 240)
            else:
                kb = _brillo_barrido(dt, math.hypot(x - OX, y - OY))
                rg = 11 + 9 * kb
                ds.ellipse((x - rg, y - rg, x + rg, y + rg), fill=FOS + (int(af * al * (.35 + .65 * kb)),))
                ds.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(240, 255, 240, int(255 * al * atenua)))
            if sit[nn] == "lejos" and nn not in perdido and anillo > 0:
                ds.line([(x, y), (RX, RY)], fill=FOS + (int(80 * atenua),), width=1)
            c = caras.get(nn)
            cx_ = x + lado_ * (LC / 2 + 34)
            if c is not None and e > 0:
                lado = LC * min(1.0, e)
                cc = c.resize((max(2, int(lado)),) * 2, Image.LANCZOS)
                mcir = Image.new("L", cc.size, 0)
                ImageDraw.Draw(mcir).ellipse((0, 0, cc.width - 1, cc.height - 1), fill=255)
                k_a = (.3 if nn in perdido else al) * (atenua ** .5)
                cc.putalpha(Image.fromarray((np.asarray(mcir, np.float32) * k_a).astype(np.uint8)))
                if modo == "registro" or sit[nn] == "lejos":
                    cc = Image.merge("RGBA", (*Image.merge("RGB", cc.split()[:3]).convert("L").convert("RGB").split(), cc.split()[3]))
                im.alpha_composite(cc, (int(cx_ - cc.width / 2), int(y - cc.height / 2)))
                ImageDraw.Draw(im).ellipse((cx_ - lado / 2, y - lado / 2, cx_ + lado / 2, y + lado / 2),
                                           outline=(GRIS if nn in perdido else FOS) + (int(230 * k_a),), width=3)
            _txt(d, (cx_, y + LC / 2 + 24), nn.upper(), fn_, BLANCO, "mm", 255 * (.5 if nn in perdido else al) * min(1, max(0, e)), track=2)
            ypl = y + LC / 2 + 66
            if nn in perdido:
                if off_t is not None and dt >= off_t + .35:
                    _pildora(d, cx_, ypl, "SEÑAL PERDIDA", ROJO, fp, 255 * _eo((dt - off_t - .35) / .12), "mm")
            elif nn in pild:
                tx_, col, mrk, t0, parp = pild[nn]
                if not (parp and int((dt - t0) / .4) % 2 == 1):
                    if tx_.endswith("…"):
                        tx_ = tx_.rstrip("…") + "." * (1 + int(dt * 2.5) % 3)
                    _pildora(d, cx_, ypl, tx_, col, fp, 255 * _eo((dt - t0) / .2), "mm", mrk)
        # ---- contador
        if modo == "vivo" and any(p[0] == "entra" and T[i] <= dt for i, p in enumerate(todos)):
            n_otro = sum(1 for nn in sit if sit[nn] == "lejos" and nn not in perdido)
            _txt(d, (pw - 30, ph - 40), f"AL OTRO LADO: {n_otro}", fh, HUESO, "rm", 240, track=1)
        # ---- objeto (pizza en trazo del fósforo)
        if objeto:
            v = dt - objeto["t"]
            L = 130
            x0, y0 = OX + 230, OY - 300
            if objeto["cruza"] is not None and dt >= objeto["cruza"]:
                k = _eo((dt - objeto["cruza"]) / .8)
                x1, y1 = OX + 150, OY - R * .82
                if k < .5:
                    q = k / .5
                    x0, y0 = x0 + (RX - x0) * q, y0 + (RY - y0) * q
                else:
                    q = (k - .5) / .5
                    x0, y0 = RX + (x1 - RX) * q, RY + (y1 - RY) * q
            pz = _pizza(L, trazo=FOS, k=min(1.0, v / .6), ancho=5)
            if objeto["cruza"] is not None and dt >= objeto["cruza"] + .4:
                pz = _alfa(pz, .62)
            sen.alpha_composite(pz, (int(x0 - L / 2), int(y0 - L / 2)))
            if objeto["cruza"] is not None and dt >= objeto["cruza"] + .6:
                e = _reb((dt - objeto["cruza"] - .6) / .35)
                _txt(d, (x0 + L / 2 + 14, y0), objeto["etiq2"], fuente("b", max(8, int(52 * min(1.25, e))), "Bold Condensed"),
                     AMBAR, "lm", 255, track=3)
            elif objeto["cruza"] is None or dt < objeto["cruza"] + .25:
                _txt(d, (x0 + L / 2 + 14, y0), objeto["etiq"], fbt, FOS, "lm", 255 * _eo(v / .3) * (atenua ** .3), track=3)
        # ---- interruptor
        sx, sy, bw, bh = pw - 210, 92, 170, 96
        on = modo != "emergencia" and (off_t is None or dt < off_t)
        _txt(d, (sx + bw / 2, sy - 22), interruptor, fp, HUESO, "mm", 240, track=2)
        d.rounded_rectangle((sx, sy, sx + bw, sy + bh), radius=10, fill=(10, 13, 14, 235), outline=(110, 116, 118, 255), width=2)
        if off_t is not None and dt >= off_t:
            yk = sy + 8 + 44 * min(1.12, _reb((dt - off_t) / .22))
        else:
            yk = sy + 8 if on else sy + 52
        d.rounded_rectangle((sx + 10, yk, sx + bw - 10, yk + 36), radius=6, fill=(VERDE if on else ROJO) + (255,))
        _txt(d, (sx + bw / 2, yk + 18), "ON" if on else "OFF", fuente("b", 32, "Bold Condensed"), OSCURO, "mm", 255, track=3)
        if aviso_t is not None and dt >= aviso_t and (off_t is None or dt < off_t):
            hl = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
            ImageDraw.Draw(hl).rounded_rectangle((sx - 9, sy - 9, sx + bw + 9, sy + bh + 9), radius=14,
                                                 outline=AMBAR + (int(160 + 95 * math.sin((dt - aviso_t) * 9)),), width=6)
            im.alpha_composite(hl.filter(ImageFilter.GaussianBlur(5)))
            im.alpha_composite(hl)
        if destella_t is not None and 0 <= dt - destella_t < 1.2 and int((dt - destella_t) / .2) % 2 == 0:
            ImageDraw.Draw(im).rounded_rectangle((sx - 7, sy - 7, sx + bw + 7, sy + bh + 7), radius=12, outline=ROJO + (255,), width=6)
        # ---- ficha de la cara grande + rótulo
        if cara_g:
            nn, sb, t0 = cara_g
            e = _reb((dt - t0) / .35)
            c = caras_g.get(nn)
            cx_, cy_ = pw - 250, 330
            if c is not None and e > 0:
                cc = c.resize((max(2, int(LG * min(1.08, e))),) * 2, Image.LANCZOS)
                im.alpha_composite(cc, (int(cx_ - cc.width / 2), int(cy_ - cc.height / 2)))
                ImageDraw.Draw(im).rectangle((cx_ - cc.width / 2 - 3, cy_ - cc.height / 2 - 3, cx_ + cc.width / 2 + 3,
                                              cy_ + cc.height / 2 + 3), outline=FOS + (255,), width=3)
            _txt(d, (cx_, cy_ + LG / 2 + 30), nn.upper(), fn_, BLANCO, "mm", 255 * _eo((dt - t0) / .3), track=2)
            _txt(d, (cx_, cy_ + LG / 2 + 70), sb[:int((dt - t0) * 50)], fp, HUESO, "mm", 240, track=1)
        if rotulo:
            r1, r2, t1, t2 = rotulo
            if dt >= t1:                                                 # bajo la ficha de la cara
                _txt(d, (pw - 250, ph - 128), r1[:int((dt - t1) * 50) + 1], fh, HUESO, "mm", 255, track=2)
            if dt >= t2:
                e = _reb((dt - t2) / .35)
                _txt(d, (pw - 250, ph - 70), r2, fuente("b", max(8, int(72 * min(1.2, e))), "Bold Condensed"), AMBAR, "mm", 255, track=3)
        # ---- filas de bitácora (con *resalte*)
        yf = 86 if rotulo else ph - 40
        for k, (txt_, t0) in enumerate(filas):
            if dt < t0:
                continue
            vis = int((dt - t0) * 50) + 1
            x = 34
            for q, pa in enumerate(txt_.split("*")):
                f_ = fp if q % 2 == 0 else fbt
                _txt(d, (x, yf + (k * 44 if rotulo else -k * 44)), pa[:max(0, vis)], f_, HUESO if q % 2 == 0 else AMBAR, "lm", 255, track=1)
                vis -= len(pa)
                x += _ancho(pa, f_) + len(pa) + 4
        # ---- compone el fósforo con brillo
        im.alpha_composite(_alfa(sen.filter(ImageFilter.GaussianBlur(5)), .6))
        im.alpha_composite(sen)
        # ---- encendido, sacudida, apagón CRT y velo
        cx0, cy0 = pos[0] * w, pos[1] * h
        sac = 3 * math.sin((dt - off_t) * 90) if (off_t is not None and 0 <= dt - off_t < .18) else 0
        if not apagado:
            if modo == "emergencia" and dt < .4:                         # se abre una línea en vertical
                hh = max(2, int(ph * _eo(dt / .4)))
                im = im.resize((pw, hh), Image.BICUBIC)
            elif dt < .3:                                                # entra abriéndose en horizontal
                im = im.resize((max(2, int(pw * (.05 + .95 * _eo(dt / .3)))), ph), Image.BICUBIC)
            out.alpha_composite(im, (int(cx0 - im.width / 2 + sac), int(cy0 - im.height / 2)))
        else:
            v = dt - off_t - apagon
            out.alpha_composite(Image.new("RGBA", (w, h), (0, 0, 0, int(255 * .65 * _eo(v / .3)))))
            if v < .24:                                                  # parpadeo
                out.alpha_composite(_alfa(im, [1, .35, .85, .2][int(v / .06)]), (int(cx0 - pw / 2), int(cy0 - ph / 2)))
            elif v < .44:                                                # se aplasta a una línea brillante
                q = _eo((v - .24) / .2)
                hh = max(4, int(ph * (1 - q)))
                im2 = im.resize((pw, hh), Image.BICUBIC)
                blanco = Image.new("RGBA", im2.size, (235, 255, 235, 0))
                blanco.putalpha(im2.getchannel("A").point(lambda a_: int(min(255, a_ * (.45 + .8 * q)))))
                im2.alpha_composite(blanco)
                out.alpha_composite(im2, (int(cx0 - pw / 2), int(cy0 - hh / 2)))
            elif v < .64:                                                # la línea se encoge a un punto
                ww = max(8, int(pw * (1 - _eo((v - .44) / .2))))
                ImageDraw.Draw(out).rectangle((cx0 - ww / 2, cy0 - 2, cx0 + ww / 2, cy0 + 2), fill=(235, 255, 235, 245))
            elif v < 1.0:                                                # punto residual
                r = 6
                ImageDraw.Draw(out).ellipse((cx0 - r, cy0 - r, cx0 + r, cy0 + r), fill=(235, 255, 235, int(245 * (1 - (v - .64) / .36))))
        return _bgra(out, min(_eo(dt / .15), (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ 9-dic-2026, cod_bo3_cortado (R48: cuatro MG nuevos)
_PAPEL, _TINTA, _MARCADOR = (234, 226, 204), (34, 32, 30), (255, 226, 64)


def nota_dev(titulo, lineas, cabecera="NOTA DE DESARROLLO", dlc="", resalta=(), sello="CORTADO", w=980, giro=-1.6):
    """DOCUMENTO INTERNO FILTRADO rehecho como MG propio (nunca la hoja ajena): hoja de papel que sube con sombra, cabecera
    mecanografiada (`cabecera` · `dlc`), `titulo` y una línea por marca en máquina de escribir; las líneas de `resalta`
    (índices) reciben una pasada de MARCADOR amarillo al aparecer; la marca n (tras la última línea) estampa `sello` rojo
    (CORTADO | CAMBIADO | NUNCA SALIÓ …). Pastilla ámbar «DOCUMENTO INTERNO FILTRADO» siempre visible."""
    fC = fuente("mb", 22)
    fT = ajustar(titulo.upper(), "b", 60, w - 120, peso="Bold Condensed")
    fL = fuente("mb", 36)
    fP = fuente("mb", 22)
    filas = []
    for i, s in enumerate(lineas):
        for j, p in enumerate(_parte(s, fL, w - 130, maxl=4)):
            filas.append((i, p, j == 0))
    h = 220 + 54 * len(filas) + 120
    M = 90

    def fn(dt, dur, marcas):
        mk = _llena(marcas, len(lineas) + 1, t0=.6, paso=1.0)
        W, H = w + 2 * M, h + 2 * M
        hoja = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sh = Image.new("L", (W, H), 0)
        ImageDraw.Draw(sh).rectangle((M + 14, M + 18, M + w + 14, M + h + 18), fill=120)
        hoja.putalpha(sh.filter(ImageFilter.GaussianBlur(14)))
        hoja = Image.composite(Image.new("RGBA", (W, H), (0, 0, 0, 255)), Image.new("RGBA", (W, H), (0, 0, 0, 0)), hoja.getchannel("A"))
        d = ImageDraw.Draw(hoja)
        d.rectangle((M, M, M + w, M + h), fill=_PAPEL + (250,))
        for k in range(M + 210, M + h - 40, 54):                       # renglones tenues
            d.line([(M + 50, k + 30), (M + w - 40, k + 30)], fill=(160, 170, 190, 70), width=1)
        d.line([(M + 40, M), (M + 40, M + h)], fill=(200, 90, 90, 90), width=2)   # margen rojo
        cab = (cabecera + (" · " + dlc if dlc else "")).upper()
        _txt(d, (M + 60, M + 48), cab[:int(max(0, (dt - .1) * 60))], fC, (90, 84, 76), "lm", 255, track=2)
        d.line([(M + 60, M + 74), (M + w - 50, M + 74)], fill=(60, 56, 50, 200), width=2)
        _txt(d, (M + 60, M + 136), titulo.upper()[:int(max(0, (dt - .25) * 40))], fT, _TINTA, "lm", 255)
        y = M + 210
        for i, p, primera in filas:
            v = dt - mk[i]
            if v >= 0:
                n = int(v * 55)
                if i in resalta and v > .1:
                    u = _eo((v - .1) / .45)
                    lx = _ancho(p, fL) * u
                    d.rectangle((M + 56, y + 4, M + 64 + lx, y + 48), fill=_MARCADOR + (150,))
                _txt(d, (M + 60, y + 26), p[:n], fL, _TINTA, "lm", 255)
            y += 54
        _pildora(d, M + w - 60, M + h - 44, "DOCUMENTO INTERNO FILTRADO", AMBAR, fP, 235, ancla="rm")
        u = _eo(dt / .45)
        out = hoja.rotate(giro * (1 + 1.5 * (1 - u)), center=(W / 2, H / 2), resample=Image.BICUBIC)
        if sello:
            _estampa(out, sello.upper(), W * .64, M + h * .52, dt - mk[len(lineas)], tam=96, giro=-12)
        if u < 1:
            capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            capa.alpha_composite(out, (0, int((1 - u) * 140)))
            out = capa
        return _bgra(out, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def calendario(total=108, cats=3, juego_final=0, titulo="TABLERO DE DESAFÍOS", sub="SHADOWS OF EVIL · DISEÑO ORIGINAL", lado=720):
    """CALENDARIO MAYA DE PIEDRA: disco tallado con `total` gemas en anillo repartidas en `cats` arcos; en la marca i se
    enciende la categoría i (barrido gema a gema, cada una con su color) y el contador central sube; la marca `cats` apaga
    todo a gris con grietas y el centro dice «EN EL JUEGO: `juego_final`» en rojo."""
    cols = [(64, 214, 190), (246, 190, 52), (196, 92, 230), (120, 200, 255)]
    fN = fuente("b", 120, "Bold Condensed")
    fS = fuente("mb", 22)
    fT = fuente("b", 40, "Bold Condensed")
    M = 50
    W, H = lado + 2 * M, lado + 2 * M + 110
    cx, cy, R = W / 2, M + 90 + lado / 2, lado / 2 - 30
    por = [total // cats + (1 if k < total % cats else 0) for k in range(cats)]
    ini = [sum(por[:k]) for k in range(cats)]

    def fn(dt, dur, marcas):
        mk = _llena(marcas, cats + 1, t0=.6, paso=1.1)
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        a = _eo(dt / .35)
        apag = dt >= mk[cats]
        d.ellipse((cx - R - 26, cy - R - 26, cx + R + 26, cy + R + 26), fill=(72, 70, 64, int(235 * a)), outline=(30, 28, 26, int(255 * a)), width=6)
        d.ellipse((cx - R + 40, cy - R + 40, cx + R - 40, cy + R - 40), fill=(58, 56, 52, int(235 * a)), outline=(30, 28, 26, int(255 * a)), width=4)
        for k in range(24):                                            # glifos tallados del anillo interior
            ang = k / 24 * 2 * math.pi
            r1, r2 = R - 70, R - 110
            d.line([(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)), (cx + r2 * math.cos(ang + .08), cy + r2 * math.sin(ang + .08))],
                   fill=(36, 34, 30, int(200 * a)), width=4)
        encendidas = 0
        for g in range(total):
            c = max(k for k in range(cats) if ini[k] <= g)
            ang = -math.pi / 2 + g / total * 2 * math.pi
            x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
            v = dt - mk[c] - (g - ini[c]) * (.7 / por[c])
            on = v >= 0 and not apag
            s = 9
            col = cols[c % len(cols)] if on else (110, 106, 98)
            if on:
                encendidas += 1
                gl = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse((8, 8, 32, 32), fill=col + (150,))
                im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(5)), (int(x - 20), int(y - 20)))
            d.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], fill=col + (int(255 * a),), outline=(20, 20, 18, int(255 * a)))
        if apag:                                                       # grietas al apagarse
            v = dt - mk[cats]
            rnd = np.random.default_rng(7)
            for k in range(7):
                ang = rnd.uniform(0, 2 * math.pi)
                pts = [(cx, cy)]
                r = 0
                while r < R - 50:
                    r += rnd.uniform(30, 70) * min(1, v / .5)
                    ang += rnd.uniform(-.35, .35)
                    pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
                d.line(pts, fill=(18, 16, 14, 230), width=3)
        _txt(d, (cx, M + 26), titulo, fT, BLANCO, "mm", 255 * a)
        _txt(d, (cx, M + 64), sub, fS, AMBAR, "mm", 235 * a, track=2)
        if apag:
            _txt(d, (cx, cy - 26), "0", fN, ROJO, "mm", 255)
            _txt(d, (cx, cy + 56), f"EN EL JUEGO: {juego_final}", fS, ROJO, "mm", 255, track=2)
        else:
            _txt(d, (cx, cy - 26), str(encendidas), fN, BLANCO, "mm", 255 * a)
            _txt(d, (cx, cy + 56), f"DE {total} GEMAS", fS, HUESO, "mm", 235 * a, track=2)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def ensamblaje(piezas, titulo="TRAJE DE PODER", sub="SEGÚN LOS DOCUMENTOS · NUNCA SALIÓ", combustible="DIÉSEL", w=900, h=820):
    """EL TRAJE SE ARMA SOBRE TI: silueta de soldado flotando sobre una estación con haz; en la marca i la pieza i
    (casco | peto | brazo | hombro, en ese orden) cae del cielo con estela y encaja con destello y su nombre en píldora;
    la marca n llena la barra de `combustible`. Pastilla «RECREACIÓN» siempre visible."""
    fP = fuente("mb", 22)
    fT = fuente("b", 46, "Bold Condensed")
    M = 40
    W, H = w + 2 * M, h + 2 * M
    cx, base = W / 2, M + h - 120
    METAL, FILO = (92, 104, 96), AMBAR
    # (forma, caja final relativa al centro del cuerpo, etiqueta en x)
    formas = [("casco", (-48, -330, 48, -238), 1), ("peto", (-92, -236, 92, -70), -1),
              ("brazo", (104, -190, 176, -50), 1), ("hombro", (-156, -296, -62, -222), -1)]

    def fn(dt, dur, marcas):
        n = len(piezas)
        mk = _llena(marcas, n + 1, t0=.6, paso=.9)
        im, _ = _cristal(w, h, M=M, alfa=.55)
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        flota = 8 * math.sin(dt * 2.4)
        by = base - 40 + flota
        hz = Image.new("RGBA", (W, H), (0, 0, 0, 0))                     # haz de la estación
        ImageDraw.Draw(hz).polygon([(cx - 140, base + 40), (cx + 140, base + 40), (cx + 60, M + 40), (cx - 60, M + 40)], fill=(120, 230, 255, 46))
        im.alpha_composite(hz.filter(ImageFilter.GaussianBlur(18)))
        d.ellipse((cx - 170, base + 20, cx + 170, base + 64), fill=(40, 60, 66, int(220 * a)), outline=(120, 230, 255, int(230 * a)), width=4)
        sil = (180, 190, 186, int(150 * a))                             # silueta del soldado
        d.ellipse((cx - 38, by - 320, cx + 38, by - 244), fill=sil)
        d.polygon([(cx - 80, by - 236), (cx + 80, by - 236), (cx + 64, by - 70), (cx - 64, by - 70)], fill=sil)
        d.line([(cx - 80, by - 226), (cx - 150, by - 90)], fill=sil, width=34)
        d.line([(cx + 80, by - 226), (cx + 150, by - 90)], fill=sil, width=34)
        d.line([(cx - 40, by - 72), (cx - 56, by + 30)], fill=sil, width=40)
        d.line([(cx + 40, by - 72), (cx + 56, by + 30)], fill=sil, width=40)
        for i, nombre in enumerate(piezas[:4]):
            v = dt - mk[i]
            if v < 0:
                continue
            forma, (x0, y0, x1, y1), lado = formas[i]
            u = _eo(min(1, v / .45))
            dy = (1 - u) * -(by + y0 + 200)
            caja = (cx + x0, by + y0 + dy, cx + x1, by + y1 + dy)
            if u < 1:                                                  # estela
                d.rectangle((caja[0] + 10, caja[1] - 160, caja[2] - 10, caja[1]), fill=(246, 190, 52, 60))
            if forma == "casco":
                d.rounded_rectangle(caja, radius=30, fill=METAL + (255,), outline=FILO + (255,), width=4)
                d.rectangle((caja[0] + 14, caja[1] + 36, caja[2] - 14, caja[1] + 52), fill=(120, 230, 255, 255))
            elif forma == "peto":
                d.polygon([(caja[0], caja[1]), (caja[2], caja[1]), (caja[2] - 18, caja[3]), (caja[0] + 18, caja[3])], fill=METAL + (255,), outline=FILO + (255,))
                d.ellipse(((caja[0] + caja[2]) / 2 - 22, caja[1] + 50, (caja[0] + caja[2]) / 2 + 22, caja[1] + 94), fill=(120, 230, 255, 255))
            elif forma == "brazo":
                d.rounded_rectangle(caja, radius=16, fill=METAL + (255,), outline=FILO + (255,), width=4)
                for k in range(3):
                    d.line([(caja[0] + 20 + k * 26, caja[3]), (caja[0] + 20 + k * 26, caja[3] + 30)], fill=(120, 230, 255, 255), width=6)
            else:
                d.rectangle(caja, fill=METAL + (255,), outline=FILO + (255,), width=4)
                for k in range(3):
                    for j in range(2):
                        d.ellipse((caja[0] + 12 + k * 28, caja[1] + 12 + j * 34, caja[0] + 34 + k * 28, caja[1] + 34 + j * 34), fill=(30, 30, 30, 255))
            if .45 <= v < .75:                                         # destello al encajar
                fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(fl).ellipse((caja[0] - 40, caja[1] - 40, caja[2] + 40, caja[3] + 40), fill=(255, 255, 230, int(200 * (1 - (v - .45) / .3))))
                im.alpha_composite(fl.filter(ImageFilter.GaussianBlur(16)))
            if v >= .45:
                px = caja[2] + 30 if lado > 0 else caja[0] - 30
                _pildora(d, px, (caja[1] + caja[3]) / 2, nombre.upper(), AMBAR, fP, 255 * _eo((v - .45) / .25), ancla="lm" if lado > 0 else "rm")
        _txt(d, (M + 40, M + 46), titulo, fT, BLANCO, "lm", 255 * a)
        _txt(d, (M + 40, M + 90), sub, fP, AMBAR, "lm", 235 * a, track=2)
        _pildora(d, W - M - 30, M + 46, "RECREACIÓN", ROJO, fP, 240 * a, ancla="rm")
        v = dt - mk[n]
        bx0, bx1, byy = M + 60, W - M - 60, H - M - 40
        d.rectangle((bx0, byy - 14, bx1, byy + 14), outline=HUESO + (int(200 * a),), width=2)
        if v >= 0:
            d.rectangle((bx0 + 4, byy - 10, bx0 + 4 + (bx1 - bx0 - 8) * _eo(v / 1.2), byy + 10), fill=AMBAR + (235,))
        _txt(d, (bx0, byy - 34), combustible, fP, HUESO, "lm", 230 * a, track=2)
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


def afinidad(foto, nombres=("PORTADOR 1", "PORTADOR 2"), arma="SIERVO APOTICÓN", w=1400, h=560):
    """DOS ARMAS VIVAS QUE SE BUSCAN: dos tarjetas (la misma `foto` del arma, una a cada lado, con su portador); marca 0 =
    CANTO DE APAREAMIENTO (ondas que viajan de una a otra), marca 1 = ATAQUE COMBINADO (dos haces que se juntan en un
    estallido violeta), marca 2 = el portador derecho cae (tarjeta a B/N con X) y el arma izquierda GUARDA LUTO (corazón gris
    que late lento + sello). Pastilla «SEGÚN LOS DOCUMENTOS» siempre visible."""
    VIO = (178, 96, 255)
    lado = 300
    img, img_bn = _retrato(foto, lado), _retrato(foto, lado, bn=True)
    fP = fuente("mb", 30)   # 9-dic: 22 no se leía en el celular
    fN = fuente("b", 40, "Bold Condensed")
    M = 40
    W, H = w + 2 * M, h + 2 * M
    xs = (M + 60, W - M - 60 - lado)
    y0 = M + 120

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 3, t0=.8, paso=1.4)
        im, _ = _cristal(w, h, M=M, alfa=.6)
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        muerto = dt >= mk[2]
        for k, x in enumerate(xs):
            b = img_bn if (k == 1 and muerto) else img
            c = b.copy()
            c.putalpha(c.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(c, (int(x), int(y0)))
            d.rectangle((x - 2, y0 - 2, x + lado + 1, y0 + lado + 1), outline=(VIO if not (k == 1 and muerto) else GRIS) + (int(220 * a),), width=3)
            _txt(d, (x + lado / 2, y0 + lado + 34), nombres[k], fP, HUESO, "mm", 235 * a, track=2)
        cx0, cx1, cy = xs[0] + lado + 20, xs[1] - 20, y0 + lado / 2
        v0 = dt - mk[0]
        if 0 <= v0 and dt < mk[2]:                                     # canto: ondas que viajan
            for k in range(5):
                u = ((v0 * .6 + k / 5) % 1)
                x = cx0 + (cx1 - cx0) * u
                pts = [(x + j * 5, cy + 44 * math.sin((x + j * 5) / 18 + dt * 6) * math.sin(u * math.pi)) for j in range(-12, 13)]
                d.line(pts, fill=VIO + (int(240 * math.sin(u * math.pi)),), width=6)
            _txt(d, ((cx0 + cx1) / 2, y0 - 34), "CANTO DE APAREAMIENTO", fN, VIO, "mm", 255 * _eo(v0 / .3))
        v1 = dt - mk[1]
        if 0 <= v1 < 1.4:                                              # ataque combinado
            u = _eo(min(1, v1 / .4))
            mx = (cx0 + cx1) / 2
            d.line([(cx0, cy + 60), (cx0 + (mx - cx0) * u, cy + 120)], fill=(240, 220, 255, 255), width=8)
            d.line([(cx1, cy + 60), (cx1 - (cx1 - mx) * u, cy + 120)], fill=(240, 220, 255, 255), width=8)
            if u >= 1:
                r = 40 + 120 * _eo((v1 - .4) / .5)
                fl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(fl).ellipse((mx - r, cy + 120 - r, mx + r, cy + 120 + r), fill=VIO + (int(220 * max(0, 1 - (v1 - .4) / 1.0)),))
                im.alpha_composite(fl.filter(ImageFilter.GaussianBlur(14)))
                _txt(d, (mx, cy + 220), "ATAQUE COMBINADO", fP, BLANCO, "mm", 255 * max(0, 1 - (v1 - .9) / .5), track=2)
        if muerto:
            v2 = dt - mk[2]
            x1 = xs[1]
            u = _eo(min(1, v2 / .25))
            d.line([(x1 + 20, y0 + 20), (x1 + 20 + (lado - 40) * u, y0 + 20 + (lado - 40) * u)], fill=ROJO + (255,), width=10)
            d.line([(x1 + lado - 20, y0 + 20), (x1 + lado - 20 - (lado - 40) * u, y0 + 20 + (lado - 40) * u)], fill=ROJO + (255,), width=10)
            lat = 1 + .08 * math.sin(v2 * 2.6)
            hx, hy, s = xs[0] + lado / 2, y0 - 40, 34 * lat
            d.polygon([(hx, hy + s), (hx - s * 1.1, hy - s * .1), (hx - s * .55, hy - s * .75), (hx, hy - s * .35),
                       (hx + s * .55, hy - s * .75), (hx + s * 1.1, hy - s * .1)], fill=(150, 150, 156, 245))
            _estampa(im, "LUTO", (cx0 + cx1) / 2, cy, v2 - .5, col=HUESO, tam=110, giro=-8)
        _txt(d, (M + 40, M + 40), arma, fP, AMBAR, "lm", 235 * a, track=2)
        _pildora(d, W - M - 30, M + 40, "SEGÚN LOS DOCUMENTOS", AMBAR, fP, 235 * a, ancla="rm")
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .35))
    return fn


# ------------------------------------------------------------------ 12-dic-2026, cod_mitos_zombies (R48)
def poligrafo(afirmacion, veredicto="FALSO", titulo="PRUEBA DEL POLÍGRAFO", sub="EXPEDIENTE 141 · MITO A PRUEBA", w=1240, h=560):
    """POLÍGRAFO DEL MITO: arriba la `afirmacion` (el mito, entre comillas) se escribe en monoespaciada; abajo una tira de papel
    milimetrado corre de derecha a izquierda con tres plumillas (pulso, respiración, sudor). Marca 0 = plumillas tranquilas;
    marca 1 = PICO: las trazas se disparan y se vuelven rojas con sacudida del panel; marca 2 = sello del `veredicto`
    (FALSO rojo | CIERTO verde | A MEDIAS ámbar) sobre la tira."""
    fC = fuente("mb", 22)
    fT = fuente("b", 40, "Bold Condensed")
    fA, lsA, lhA = caja("«" + afirmacion + "»", "mb", 34, w - 120, max_lineas=3, minimo=20)
    fE = fuente("mb", 18)
    base, M = _cristal(w, h)
    col_v = {"FALSO": ROJO, "CIERTO": VERDE, "VERDAD": VERDE}.get(veredicto.upper(), AMBAR)
    ty0, ty1 = M + 120 + lhA * len(lsA) + 20, M + h - 40       # tira de papel
    canales = [("PULSO", (60, 200, 120)), ("RESPIRACIÓN", (70, 150, 230)), ("SUDOR", (200, 120, 60))]
    rng = np.random.default_rng(141)
    ruido = rng.normal(0, 1, (3, 4000))

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 3, t0=.6, paso=1.2)
        sac = 6 * math.sin(dt * 60) * max(0.0, 1 - (dt - mk[1]) / .5) if mk[1] <= dt < mk[1] + .5 else 0
        im = base.copy()
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 36), sub, fC, AMBAR, "lm", 255 * a, track=2)
        _txt(d, (M + w - 44, M + 36), titulo, fT, BLANCO, "rm", 255 * a)
        n = max(0.0, (dt - .3) * 45)
        y = M + 96
        for ln in lsA:
            _txt(d, (M + 60, y + lhA / 2), ln[:int(n)], fA, BLANCO, "lm", 255)
            n -= len(ln)
            y += lhA
        d.rectangle((M + 40, ty0, M + w - 40, ty1), fill=(236, 232, 218, int(235 * a)))
        for gx in range(int(M + 40 - (dt * 160) % 40), int(M + w - 40), 40):       # cuadrícula que corre
            if gx > M + 40:
                d.line([(gx, ty0), (gx, ty1)], fill=(200, 150, 150, int(110 * a)), width=1)
        for gy in range(int(ty0), int(ty1), 28):
            d.line([(M + 40, gy), (M + w - 40, gy)], fill=(200, 150, 150, int(90 * a)), width=1)
        xp = M + w * .78                                           # plumillas fijas; el papel corre a la izquierda
        alto = (ty1 - ty0) / 3
        pico = _eo((dt - mk[1]) / .35) if dt >= mk[1] else 0.0
        for c, (nom, col) in enumerate(canales):
            yc = ty0 + alto * (c + .5)
            pts = []
            for px in range(int(M + 44), int(xp), 3):
                tpx = dt - (xp - px) / 160                       # instante en que esa x pasó por la plumilla
                if tpx < .3:
                    continue
                amp = 6 + 3 * c
                k = int((tpx * 60 + c * 777) % 3999)
                v = math.sin(tpx * (6 + 2.5 * c)) * amp + ruido[c, k] * 2.5
                if tpx >= mk[1]:
                    u = min(1.0, (tpx - mk[1]) / .25)
                    v += u * (alto * .42) * math.sin(tpx * (31 + 7 * c)) + ruido[c, (k * 7) % 3999] * 10 * u
                pts.append((px, yc + max(-alto * .48, min(alto * .48, v))))
            colc = tuple(int(col[j] + (ROJO[j] - col[j]) * pico) for j in range(3))
            if len(pts) > 1:
                d.line(pts, fill=colc + (int(255 * a),), width=3)
                d.line([(xp, pts[-1][1]), (xp + 46, yc - alto * .3)], fill=(40, 40, 40, int(255 * a)), width=3)
            _txt(d, (M + w - 50, yc), nom, fE, (40, 38, 34), "rm", 230 * a, track=1)
        if dt >= mk[1]:
            _pildora(d, M + 60, ty0 + 26, "PICO DETECTADO", ROJO, fuente("mb", 24), 255 * _eo((dt - mk[1]) / .2))
        out = im
        if sac:
            out = Image.new("RGBA", im.size, (0, 0, 0, 0))
            out.alpha_composite(im, (int(sac), 0))
        _estampa(out, veredicto.upper(), M + w * .45, (ty0 + ty1) / 2, dt - mk[2], col=col_v, tam=110, giro=-9)
        return _salida(out, dt, dur)
    return fn


def rumor(versiones, titulo="ASÍ CRECIÓ EL RUMOR", remate="MITO", w=1640, h=640, veces=None):
    """EL RUMOR DE BOCA EN BOCA: `versiones` = [(emisor, texto)] (p. ej. («FORO · 2009», «…»)); cada versión entra como
    globo de diálogo en zigzag (una por marca), unido al anterior por una línea discontinua que se dibuja, y cada globo es
    más grande y más torcido que el anterior (el rumor engorda). `veces` = cifra REAL con fuente (sin ella no hay contador). La marca n estampa
    `remate` rojo sobre el último globo."""
    n = len(versiones)
    fE = fuente("mb", 20)
    fT = fuente("b", 42, "Bold Condensed")
    fN = fuente("b", 60, "Bold Condensed")
    base, M = _cristal(w, h)
    pos = []
    for i in range(n):
        x = M + 60 + (w - 520) * (i / max(1, n - 1))
        y = M + 150 + (h - 330) * (0 if i % 2 == 0 else 1)
        pos.append((x, y))

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n + 1, t0=.5, paso=.9)
        im = base.copy()
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 44), titulo, fT, BLANCO, "lm", 255 * a)
        vistos = sum(1 for i in range(n) if dt >= mk[i])
        if veces:                                            # 21-dic: solo con un dato real; antes salía de una fórmula
            cont = int(veces * vistos / max(1, n))
            _txt(d, (M + w - 44, M + 34), "VECES CONTADO", fE, AMBAR, "rm", 255 * a, track=2)
            _txt(d, (M + w - 44, M + 80), f"{cont:,}".replace(",", " "), fN, AMBAR, "rm", 255 * a)
        for i, (emisor, texto) in enumerate(versiones):
            v = dt - mk[i]
            if v < 0:
                continue
            x, y = pos[i]
            esc = 1 + .16 * i
            fG, ls, lh = caja(texto, "b", int(28 * esc), int(340 * esc), max_lineas=4, minimo=16, peso="SemiBold Condensed")
            bw = max(_ancho(l, fG) for l in ls) + 44
            bh = lh * len(ls) + 40
            u = _reb(v / .35)
            x = min(x, M + w - bw - 90)
            if i > 0:                                              # línea discontinua desde el anterior
                px, py = pos[i - 1]
                k = min(1.0, v / .4)
                px = min(px, M + w - 500)
                x0, y0 = px + 150, py + 60
                x1, y1 = x0 + (x + 40 - x0) * k, y0 + (y + 20 - y0) * k
                seg = 14
                L = math.hypot(x1 - x0, y1 - y0)
                for s in range(0, int(L), seg * 2):
                    t0, t1 = s / max(1, L), min(1, (s + seg) / max(1, L))
                    d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)],
                           fill=AMBAR + (200,), width=3)
            g = Image.new("RGBA", (int(bw + 40), int(bh + 60)), (0, 0, 0, 0))
            dg = ImageDraw.Draw(g)
            ultimo = i == n - 1
            borde = ROJO if (ultimo and dt >= mk[n]) else BLANCO
            dg.rounded_rectangle((10, 10, 10 + bw, 10 + bh), radius=22, fill=(16, 18, 20, 225), outline=borde + (255,), width=3)
            dg.polygon([(40, 8 + bh), (70, 8 + bh), (30, 10 + bh + 34)], fill=(16, 18, 20, 225))
            dg.line([(40, 10 + bh), (30, 10 + bh + 34), (70, 10 + bh)], fill=borde + (255,), width=3)
            yy = 30 + lh / 2
            for l in ls:
                _txt(dg, (32, yy), l, fG, HUESO, "lm", 255)
                yy += lh
            g = g.rotate((-1) ** i * (1.5 + 1.2 * i), expand=True, resample=Image.BICUBIC)
            if u < 1:
                g = g.resize((max(2, int(g.width * u)), max(2, int(g.height * u))), Image.BICUBIC)
            im.alpha_composite(g, (int(x), int(y)))
            _txt(d, (x + 14, y - 14), emisor, fE, AMBAR, "lm", 255 * min(1, v / .3), track=2)
        if n:
            x, y = pos[-1]
            _estampa(im, remate, min(x + 210, M + w - 260), y + 150, dt - mk[n], tam=96, giro=-10)
        return _salida(im, dt, dur)
    return fn


def pruebas(titulo, intentos=100, exitos=0, prueba="", nota=None, w=1100, cols=20):
    """BANCO DE PRUEBAS: rejilla de `intentos` casillas que se llenan a toda prisa (✗ roja = falló, ✓ verde = funcionó,
    las `exitos` primeras al azar); contadores INTENTOS y ÉXITOS a la derecha; marca 0 = arranca la tanda; marca 1 = cierre
    «RESULTADO: exitos DE intentos» (rojo si 0) y `nota`. `prueba` = qué se probó (línea ámbar bajo el título)."""
    filas = math.ceil(intentos / cols)
    lado = int((w - 420) / cols)
    gh = filas * lado
    h = 150 + gh + 110
    fT = ajustar(titulo.upper(), "b", 46, w - 100, peso="Bold Condensed")
    fP = fuente("mb", 22)
    fN = fuente("b", 64, "Bold Condensed")
    fE = fuente("mb", 20)
    base, M = _cristal(w, h)
    rng = np.random.default_rng(7)
    buenos = set(rng.choice(intentos, size=min(exitos, intentos), replace=False).tolist()) if exitos else set()

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.5, paso=2.2)
        im = base.copy()
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 50), titulo.upper(), fT, BLANCO, "lm", 255 * a)
        if prueba:
            _txt(d, (M + 44, M + 100), prueba.upper()[:int(max(0, (dt - .2) * 60))], fP, AMBAR, "lm", 255, track=1)
        gx0, gy0 = M + 44, M + 140
        dur_t = max(.6, (mk[1] - mk[0]) * .9)
        hechos = int(intentos * min(1.0, max(0.0, (dt - mk[0]) / dur_t))) if dt >= mk[0] else 0
        ok = 0
        for k in range(intentos):
            r, c = divmod(k, cols)
            x, y = gx0 + c * lado, gy0 + r * lado
            d.rectangle((x + 2, y + 2, x + lado - 3, y + lado - 3), outline=(120, 126, 130, int(160 * a)), width=1)
            if k < hechos:
                s = lado * .26
                cx, cy = x + lado / 2, y + lado / 2
                if k in buenos:
                    ok += 1
                    d.line([(cx - s, cy), (cx - s * .2, cy + s * .8), (cx + s, cy - s * .8)], fill=VERDE + (255,), width=3)
                else:
                    d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=ROJO + (255,), width=3)
                    d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=ROJO + (255,), width=3)
        xr = M + w - 44
        _txt(d, (xr, gy0 + 10), "INTENTOS", fE, HUESO, "rm", 255 * a, track=2)
        _txt(d, (xr, gy0 + 62), str(hechos), fN, BLANCO, "rm", 255 * a)
        _txt(d, (xr, gy0 + 130), "ÉXITOS", fE, HUESO, "rm", 255 * a, track=2)
        _txt(d, (xr, gy0 + 182), str(ok), fN, VERDE if ok else ROJO, "rm", 255 * a)
        v = dt - mk[1]
        if v >= 0:
            col = ROJO if exitos == 0 else (AMBAR if exitos < intentos / 2 else VERDE)
            _pildora(d, M + 44, M + h - 50, f"RESULTADO: {exitos} DE {intentos}", col, fuente("mb", 26), 255 * _eo(v / .25))
            if nota:
                _txt(d, (M + w - 44, M + h - 50), nota.upper(), fE, HUESO, "rm", 255 * _eo((v - .2) / .3), track=1)
        return _salida(im, dt, dur)
    return fn


def meta_subs(actual, meta=1000, titulo="OBJETIVO DEL EXPEDIENTE", sub="SUSCRIPTORES PARA MONETIZAR", boton=True, w=1300, h=380):
    """META DE SUSCRIPTORES (barra táctica): la barra se llena de 0 a `actual` con contador; el tramo que falta hasta `meta`
    late en ámbar con «FALTAN N»; marcas de 250 en 250. Si `boton`, en la marca 1 un botón SUSCRIBIRSE se pulsa (destello,
    cambia a SUSCRITO gris) y el contador sube +1. Marca 0 = empieza a llenarse."""
    fT = fuente("b", 44, "Bold Condensed")
    fS = fuente("mb", 22)
    fN = fuente("b", 72, "Bold Condensed")
    fE = fuente("mb", 18)
    fB = fuente("b", 30, "Bold Condensed")
    base, M = _cristal(w, h)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.4, paso=1.6)
        im = base.copy()
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 44), titulo, fT, BLANCO, "lm", 255 * a)
        _txt(d, (M + 44, M + 88), sub, fS, AMBAR, "lm", 255 * a, track=2)
        pulsado = boton and dt >= mk[1]
        val = int(actual * _eo(min(1.0, max(0.0, (dt - mk[0]) / 1.1)))) + (1 if pulsado else 0)
        _txt(d, (M + w - 44, M + 66), f"{val} / {meta:,}".replace(",", " "), fN, BLANCO, "rm", 255 * a)
        bx0, bx1, by0, by1 = M + 44, M + w - 44, M + 150, M + 200
        d.rectangle((bx0, by0, bx1, by1), outline=(200, 204, 206, int(200 * a)), width=2, fill=(0, 0, 0, int(90 * a)))
        xa = bx0 + (bx1 - bx0) * val / meta
        if dt > mk[0] + 1.1:                                       # lo que falta, latiendo
            lat = .35 + .35 * (1 + math.sin(dt * 6)) / 2
            d.rectangle((xa, by0 + 3, bx1 - 3, by1 - 3), fill=AMBAR + (int(110 * lat),))
            _txt(d, ((xa + bx1) / 2, (by0 + by1) / 2), f"FALTAN {meta - val}", fB, BLANCO, "mm", 255)
        d.rectangle((bx0 + 3, by0 + 3, max(bx0 + 3, xa), by1 - 3), fill=VERDE + (int(220 * a),))
        for k in range(0, meta + 1, meta // 4):
            x = bx0 + (bx1 - bx0) * k / meta
            d.line([(x, by1 + 4), (x, by1 + 16)], fill=HUESO + (int(220 * a),), width=2)
            _txt(d, (x, by1 + 32), f"{k:,}".replace(",", " "), fE, HUESO, "mm", 220 * a)
        if boton:
            cx, cy = M + w - 170, M + h - 44
            v = dt - mk[1]
            if v >= 0:
                fl = max(0.0, 1 - v / .4)
                col, txt = (GRIS, "SUSCRITO") if v > .15 else (ROJO, "SUSCRIBIRSE")
                s = 1 - .12 * math.sin(min(1.0, v / .15) * math.pi)
            else:
                fl, col, txt, s = 0.0, ROJO, "SUSCRIBIRSE", 1.0
            bw2, bh2 = 240 * s, 52 * s
            d.rounded_rectangle((cx - bw2 / 2, cy - bh2 / 2, cx + bw2 / 2, cy + bh2 / 2), radius=10, fill=col + (int(240 * a),))
            _txt(d, (cx, cy), txt, fB, BLANCO, "mm", 255 * a)
            if fl:
                d.ellipse((cx - 150 * (1 - fl) - 30, cy - 150 * (1 - fl) - 30, cx + 150 * (1 - fl) + 30, cy + 150 * (1 - fl) + 30),
                          outline=BLANCO + (int(200 * fl),), width=4)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 17-dic-2026 (cod_sin_resolver, §R48): misterios abiertos
def abierto(titulo, desde, hasta=2026, sub="EXPEDIENTE ABIERTO", datos=(), sello="SIN RESOLVER", w=1240, h=None):
    """EXPEDIENTE ABIERTO: carpeta con pestaña y `titulo`; una línea de tiempo de `desde` a `hasta` se llena año a año con
    un contador grande «AÑOS SIN RESOLVER» que rueda de 0 a hasta-desde; `datos` = hasta 3 líneas cortas («PISTAS: 4»,
    «RESPUESTAS: 0») que se escriben bajo la línea. Marca 0 = arranca la cuenta; marca 1 = cae el `sello` (rojo) y el
    contador se queda latiendo."""
    fT = ajustar(titulo.upper(), "b", 48, w - 420, peso="Bold Condensed")
    fS = fuente("mb", 22)
    fN = fuente("b", 120, "Bold Condensed")
    fE = fuente("mb", 20)
    fD = fuente("mb", 26)
    h = h or (290 + 44 * max(1, len(datos[:3])))
    base, M = _cristal(w, h, alfa=.86)   # §R72: casi opaco, se lee sobre nieve y fuego
    dpes = ImageDraw.Draw(base)                                          # pestaña de carpeta
    dpes.polygon([(M + 30, M + 4), (M + 300, M + 4), (M + 330, M + 34), (M + 30, M + 34)], fill=(120, 92, 44, 200))
    n_anos = max(1, hasta - desde)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.5, paso=2.0)
        im = base.copy()
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 19), sub, fuente("mb", 18), BLANCO, "lm", 255 * a, track=2)
        _txt(d, (M + 44, M + 80), titulo.upper(), fT, BLANCO, "lm", 255 * a)
        u = _eo(min(1.0, max(0.0, (dt - mk[0]) / max(.8, (mk[1] - mk[0]) * .85))))
        n = int(round(n_anos * u))
        x0, x1, yl = M + 60, M + w - 60, M + 210
        d.line([(x0, yl), (x1, yl)], fill=GRIS + (int(200 * a),), width=3)
        xa = x0 + (x1 - x0) * u
        d.line([(x0, yl), (xa, yl)], fill=AMBAR + (255,), width=7)
        paso = max(1, n_anos // 12)
        for k in range(0, n_anos + 1, paso):
            x = x0 + (x1 - x0) * k / n_anos
            on = k <= n
            d.line([(x, yl - 12), (x, yl + 12)], fill=(AMBAR if on else GRIS) + (int(255 * a),), width=2)
            if k in (0, n_anos) or (k // paso) % 2 == 0:
                _txt(d, (x, yl + 34), str(desde + k), fE, HUESO if on else GRIS, "mm", 230 * a)
        if n_anos % paso:
            _txt(d, (x1, yl + 34), str(hasta), fE, HUESO if n >= n_anos else GRIS, "mm", 230 * a)
        d.ellipse((xa - 10, yl - 10, xa + 10, yl + 10), fill=BLANCO + (255,))
        lat = 1.0 if dt < mk[1] else .75 + .25 * (1 + math.sin(dt * 5)) / 2
        _txt(d, (M + w - 60, M + 80), str(n), fN, ROJO if dt >= mk[1] else BLANCO, "rm", 255 * a * lat)
        _txt(d, (M + w - 60, M + 150), "AÑOS SIN RESOLVER", fE, AMBAR, "rm", 255 * a, track=2)
        y = yl + 90
        for k, ln in enumerate(list(datos)[:3]):
            vis = int(max(0, (dt - mk[0] - .4 - k * .5) * 40))
            _txt(d, (M + 60, y), ln.upper()[:vis], fD, BLANCO, "lm", 255)
            y += 44
        _estampa(im, sello, M + w - 250, M + h - 70, dt - mk[1], ROJO, 58, giro=-7)
        return _salida(im, dt, dur)
    return fn


def corcho(pistas, centro="?", titulo="TABLERO DE PISTAS", sub="NADIE HA UNIDO LAS PIEZAS", w=1500, h=760):
    """TABLERO DE CORCHO: corcho procedural; cada pista (texto corto) es una nota de papel clavada que entra en su marca
    (marca k = pista k) alrededor de una tarjeta central con `centro` (un «?» por defecto); al clavarse, un hilo rojo se
    tiende de la nota a la tarjeta central con una curva que se tensa. Tras la última marca, la tarjeta central late y
    aparece el `sub` en ámbar. Las notas giran un poco cada una (determinista)."""
    fT = fuente("b", 46, "Bold Condensed")
    fS = fuente("mb", 22)
    fC = fuente("b", 150, "Bold Condensed")
    base, M = _cristal(w, h, alfa=.0)
    rng = np.random.default_rng(115)
    ruido = (rng.random((h // 4 + 1, w // 4 + 1)) * 60).astype(np.uint8)
    cor = np.zeros((h, w, 4), np.uint8)
    r = np.kron(ruido, np.ones((4, 4), np.uint8))[:h, :w]
    cor[..., 0], cor[..., 1], cor[..., 2], cor[..., 3] = 130 + r // 2, 92 + r // 3, 52 + r // 4, 240
    tabla = Image.fromarray(cor, "RGBA")
    dm = ImageDraw.Draw(tabla)
    dm.rectangle((0, 0, w - 1, h - 1), outline=(70, 46, 22, 255), width=14)
    base.alpha_composite(tabla, (M, M))
    cx, cy = M + w / 2, M + h / 2 + 30
    n = len(pistas)
    pos = []
    for k in range(n):
        ang = -math.pi / 2 + 2 * math.pi * (k + .5) / max(1, n)
        pos.append((cx + math.cos(ang) * w * .36, cy + math.sin(ang) * h * .32, float(rng.uniform(-6, 6))))
    fN = fuente("b", 30, "Bold Condensed")

    def nota(txt, giro):
        f, ls, lh = caja(txt.upper(), "b", 30, 270, max_lineas=3, minimo=18, peso="Bold Condensed")
        nw, nh = 310, int(40 + lh * len(ls))
        p = Image.new("RGBA", (nw + 20, nh + 20), (0, 0, 0, 0))
        dp = ImageDraw.Draw(p)
        dp.rectangle((14, 14, nw + 14, nh + 14), fill=(0, 0, 0, 90))
        dp.rectangle((6, 6, nw + 6, nh + 6), fill=(242, 236, 214, 255))
        yy = 26
        for ln in ls:
            _txt(dp, (nw / 2 + 6, yy + lh / 2), ln, f, (30, 30, 30), "mm", 255)
            yy += lh
        return p.rotate(giro, expand=True, resample=Image.BICUBIC)
    notas = [nota(t, g) for t, (_, _, g) in zip(pistas, pos)]

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n, t0=.6, paso=.9)
        im = base.copy()
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        _txt(d, (M + 40, M + 44), titulo, fT, BLANCO, "lm", 255 * a)
        for k in range(n):                                               # hilos primero (debajo de las notas)
            v = dt - mk[k]
            if v < 0:
                continue
            x, y, _ = pos[k]
            u = _eo(min(1.0, v / .45))
            flo = 40 * (1 - u)                                           # el hilo cuelga y se tensa
            pts = _bezier((x, y - 20), (x + (cx - x) * .3, y + flo + 30), (cx - (cx - x) * .3, cy + flo + 30), (cx, cy - 90))
            pts = pts[:max(2, int(len(pts) * min(1.0, v / .3)))]
            d.line(pts, fill=(200, 30, 30, 255), width=4)
        lat = .5 + .5 * (1 + math.sin(dt * 5)) / 2 if dt > mk[-1] + .4 else 1.0
        tw, th = 260, 300                                                # tarjeta central
        d.rectangle((cx - tw / 2 + 8, cy - th / 2 + 8, cx + tw / 2 + 8, cy + th / 2 + 8), fill=(0, 0, 0, 110))
        d.rectangle((cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2), fill=(250, 246, 230, int(255 * a)))
        _txt(d, (cx, cy + 6), centro, fC, ROJO, "mm", 255 * a * lat)
        d.ellipse((cx - 11, cy - th / 2 - 4, cx + 11, cy - th / 2 + 18), fill=(200, 30, 30, int(255 * a)))
        for k in range(n):
            v = dt - mk[k]
            if v < 0:
                continue
            x, y, _ = pos[k]
            s = 1.25 - .25 * _eo(v / .2)
            p = notas[k]
            if s != 1:
                p = p.resize((int(p.width * s), int(p.height * s)), Image.BICUBIC)
            im.alpha_composite(p, (int(x - p.width / 2), int(y - p.height / 2)))
            d.ellipse((x - 10, y - p.height / 2 + 4, x + 10, y - p.height / 2 + 24), fill=(200, 30, 30, 255))
        if dt > mk[-1] + .4 and sub:
            _txt(d, (M + w - 40, M + h - 40), sub.upper(), fS, AMBAR, "rm", 255 * _eo((dt - mk[-1] - .4) / .3), track=2)
        return _salida(im, dt, dur)
    return fn


def cifrado_roto(cifrado, metodos=("CÉSAR", "VIGENÈRE", "ATBASH", "SUSTITUCIÓN"), titulo="CIFRADO SIN ROMPER",
                 sub=None, w=1300, h=None):
    """CIFRADO SIN ROMPER: el texto `cifrado` (tal cual sale en el juego) llena una rejilla monoespaciada en verde fósforo;
    una banda de escaneo baja por la rejilla; en cada marca k se prueba `metodos[k]`: abajo sale una fila «PROBANDO …»
    con una salida de letras basura que se baraja y termina en ✗ roja (contador INTENTOS sube). Tras la última, píldora
    roja «0 % DESCIFRADO» y el texto cifrado parpadea. `sub` = juego/mapa en ámbar."""
    fT = fuente("b", 46, "Bold Condensed")
    fS = fuente("mb", 22)
    fG = fuente("mb", 34)
    fE = fuente("mb", 24)
    cols = 26
    txt = "".join(ch for ch in cifrado.upper() if not ch.isspace())
    filas = [txt[i:i + cols] for i in range(0, len(txt), cols)][:6]
    h = h or (120 + len(filas) * 46 + 190)
    base, M = _cristal(w, h, alfa=.86)   # §R72: casi opaco, se lee sobre nieve y fuego
    gy0 = M + 120
    lh = 46
    gx0 = M + (w - cols * 34) / 2
    rng = np.random.default_rng(9)
    alfab = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    n = len(metodos)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n, t0=.8, paso=1.0)
        im = base.copy()
        d = ImageDraw.Draw(im)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 50), titulo, fT, BLANCO, "lm", 255 * a)
        if sub:
            _txt(d, (M + w - 44, M + 50), sub.upper(), fS, AMBAR, "rm", 255 * a, track=2)
        fin = dt > mk[-1] + .7
        par = .45 + .55 * (1 + math.sin(dt * 9)) / 2 if fin else 1.0
        vis = int(max(0, (dt - .2) * 90))
        for r, fila in enumerate(filas):
            for c, ch in enumerate(fila):
                k = r * cols + c
                if k >= vis:
                    break
                _txt(d, (gx0 + c * 34 + 17, gy0 + r * lh), ch, fG, VERDE, "mm", 255 * par)
        yb = gy0 - 20 + ((dt * 140) % max(1, len(filas) * lh + 20))
        d.rectangle((M + 30, yb, M + w - 30, yb + 6), fill=VERDE + (60,))
        yp = gy0 + len(filas) * lh + 24
        hechos = 0
        for k, met in enumerate(metodos):
            v = dt - mk[k]
            if v < 0:
                break
            hechos += 1
            if k < n - 1 and dt >= mk[k + 1]:
                continue                                                 # solo se ve el intento en curso
            basura = "".join(alfab[int(x)] for x in rng.integers(0, 36, 16)) if v < .6 else \
                "".join(alfab[(ord(ch) * 7 + k * 5) % 36] for ch in (txt + "X" * 16)[:16])
            _txt(d, (M + 60, yp), f"PROBANDO {met}:", fE, HUESO, "lm", 255)
            _txt(d, (M + 60 + _ancho(f"PROBANDO {met}:  ", fE), yp), basura, fE, BLANCO, "lm", 255)
            if v >= .6:
                xx, s = M + w - 200, 14
                d.line([(xx - s, yp - s), (xx + s, yp + s)], fill=ROJO + (255,), width=5)
                d.line([(xx - s, yp + s), (xx + s, yp - s)], fill=ROJO + (255,), width=5)
        _txt(d, (M + w - 44, yp + 60), f"INTENTOS: {hechos}", fE, HUESO, "rm", 255 * a, track=2)
        if fin:
            _estampa(im, "0 % DESCIFRADO", M + 400, yp + 80, dt - mk[-1] - .7, ROJO, 40, giro=-4)
        return _salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 18-dic-2026 (cod_cambios_zombies, §R48): lo que CAMBIÓ entre versiones
def _cubre(ruta, w, h, foco=(.5, .5)):
    """Imagen recortada para CUBRIR w×h (sin franjas), centrada en `foco` (fracciones)."""
    im = Image.open(ruta).convert("RGBA")
    iw, ih = im.size
    k = max(w / iw, h / ih)
    im = im.resize((max(w, int(iw * k + .5)), max(h, int(ih * k + .5))), Image.LANCZOS)
    x0 = int(min(max(0, im.width * foco[0] - w / 2), im.width - w))
    y0 = int(min(max(0, im.height * foco[1] - h / 2), im.height - h))
    return im.crop((x0, y0, x0 + w, y0 + h))


def comparador(antes, despues, etq_antes, etq_despues, titulo="ANTES · DESPUÉS", circulos=(), cambio="CAMBIÓ",
               foco_a=(.5, .5), foco_d=(.5, .5), w=1240, barrido=3.4):
    """COMPARADOR CON CORTINILLA (dos versiones del MISMO sitio): cuadro real de la versión `antes` a la izquierda y de la
    `despues` a la derecha, separados por una cortinilla blanca con asa ◄ ►. Marca 0 = la cortinilla barre de lado a lado
    (va y viene, periodo `barrido` s) para enseñar las dos versiones enteras; marca 1 = se para al centro y se dibujan a mano
    los `circulos` rojos [(x, y, r) en fracciones del cuadro] sobre lo que cambió + píldora `cambio`. Etiquetas de versión
    arriba de cada lado (se apagan cuando su lado queda tapado). Imágenes: rutas a cuadros reales de cada versión."""
    iw = w - 80
    ih = int(iw * 9 / 16)
    h = ih + 200
    base, M = _cristal(w, h, alfa=.86)
    ia = _cubre(antes, iw, ih, foco_a)
    idp = _cubre(despues, iw, ih, foco_d)
    fT = fuente("b", 44, "Bold Condensed")
    fE = fuente("b", 38, "Bold Condensed")
    fP = fuente("b", 42, "Bold Condensed")
    x0, y0 = M + 40, M + 110

    def pos(dt, mk):
        if dt < mk[0]:
            return 1.0                                            # solo «antes»
        if dt < mk[1]:
            v = dt - mk[0]
            return .5 + .5 * math.cos(v * 2 * math.pi / barrido)    # 1 → 0 → 1 …
        u = _eo((dt - mk[1]) / .45)
        v = mk[1] - mk[0]
        p1 = .5 + .5 * math.cos(v * 2 * math.pi / barrido)
        return p1 + (.5 - p1) * u

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.6, paso=2.4)
        im = base.copy()
        a = _eo(dt / .3)
        p = pos(dt, mk)
        cx = int(iw * p)
        cuadro = idp.copy()
        if cx > 0:
            cuadro.paste(ia.crop((0, 0, cx, ih)), (0, 0))
        im.alpha_composite(_alfa(cuadro, a), (x0, y0))
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))      # lo translúcido va en capa aparte (no perfora el cristal)
        d = ImageDraw.Draw(capa)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 56), titulo, fT, BLANCO, "lm", 255 * a)
        d.rectangle((x0, y0, x0 + iw, y0 + ih), outline=BLANCO + (int(200 * a),), width=2)
        # etiquetas de versión (cada una se apaga cuando su lado queda tapado)
        aa = 255 * a * min(1.0, p * 4)
        ad = 255 * a * min(1.0, (1 - p) * 4)
        if aa > 8:
            _pildora(d, x0 + 18, y0 + 40, etq_antes, AMBAR, fE, aa, fondo=(8, 8, 8, .82))
        if ad > 8:
            _pildora(d, x0 + iw - 18, y0 + 40, etq_despues, VERDE, fE, ad, ancla="rm", fondo=(8, 8, 8, .82))
        # cortinilla con asa
        if 0 < p < 1:
            X = x0 + cx
            d.rectangle((X - 3, y0, X + 3, y0 + ih), fill=BLANCO + (240,))
            cy = y0 + ih / 2
            d.ellipse((X - 30, cy - 30, X + 30, cy + 30), fill=(20, 22, 24, 230), outline=BLANCO + (255,), width=4)
            d.polygon([(X - 22, cy), (X - 8, cy - 11), (X - 8, cy + 11)], fill=BLANCO + (255,))
            d.polygon([(X + 22, cy), (X + 8, cy - 11), (X + 8, cy + 11)], fill=BLANCO + (255,))
        # círculos rojos dibujados a mano sobre lo que cambió
        v = dt - mk[1]
        if v >= 0:
            for k, (fx, fy, fr) in enumerate(circulos):
                u = _eo((v - .25 * k) / .5)
                if u <= 0:
                    continue
                X, Y, R = x0 + fx * iw, y0 + fy * ih, fr * iw
                pts = [(X + R * 1.08 * math.cos(t), Y + R * .86 * math.sin(t))
                       for t in np.linspace(-.6, -.6 + 2.15 * math.pi * u, 60)]
                if len(pts) > 1:
                    d.line(pts, fill=(0, 0, 0, 150), width=11)
                    d.line(pts, fill=ROJO + (255,), width=7)
            if cambio:
                _pildora(d, x0 + iw / 2, y0 + ih + 48, cambio, ROJO, fP, 255 * _eo((v - .3) / .3), ancla="mm")
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


def parche(juego, lineas, version=("1.00", "1.07"), titulo="NOTAS DEL PARCHE", sello="NADIE LO ANUNCIÓ", w=1320):
    """NOTAS DEL PARCHE EN DIFF: terminal oscura con la cabecera `juego` y el número de versión que RUEDA de `version[0]` a
    `version[1]` (dígitos tipo contador). `lineas` = [(signo, texto)]: «-» roja que se escribe y luego se TACHA, «+» verde que
    se escribe, «=» gris (contexto). Una línea por marca, con número de línea en el margen. La marca n (tras la última línea)
    estampa `sello` (ámbar). Sirve para cambios silenciosos entre versiones o parches."""
    fT = fuente("b", 44, "Bold Condensed")
    fS = fuente("mb", 22)
    fL = fuente("mb", 38)
    fV = fuente("b", 64, "Bold Condensed")
    fN = fuente("mb", 22)
    lh = 66
    n = len(lineas)
    h = 170 + n * lh + 120
    base, M = _cristal(w, h, alfa=.96)   # 19-dic: a .9 el texto del clip (LOADING, TAP TO…) atravesaba la terminal
    ancho_txt = w - 200
    lineas = [(s, t if _ancho(t, fL) <= ancho_txt else t) for s, t in lineas]

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n + 1, t0=.9, paso=1.1)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))      # lo translúcido va en capa aparte (no perfora el cristal)
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 50), titulo, fT, BLANCO, "lm", 255 * a)
        _txt(d, (M + 44, M + 96), juego.upper(), fS, AMBAR, "lm", 255 * a, track=2)
        # versión que rueda
        u = _eo(min(1.0, max(0.0, (dt - .2) / .9)))
        try:
            va, vb = float(version[0]), float(version[1])
            dec = len(version[1].split(".")[1]) if "." in version[1] else 0
            rot = f"v{va + (vb - va) * u:.{dec}f}"
        except ValueError:                                             # («ANTES», «HOY»): sin número de versión comprobado (31-dic)
            rot = version[1] if u >= 1 else version[0]
        _txt(d, (M + w - 44, M + 66), rot, fV, VERDE if u >= 1 else BLANCO, "rm", 255 * a)
        y = M + 170
        d.line([(M + 40, y - 18), (M + w - 40, y - 18)], fill=(255, 255, 255, int(60 * a)), width=1)
        for k, (sg, tx) in enumerate(lineas):
            v = dt - mk[k]
            yc = y + k * lh + lh / 2
            if v < 0:
                break
            col = {"-": ROJO, "+": VERDE}.get(sg, GRIS)
            if sg in "+-":
                d.rectangle((M + 40, yc - lh / 2 + 4, M + w - 40, yc + lh / 2 - 4), fill=col + (int(38 * _eo(v / .2)),))
            _txt(d, (M + 76, yc), str(100 + 7 * k), fN, GRIS, "rm", 200)
            _txt(d, (M + 96, yc), sg if sg in "+-" else " ", fL, col, "lm", 255)
            vis = int(v * 55)
            _txt(d, (M + 130, yc), tx[:vis], fL, BLANCO if sg != "=" else HUESO, "lm", 255)
            if sg == "-" and v > len(tx) / 55 + .25:                    # se tacha
                t = _eo((v - len(tx) / 55 - .25) / .3)
                xe = M + 130 + _ancho(tx, fL) * t
                d.line([(M + 126, yc + 2), (xe, yc + 2)], fill=ROJO + (255,), width=4)
        im.alpha_composite(capa)
        if dt >= mk[n] and sello:
            _estampa(im, sello, M + w - 330, M + h - 66, dt - mk[n], AMBAR, 44, giro=-5)
        return _salida(im, dt, dur)
    return fn


def _envolvente(ruta, n=600, desde=0.0, dura=None):
    """Envolvente (0-1) de un audio real con ffmpeg (8 kHz mono), n columnas; None si falla."""
    import subprocess
    try:
        cmd = ["ffmpeg", "-v", "error", "-ss", str(desde)] + (["-t", str(dura)] if dura else []) + \
              ["-i", ruta, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"]
        raw = subprocess.run(cmd, capture_output=True, timeout=60).stdout
        x = np.abs(np.frombuffer(raw, np.int16).astype(np.float32))
        if len(x) < n:
            return None
        e = np.array([c.max() for c in np.array_split(x, n)])
        return e / max(1.0, np.percentile(e, 98))
    except Exception:
        return None


def onda(etq_antes, etq_despues, frase=None, audio_antes=None, audio_despues=None, desde=(0, 0), dura=None,
         titulo="LA MISMA FRASE, DOS GRABACIONES", cambio="REGRABADA", w=1400):
    """DOS GRABACIONES: dos pistas de onda una sobre otra (arriba `etq_antes` en ámbar, abajo `etq_despues` en verde),
    calculadas del AUDIO REAL de cada versión si se dan `audio_antes/despues` (+ `desde` y `dura`), o de un patrón fijo.
    Un cabezal blanco las recorre a la vez; `frase` (la línea que se dice) se escribe arriba entre comillas. Marca 0 = arranca
    el cabezal; marca 1 = las zonas donde las dos ondas difieren se pintan de rojo entre las pistas con «≠» y píldora `cambio`."""
    fT = fuente("b", 44, "Bold Condensed")
    fE = fuente("b", 34, "Bold Condensed")
    fQ = fuente("mb", 36)
    fP = fuente("b", 42, "Bold Condensed")
    fX = fuente("mb", 34)
    N = 300
    pist_h = 150
    h = 130 + (60 if frase else 0) + 2 * pist_h + 70 + 90
    base, M = _cristal(w, h, alfa=.88)
    rng = np.random.default_rng(141)

    def patron(semilla):
        r = np.random.default_rng(semilla)
        t = np.linspace(0, 1, N)
        env = np.clip(.25 + .75 * np.abs(np.sin(t * math.pi * (5 + semilla % 3))) * (.6 + .4 * r.random(N)), 0, 1)
        return env * (t > .04) * (t < .96)

    ea = _envolvente(audio_antes, N, desde[0], dura) if audio_antes else None
    ed = _envolvente(audio_despues, N, desde[1], dura) if audio_despues else None
    ea = ea if ea is not None else patron(3)
    ed = ed if ed is not None else patron(8)
    dif = np.convolve(np.abs(ea - ed), np.ones(9) / 9, "same")
    umbral = max(.18, np.percentile(dif, 70))
    x0, x1 = M + 250, M + w - 44
    ya = M + 130 + (60 if frase else 0) + pist_h / 2
    yd = ya + pist_h + 70

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.5, paso=2.0)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))      # lo translúcido va en capa aparte (no perfora el cristal)
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 56), titulo, fT, BLANCO, "lm", 255 * a)
        if frase:
            vis = int(max(0, (dt - .2) * 50))
            _txt(d, (M + 44, M + 120), ("«" + frase + "»")[:vis], fQ, HUESO, "lm", 255 * a)
        cab = min(1.0, max(0.0, (dt - mk[0]) / max(.5, dur - mk[0] - .6))) if dt >= mk[0] else 0.0
        marcar = dt >= mk[1]
        um = _eo((dt - mk[1]) / .4) if marcar else 0
        paso = (x1 - x0) / N
        for (yc, env, col, etq) in ((ya, ea, AMBAR, etq_antes), (yd, ed, VERDE, etq_despues)):
            d.rectangle((x0 - 6, yc - pist_h / 2, x1 + 6, yc + pist_h / 2), fill=(0, 0, 0, int(110 * a)))
            _txt(d, (M + 44, yc), etq, fE, col, "lm", 255 * a)
            for i in range(N):
                x = x0 + i * paso
                hh = max(2, env[i] * pist_h * .45)
                rojo = marcar and dif[i] >= umbral
                c = tuple(int(col[j] + (ROJO[j] - col[j]) * um) for j in range(3)) if rojo else col
                al = 255 if (x - x0) / (x1 - x0) <= cab else 120
                d.line([(x, yc - hh), (x, yc + hh)], fill=c + (int(al * a),), width=max(1, int(paso * .7)))
        if marcar:                                                   # bandas rojas entre pistas
            i = 0
            while i < N:
                if dif[i] >= umbral:
                    j = i
                    while j < N and dif[j] >= umbral:
                        j += 1
                    xa, xb = x0 + i * paso, x0 + j * paso
                    d.rectangle((xa, ya + pist_h / 2 + 8, xb, yd - pist_h / 2 - 8), fill=ROJO + (int(150 * um),))
                    if xb - xa > 30:
                        _txt(d, ((xa + xb) / 2, (ya + yd) / 2), "≠", fX, BLANCO, "mm", 255 * um)
                    i = j
                else:
                    i += 1
            _pildora(d, M + w / 2, M + h - 52, cambio, ROJO, fP, 255 * um, ancla="mm")
        if cab > 0:
            X = x0 + (x1 - x0) * cab
            d.line([(X, ya - pist_h / 2 - 10), (X, yd + pist_h / 2 + 10)], fill=BLANCO + (240,), width=3)
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


# ================================================================== 22-dic-2026 (cod_easter_eggs): MG nuevos (R48)
# Tres maneras nuevas de contar CUÁNTO COSTÓ un Easter egg: los días de la cacería, la escuadra obligatoria y la ronda
# que nadie alcanzaba. Más el «primero del mundo» anulado. Ninguna inventa cifras: todo sale del guion y su fuente.
def dias(n, juego, titulo="DÍAS HASTA RESOLVERLO", record=None, sello="RESUELTO", total=None, w=1500):
    """CACERÍA EN DÍAS: tira de casillas-día (una por día hasta `total`, 24 por defecto o n si es mayor) que se TACHAN en rojo
    una a una a toda prisa con el contador «DÍA k» rodando; al llegar a `n` la casilla se pone verde y cae `sello`. `record`
    = (días, etiqueta) dibuja una bandera ámbar del récord anterior sobre su casilla («RÉCORD: 9 DÍAS»). marca 0 = empieza
    a contar; marca 1 = sello. Para días fraccionarios (horas) usa n=1 y sub de horas en `juego`."""
    total = max(n, total or 24)
    fT = fuente("b", 48, "Bold Condensed")
    fJ = fuente("mb", 34)
    fC = fuente("b", 120, "Bold Condensed")
    fd = fuente("mb", 26)
    cols = 12 if total > 12 else total
    filas = math.ceil(total / cols)
    cel = (w - 120) / cols
    h = 230 + filas * (cel * .78 + 14) + 60
    base, M = _cristal(w, int(h), alfa=.9)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.5, paso=max(1.2, n * .09 + .6))
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 50, M + 56), titulo, fT, BLANCO, "lm", 255 * a)
        _txt(d, (M + 50, M + 108), juego.upper(), fJ, AMBAR, "lm", 255 * a, track=2)
        paso = min(.18, max(.05, (mk[1] - mk[0] - .3) / max(1, n)))
        k = int(max(0.0, dt - mk[0]) / paso) if dt >= mk[0] else 0
        k = min(n, k)
        fin = dt >= mk[0] + n * paso
        _txt(d, (M + w - 50, M + 92), f"DÍA {max(1, k) if dt >= mk[0] else 0}", fC, VERDE if fin else BLANCO, "rm", 255 * a)
        y0 = M + 200
        for i in range(total):
            fx, fy = i % cols, i // cols
            x = M + 60 + fx * cel
            y = y0 + fy * (cel * .78 + 14)
            caj = (x + 5, y, x + cel - 5, y + cel * .78)
            dentro = i < k
            if i == n - 1 and fin:
                d.rectangle(caj, fill=VERDE + (90,), outline=VERDE + (255,), width=4)
            elif dentro:
                d.rectangle(caj, fill=ROJO + (60,), outline=ROJO + (230,), width=3)
                d.line([(caj[0] + 8, caj[1] + 8), (caj[2] - 8, caj[3] - 8)], fill=ROJO + (255,), width=5)
                d.line([(caj[2] - 8, caj[1] + 8), (caj[0] + 8, caj[3] - 8)], fill=ROJO + (255,), width=5)
            else:
                d.rectangle(caj, outline=(255, 255, 255, int(70 * a)), width=2)
            _txt(d, (caj[0] + 10, caj[1] + 18), str(i + 1), fd, BLANCO if (dentro or i == n - 1 and fin) else GRIS, "lm",
                 (255 if dentro else 150) * a)
            if record and i == record[0] - 1:
                xb = (caj[0] + caj[2]) / 2
                d.polygon([(xb, caj[1] - 6), (xb - 14, caj[1] - 30), (xb + 14, caj[1] - 30)], fill=AMBAR + (int(255 * a),))
                _txt(d, (xb, caj[1] - 48), record[1], fuente("b", 30, "Bold Condensed"), AMBAR, "mm", 255 * a)
        im.alpha_composite(capa)
        if fin and sello:
            _estampa(im, sello, M + w / 2, M + h - 70, dt - max(mk[1], mk[0] + n * paso), VERDE, 54, giro=-4)
        return _salida(im, dt, dur)
    return fn


def _soldado(d, cx, cy, s, col, a, tachado=False):
    """Silueta de soldado de Zombies (casco, hombros, arma) de alto ~2,4·s centrada en (cx, cy)."""
    c = col + (int(a),)
    d.ellipse((cx - .32 * s, cy - 1.15 * s, cx + .32 * s, cy - .5 * s), fill=c)                 # cabeza
    d.chord((cx - .42 * s, cy - 1.32 * s, cx + .42 * s, cy - .72 * s), 180, 360, fill=c)       # casco
    d.rounded_rectangle((cx - .62 * s, cy - .42 * s, cx + .62 * s, cy + .95 * s), radius=.28 * s, fill=c)   # torso
    d.line([(cx - .9 * s, cy + .05 * s), (cx + .95 * s, cy - .35 * s)], fill=c, width=max(3, int(.16 * s)))  # arma
    if tachado:
        d.line([(cx - .9 * s, cy - 1.2 * s), (cx + .9 * s, cy + 1.0 * s)], fill=ROJO + (int(a),), width=max(4, int(.14 * s)))


def escuadra(obligatorios, titulo="JUGADORES OBLIGATORIOS", nota=None, solo=True, w=1180):
    """LA ESCUADRA OBLIGATORIA: cuatro siluetas de soldado en fila, apagadas; se encienden una por marca hasta `obligatorios`
    (verde), las que sobran quedan grises. Contador «k/4». Si `solo`, la última marca muestra una quinta silueta SOLA y
    tachada en rojo con «SOLO: NO SE PUEDE». `nota` = frase corta abajo («SIN CUATRO, NO HAY FINAL»)."""
    fT = fuente("b", 48, "Bold Condensed")
    fC = fuente("b", 110, "Bold Condensed")
    fN = fuente("b", 40, "Bold Condensed")
    h = 520
    base, M = _cristal(w, h, alfa=.9)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, obligatorios + 1, t0=.5, paso=.45)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 50, M + 56), titulo, fT, BLANCO, "lm", 255 * a)
        enc = sum(1 for k in range(obligatorios) if dt >= mk[k])
        _txt(d, (M + w - 50, M + 80), f"{enc}/4", fC, VERDE if enc >= obligatorios else AMBAR, "rm", 255 * a)
        s = 92
        for k in range(4):
            cx = M + 150 + k * 190
            cy = M + 300
            on = k < obligatorios and dt >= mk[k]
            v = dt - mk[k] if on else 0
            col = VERDE if on else GRIS
            if on and v < .25:
                d.ellipse((cx - 1.3 * s, cy - 1.3 * s, cx + 1.3 * s, cy + 1.3 * s), fill=VERDE + (int(70 * (1 - v / .25)),))
            _soldado(d, cx, cy - (8 * _reb(min(1, v / .25)) if on else 0), s, col, (255 if on else 90) * a)
        if solo and dt >= mk[obligatorios]:
            v = dt - mk[obligatorios]
            cx = M + w - 170
            _soldado(d, cx, M + 300, s, BLANCO, 255 * _eo(v / .2), tachado=v > .25)
            if v > .25:
                _txt(d, (cx, M + 440), "SOLO: NO", fN, ROJO, "mm", 255 * _eo((v - .25) / .2))
        if nota:
            _txt(d, (M + 50, M + h - 40), nota, fN, HUESO, "lm", 255 * _eo(max(0.0, dt - mk[-1]) / .3))
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


def rondas(meta=150, cuelgue=60, titulo="RONDA", nota_cuelgue="EL JUEGO SE CERRÓ", nota_fin="CINEMÁTICA FINAL", w=1100):
    """LA RONDA IMPOSIBLE: número de ronda gigante en rojo sangre de Zombies que sube a toda prisa; marca 0 = arranca;
    al pasar `cuelgue` el número se CONGELA con tirones, la imagen se raja en bandas desplazadas y sale una ventana de error
    `nota_cuelgue`; marca 1 = reintento: la ventana se cierra y el número sigue hasta `meta`; al llegar, píldora verde
    `nota_fin`. Barra fina abajo con las dos marcas (cuelgue en rojo, meta en verde)."""
    fR = fuente("b", 250, "Bold Condensed")
    fT = fuente("b", 44, "Bold Condensed")
    fE = fuente("mb", 36)
    fP = fuente("b", 40, "Bold Condensed")
    h = 560
    base, M = _cristal(w, h, alfa=.9)
    SANGRE = (170, 14, 14)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.4, paso=2.6)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 50, M + 56), titulo, fT, BLANCO, "lm", 255 * a)
        sube = 1.6                                      # s en llegar al cuelgue y otros tantos a la meta
        if dt < mk[0]:
            r = 1
        elif dt < mk[1]:
            r = min(cuelgue, 1 + int((cuelgue - 1) * _eo(min(1.0, (dt - mk[0]) / sube))))
        else:
            r = min(meta, cuelgue + int((meta - cuelgue) * _eo(min(1.0, (dt - mk[1] - .3) / sube)))) if dt > mk[1] + .3 else cuelgue
        colgado = r == cuelgue and mk[0] + sube <= dt < mk[1] + .3
        fin = r >= meta
        col = VERDE if fin else SANGRE
        _txt(d, (M + w / 2 + (6 * math.sin(dt * 90) if colgado else 0), M + 250), str(r), fR, col, "mm", 255 * a)
        # barra de progreso con las dos marcas
        x0, x1, yb = M + 60, M + w - 60, M + h - 70
        d.rectangle((x0, yb - 6, x1, yb + 6), fill=(255, 255, 255, int(40 * a)))
        d.rectangle((x0, yb - 6, x0 + (x1 - x0) * r / meta, yb + 6), fill=col + (int(230 * a),))
        xc = x0 + (x1 - x0) * cuelgue / meta
        d.line([(xc, yb - 22), (xc, yb + 22)], fill=ROJO + (int(255 * a),), width=4)
        _txt(d, (xc, yb + 40), str(cuelgue), fE, ROJO, "mm", 255 * a)
        _txt(d, (x1, yb + 40), str(meta), fE, VERDE, "rm", 255 * a)
        im.alpha_composite(capa)
        if colgado:                                     # imagen rajada + ventana de error
            v = dt - (mk[0] + sube)
            arr = np.asarray(im).copy()
            rng = np.random.default_rng(int(dt * 12))
            for _ in range(5):
                y = int(rng.integers(M, M + h - 30))
                hh = int(rng.integers(8, 30))
                arr[y:y + hh] = np.roll(arr[y:y + hh], int(rng.integers(-40, 40)), axis=1)
            im = Image.fromarray(arr)
            ew, eh = 640, 150
            ex, ey = M + (w - ew) / 2, M + 150
            ap = 255 * _eo(v / .15)
            capa2 = Image.new("RGBA", im.size, (0, 0, 0, 0))
            d2 = ImageDraw.Draw(capa2)
            d2.rectangle((ex, ey, ex + ew, ey + eh), fill=(20, 20, 24, int(ap * .95)), outline=ROJO + (int(ap),), width=4)
            d2.rectangle((ex, ey, ex + ew, ey + 40), fill=ROJO + (int(ap),))
            _txt(d2, (ex + 16, ey + 20), "ERROR", fuente("mb", 28), BLANCO, "lm", ap)
            _txt(d2, (ex + ew / 2, ey + 95), nota_cuelgue, fP, BLANCO, "mm", ap)
            im.alpha_composite(capa2)
        if fin:
            _estampa(im, nota_fin, M + w / 2, M + 420, dt - (mk[1] + .3 + sube), VERDE, 46, giro=-3)
        return _salida(im, dt, dur)
    return fn


def anulado(titulo="PRIMERO DEL MUNDO", frase="«MI VICTORIA NO CUENTA»", sub=None, w=1240):
    """EL TROFEO QUE SE DEVUELVE: banda dorada de campeonato con laurel y `titulo` que entra brillando (marca 0); marca 1 = un
    tachón rojo la cruza, el dorado se apaga a gris y debajo se escribe `frase` a máquina en blanco; `sub` = línea ámbar
    pequeña («EL PARCHE LLEGÓ DESPUÉS»)."""
    fT = fuente("b", 96, "Bold Condensed")
    fF = fuente("b", 60, "Bold Condensed")
    fS = fuente("mb", 34)
    h = 440
    base, M = _cristal(w, h, alfa=.9)
    ORO = (236, 196, 84)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.3, paso=1.6)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        v1 = dt - mk[1]
        apaga = _eo(max(0.0, v1) / .4) if v1 > 0 else 0
        col = tuple(int(ORO[i] * (1 - apaga) + GRIS[i] * apaga) for i in range(3))
        cx, cy = M + w / 2, M + 150
        ent = _eo(max(0.0, dt - mk[0]) / .35)
        tw = _ancho(titulo, fT) + 160
        d.rounded_rectangle((cx - tw / 2, cy - 75, cx + tw / 2, cy + 75), radius=22, fill=col + (int(60 * ent),),
                            outline=col + (int(255 * ent),), width=5)
        for lado in (-1, 1):                         # estrellas de campeón a los lados
            sx, sy, R = cx + lado * (tw / 2 + 60), cy, 34 * ent
            pts = [(sx + (R if k % 2 == 0 else R * .45) * math.cos(math.radians(-90 + k * 36)),
                    sy + (R if k % 2 == 0 else R * .45) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
            if R > 1:
                d.polygon(pts, fill=col + (int(255 * ent),))
        _txt(d, (cx, cy), titulo, fT, col, "mm", 255 * ent, track=2)
        if 0 < dt - mk[0] < .8 and apaga == 0 and ent > .5:   # destello que barre
            u = (dt - mk[0]) / .8
            xs = cx - tw / 2 + tw * u
            d.polygon([(xs - 30, cy - 75), (xs + 10, cy - 75), (xs - 20, cy + 75), (xs - 60, cy + 75)], fill=(255, 255, 255, 70))
        if v1 > 0:
            t = _eo(v1 / .25)
            d.line([(cx - tw / 2 - 20, cy + 60), (cx - tw / 2 - 20 + (tw + 40) * t, cy - 60)], fill=ROJO + (255,), width=12)
            vis = int(max(0.0, v1 - .3) * 30)
            _txt(d, (cx, M + 320), frase[:vis], fF, BLANCO, "mm", 255)
            if sub and v1 > .3 + len(frase) / 30 + .3:
                _txt(d, (cx, M + 392), sub, fS, AMBAR, "mm", 255 * _eo((v1 - .6 - len(frase) / 30) / .3))
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


# ================================================================== 25-dic-2026 (cod_perturbadores): MG nuevos (R48)
# Cinco maneras de enseñar algo INQUIETANTE: la linterna que lo encuentra, la cinta que lo dice, el informe que se destapa,
# el ciclo que no termina y el pulso que se para. Ninguna inventa cifras ni textos: todo sale del guion y su fuente.
def linterna(ruta, foco, etiqueta, sub=None, recorrido=((.2, .3), (.8, .25)), radio=250, luz=1.5, zoom=1.35):
    """LA LINTERNA: la captura REAL a pantalla completa (1920×1080) casi negra; un haz con temblor de mano barre `recorrido` y
    en la marca 1 se clava en `foco` (x, y de 0 a 1): la cámara se acerca, el haz se abre y sale el corchete con `etiqueta` en
    placa opaca. marca 0 = se enciende. Va con x=.5, y=.5."""
    W, H = 1920, 1080
    foto = _cubre(ruta, W, H).convert("RGB")
    if luz != 1:
        foto = foto.point([int(255 * (i / 255) ** (1 / luz) + .5) for i in range(256)] * 3)
    fE = fuente("b", 74, "Bold Condensed")
    fS = fuente("b", 44, "SemiBold Condensed")
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.1, paso=1.8)
        pts = list(recorrido) + [foco]
        u = max(0.0, min(1.0, (dt - mk[0]) / max(.3, mk[1] - mk[0]))) * (len(pts) - 1)
        i = min(len(pts) - 2, int(u))
        v = _eo(u - i) if u < len(pts) - 1 else 1.0
        cx = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * v
        cy = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * v
        fija = _eo(max(0.0, dt - mk[1]) / .7)
        tiembla = 1 - .75 * fija
        cx += tiembla * (.008 * math.sin(dt * 7.1) + .005 * math.sin(dt * 13.7))
        cy += tiembla * (.010 * math.sin(dt * 6.3 + 1) + .006 * math.sin(dt * 11.9))
        z = 1 + (zoom - 1) * fija + .01 * max(0.0, dt - mk[1])
        fx, fy = foco[0] * W, foco[1] * H
        ox = min(max(0, fx - fx / z), W - W / z)
        oy = min(max(0, fy - fy / z), H - H / z)
        im = foto.transform((W, H), Image.AFFINE, (1 / z, 0, ox, 0, 1 / z, oy), Image.BILINEAR)
        px, py = (cx * W - ox) * z, (cy * H - oy) * z
        r = radio * (1 + .75 * fija) * (.2 + .8 * _eo((dt - mk[0]) / .25))
        dist = np.hypot(xx - px, (yy - py) * 1.05) / r
        haz = np.clip(1.25 - dist, 0, 1) ** .8 + .10 * np.clip(2.2 - dist, 0, 1)
        if dt < mk[0]:
            haz = haz * 0
        elif .10 < dt - mk[0] < .16 or .24 < dt - mk[0] < .28:          # parpadeo al encender
            haz = haz * .15
        m = np.clip(.045 + .16 * fija + haz, 0, 1)
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32)[..., None] / 255
        arr = np.asarray(im, np.float32) * m
        arr[..., 0] += 10 * m[..., 0]                                     # luz cálida
        arr[..., 2] -= 8 * m[..., 0]
        im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        t = dt - mk[1] - .35
        if t > 0:
            a = _eo(t / .25)
            q = 190 + 60 * (1 - a)
            _escuadras(d, px - q, py - q, px + q, py + q, 255 * a, L=54, color=ROJO, ancho=8)
            tw = max(_ancho(etiqueta, fE), _ancho(sub or "", fS)) + 90
            th = 176 if sub else 116
            bx = min(max(60, px - tw / 2), W - tw - 60)
            by = py + q + 34 if py + q + th + 60 < H * .80 else py - q - th - 34
            by = min(max(40, by), H - th - 40)
            d.rectangle((bx, by, bx + tw * a, by + th), fill=OSCURO + (int(238 * a),))
            d.rectangle((bx, by, bx + 12, by + th), fill=ROJO + (int(255 * a),))
            if a > .6:
                _txt(d, (bx + 46, by + 60), etiqueta, fE, BLANCO, "lm", 255 * a)
                if sub:
                    _txt(d, (bx + 46, by + 130), sub, fS, AMBAR, "lm", 255 * a)
        im.alpha_composite(capa)
        return _bgra(im, min(_eo(dt / .15), (dur - dt) / .25))
    return fn


def cinta(titulo, lineas, origen="GRABACIÓN RECUPERADA", w=1500, h=620):
    """LA CINTA: magnetófono de bobina abierta; los dos carretes giran (el izquierdo se vacía, el derecho se llena), la cinta pasa por
    el cabezal y las agujas del vúmetro brincan. `lineas` = [(original, traducción)], una por marca desde la marca 0."""
    fT = fuente("b", 50, "Bold Condensed")
    fO = fuente("mb", 30)
    fL = [ajustar(o, "b", 62, w - 640, 34, "Bold Condensed") for o, _ in lineas]
    fR = [ajustar(t, "b", 46, w - 640, 30, "SemiBold Condensed") for _, t in lineas]
    base, M = _cristal(w, h, alfa=.95)

    def carrete(d, cx, cy, R, lleno, ang, a):
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=HUESO + (int(230 * a),), width=5)
        rl = R * (.32 + .58 * lleno)
        d.ellipse((cx - rl, cy - rl, cx + rl, cy + rl), fill=(74, 46, 30, int(255 * a)))
        for k in range(3):
            q = ang + k * 2 * math.pi / 3
            x, y = cx + R * .62 * math.cos(q), cy + R * .62 * math.sin(q)
            d.ellipse((x - R * .17, y - R * .17, x + R * .17, y + R * .17), fill=OSCURO + (int(255 * a),), outline=HUESO + (int(150 * a),), width=2)
        d.ellipse((cx - R * .26, cy - R * .26, cx + R * .26, cy + R * .26), fill=HUESO + (int(255 * a),))
        for k in range(3):
            q = ang + k * 2 * math.pi / 3
            d.line([(cx, cy), (cx + R * .22 * math.cos(q), cy + R * .22 * math.sin(q))], fill=OSCURO + (int(255 * a),), width=7)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, len(lineas), t0=.5, paso=2.4)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        rec = (dt * 1.6) % 1 < .6
        d.ellipse((M + 44, M + 34, M + 68, M + 58), fill=(ROJO if rec else GRIS) + (int(255 * a),))
        _txt(d, (M + 84, M + 46), origen, fO, AMBAR, "lm", 255 * a, track=2)
        _txt(d, (M + 44, M + 104), titulo, fT, BLANCO, "lm", 255 * a)
        gira = dt * 2.6 + .12 * math.sin(dt * 5)
        p = max(0.0, min(1.0, dt / max(1.0, dur)))
        c1, c2, R = (M + 160, M + 280), (M + 420, M + 280), 118
        carrete(d, *c1, R, 1 - .75 * p, gira, a)
        carrete(d, *c2, R, .2 + .75 * p, gira * 1.1, a)
        yc = M + 466
        d.line([(c1[0] - R * .7, c1[1] + R * .7), (M + 200, yc), (M + 380, yc), (c2[0] + R * .7, c2[1] + R * .7)], fill=(150, 96, 60, int(255 * a)), width=6)
        d.rectangle((M + 246, yc - 26, M + 334, yc + 22), fill=GRIS + (int(255 * a),))
        for k, x in enumerate((M + 90, M + 330)):                      # vúmetros
            d.rectangle((x, M + 510, x + 170, M + 590), fill=(232, 222, 190, int(255 * a)))
            suena = dt >= mk[0]
            n = (.35 + .3 * math.sin(dt * 11 + k) * math.sin(dt * 4.7 + 2 * k) + .15 * math.sin(dt * 23)) if suena else .02
            q = math.radians(-150 + 120 * max(.02, min(.98, n + .15 * suena)))
            d.line([(x + 85, M + 584), (x + 85 + 64 * math.cos(q), M + 584 + 64 * math.sin(q))], fill=(150, 20, 16, int(255 * a)), width=5)
        x0 = M + 600
        k = max([i for i in range(len(lineas)) if dt >= mk[i]], default=-1)
        if k >= 0:
            v = dt - mk[k]
            o, t = lineas[k]
            yb = M + 300
            for dy in range(2):
                pass
            _txt(d, (x0, yb - 40), o[:int(v * 34) + 1], fL[k], BLANCO, "lm", 255)
            if v > .5:
                _txt(d, (x0, yb + 44), t, fR[k], AMBAR, "lm", 255 * _eo((v - .5) / .3))
            n = 70
            for i in range(n):                                          # onda
                x = x0 + (w - 660) * i / n
                amp = 5 + 34 * abs(math.sin(i * .9 + dt * 12) * math.sin(i * .23 + dt * 5)) * _eo(v / .2)
                d.line([(x, M + 470 - amp), (x, M + 470 + amp)], fill=ROJO + (230,), width=6)
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


def censurado(titulo, campos, foto=None, sello=None, cabecera="ARCHIVO CENSURADO", w=1380):
    """EL INFORME QUE SE DESTAPA: hoja amarillenta a máquina; cada campo (etiqueta, texto) nace tapado por una barra negra y, en su
    marca, la barra se ARRANCA (tira que se levanta y cae girando) y deja el texto en tinta roja. `foto` con clip a la derecha;
    `sello` en la marca n."""
    fT = fuente("b", 66, "Bold Condensed")
    fC = fuente("mb", 28)
    fQ = fuente("mb", 30)
    an = w - (440 if foto else 0) - 120
    fV = [ajustar(t, "b", 58, an - 30, 34, "Bold Condensed") for _, t in campos]
    paso = 124
    h = 250 + paso * len(campos) + 30
    PAPEL, TINTA = (222, 210, 178), (34, 30, 26)
    rng = np.random.default_rng(141)
    g = rng.normal(0, 5, (h, w, 1))
    yy = np.linspace(-1, 1, h)[:, None, None]
    pap = np.clip(np.array(PAPEL)[None, None] + g - 16 * yy ** 4, 0, 255).astype(np.uint8)
    hoja = Image.fromarray(pap).convert("RGBA")
    M = 60
    base = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    som = Image.new("L", base.size, 0)
    ImageDraw.Draw(som).rectangle((M + 12, M + 16, M + w + 12, M + h + 16), fill=190)
    base.putalpha(som.filter(ImageFilter.GaussianBlur(16)))
    base.paste(hoja, (M, M))
    if foto:
        f = _cubre(foto, 340, 400).convert("RGB")
        marco = Image.new("RGBA", (372, 432), (244, 242, 234, 255))
        marco.paste(f, (16, 16))
        marco = marco.rotate(-3.5, expand=True, resample=Image.BICUBIC)
        base.alpha_composite(marco, (M + w - 420, M + 60))
        d0 = ImageDraw.Draw(base)
        d0.rounded_rectangle((M + w - 250, M + 34, M + w - 222, M + 116), radius=12, outline=(120, 124, 130, 255), width=6)

    def plano(d, xy, s, f, c, a=255, anc="lm"):
        d.text(xy, s, font=f, fill=c + (int(a),), anchor=anc)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, len(campos) + (1 if sello else 0), t0=.7, paso=1.0)
        im = base.copy()
        d = ImageDraw.Draw(im)
        plano(d, (M + 60, M + 50), cabecera + " · EXPEDIENTE 141", fC, (128, 30, 24))
        plano(d, (M + 60, M + 112), titulo, fT, TINTA)
        d.line([(M + 60, M + 160), (M + 60 + an, M + 160)], fill=TINTA + (200,), width=4)
        for i, (e, t) in enumerate(campos):
            y = M + 200 + i * paso
            plano(d, (M + 60, y), e.upper(), fQ, (92, 82, 66))
            v = dt - mk[i]
            if v > 0:
                plano(d, (M + 60, y + 56), t, fV[i], (168, 20, 16), 255 * _eo(v / .15))
            bw = min(an, _ancho(t, fV[i]) + 40)
            if v < .55:
                u = max(0.0, v) / .55
                barra = Image.new("RGBA", (int(bw), 70), (14, 13, 12, 255))
                if u > 0:
                    barra = barra.rotate(-28 * u, expand=True, resample=Image.BICUBIC)
                    if u > .5:
                        barra.putalpha(barra.getchannel("A").point(lambda q: int(q * (1 - (u - .5) * 2))))
                im.alpha_composite(barra, (int(M + 50 + 60 * u), int(y + 22 + 170 * u * u)))
        if sello and dt >= mk[len(campos)]:
            _estampa(im, sello, M + w - 320, M + h - 90, dt - mk[len(campos)], (255, 74, 62), 72, giro=-7, fondo=.94)
        y = (1 - _eo(dt / .35)) * 160                                   # sube al entrar
        if y > 1:
            out = Image.new("RGBA", im.size, (0, 0, 0, 0))
            out.paste(im, (0, int(y)))
            im = out
        return _bgra(im, min(_eo(dt / .2), (dur - dt) / .3))
    return fn


def ciclo(pasos, titulo="EL CICLO", remate="OTRA VEZ", w=1300, h=760):
    """EL CICLO QUE NO TERMINA: rueda de `pasos` unidos por flechas curvas; un pulso rojo va de nodo en nodo (uno por marca) y, en la marca n,
    la rueda da una vuelta entera de golpe, los nodos se apagan y vuelve a encenderse el primero con `remate` en el centro."""
    fT = fuente("b", 52, "Bold Condensed")
    fP = [ajustar(p, "b", 50, 430, 30, "Bold Condensed") for p in pasos]
    fR = fuente("b", 84, "Bold Condensed")
    base, M = _cristal(w, h, alfa=.93)
    n = len(pasos)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n + 1, t0=.5, paso=.9)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 46, M + 52), titulo, fT, AMBAR, "lm", 255 * a)
        cx, cy, R = M + w / 2, M + h / 2 + 30, 225
        vuelta = dt - mk[n]
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=GRIS + (int(150 * a),), width=6)
        k = sum(1 for m in mk[:n] if dt >= m)
        if vuelta > 0:                                                   # la vuelta entera, y otra más lenta sin parar
            ang = 360 * _eo(vuelta / .9) + 60 * max(0.0, vuelta - .9)
        else:
            ult = mk[k - 1] if k else dt
            ang = 360 / n * max(0, k - 1 - (1 - _eo((dt - ult) / .35))) if k else 0
        d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + min(360, ang), fill=ROJO + (int(255 * a),), width=14)
        q = math.radians(-90 + ang)
        bx, by = cx + R * math.cos(q), cy + R * math.sin(q)
        for rr, al in ((40, 60), (28, 120), (17, 255)):
            d.ellipse((bx - rr, by - rr, bx + rr, by + rr), fill=ROJO + (int(al * a),))
        for i, p in enumerate(pasos):
            qi = -math.pi / 2 + 2 * math.pi * i / n
            on = dt >= mk[i] and (vuelta < 0 or ((ang % 360) / 360 * n) >= i - .02)
            x, y = cx + R * math.cos(qi), cy + R * math.sin(qi)
            d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(BLANCO if on else GRIS) + (int(255 * a),))
            lx, ly = cx + (R + 46) * math.cos(qi), cy + (R + 46) * math.sin(qi)
            anc = "mm" if abs(math.cos(qi)) < .25 else ("lm" if math.cos(qi) > 0 else "rm")
            if dt >= mk[i]:
                _txt(d, (lx, ly - (8 if anc == "mm" and qi < 0 else 0)), p, fP[i], BLANCO if on else GRIS, anc, 255 * _eo((dt - mk[i]) / .2))
        if vuelta > .3:
            lat = 1 + .05 * math.sin(dt * 7)
            _txt(d, (cx, cy), remate, fuente("b", int(84 * lat), "Bold Condensed"), ROJO if vuelta < 1.2 else BLANCO, "mm", 255 * _eo((vuelta - .3) / .2))
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


def pulso(titulo, estado_vivo="ESTABLE", estado_fin="SIN SEÑAL", sub=None, w=1240, h=430):
    """EL PULSO QUE SE PARA: monitor cardiaco con trazo verde que barre; marca 1 = el trazo se vuelve línea plana roja y cambia el estado."""
    fT = fuente("b", 54, "Bold Condensed")
    fE = fuente("b", 70, "Bold Condensed")
    fS = fuente("b", 44, "SemiBold Condensed")
    base, M = _cristal(w, h, alfa=.94)

    def onda_(x):
        x = x % 1.0
        for c, s, amp in ((.18, .035, .16), (.335, .012, -.18), (.37, .014, 1.0), (.405, .014, -.32), (.60, .055, .24)):
            if abs(x - c) < s * 3:
                return amp * math.exp(-((x - c) / s) ** 2 / 2)
        return 0.0

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.2, paso=2.0)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        fin = dt >= mk[1]
        _escuadras(d, M, M, M + w, M + h, 230 * a, color=ROJO if fin else VERDE)
        _txt(d, (M + 44, M + 54), titulo, fT, BLANCO, "lm", 255 * a)
        x0, x1, yc = M + 40, M + w - 40, M + 230
        for x in range(int(x0), int(x1), 58):
            d.line([(x, M + 104), (x, M + 330)], fill=(255, 255, 255, 18))
        vel, ant = .30, None                                              # pantallas por segundo
        for i in range(0, 581):
            x = x0 + (x1 - x0) * i / 580
            edad = (dt * vel - i / 580) % 1.0 / vel                       # segundos desde que el barrido pasó por x
            t = dt - edad
            if t < 0:
                ant = None
                continue
            y = yc - 105 * (onda_(t * 1.25) if t < mk[1] else 0)
            al = 255 * max(.12, 1 - edad / 3.0)
            if ant and edad > .02:
                d.line([ant, (x, y)], fill=(ROJO if t >= mk[1] else VERDE) + (int(al * a),), width=6)
            ant = (x, y)
        late = fin and (dt * 2) % 1 < .6 or not fin
        if late:
            _txt(d, (M + 44, M + h - 48), estado_fin if fin else estado_vivo, fE, ROJO if fin else VERDE, "lm", 255 * a)
        if sub and fin:
            _txt(d, (M + w - 44, M + h - 48), sub, fS, HUESO, "rm", 255 * _eo((dt - mk[1] - .3) / .3))
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


# ====================================================================== 29-dic-2026, cod_prohibidos (R48): el sitio donde no te dejan entrar
def _clip_o_foto(ruta, ini=0.0, foco=(.5, .5), luz=1.0):
    """Devuelve cuadro(t) → RGB 1920×1080 de una imagen o un video (para las piezas a pantalla completa)."""
    import mg_expediente as X
    m = X._Material(ruta, ini, luz, foco)
    return m.cuadro


def limite(titulo="ZONA PROHIBIDA", cuenta=10, orden="REGRESA AL ÁREA DE COMBATE", sub=None):
    """FUERA DEL ÁREA DE COMBATE (1920×1080, x=.5 y=.5; el clip se ve debajo): borde rojo con estática que late, banda negra con la orden
    y la cuenta atrás. marca 0 = salta la alarma; marca 1 = la cuenta llega a cero, se congela y la banda pasa a `titulo` (+ `sub`)."""
    W, H = 1920, 1080
    fO, fN = ajustar(orden, "b", 84, 1200, peso="Bold Condensed"), fuente("b", 190, "Bold Condensed")
    fT, fS = ajustar(titulo, "b", 128, 1500, peso="Bold Condensed"), fuente("b", 56, "SemiBold Condensed")
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    bx = np.minimum(xx, W / 4 - xx) / (W / 4)
    by = np.minimum(yy, H / 4 - yy) / (H / 4)
    borde = np.clip(1 - np.minimum(bx * 1.6, by) / .17, 0, 1) ** 1.6
    rng = np.random.default_rng(141)
    ruido = [rng.random((H // 8, W // 8)).astype(np.float32) for _ in range(6)]

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.1, paso=2.2)
        t = dt - mk[0]
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if t < 0:
            return _bgra(im, 0)
        a = _eo(t / .2)
        fin = _eo((dt - mk[1]) / .25) if dt > mk[1] else 0.0
        late = .72 + .28 * math.cos(t * 7.5) if not fin else 1.0
        r = np.repeat(np.repeat(ruido[int(dt * 15) % 6], 2, 0), 2, 1)[:H // 4, :W // 4]
        m = np.clip(borde * (.62 + .55 * r) * late, 0, 1)
        capa = np.zeros((H // 4, W // 4, 4), np.uint8)
        capa[..., 0], capa[..., 1], capa[..., 2] = 200, (26 * r).astype(np.uint8), (20 * r).astype(np.uint8)
        capa[..., 3] = (m * 235 * a).astype(np.uint8)
        im = Image.fromarray(capa, "RGBA").resize((W, H), Image.BILINEAR)
        d = ImageDraw.Draw(im)
        alto = int(118 + 40 * fin)
        yc = 300
        d.rectangle((0, yc - alto * a, W, yc + alto * a), fill=OSCURO + (int(236 * a),))
        for k in range(-1, 26):                                          # franjas de peligro que corren arriba y abajo
            x = k * 84 + (dt * 60) % 84
            for y0 in (yc - alto, yc + alto - 20):
                d.polygon([(x, y0 + 20), (x + 42, y0 + 20), (x + 62, y0), (x + 20, y0)], fill=(ROJO if fin else AMBAR) + (int(255 * a),))
        if not fin:
            n = max(0, cuenta - int(max(0.0, t) / max(.3, mk[1] - mk[0]) * (cuenta + .001)))
            u = (max(0.0, t) / max(.3, mk[1] - mk[0]) * cuenta) % 1
            _txt(d, (130, yc), orden, fO, BLANCO, "lm", 255 * a)
            _txt(d, (W - 230, yc - 4), str(n), fN, ROJO if n <= 3 else AMBAR, "mm", 255 * a * (1 - .35 * u))
        else:
            dx = 14 * math.sin(dt * 90) * max(0, 1 - (dt - mk[1]) / .25)
            _txt(d, (W / 2 + dx, yc - (38 if sub else 0)), titulo, fT, ROJO, "mm", 255 * fin)
            if sub:
                _txt(d, (W / 2, yc + 72), sub, fS, BLANCO, "mm", 255 * fin)
        return _bgra(im, min(1, (dur - dt) / .3))
    return fn


def atraviesa(delante, detras, etiqueta, sub=None, ini=(0.0, 0.0), foco=(.5, .5), luz=(1.0, 1.0), aviso="COLISIÓN: DESACTIVADA"):
    """ATRAVESAR LA PARED (1920×1080, x=.5 y=.5): `delante` = lo que ves jugando (captura o clip); marca 0 = una línea de escaneo lo
    convierte en MALLA verde (bordes reales de esa imagen); marca 1 = la cámara cruza la malla y aparece `detras` (lo que hay del
    otro lado) con corchete, `etiqueta` y `sub`. Las dos imágenes tienen que ser REALES del mismo sitio."""
    import cv2
    W, H = 1920, 1080
    A, B = _clip_o_foto(delante, ini[0], foco, luz[0]), _clip_o_foto(detras, ini[1], foco, luz[1])
    fE, fS, fM = ajustar(etiqueta, "b", 84, 1500, peso="Bold Condensed"), fuente("b", 50, "SemiBold Condensed"), fuente("mb", 40)
    yy = np.arange(H, dtype=np.float32)[:, None]

    def malla(rgb):
        g = cv2.cvtColor(cv2.resize(rgb, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
        g = cv2.createCLAHE(3.0, (8, 8)).apply(g)
        e = cv2.dilate(cv2.Canny(cv2.GaussianBlur(g, (3, 3), 0), 45, 120), np.ones((2, 2), np.uint8))
        e = cv2.resize(e, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255
        out = np.zeros((H, W, 3), np.float32)
        out[...] = (5, 14, 11)
        out[::54, :] += (4, 22, 14)
        out[:, ::54] += (4, 22, 14)
        return out + e[..., None] * np.float32([120, 255, 150])

    def fn(dt, dur, marcas):
        mk = _llena(marcas, 2, t0=.6, paso=1.6)
        cruza = _eo((dt - mk[1]) / .8) if dt > mk[1] else 0.0
        esc = max(0.0, min(1.0, (dt - mk[0]) / max(.35, min(.9, mk[1] - mk[0]))))
        if cruza < 1:
            z = 1 + .03 * dt + 1.1 * cruza ** 2
            a = np.asarray(A(dt, z, foco), np.uint8)
            base = a.astype(np.float32)
            if esc > 0:
                ml = malla(a)
                y = esc * (H + 60) - 30
                k = np.clip((y - yy) / 26, 0, 1)[..., None]
                base = base * (1 - k) + ml * k
                base += np.exp(-((yy - y) / 9) ** 2)[..., None] * np.float32([150, 255, 180]) * (1 if esc < 1 else 0)
        if cruza > 0:
            b = np.asarray(B(max(0.0, dt - mk[1]), 1.14 - .14 * cruza + .012 * max(0.0, dt - mk[1]), foco), np.float32)
            base = b if cruza >= 1 else base * (1 - cruza) + b * cruza
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        if esc > .15 and dt < mk[1] + .5:
            al = 255 * min(1, (mk[1] + .5 - dt) / .3)
            w = _ancho(aviso, fM) + 60
            d.rectangle((60, 60, 60 + w, 136), fill=OSCURO + (int(.94 * al),))
            _txt(d, (90, 98), aviso, fM, VERDE, "lm", al * (1 if (dt * 3) % 1 < .75 else .5))
        t = dt - mk[1] - .65
        if t > 0:
            u = _eo(t / .3)
            _escuadras(d, 90, 70, W - 90, H - 250, 255 * u, L=110, color=VERDE, ancho=8)
            tw, th = max(_ancho(etiqueta, fE), _ancho(sub or "", fS)) + 100, 184 if sub else 122
            x0, y0 = 90, H - 250 - th - 10
            d.rectangle((x0, y0, x0 + tw * u, y0 + th), fill=OSCURO + (int(242 * u),))
            d.rectangle((x0, y0, x0 + 14, y0 + th), fill=VERDE + (int(255 * u),))
            if u > .6:
                _txt(d, (x0 + 52, y0 + 62), etiqueta, fE, BLANCO, "lm", 255 * u)
                if sub:
                    _txt(d, (x0 + 52, y0 + 140), sub, fS, AMBAR, "lm", 255 * u)
        im.alpha_composite(capa)
        return _bgra(im, min(_eo(dt / .15), (dur - dt) / .25))
    return fn


def corte(capas, titulo="CORTE DEL MAPA", foco=-1, sello="NO DEBERÍAS ESTAR AQUÍ", w=1180, h=760):
    """CORTE DEL SUELO: columna de capas de arriba abajo (`capas` = [(nombre, nota)]); una sonda baja una capa por marca; al llegar a
    `foco` esa capa se enciende en rojo; la marca n estampa `sello`. Es un esquema: no pone metros ni escalas inventadas."""
    n = len(capas)
    foco = foco % n
    fT = ajustar(titulo, "b", 58, w - 100, peso="Bold Condensed")
    fC, fN = fuente("b", 56, "Bold Condensed"), fuente("b", 40, "SemiBold Condensed")
    base, M = _cristal(w, h, alfa=.95)
    y0, alto = M + 110, (h - 150) / n
    tonos = [(74, 84, 70), (58, 60, 62), (40, 36, 34), (28, 26, 30), (20, 18, 22)]
    rng = np.random.default_rng(7)
    motas = [(rng.random(), rng.random(), rng.integers(2, 6)) for _ in range(26 * n)]

    def fn(dt, dur, marcas):
        mk = _llena(marcas, n + 1, t0=.4, paso=.9)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        _escuadras(d, M, M, M + w, M + h, 230 * a)
        _txt(d, (M + 44, M + 56), titulo, fT, AMBAR, "lm", 255 * a)
        llega = [_eo((dt - m) / .35) if dt > m else 0.0 for m in mk]
        prof = sum(llega[:n]) - .5
        for i, (nom, nota) in enumerate(capas):
            y, v = y0 + i * alto, llega[i]
            col = tonos[min(i, len(tonos) - 1)]
            if i == foco and v:
                col = tuple(int(c + (r - c) * .55 * v) for c, r in zip(col, (150, 26, 22)))
            d.rectangle((M + 190, y + 4, M + w - 40, y + alto - 4), fill=col + (int(255 * a * (.45 + .55 * v)),))
            for mx, my, r in motas[i * 26:(i + 1) * 26]:
                px, py = M + 200 + mx * (w - 260), y + 12 + my * (alto - 26)
                d.ellipse((px, py, px + r, py + r), fill=(255, 255, 255, 26))
            if v:
                yc = y + alto / 2
                if i == foco:
                    b = .6 + .4 * math.sin(dt * 7)
                    d.rectangle((M + 190, y + 4, M + w - 40, y + alto - 4), outline=ROJO + (int(255 * v * b),), width=8)
                _txt(d, (M + 230, yc - (26 if nota else 0)), nom, fC, BLANCO, "lm", 255 * v)
                if nota:
                    _txt(d, (M + 230, yc + 32), nota, fN, AMBAR if i == foco else HUESO, "lm", 255 * v)
        x = M + 110                                                       # la sonda
        yf = y0 + max(0.0, prof + .5) * alto - alto / 2
        yf = max(y0 - 6, yf)
        d.line([(x, y0 - 6), (x, yf)], fill=VERDE + (int(255 * a),), width=8)
        for k in range(3):
            q = ((dt * 1.6 + k / 3) % 1)
            d.ellipse((x - 18 - 34 * q, yf - 18 - 34 * q, x + 18 + 34 * q, yf + 18 + 34 * q), outline=VERDE + (int(200 * (1 - q) * a),), width=4)
        d.ellipse((x - 18, yf - 18, x + 18, yf + 18), fill=VERDE + (int(255 * a),))
        if llega[n] and sello:
            _estampa(capa, sello, M + w * .74, y0 + alto * (foco + .5), llega[n], tam=58, giro=-7)
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn


def acceso(lugar, motivo="", intentos=2, concedido=None, w=1160, h=460):
    """LECTOR DE TARJETA: la tarjeta «EXPEDIENTE 141» pasa por la ranura; marca 0 = ACCESO DENEGADO (rojo, sacude) y repite hasta
    `intentos`; con `concedido`, la marca `intentos` lo pone en verde con ese texto."""
    fL = ajustar(lugar, "b", 66, w - 470, peso="Bold Condensed")
    fE = fuente("b", 74, "Bold Condensed")
    fS = ajustar(motivo or " ", "b", 44, w - 470, peso="SemiBold Condensed")
    fC, fM = fuente("b", 34, "Bold Condensed"), fuente("mb", 40)
    base, M = _cristal(w, h, alfa=.95)

    def fn(dt, dur, marcas):
        mk = _llena(marcas, intentos + (1 if concedido else 0), t0=.7, paso=1.1)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        idx = sum(1 for m in mk if dt >= m) - 1
        ok = bool(concedido) and idx >= intentos
        col = VERDE if ok else ROJO if idx >= 0 else AMBAR
        t = dt - mk[idx] if idx >= 0 else 9
        sac = 12 * math.sin(t * 60) * max(0, 1 - t / .3) if idx >= 0 and not ok else 0
        _escuadras(d, M, M, M + w, M + h, 235 * a, color=col)
        lx, ly = M + 60, M + 60                                           # el lector
        d.rounded_rectangle((lx, ly, lx + 270, ly + h - 120), 18, fill=(30, 34, 36, int(255 * a)), outline=(96, 104, 108, int(255 * a)), width=4)
        d.rectangle((lx + 122, ly + 18, lx + 148, ly + h - 138), fill=(0, 0, 0, int(255 * a)))
        for r, al in ((30, 70), (18, 255)):
            d.ellipse((lx + 216 - r, ly + 46 - r, lx + 216 + r, ly + 46 + r), fill=col + (int(al * a),))
        sig = next((m for m in mk if dt < m), None)                       # la tarjeta baja por la ranura y llega en la marca
        if sig is not None and sig - dt < .7:
            u = 1 - (sig - dt) / .7
            cy = ly - 30 + u * (h - 230)
            d.rounded_rectangle((lx + 26, cy, lx + 136, cy + 170), 10, fill=(222, 216, 198, 255), outline=(60, 60, 58, 255), width=3)
            d.rectangle((lx + 26, cy + 20, lx + 136, cy + 52), fill=ROJO + (255,))
            _txt(d, (lx + 81, cy + 36), "141", fC, BLANCO, "mm", 255)
            for k in range(3):
                d.line([(lx + 40, cy + 84 + k * 24), (lx + 122, cy + 84 + k * 24)], fill=(90, 90, 86, 255), width=5)
        x = M + 390 + sac
        _txt(d, (x, M + 96), lugar, fL, BLANCO, "lm", 255 * a)
        txt = concedido if ok else "ACCESO DENEGADO" if idx >= 0 else "LEYENDO…"
        f2 = ajustar(txt, "b", 92, w - 470, peso="Bold Condensed")
        d.rectangle((x - 14, M + 170, M + w - 40 + sac, M + 290), fill=col + (int((50 if idx < 0 else 225) * a),))
        _txt(d, (x + 14, M + 230), txt, f2, BLANCO if not ok else OSCURO, "lm", 255 * a)
        if motivo and idx >= 0:
            _txt(d, (x, M + 346), motivo, fS, HUESO, "lm", 255 * _eo((dt - mk[0] - .2) / .3))
        if idx >= 0 and not ok:
            _txt(d, (x, M + h - 46), f"INTENTO {idx + 1}", fM, AMBAR, "lm", 255 * a)
        im.alpha_composite(capa)
        return _salida(im, dt, dur)
    return fn
