# -*- coding: utf-8 -*-
"""MOTION GRAPHICS TRANSLÚCIDOS con la interfaz del PIP-BOY de FALLOUT 4 (Radio Yermo; primer uso `fo_nunca_f4`, 17-nov-2026).
Regla de canal: fichas translúcidas con la interfaz del juego, nunca carteles opacos que tapen el video.
Copiado de capturas REALES del Fallout 4 en español (`nucleo/datos/ref_fo/`, gameplay de AdayCanarioWTF):
  - verde fósforo medido en pantalla (33, 238, 39) sobre paneles verde oscuro translúcidos (`special_registro_es.jpg`);
  - cabecera con su línea larga y escuadras abajo («FORMULARIO DE REGISTRO»), fila elegida = barra verde llena con texto oscuro;
  - pestañas del Pip-Boy EST · INV · DATOS · MAPA · RADIO, objetivos con ✓ apagado (`pipboy_datos_es.jpg`);
  - cajitas de estadísticas «PS / Rads / Peso / Valor» (`trueque_stats_es.jpg`);
  - V.A.T.S.: porcentajes en corchetes, barra CRÍT, PS y PA abajo; nombre del enemigo en ROJO con su barra (`vats_es.jpg`);
  - «+1 RAD.» con el trébol de radiación junto a la barra de PS (`hud_rad_es.jpg`); botín con COGER / TRANSFERIR (`botin_es.jpg`).
Letra: Bahnschrift condensada (el juego usa una sans condensada parecida); terminal RobCo en Consolas.
    import mg_fo as F
  puesto(num, titulo, sub, total)       entrada de puesto como fila elegida de DATOS > MISIONES (objetivo con casilla debajo)
  ficha(nombre, filas, texto, cab)      cajitas de estadísticas del Pip-Boy (`filas` = [(etiqueta, valor)]) + descripción
  objetivo(texto, sub, hecho)           objetivo de misión del HUD; con `hecho` la casilla se marca ✓ en la 1.ª marca y se apaga
  special(valores, foco, cambios)       FORMULARIO DE REGISTRO: S.P.E.C.I.A.L. con flechas; `cambios` = [(stat, nuevo)] uno por marca
  terminal(lineas, titulo)              terminal RobCo: líneas que se teclean con cursor ▮ (una línea por marca si hay marcas)
  vats(partes, crit)                    V.A.T.S.: corchetes con % que aparecen (marca por parte), barra CRÍT que se llena
  enemigo(nombre, vida, a)              nombre del enemigo en rojo con su barra que baja de `vida` a `a` (fracciones 0-1)
  rads(n, ps)                           «+N RAD.» con trébol que late y la barra de PS que se come en rojo por la derecha
  radio(emisoras, activa, texto)        pestaña RADIO: lista de emisoras con la activa elegida y la onda que vibra (Radio Yermo)
  botin(titulo, objetos, elegido)       ventana de botín (COGER / TRANSFERIR); los objetos entran uno por marca
  aviso(texto, sub)                     aviso del HUD arriba a la izquierda (objeto añadido, compañero, ubicación descubierta)
  rejilla(titulo, n, encendidas, remate)  rejilla de 100 cuadritos (de cada 100…, porcentajes) en verde fósforo
  contador(valor, unidad, titulo)       cifra que rueda en monoespaciada (chapas, daño, rads)
  pegatina(ruta, titulo, tam)           imagen REAL con borde blanco (mg_tes) y placa verde Pip-Boy
  anios(hitos, titulo, foco)            (30-nov) línea de tiempo: hitos (año, texto) a la misma distancia, «+N AÑOS» entre ellos
  antes_despues(nombre, antes, despues) (30-nov) REGISTRO de dos columnas: lo de FO3 se tacha y se escribe lo de FO4 + «ACTUALIZADO»
  holocinta(titulo, lineas, autor)      (30-nov) reproductor de holocinta: onda, progreso y transcripción línea a línea
  escala(nombre, etiquetas, de, a, sello)  (3-dic) DATOS > REPUTACIÓN hecha regla: el cursor va de `de` a `a` en la 1.ª marca y el sello cae en la 2.ª
  tragaperras(titulo, opciones, resultado) (3-dic) tres rodillos de un casino del Strip que paran uno por uno
  divisas(titulo, monedas)              (3-dic) chapas / dólar RNC / denario con barra de valor que se desploma («SIN VALOR»)
  visiones(cartas, grieta)              (9-dic) naipes de la vidente que giran uno por marca (emblema + visión); uno se agrieta
  palabras_prohibidas(palabras, objetos) (9-dic) terminal que escanea N episodios: cada palabra = 0, sello NUNCA DICHO + inventario
  matriz_finales(filas, columnas, valores, quedan)  (9-dic) tabla final × pregunta con ✓/✗; tacha las filas que no encajan
  hermanos(a, b, enlace, revela, onda)  (9-dic) dos fichas enlazadas; una se revela SYNTH (glitch) y/o una onda de voz común
  tamanos(titulo, figuras, nota)        (10-dic) criaturas recortadas a escala sobre una regla; la normal en silueta verde, cota «×2»
  interruptor(con, sin, rasgo)          (10-dic) casilla del rasgo YERMO SALVAJE que se marca y enciende CON / tacha SIN
  brujula(conocidas, oculta)            (10-dic) barra de brújula del HUD que gira; donde no hay marcador late un «?» rojo
  ramas(origen, opciones)               (10-dic) árbol de consecuencias: una decisión y sus ramas con foto (vivas / apagadas)
  consola(lineas, sello, cab)           (19-dic) consola de comandos de Bethesda que teclea `player.additem …` y responde; sello SOLO CONSOLA
  desborde(titulo, normal, raro)        (19-dic) FUERA DE ESCALA: barra del arma normal vs la rara que revienta la regla (×N)
  cadencia(nombre, por_s, normal)       (19-dic) UN SEGUNDO A CÁMARA LENTA: cabezal que barre 1 s y marca cada disparo
  ventana(titulo, accion, quien)        (19-dic) OPORTUNIDAD ÚNICA: ventana de tiempo que se cierra (éxito o DESAPARECIDO)
  (3-dic) antes_despues(…, alfa=.93) sobre cielo blanco; objetivo con panel .70 y aviso con sombra oscura difusa (se leían mal sobre fondo claro)
Entrada de cada panel = ENCENDIDO DE CRT (franja que se abre en vertical con parpadeo de fósforo); salida con apagón corto.
Probar SIEMPRE con una hoja de cuadros (`_prueba_mg.py` del video) y en `FAB_FX_FINAL=1 fab.py <v> fx hoja` antes del render.
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

VERDE = (40, 255, 70)          # fósforo (texto y barras); medido (33, 238, 39) en la barra elegida
VERDE_T = (120, 235, 120)      # texto secundario
APAGADO = (52, 120, 58)        # objetivos hechos / pestañas no elegidas
APAGADO_LEE = (110, 190, 115)   # objetivo hecho: apagado pero legible (9-dic, fo_commonwealth_despues: el verde oscuro no se leía)
TACHADO = (125, 185, 128)       # filas tachadas de matriz_finales: legibles bajo la raya roja
FONDO = (6, 28, 10)            # panel (verde muy oscuro, translúcido)
OSCURO = (4, 16, 6)            # texto sobre barra elegida
ROJO = (236, 98, 74)           # nombre del enemigo, rads
BLANCO = (238, 244, 232)
_fc = {}
_D = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
_F = {"b": "C:/Windows/Fonts/bahnschrift.ttf", "m": "C:/Windows/Fonts/consola.ttf", "mb": "C:/Windows/Fonts/consolab.ttf"}


def fuente(estilo, tam, peso=None):
    """«b» Bahnschrift (peso 'SemiBold Condensed' por defecto), «m»/«mb» Consolas."""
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


def _eo(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def _bgra(im, alfa=1.0):
    a = np.array(im)
    if alfa < 1:
        a[..., 3] = (a[..., 3] * max(0.0, alfa)).astype(np.uint8)
    return a[..., [2, 1, 0, 3]].copy()


def _ancho(s, f):
    return _D.textlength(s.replace("*", ""), font=f)


def ajustar(s, estilo, tam, ancho, minimo=14, peso=None):
    while tam > minimo and _ancho(s, fuente(estilo, tam, peso)) > ancho:
        tam -= 1
    return fuente(estilo, tam, peso)


def _partir(s, f, ancho):
    out, cur = [], ""
    for w in s.split():
        p = (cur + " " + w).strip()
        if _ancho(p, f) <= ancho or not cur:
            cur = p
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def caja(s, estilo, tam, ancho, max_lineas=6, interlinea=1.28, minimo=18, peso=None):
    while True:
        f = fuente(estilo, tam, peso)
        ls = _partir(s, f, ancho)
        if (len(ls) <= max_lineas and max(_ancho(x, f) for x in ls) <= ancho) or tam <= minimo:
            return f, ls, tam * interlinea
        tam -= 1


def _txt(d, xy, s, f, color, ancla="la", alfa=255, brillo=True):
    a = int(max(0, min(255, alfa)))
    if a <= 0 or not s:
        return
    if brillo:                                             # sombra oscura para leerse sobre gameplay claro
        d.text((xy[0] + 2, xy[1] + 2), s, font=f, fill=(0, 10, 0, int(a * .7)), anchor=ancla)
    d.text(xy, s, font=f, fill=tuple(color) + (a,), anchor=ancla)


def _rica(d, x, y, s, f, color, resalte, alfa, ancla="l", hasta=None):
    """Línea con *resaltado* (en blanco-verde brillante); `hasta` = letras visibles (máquina de escribir)."""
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


def _panel(w, h, M=36, alfa=.74):   # .50 → .74 (fo_yermo_capital 30-nov: sobre fondos claros no se leía)
    """Panel verde oscuro translúcido de borde difuminado con líneas de barrido tenues (como el FORMULARIO DE REGISTRO)."""
    im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rectangle((M, M, M + w, M + h), fill=int(255 * alfa))
    m = m.filter(ImageFilter.GaussianBlur(6))
    capa = Image.new("RGBA", im.size, FONDO + (255,))
    capa.putalpha(m)
    im.alpha_composite(capa)
    d = ImageDraw.Draw(im)
    for y in range(M + 3, M + h, 3):
        d.line([(M, y), (M + w, y)], fill=VERDE + (9,))
    return im, M


def _cabecera(d, x0, y, x1, texto, f, alfa=255, u=1.0, engrane=True):
    """Título del panel con la línea larga a su derecha y el remate a la izquierda (estilo «FORMULARIO DE REGISTRO»)."""
    a = int(alfa)
    tw = _ancho(texto, f)
    d.line([(x0, y + 22), (x0, y + 6), (x0 + 30, y + 6)], fill=VERDE + (a,), width=3)
    _txt(d, (x0 + 42, y + 6), texto, f, VERDE, "lm", a)
    xa = x0 + 54 + tw
    xb = xa + (x1 - xa) * u
    d.line([(xa, y + 6), (xb, y + 6)], fill=VERDE + (a,), width=3)
    if engrane and u > .98:                                  # el engrane del Refugio al final de la línea
        cx, cy = x1 - 34, y + 6
        d.ellipse((cx - 13, cy - 13, cx + 13, cy + 13), outline=VERDE + (a,), width=4)
        d.ellipse((cx - 5, cy - 5, cx + 5, cy + 5), fill=VERDE + (a,))
        for s in (-1, 1):
            d.rectangle((cx + s * 15 - 6, cy - 3, cx + s * 15 + 6, cy + 3), fill=VERDE + (a,))
    d.line([(x1, y + 6), (x1, y + 22)], fill=VERDE + (a,), width=3)


def _pie(d, x0, y, x1, alfa=255):
    """Línea inferior con escuadras (el cierre del panel)."""
    a = int(alfa)
    d.line([(x0, y - 14), (x0, y), (x1, y), (x1, y - 14)], fill=VERDE + (a,), width=3)


def _crt(im, dt, dur, abre=.30, cierra=.28):
    """Encendido de CRT: franja horizontal que se abre en vertical + parpadeo de fósforo; apagón al salir."""
    W, H = im.size
    u = _eo(dt / abre)
    if u < 1:
        h = max(2, int(H * (.04 + .96 * u)))
        p = im.resize((W, h), Image.BICUBIC)
        out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        out.alpha_composite(p, (0, (H - h) // 2))
        im = out
    q = dur - dt
    if q < cierra:                                        # apagón: se aplasta y se desvanece
        v = max(.02, q / cierra)
        h = max(2, int(H * v))
        p = im.resize((W, h), Image.BICUBIC)
        out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        out.alpha_composite(p, (0, (H - h) // 2))
        im = out
    parp = .55 if (.10 < dt < .14 or .22 < dt < .25) else 1.0
    return _bgra(im, min(1.0, _eo(dt / .12)) * parp * min(1.0, max(0.0, q / .12) + .0001 if q < .12 else 1.0))


def _cursor(dt):
    return (dt * 2.4) % 1 < .55


def _marca_t(marcas, i, defecto):
    return marcas[i] if marcas and len(marcas) > i else defecto


# ------------------------------------------------------------------ puesto = fila elegida de DATOS > MISIONES
def puesto(num, titulo, sub=None, total=15, cab="NUNCA LO HAGAS", w=1240):
    """Entrada de cada puesto como el Pip-Boy en DATOS > MISIONES: pestañas arriba (DATOS encendida), «Nº 15/15» y el
    título en la BARRA ELEGIDA (verde llena, texto oscuro) que barre de izquierda a derecha; `sub` = objetivo con casilla."""
    ft = ajustar(titulo, "b", 64, w - 170, peso="Bold Condensed")
    fs = ajustar(sub or "", "b", 36, w - 170)
    fp = fuente("b", 30, "Bold Condensed")
    fn_ = fuente("mb", 34)
    h = 300 if sub else 236
    pest = ["EST", "INV", "DATOS", "MAPA", "RADIO"]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 26, M + w - 26
        # pestañas
        paso = (x1 - x0 - 120) / 4
        for k, p in enumerate(pest):
            cx = x0 + 60 + k * paso
            on = p == "DATOS"
            _txt(d, (cx, M + 34), p, fp, VERDE if on else APAGADO, "mm", 255 * _eo((dt - .05 * k) / .2))
            if on:
                tw = _ancho(p, fp) / 2 + 10
                d.line([(cx - tw, M + 54), (cx - tw, M + 16), (cx - tw + 8, M + 16)], fill=VERDE + (255,), width=2)
                d.line([(cx + tw, M + 54), (cx + tw, M + 16), (cx + tw - 8, M + 16)], fill=VERDE + (255,), width=2)
        d.line([(x0, M + 54), (x1, M + 54)], fill=VERDE + (int(200 * _eo(dt / .3)),), width=2)
        # número
        lab = f"{cab}  ·  Nº {num:02d}/{total}"
        vis = lab[:int(max(0, (dt - .15) * 60))]
        _txt(d, (x0 + 8, M + 92), vis + ("_" if _cursor(dt) and len(vis) < len(lab) else ""), fn_, VERDE, "lm", 255)
        # barra elegida que barre
        u = _eo((dt - .35) / .45)
        yb = M + 128
        bh = 84
        if u > 0:
            d.rectangle((x0, yb, x0 + (x1 - x0) * u, yb + bh), fill=VERDE + (235,))
            d.polygon([(x0 + (x1 - x0) * u, yb), (x0 + (x1 - x0) * u + 26 * u, yb + bh / 2), (x0 + (x1 - x0) * u, yb + bh)],
                      fill=VERDE + (235,))
        if u > .55:
            d.rectangle((x0 + 18, yb + bh / 2 - 7, x0 + 32, yb + bh / 2 + 7), fill=OSCURO + (255,))
            d.text((x0 + 50, yb + bh / 2), titulo, font=ft, fill=OSCURO + (int(255 * _eo((u - .55) / .3)),), anchor="lm")
        if sub:
            k2 = _eo((dt - .9) / .3)
            ys = yb + bh + 46
            d.rectangle((x0 + 22, ys - 13, x0 + 48, ys + 13), outline=VERDE + (int(255 * k2),), width=3)
            vis2 = sub[:int(max(0, (dt - .95) * 55))]
            _txt(d, (x0 + 70, ys), vis2, fs, VERDE_T, "lm", 255 * k2)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ ficha = cajitas de estadísticas
def ficha(nombre, filas=(), texto=None, cab=None, w=760):
    """Panel de objeto del Pip-Boy: cabecera con línea («cab» o el nombre), nombre grande, cajitas oscuras con
    etiqueta a la izquierda y cifra a la derecha (como «PS 35 / Rads 10 / Peso 0.5 / Valor 18»), y la descripción que
    se escribe. Las cajitas entran una a una (o una por marca). *x* resalta."""
    in_w = w - 2 * 34
    fc = fuente("b", 30, "Bold Condensed")
    fnm = ajustar(nombre, "b", 54, in_w, peso="Bold Condensed")
    fr = fuente("b", 36)
    fx, ls, lh = (caja(texto, "b", 32, in_w, max_lineas=5) if texto else (None, [], 0))
    fh = 54
    h = int(64 + 70 + len(filas) * (fh + 6) + (22 + lh * len(ls) if ls else 0) + 40)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, (cab or "INV").upper(), fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 14, M + 92), nombre, fnm, VERDE, "lm", 255 * _eo((dt - .15) / .3))
        y = M + 132
        for k, (et, val) in enumerate(filas):
            t0 = _marca_t(marcas, k, .35 + .18 * k)
            u = _eo((dt - t0) / .25)
            if u > 0:
                d.rectangle((x0 + 14, y, x0 + 14 + (in_w - 28) * u, y + fh), fill=(10, 52, 16, int(215 * u)))
                _txt(d, (x0 + 30, y + fh / 2), et, fr, VERDE, "lm", 255 * u)
                _txt(d, (x1 - 30, y + fh / 2), str(val), fr, BLANCO if u > .9 and dt - t0 < .5 else VERDE, "rm", 255 * u)
            y += fh + 6
        if ls:
            y += 22 + lh / 2
            t0 = .5 + .18 * len(filas)
            quedan = max(0.0, (dt - t0) * 70)
            for ln in ls:
                _rica(d, x0 + 14, y, ln, fx, VERDE_T, BLANCO, 255, "l", hasta=quedan)
                quedan -= len(ln.replace("*", ""))
                y += lh
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ objetivo del HUD
def objetivo(texto, sub=None, hecho=False, cab="MISIONES", w=820):
    """Objetivo de misión (como la lista de DATOS): casilla + texto; con `hecho` la casilla recibe el ✓ en la 1.ª marca
    (o al 65 %) y el texto se APAGA, como los objetivos cumplidos del Pip-Boy."""
    f = ajustar(texto, "b", 40, w - 130)
    fs = ajustar(sub or "", "b", 30, w - 130)
    fc = fuente("b", 28, "Bold Condensed")
    h = 150 if sub else 112

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.86)   # .42 → .70 → .86 (fo_mojave_despues 3-dic: sobre cielo claro, beige o el holograma verde de House no se leía)
        d = ImageDraw.Draw(im)
        x0 = M + 20
        _txt(d, (x0, M + 22), cab, fc, VERDE, "lm", 255 * _eo(dt / .25))
        t_ok = _marca_t(marcas, 0, dur * .65) if hecho else 1e9
        ok = _eo((dt - t_ok) / .25)
        col = tuple(int(VERDE_T[i] * (1 - ok) + APAGADO_LEE[i] * ok) for i in range(3))
        y = M + 70
        d.rectangle((x0 + 4, y - 14, x0 + 32, y + 14), outline=VERDE + (255,), width=3)
        if ok > 0:
            d.line([(x0 + 8, y), (x0 + 16, y + 10), (x0 + 16 + 22 * ok, y - 16 * ok)], fill=VERDE + (255,), width=5)
        vis = texto[:int(max(0, (dt - .2) * 60))]
        _txt(d, (x0 + 52, y), vis, f, col, "lm", 255)
        if sub:
            _txt(d, (x0 + 52, y + 44), sub, fs, APAGADO if ok > .5 else VERDE_T, "lm", 255 * _eo((dt - .5) / .3))
        return _crt(im, dt, dur, abre=.22)
    return fn


# ------------------------------------------------------------------ S.P.E.C.I.A.L.
_SPECIAL = ["Fuerza", "Percepción", "Resistencia", "Carisma", "Inteligencia", "Agilidad", "Suerte"]


def special(valores, foco=None, cambios=(), titulo="FORMULARIO DE REGISTRO", nota=None, w=820):
    """El FORMULARIO DE REGISTRO del Refugio 111: las siete estadísticas con ◀ n ▶; `foco` (nombre) en barra elegida;
    `cambios` = [(nombre, nuevo_valor)] uno por marca: la cifra rueda y parpadea. `nota` = texto abajo."""
    fc = fuente("b", 32, "Bold Condensed")
    fr = fuente("b", 40)
    fnota = None
    ls, lh = [], 0
    if nota:
        fnota, ls, lh = caja(nota, "b", 30, w - 80, max_lineas=3)
    fila = 58
    h = int(80 + 7 * fila + 30 + (lh * len(ls) + 20 if ls else 0))

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo, fc, 255, _eo(dt / .45))
        val = dict(zip(_SPECIAL, valores))
        cambio_t = {}
        for k, (nom, nuevo) in enumerate(cambios):
            t0 = _marca_t(marcas, k, .8 + .7 * k)
            if dt >= t0:
                val[nom] = nuevo
                cambio_t[nom] = t0
        y = M + 80
        for k, nom in enumerate(_SPECIAL):
            u = _eo((dt - .2 - .06 * k) / .25)
            yc = y + fila / 2
            elegido = nom == foco or (nom in cambio_t and dt - cambio_t[nom] < .9)
            if elegido and u > 0:
                d.rectangle((x0 + 14, y + 4, x1 - 14, y + fila - 4), fill=VERDE + (int(235 * u),))
            col = OSCURO if elegido else VERDE
            _txt(d, (x0 + 36, yc), nom, fr, col, "lm", 255 * u, brillo=not elegido)
            xv = x1 - 110
            v = val.get(nom, 1)
            fl = nom in cambio_t and dt - cambio_t[nom] < .5 and int(dt * 16) % 2 == 0
            _txt(d, (xv, yc), str(v), fr, BLANCO if fl and not elegido else col, "mm", 255 * u, brillo=not elegido)
            for s in (-1, 1):
                ax = xv + s * 56
                d.polygon([(ax - s * 8, yc - 12), (ax + s * 8, yc), (ax - s * 8, yc + 12)], fill=col + (int(255 * u),))
            y += fila
        if ls:
            y += 20 + lh / 2
            for ln in ls:
                _rica(d, x0 + 30, y, ln, fnota, VERDE_T, BLANCO, 255 * _eo((dt - .6) / .3))
                y += lh
        _pie(d, x0, M + h - 8, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ terminal RobCo
def terminal(lineas, titulo="ROBCO INDUSTRIES (TM) TERMLINK", w=1180, vel=46):
    """Terminal de RobCo: cabecera en mayúsculas, líneas que se TECLEAN letra a letra con el cursor ▮; con marcas, cada
    línea empieza en su marca. `>` al inicio de una línea = comando del jugador (brillante). *x* resalta."""
    f = fuente("m", 34)
    fb = fuente("mb", 34)
    lh = 46
    h = int(90 + lh * len(lineas) + 40)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.62)
        d = ImageDraw.Draw(im)
        x0 = M + 34
        cab = titulo[:int(max(0, dt * 70))]
        _txt(d, (x0, M + 40), cab, fb, VERDE, "lm", 255)
        y = M + 96
        ult = None
        for k, ln in enumerate(lineas):
            t0 = _marca_t(marcas, k, .45 + k * (len(lineas[k - 1]) / vel + .2 if k else 0))
            if k and not marcas:
                t0 = .45 + sum(len(lineas[j]) / vel + .2 for j in range(k))
            n = int(max(0, (dt - t0) * vel))
            if n <= 0:
                break
            vis = ln[:n]
            com = vis.startswith(">")
            _rica(d, x0, y, vis, fb if com else f, BLANCO if com else VERDE, BLANCO, 255)
            ult = (x0 + _ancho(vis, fb if com else f) + 6, y, n < len(ln))
            y += lh
        if ult and _cursor(dt):
            d.rectangle((ult[0], ult[1] - 17, ult[0] + 18, ult[1] + 17), fill=VERDE + (255,))
        return _crt(im, dt, dur, abre=.25)
    return fn


# ------------------------------------------------------------------ V.A.T.S.
def vats(partes, crit=.0, titulo=None, w=1100, h=760):
    """V.A.T.S. sobre el gameplay: `partes` = [(x, y, pct)] en fracciones del lienzo (cabeza arriba…); los corchetes
    aparecen uno por marca (o en cascada) con su porcentaje, el elegido (el mayor) en verde lleno; barra CRÍT que se llena
    hasta `crit` (0-1) abajo. `titulo` = nombre del enemigo en rojo arriba con su barra."""
    fp = fuente("b", 52, "Bold Condensed")
    fcr = fuente("b", 40, "Bold Condensed")
    ft = fuente("b", 44, "Bold Condensed")
    mejor = max(range(len(partes)), key=lambda i: partes[i][2]) if partes else -1

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if titulo:
            u = _eo(dt / .3)
            _txt(d, (w / 2, 40), titulo.upper(), ft, ROJO, "mm", 255 * u)
            d.rectangle((w / 2 - 160, 70, w / 2 + 160, 80), fill=(60, 14, 10, int(200 * u)))
            d.rectangle((w / 2 - 160, 70, w / 2 + 160, 80), fill=ROJO + (int(255 * u),))
        for k, (x, y, p) in enumerate(partes):
            t0 = _marca_t(marcas, k, .2 + .15 * k)
            u = _eo((dt - t0) / .22)
            if u <= 0:
                continue
            cx, cy = x * w, y * h
            s = f"{int(p)}"
            bw, bh = _ancho(s, fp) / 2 + 30, 40
            sc = 1.6 - .6 * u
            bw, bh = bw * sc, bh * sc
            a = int(255 * u)
            if k == mejor and dt - t0 > .4:
                d.rectangle((cx - bw + 6, cy - bh + 6, cx + bw - 6, cy + bh - 6), fill=VERDE + (int(70 + 40 * math.sin(dt * 7)),))
            for sx in (-1, 1):
                ex = cx + sx * bw
                d.line([(ex - sx * 14, cy - bh), (ex, cy - bh), (ex, cy + bh), (ex - sx * 14, cy + bh)], fill=VERDE + (a,), width=4)
            _txt(d, (cx, cy), s, fp, VERDE, "mm", a)
        if crit > 0:
            u = _eo((dt - .5) / 1.2) * crit
            y = h - 50
            _txt(d, (w / 2 - 250, y), "CRÍT", fcr, VERDE, "rm", 255 * _eo((dt - .4) / .3))
            d.rectangle((w / 2 - 230, y - 8, w / 2 - 230 + 500 * u, y + 8), fill=VERDE + (255,))
            d.rectangle((w / 2 - 230, y - 8, w / 2 + 270, y + 8), outline=VERDE + (110,), width=2)
        a = min(_eo(dt / .2), max(0.0, (dur - dt) / .3))
        return _bgra(im, a)
    return fn


# ------------------------------------------------------------------ nombre del enemigo con su barra
def enemigo(nombre, vida=1.0, a=None, sub=None, w=760):
    """Nombre del enemigo en ROJO con su barra de vida (como «KATE SONRISAS»); la barra baja de `vida` a `a` en la 1.ª
    marca (o al 40 %). Con `sub` (p. ej. «LEGENDARIO») una estrella y el texto debajo."""
    fnm = ajustar(nombre.upper(), "b", 56, w - 40, peso="Bold Condensed")
    fs = fuente("b", 30, "Bold Condensed")
    H = 150 if sub else 112

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        u = _eo(dt / .25)
        _txt(d, (w / 2, 34), nombre.upper(), fnm, ROJO, "mm", 255 * u)
        v = vida
        if a is not None:
            t0 = _marca_t(marcas, 0, dur * .4)
            k = _eo((dt - t0) / .5)
            v = vida + (a - vida) * k
        bx0, bx1, by = w / 2 - 230, w / 2 + 230, 70
        d.rectangle((bx0, by, bx1, by + 12), fill=(70, 18, 12, int(170 * u)))
        d.rectangle((bx0, by, bx0 + (bx1 - bx0) * max(0.0, v), by + 12), fill=ROJO + (int(255 * u),))
        if sub:
            sx = w / 2 - _ancho(sub.upper(), fs) / 2 - 26
            pts = [(sx + 13 * math.cos(math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else .45),
                    118 - 13 * math.sin(math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else .45)) for i in range(10)]
            d.polygon(pts, fill=ROJO + (int(255 * u),))
            _txt(d, (w / 2 + 10, 118), sub.upper(), fs, ROJO, "mm", 255 * u)
        return _bgra(im, min(u, max(0.0, (dur - dt) / .3)))
    return fn


# ------------------------------------------------------------------ radiación
def _trebol(d, cx, cy, r, color, a):
    for k in range(3):
        ang = -90 + k * 120
        d.pieslice((cx - r, cy - r, cx + r, cy + r), ang - 30, ang + 30, fill=color + (a,))
    d.ellipse((cx - r * .34, cy - r * .34, cx + r * .34, cy + r * .34), fill=(0, 0, 0, a))
    d.ellipse((cx - r * .22, cy - r * .22, cx + r * .22, cy + r * .22), fill=color + (a,))


def rads(n, ps=1.0, come=.35, titulo=None, w=900):
    """«+N RAD.» del HUD con el trébol que late, y la barra de PS (verde) que se COME EN ROJO desde la derecha hasta dejar
    `ps - come`; `n` rueda desde 0. `titulo` (opcional) arriba en verde."""
    fr = fuente("b", 64, "Bold Condensed")
    fps_ = fuente("b", 44, "Bold Condensed")
    ft = fuente("b", 34, "Bold Condensed")
    H = 230 if titulo else 180

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        y0 = 50 if titulo else 0
        if titulo:
            _txt(d, (40, 26), titulo.upper(), ft, VERDE, "lm", 255 * _eo(dt / .3))
        k = _eo((dt - .1) / 1.1)
        val = int(round(n * k))
        late = 1 + .12 * max(0.0, math.sin(dt * 9)) * (1 if k < 1 else .4)
        _txt(d, (w - 150, y0 + 52), f"+{val} RAD.", fr, ROJO, "rm", 255 * _eo(dt / .2))
        _trebol(d, w - 80, y0 + 52, 34 * late, ROJO, int(255 * _eo(dt / .2)))
        by = y0 + 120
        _txt(d, (40, by), "PS", fps_, VERDE, "lm", 255)
        x0, x1 = 110, w - 60
        d.rectangle((x0, by - 10, x1, by + 10), fill=(10, 40, 14, 180))
        verde_hasta = x0 + (x1 - x0) * (ps - come * k)
        d.rectangle((x0, by - 10, x0 + (x1 - x0) * ps, by + 10), fill=ROJO + (255,))
        d.rectangle((x0, by - 10, verde_hasta, by + 10), fill=VERDE + (255,))
        return _bgra(im, min(_eo(dt / .2), max(0.0, (dur - dt) / .3)))
    return fn


# ------------------------------------------------------------------ RADIO (la identidad del canal)
def radio(emisoras, activa=0, texto=None, w=1240, h=520):
    """Pestaña RADIO del Pip-Boy: lista de emisoras a la izquierda (la `activa` en barra elegida con ■), y a la derecha
    la ONDA que vibra (seno con ruido) sobre su rejilla. `texto` = línea abajo («Transmitiendo desde el Yermo…»)."""
    fe = fuente("b", 42)
    fp = fuente("b", 30, "Bold Condensed")
    ft = fuente("b", 30)
    pest = ["EST", "INV", "DATOS", "MAPA", "RADIO"]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 26, M + w - 26
        paso = (x1 - x0 - 120) / 4
        for k, p in enumerate(pest):
            cx = x0 + 60 + k * paso
            _txt(d, (cx, M + 34), p, fp, VERDE if p == "RADIO" else APAGADO, "mm", 255)
        d.line([(x0, M + 54), (x1, M + 54)], fill=VERDE + (200,), width=2)
        y = M + 110
        lw = int(w * .44)
        for k, e in enumerate(emisoras):
            u = _eo((dt - .15 - .08 * k) / .25)
            if k == activa:
                d.rectangle((x0, y - 30, x0 + lw * u, y + 30), fill=VERDE + (int(235 * u),))
                d.rectangle((x0 + 14, y - 7, x0 + 28, y + 7), fill=OSCURO + (int(255 * u),))
                d.text((x0 + 44, y), e, font=fe, fill=OSCURO + (int(255 * u),), anchor="lm")
            else:
                _txt(d, (x0 + 44, y), e, fe, VERDE, "lm", 255 * u)
            y += 70
        gx0, gx1, gy0, gy1 = x0 + lw + 60, x1 - 10, M + 90, M + h - 90
        for gx in np.linspace(gx0, gx1, 9):
            d.line([(gx, gy0), (gx, gy1)], fill=VERDE + (40,), width=1)
        for gy in np.linspace(gy0, gy1, 6):
            d.line([(gx0, gy), (gx1, gy)], fill=VERDE + (40,), width=1)
        d.line([(gx0, gy1), (gx1, gy1)], fill=VERDE + (200,), width=2)
        d.line([(gx0, gy0), (gx0, gy1)], fill=VERDE + (200,), width=2)
        cy, amp = (gy0 + gy1) / 2, (gy1 - gy0) * .36 * _eo((dt - .3) / .4)
        rng = np.random.default_rng(int(dt * 12))
        pts = []
        for i, gx in enumerate(np.linspace(gx0, gx1, 140)):
            ph = (gx - gx0) / (gx1 - gx0)
            v = math.sin(ph * 18 + dt * 9) * (.55 + .45 * math.sin(ph * 3 + dt * 2.3)) + rng.normal(0, .08)
            pts.append((gx, cy - amp * v))
        d.line(pts, fill=VERDE + (255,), width=3)
        if texto:
            vis = texto[:int(max(0, (dt - .6) * 55))]
            _txt(d, (x0, M + h - 42), vis, ft, VERDE_T, "lm", 255)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ botín
def botin(titulo, objetos, elegido=0, w=620):
    """Ventana de botín del HUD (como «NECRÓFAGO SALVAJE ERRANTE / Chapa (3)»): título, objetos que entran uno por marca
    (o en cascada), el `elegido` en barra llena, y «COGER  TRANSFERIR» abajo."""
    ft = ajustar(titulo.upper(), "b", 38, w - 40, peso="Bold Condensed")
    fo = fuente("b", 36)
    fb = fuente("b", 28, "Bold Condensed")
    fl = 52
    h = int(70 + len(objetos) * fl + 70)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.42)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 14, M + w - 14
        _txt(d, (x0 + 10, M + 30), titulo.upper(), ft, VERDE, "lm", 255 * _eo(dt / .25))
        d.line([(x0, M + 56), (x1, M + 56)], fill=VERDE + (200,), width=2)
        y = M + 66
        for k, o in enumerate(objetos):
            t0 = _marca_t(marcas, k, .25 + .2 * k)
            u = _eo((dt - t0) / .2)
            if u > 0:
                if k == elegido:
                    d.rectangle((x0, y + 3, x0 + (x1 - x0) * u, y + fl - 3), fill=VERDE + (int(235 * u),))
                    d.text((x0 + 16, y + fl / 2), o, font=fo, fill=OSCURO + (int(255 * u),), anchor="lm")
                else:
                    _txt(d, (x0 + 16, y + fl / 2), o, fo, VERDE, "lm", 255 * u)
            y += fl
        k = _eo((dt - .5) / .3)
        xb = x0 + 16
        for letra, accion in (("A", "COGER"), ("X", "TRANSFERIR")):      # botones redondos dibujados (la fuente no trae Ⓐ)
            yb = M + h - 30
            d.ellipse((xb, yb - 15, xb + 30, yb + 15), outline=VERDE + (int(255 * k),), width=2)
            _txt(d, (xb + 15, yb), letra, fuente("b", 22, "Bold Condensed"), VERDE, "mm", 255 * k, brillo=False)
            _txt(d, (xb + 40, yb), accion, fb, VERDE, "lm", 255 * k)
            xb += 40 + _ancho(accion, fb) + 40
        return _crt(im, dt, dur, abre=.2)
    return fn


# ------------------------------------------------------------------ aviso
def aviso(texto, sub=None, icono=None, w=880):
    """Aviso del HUD (texto verde con sombra arriba a la izquierda, sin caja): «Núcleo de fusión retirado», «A Nick le
    ha gustado eso», «Ubicación descubierta». `icono` = 'rad' | 'ok' | None."""
    f = ajustar(texto, "b", 44, w - 90, peso="Bold Condensed")
    fs = ajustar(sub or "", "b", 32, w - 90)
    H = 120 if sub else 80

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        u = _eo(dt / .25)
        x = 70 if icono else 10
        if icono == "rad":
            _trebol(d, 34, 40, 26, VERDE, int(255 * u))
        elif icono == "ok":
            d.line([(14, 40), (28, 56), (56, 20)], fill=VERDE + (int(255 * u),), width=7)
        vis = texto[:int(max(0, dt * 65))]
        # sombra verde oscura difusa detrás (fo_mojave_despues 3-dic: sobre cielo claro el texto fino no se leía; §9.2)
        ancho = max(_ancho(vis, f) if vis else 0, _ancho(sub, fs) if sub else 0)
        if ancho > 0:
            m = Image.new("L", (w, H), 0)
            ImageDraw.Draw(m).rounded_rectangle((max(0, x - 14), 8, min(w - 1, x + ancho + 22), H - 8), 14,
                                                fill=int(170 * u))
            sombra = Image.new("RGBA", (w, H), FONDO + (255,))
            sombra.putalpha(m.filter(ImageFilter.GaussianBlur(9)))
            im.alpha_composite(sombra)
        _txt(d, (x, 40), vis, f, VERDE, "lm", 255)
        if sub:
            _txt(d, (x, 92), sub, fs, VERDE_T, "lm", 255 * _eo((dt - .4) / .3))
        return _bgra(im, min(u, max(0.0, (dur - dt) / .35)))
    return fn


# ------------------------------------------------------------------ rejilla de 100
def rejilla(titulo, n=100, encendidas=2, remate=None, cols=20, w=1180):
    """Rejilla de `n` cuadritos de fósforo; las `encendidas` se iluminan una a una al final (o en la 1.ª marca).
    `remate` = texto abajo (se escribe)."""
    fc = fuente("b", 34, "Bold Condensed")
    fr = ajustar(remate or "", "b", 40, w - 80, peso="Bold Condensed")
    filas = math.ceil(n / cols)
    lado = (w - 80) / cols
    h = int(80 + filas * lado + (70 if remate else 30))

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo.upper(), fc, 255, _eo(dt / .45), engrane=False)
        t_on = _marca_t(marcas, 0, .9)
        for i in range(n):
            r, c = divmod(i, cols)
            u = _eo((dt - .2 - .006 * i) / .2)
            if u <= 0:
                continue
            x, y = M + 40 + c * lado, M + 70 + r * lado
            on = i < encendidas and dt >= t_on + .15 * i
            col = BLANCO if on else VERDE
            if on:
                d.rectangle((x + 3, y + 3, x + lado - 3, y + lado - 3), fill=VERDE + (255,))
            else:
                d.rectangle((x + 5, y + 5, x + lado - 5, y + lado - 5), outline=col + (int(150 * u),), width=2)
        if remate:
            vis = remate[:int(max(0, (dt - t_on - .3) * 50))]
            _txt(d, ((x0 + x1) / 2, M + h - 34), vis, fr, VERDE, "mm", 255)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ contador
def contador(valor, unidad="", titulo="", desde=0, decimales=0, w=760):
    """Cifra grande en monoespaciada que rueda de `desde` a `valor` (fósforo), unidad al lado y título encima."""
    fv = fuente("mb", 110)
    fu = fuente("b", 48, "Bold Condensed")
    ft = ajustar(titulo.upper(), "b", 34, w - 60, peso="Bold Condensed")
    h = 230 if titulo else 180

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.45)
        d = ImageDraw.Draw(im)
        if titulo:
            _cabecera(d, M + 20, M + 18, M + w - 20, titulo.upper(), ft, 255, _eo(dt / .4), engrane=False)
        k = _eo((dt - .2) / 1.2)
        v = desde + (valor - desde) * k
        s = f"{v:,.{decimales}f}".replace(",", " ")
        yc = M + (130 if titulo else 90)
        tw = _ancho(s, fv) + (_ancho(" " + unidad, fu) if unidad else 0)
        x = M + w / 2 - tw / 2
        _txt(d, (x, yc), s, fv, BLANCO if k < 1 else VERDE, "lm", 255)
        if unidad:
            _txt(d, (x + _ancho(s, fv) + 14, yc + 14), unidad, fu, VERDE, "lm", 255)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ pegatina
def pegatina(ruta, titulo=None, tam=360, giro=-5.0):
    """Imagen REAL recortada con borde blanco (mg_tes) que entra con rebote, se balancea y flota; el nombre en una placa
    verde oscura con filo de fósforo, letra condensada."""
    import mg_tes as T
    base = T._base_pegatina(ruta, tam)
    if titulo:
        f = ajustar(titulo, "b", 36, max(260, base.width + 40), peso="Bold Condensed")
        pw, ph = int(_ancho(titulo, f) + 64), 62
        pil = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        dp = ImageDraw.Draw(pil)
        dp.rectangle((0, 0, pw - 1, ph - 1), fill=FONDO + (225,))
        dp.rectangle((0, 0, pw - 1, ph - 1), outline=VERDE + (255,), width=3)
        dp.text((pw / 2, ph / 2 + 1), titulo, font=f, fill=VERDE + (255,), anchor="mm")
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
        if dur - dt < .3:
            out[..., 3] = (out[..., 3] * max(0.0, (dur - dt) / .3)).astype(np.uint8)
        return out
    return fn


# ================================================================== NUEVAS (fo_yermo_capital, 30-nov-2026; R48)
# ------------------------------------------------------------------ años = línea de tiempo del Pip-Boy
def anios(hitos, titulo="REGISTRO DEL YERMO", foco=None, w=1300):
    """Línea de tiempo en fósforo: una regla con rayitas de año que se dibuja de izquierda a derecha; cada hito
    `(año, texto)` cae con su pin (uno por marca, o repartidos): año arriba, texto abajo, hitos a la misma distancia. `foco` = índice del hito que
    queda en BARRA ELEGIDA (verde llena, texto oscuro); entre dos hitos seguidos se escribe «+N AÑOS» sobre el tramo."""
    fc = fuente("b", 32, "Bold Condensed")
    fa = fuente("mb", 40)
    ft = fuente("b", 30)
    nh = len(hitos)
    h = 280

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 50, M + w - 50
        _cabecera(d, M + 20, M + 18, M + w - 20, titulo.upper(), fc, 255, _eo(dt / .45))
        yr = M + 175
        u = _eo((dt - .15) / .7)
        d.line([(x0, yr), (x0 + (x1 - x0) * u, yr)], fill=VERDE + (255,), width=4)

        def X(k):                                                 # hitos a la MISMA distancia (no a escala):
            return x0 + (x1 - x0) * (k + .5) / nh                 # el salto real lo dice «+N AÑOS»
        for k in range(nh * 4 + 1):                               # rayitas de la regla
            x = x0 + (x1 - x0) * k / (nh * 4)
            if x <= x0 + (x1 - x0) * u:
                d.line([(x, yr - 7), (x, yr + 7)], fill=VERDE + (110,), width=2)
        prev = None
        for k, (an, tx) in enumerate(hitos):
            t0 = _marca_t(marcas, k, .7 + .45 * k)
            v = _eo((dt - t0) / .3)
            if v <= 0:
                prev = None
                continue
            x = X(k)
            caida = (1 - v) * -40
            d.ellipse((x - 11, yr - 11 + caida, x + 11, yr + 11 + caida), fill=VERDE + (int(255 * v),))
            ya = yr - 60
            _txt(d, (x, ya + caida), str(an), fa, BLANCO if dt - t0 < .5 else VERDE, "mm", 255 * v)
            fx_ = ajustar(tx, "b", 32, (x1 - x0) / nh - 20)
            yt_ = yr + 62
            if foco == k and v > .9:
                tw = _ancho(tx, fx_) / 2 + 16
                d.rectangle((x - tw, yt_ - 22, x + tw, yt_ + 22), fill=VERDE + (235,))
                d.text((x, yt_), tx, font=fx_, fill=OSCURO + (255,), anchor="mm")
            else:
                _txt(d, (x, yt_), tx, fx_, VERDE, "mm", 255 * v)
            if prev is not None and v > .6 and an != prev:
                xp = X(k - 1)
                _txt(d, ((xp + x) / 2, yr - 26), f"+{an - prev} AÑOS", ft, BLANCO, "mm", 255 * _eo((v - .6) / .4))
            prev = an
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ antes / después
def antes_despues(nombre, antes, despues, cab_a="FALLOUT 3 · 2277", cab_d="FALLOUT 4 · 2287", w=1240, alfa=.74):
    """Registro ACTUALIZADO: dos columnas (antes → después). La izquierda se escribe, luego cada línea se TACHA con una
    raya de fósforo y la derecha se escribe; arriba parpadea «ACTUALIZADO». `antes`/`despues` = listas de líneas cortas
    (*x* resalta). Marca 0 = empieza a tachar; marca 1 = sale el sello."""
    fc = fuente("b", 30, "Bold Condensed")
    fn_ = ajustar(nombre, "b", 54, w - 300, peso="Bold Condensed")
    fl = fuente("b", 34)
    col_w = (w - 120) / 2
    filas = max(len(antes), len(despues))
    h = int(170 + filas * 52 + 40)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=alfa)   # `alfa` sube a ~.93 sobre cielo blanco (fo_mojave_despues 3-dic)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, "REGISTRO", fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 14, M + 82), nombre, fn_, VERDE, "lm", 255 * _eo((dt - .1) / .3))
        xa, xd = x0 + 20, x0 + 50 + col_w
        y0 = M + 140
        _txt(d, (xa, y0), cab_a, fc, VERDE_T, "lm", 255 * _eo((dt - .2) / .3))
        _txt(d, (xd, y0), cab_d, fc, VERDE, "lm", 255 * _eo((dt - .2) / .3))
        mid = x0 + 35 + col_w
        d.line([(mid, y0 - 14), (mid, M + h - 30)], fill=VERDE + (int(120 * _eo((dt - .2) / .3)),), width=2)
        t_tacha = _marca_t(marcas, 0, dur * .38)
        quedan = max(0.0, (dt - .35) * 60)
        for k, s in enumerate(antes):
            y = y0 + 52 * (k + 1)
            tach = _eo((dt - t_tacha - .22 * k) / .3)
            col = tuple(int(VERDE_T[i] * (1 - .3 * tach)) for i in range(3))           # tachado = 70 % de brillo, se sigue leyendo
            _rica(d, xa, y, s, fl, col, BLANCO if tach < .5 else col, 255, "l", hasta=quedan)
            quedan -= len(s.replace("*", ""))
            if tach > 0:
                lw = min(col_w - 10, _ancho(s, fl))
                d.line([(xa - 4, y + 2), (xa - 4 + (lw + 8) * tach, y + 2)], fill=VERDE + (210,), width=2)
        quedan2 = max(0.0, (dt - t_tacha - .3) * 55)
        for k, s in enumerate(despues):
            y = y0 + 52 * (k + 1)
            _rica(d, xd, y, s, fl, VERDE, BLANCO, 255, "l", hasta=quedan2)
            quedan2 -= len(s.replace("*", ""))
        t_sel = _marca_t(marcas, 1, t_tacha + .9)
        if dt > t_sel and ((dt - t_sel) > .6 or int((dt - t_sel) * 8) % 2 == 0):
            s = "ACTUALIZADO"
            tw = _ancho(s, fc) / 2 + 14
            cx = x1 - tw - 20
            d.rectangle((cx - tw, M + 62, cx + tw, M + 102), fill=VERDE + (235,))
            d.text((cx, M + 82), s, font=fc, fill=OSCURO + (255,), anchor="mm")
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ holocinta que se reproduce
def holocinta(titulo, lineas, autor=None, w=1180):
    """Reproductor de HOLOCINTA del Pip-Boy: cabecera, nombre de la cinta, onda de voz que vibra (la parte ya oída en
    verde, lo que falta apagado), barra de progreso con tiempo y la transcripción entre comillas que aparece línea a
    línea (una por marca o repartidas); la anterior se borra. Para lo que dice un registro o un personaje del juego."""
    fc = fuente("b", 30, "Bold Condensed")
    ft = ajustar(titulo.upper(), "b", 44, w - 420, peso="Bold Condensed")
    fa = ajustar(autor or "", "b", 30, 330)
    fm = fuente("mb", 28)
    _, _, lh = caja("«" + max(lineas, key=len) + "»", "b", 36, w - 120, max_lineas=2)
    h = int(290 + 2 * lh)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, "HOLOCINTA", fc, 255, _eo(dt / .45), engrane=False)
        _txt(d, (x0 + 14, M + 80), titulo.upper(), ft, VERDE, "lm", 255 * _eo((dt - .1) / .3))
        if autor:
            _txt(d, (x1 - 14, M + 80), autor, fa, VERDE_T, "rm", 255 * _eo((dt - .2) / .3))
        yo = M + 150
        n = 70
        reprod = min(1.0, max(0.0, (dt - .3) / max(.5, dur - .7)))
        for i in range(n):
            x = x0 + 30 + i * (x1 - x0 - 60) / n
            amp = (6 + 30 * abs(math.sin(i * .7 + dt * 9.0) * math.sin(i * .23 + dt * 3.1))) if dt > .3 else 3
            amp *= _eo((dt - .2) / .3)
            col = VERDE if i / n <= reprod else APAGADO
            d.line([(x, yo - amp), (x, yo + amp)], fill=col + (255,), width=4)
        yp = M + 208
        d.rectangle((x0 + 30, yp - 4, x1 - 230, yp + 4), outline=VERDE + (160,), width=1)
        d.rectangle((x0 + 30, yp - 4, x0 + 30 + (x1 - 260 - x0) * reprod, yp + 4), fill=VERDE + (255,))
        tot = max(1, int(round(dur)))
        _txt(d, (x1 - 14, yp), f"00:{int(reprod * tot):02d} / 00:{tot:02d}", fm, VERDE_T, "rm", 255)
        ty = yp + 30 + lh / 2
        nl = len(lineas)
        for k, s in enumerate(lineas):
            t0 = _marca_t(marcas, k, .45 + k * (dur - .9) / nl)
            t1 = _marca_t(marcas, k + 1, .45 + (k + 1) * (dur - .9) / nl) if k + 1 < nl else 1e9
            if dt < t0 or dt >= t1:
                continue
            f2, ls, lh2 = caja("«" + s + "»", "b", 36, w - 120, max_lineas=2)
            vis = max(0.0, (dt - t0) * 55)
            yy = ty
            for ln in ls:
                _rica(d, x0 + 30, yy, ln, f2, BLANCO, VERDE, 255, "l", hasta=vis)
                vis -= len(ln.replace("*", ""))
                yy += lh2
        return _crt(im, dt, dur)
    return fn


# ================================================================== NUEVAS (fo_mojave_despues, 3-dic-2026; R48) — New Vegas
# ------------------------------------------------------------------ escala = REPUTACIÓN del Pip-Boy de New Vegas
def escala(nombre, etiquetas, de, a, cab="REPUTACIÓN", sub_a=None, sub_b=None, sello=None, w=1180):
    """La pantalla DATOS > REPUTACIÓN de New Vegas hecha regla: el nombre de la facción, una escala con `etiquetas`
    repartidas (izq → der) y el cursor ▼ que va de la posición `de` a la `a` (0-1) en la 1.ª marca, dejando la estela;
    debajo, `sub_a` (año/fuente del punto de partida) y `sub_b` (del de llegada). `sello` = texto que se estampa al final
    (2.ª marca). Para «cómo estaba en 2281 → cómo está en 2296»."""
    fc = fuente("b", 30, "Bold Condensed")
    fn_ = ajustar(nombre.upper(), "b", 58, w - 160, peso="Bold Condensed")
    fe = fuente("b", 26, "Bold Condensed")
    fs = fuente("b", 30)
    fse = fuente("b", 46, "Bold Condensed")
    h = 360

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 14, M + 86), nombre.upper(), fn_, VERDE, "lm", 255 * _eo((dt - .1) / .3))
        ya, xa, xb = M + 190, x0 + 60, x1 - 60
        u = _eo((dt - .25) / .5)
        d.line([(xa, ya), (xa + (xb - xa) * u, ya)], fill=VERDE + (255,), width=4)
        n = len(etiquetas)
        for k, e in enumerate(etiquetas):
            x = xa + (xb - xa) * k / max(1, n - 1)
            uk = _eo((dt - .35 - .07 * k) / .25)
            if uk <= 0:
                continue
            d.line([(x, ya - 12), (x, ya + 12)], fill=VERDE + (int(255 * uk),), width=3)
            _txt(d, (x, ya + 38), e.upper(), fe, VERDE_T, "mm", 255 * uk)
        t_m = _marca_t(marcas, 0, dur * .35)
        k = _eo((dt - t_m) / 1.1)
        pos = de + (a - de) * k
        xc = xa + (xb - xa) * pos
        if dt > .5:
            x_de = xa + (xb - xa) * de
            if k > 0:                                   # estela del cambio
                d.line([(x_de, ya), (xc, ya)], fill=BLANCO + (230,), width=8)
                d.polygon([(x_de - 9, ya - 34), (x_de + 9, ya - 34), (x_de, ya - 18)], outline=APAGADO + (255,))
            d.polygon([(xc - 15, ya - 44), (xc + 15, ya - 44), (xc, ya - 18)], fill=VERDE + (255,))
            if sub_a and k < .05:
                _txt(d, (xc, ya - 62), sub_a, fs, VERDE, "mm", 255)
            if sub_a and k >= .05:
                _txt(d, (x_de, ya - 62), sub_a, fs, APAGADO, "mm", 220)
            if sub_b and k > .9:
                _txt(d, (xc, ya - 62), sub_b, fs, BLANCO, "mm", 255 * _eo((k - .9) / .1))
        t_s = _marca_t(marcas, 1, t_m + 1.4)
        if sello and dt > t_s:
            s = _eo((dt - t_s) / .18)
            tw = _ancho(sello, fse) / 2 + 22
            cx, cy = x1 - tw - 30, M + 86
            if (dt - t_s) > .5 or int((dt - t_s) * 9) % 2 == 0:
                d.rectangle((cx - tw, cy - 30, cx + tw, cy + 30), fill=VERDE + (int(235 * s),))
                d.text((cx, cy + 1), sello, font=fse, fill=OSCURO + (int(255 * s),), anchor="mm")
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ tragaperras del casino
def tragaperras(titulo, opciones, resultado, sello=None, w=1120):
    """Tragaperras de un casino del Strip en fósforo: tres rodillos que giran con las `opciones` (textos cortos) y se
    paran uno por uno (marcas 0, 1, 2) en `resultado` (lista de 3 textos; «?» vale); la palanca baja al empezar.
    `sello` = cartel que parpadea arriba cuando para el último (p. ej. «SIN PREMIO», «LA CASA GANA»)."""
    fc = fuente("b", 32, "Bold Condensed")
    fr = fuente("b", 50, "Bold Condensed")
    fse = fuente("b", 40, "Bold Condensed")
    h = 430
    rw = (w - 240) / 3

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 120
        _cabecera(d, x0, M + 18, x1 + 90, titulo.upper(), fc, 255, _eo(dt / .45), engrane=False)
        y0, y1 = M + 120, M + 330
        yc = (y0 + y1) / 2
        for r in range(3):
            xr0 = x0 + 20 + r * (rw + 20)
            xr1 = xr0 + rw
            d.rectangle((xr0, y0, xr1, y1), outline=VERDE + (255,), width=3)
            t_p = _marca_t(marcas, r, dur * (.35 + .17 * r))
            if dt < t_p:                                 # girando: desfile vertical rápido de opciones
                vel = 9.0
                off = (dt * vel + r * .37) % 1
                i = int(dt * vel + r * 1.7)
                for j in (-1, 0, 1):
                    s = opciones[(i + j) % len(opciones)]
                    y = yc + (j - off) * 86 + 43
                    if y0 + 10 < y < y1 - 10:
                        f = ajustar(s.upper(), "b", 44, rw - 30, peso="Bold Condensed")
                        _txt(d, ((xr0 + xr1) / 2, y), s.upper(), f, VERDE_T, "mm", 170)
            else:                                        # parado con un rebote corto
                reb = 14 * math.sin(min(1.0, (dt - t_p) / .25) * math.pi) * max(0.0, 1 - (dt - t_p) / .25)
                s = resultado[r]
                f = ajustar(s.upper(), "b", 54, rw - 30, peso="Bold Condensed")
                _txt(d, ((xr0 + xr1) / 2, yc + reb), s.upper(), f, BLANCO, "mm", 255)
            d.line([(xr0 + 6, yc - 46), (xr0 + 18, yc - 46)], fill=VERDE + (200,), width=2)
        d.line([(x0 + 10, yc), (x0 + 30, yc)], fill=VERDE + (255,), width=4)
        d.line([(x1 + 10, yc), (x1 - 10, yc)], fill=VERDE + (255,), width=4)
        # palanca a la derecha: baja en .3-.7 s y vuelve
        b = math.sin(min(1.0, max(0.0, (dt - .3) / .5)) * math.pi)
        px = x1 + 60
        ty = y0 + 10 + b * 150
        d.line([(px, y1 - 20), (px, ty)], fill=VERDE + (255,), width=6)
        d.ellipse((px - 20, ty - 20, px + 20, ty + 20), fill=VERDE + (255,))
        t_fin = _marca_t(marcas, 2, dur * .69)
        if sello and dt > t_fin + .2 and ((dt - t_fin) > .9 or int((dt - t_fin) * 8) % 2 == 0):
            tw = _ancho(sello, fse) / 2 + 22
            cx, cy = (x0 + x1) / 2 + 10, M + 376
            d.rectangle((cx - tw, cy - 26, cx + tw, cy + 26), fill=VERDE + (235,))
            d.text((cx, cy + 1), sello, font=fse, fill=OSCURO + (255,), anchor="mm")
        return _crt(im, dt, dur)
    return fn


# ------------------------------------------------------------------ divisas del Mojave
def divisas(titulo, monedas, w=1180):
    """Las MONEDAS del Mojave como cajitas de trueque: cada moneda = (nombre, valor_antes, valor_despues, nota) con una barra
    de valor; en su marca (una por moneda) la barra sube o se DESPLOMA hasta `valor_despues` (0-1) y, si llega a 0, se
    estampa «SIN VALOR». Para chapas / dólares de la RNC / denarios y áureos de la Legión."""
    fc = fuente("b", 30, "Bold Condensed")
    fn_ = fuente("b", 40, "Bold Condensed")
    fno = fuente("b", 28)
    fse = fuente("b", 30, "Bold Condensed")
    n = len(monedas)
    h = int(110 + n * 108)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo.upper(), fc, 255, _eo(dt / .45), engrane=False)
        for k, (nom, va, vb, nota) in enumerate(monedas):
            y = M + 110 + k * 108
            uk = _eo((dt - .25 - .12 * k) / .3)
            if uk <= 0:
                continue
            a = 255 * uk
            # moneda: círculo con el engrane del Refugio dentro
            cx, cy = x0 + 46, y + 20
            d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), outline=VERDE + (int(a),), width=4)
            d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), outline=VERDE + (int(a),), width=3)
            _txt(d, (x0 + 96, y + 4), nom.upper(), fn_, VERDE, "lm", a)
            if nota:
                _txt(d, (x0 + 96, y + 42), nota, fno, VERDE_T, "lm", a * .9)
            bx0, bx1 = x0 + 500, x1 - 30
            d.rectangle((bx0, y + 6, bx1, y + 34), outline=VERDE + (int(a * .8),), width=2)
            t_m = _marca_t(marcas, k, dur * (.3 + .5 * k / max(1, n)))
            q = _eo((dt - t_m) / .9)
            v = va + (vb - va) * q
            col = ROJO if (vb < va and q > .2) else VERDE
            d.rectangle((bx0 + 3, y + 9, bx0 + 3 + (bx1 - bx0 - 6) * max(0.0, v), y + 31), fill=col + (int(a),))
            if vb <= .001 and q > .95:
                s = "SIN VALOR"
                tw = _ancho(s, fse) / 2 + 14
                cx2 = (bx0 + bx1) / 2
                d.rectangle((cx2 - tw, y + 2, cx2 + tw, y + 38), fill=ROJO + (230,))
                d.text((cx2, y + 21), s, font=fse, fill=BLANCO + (255,), anchor="mm")
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ================================================================== fo_commonwealth_despues (9-dic-2026): 4 animaciones NUEVAS (R48)
def _foto(ruta, w, h, cara=None, verde=0.0):
    """Recorte w×h de una imagen real; `cara` = (cx, cy, zoom) en fracciones → el recorte se centra en la cara (R44).
    `verde` = cuánto se tiñe de fósforo (0 = color real)."""
    im = Image.open(ruta).convert("RGBA")
    W, H = im.size
    cx, cy, z = cara if cara else (.5, .5, 1.0)
    r = w / h
    cw = min(W, H * r) / max(1.0, z)
    ch = cw / r
    if ch > H:
        ch, cw = H, H * r
    x0 = min(max(0, cx * W - cw / 2), W - cw)
    y0 = min(max(0, cy * H - ch / 2), H - ch)
    im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((int(w), int(h)), Image.LANCZOS)
    if verde > 0:
        g = im.convert("L")
        t = Image.merge("RGB", (g.point(lambda v: int(v * VERDE[0] / 255)), g, g.point(lambda v: int(v * VERDE[2] / 255))))
        t.putalpha(im.getchannel("A"))
        im = Image.blend(im, t, verde)
    return im


def visiones(cartas, titulo="LAS VISIONES DE MAMÁ MURPHY", grieta=None, w=1500):
    """(c1) Naipes de una vidente sobre la mesa: cada carta = (ruta_emblema | None, facción, visión de 3-6 palabras).
    Entran boca abajo (engrane del Refugio) y giran UNA POR MARCA mostrando el emblema y la visión; `grieta` = índice de la
    carta que se agrieta en rojo después (marca n, o 0,9 s después de girar la última). Para «tiene una para cada facción»."""
    n = len(cartas)
    fc = fuente("b", 32, "Bold Condensed")
    cw, chh, gap = 300, 430, 36
    w = max(w, int(n * cw + (n - 1) * gap + 120))
    h = chh + 170
    ff = fuente("b", 34, "Bold Condensed")
    caras_ = []
    for ruta, fac, vis in cartas:
        caras_.append(_foto(ruta, cw - 60, 170) if ruta else None)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.88)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo.upper(), fc, 255, _eo(dt / .45))
        tot = n * cw + (n - 1) * gap
        for k, (ruta, fac, vis) in enumerate(cartas):
            xc = M + (w - tot) / 2 + k * (cw + gap) + cw / 2
            yc = M + 100 + chh / 2
            ue = _eo((dt - .15 - .1 * k) / .35)                  # reparte la carta desde arriba
            if ue <= 0:
                continue
            yc -= (1 - ue) * 60
            t_g = _marca_t(marcas, k, dur * (.2 + .55 * k / max(1, n)))
            g = min(1.0, max(0.0, (dt - t_g) / .45))
            ang = g * math.pi
            sx = abs(math.cos(ang))
            frente = ang > math.pi / 2
            hw = max(3, cw / 2 * sx)
            caja_ = (xc - hw, yc - chh / 2, xc + hw, yc + chh / 2)
            a = int(255 * ue)
            if not frente:
                d.rectangle(caja_, fill=FONDO + (int(240 * ue),), outline=VERDE + (a,), width=4)
                r = 46 * sx
                if r > 6:
                    d.ellipse((xc - r, yc - r, xc + r, yc + r), outline=VERDE + (a,), width=5)
                    d.ellipse((xc - r * .38, yc - r * .38, xc + r * .38, yc + r * .38), fill=VERDE + (a,))
                for j in range(1, 4):
                    d.rectangle((caja_[0] + 12 * j * sx, caja_[1] + 12 * j, caja_[2] - 12 * j * sx, caja_[3] - 12 * j),
                                outline=APAGADO + (int(a * .5),), width=1)
            else:
                d.rectangle(caja_, fill=(10, 40, 14, 245), outline=VERDE + (255,), width=4)
                foto = caras_[k]
                if foto is not None and sx > .05:
                    fw = max(2, int(foto.width * sx))
                    im.alpha_composite(foto.resize((fw, foto.height)), (int(xc - fw / 2), int(yc - chh / 2 + 26)))
                if sx > .6:
                    al = 255 * _eo((sx - .6) / .4)
                    f1 = ajustar(fac.upper(), "b", 40, cw - 40, peso="Bold Condensed")
                    _txt(d, (xc, yc - chh / 2 + 230), fac.upper(), f1, VERDE, "mm", al)
                    d.line([(xc - cw / 2 + 30, yc - chh / 2 + 258), (xc + cw / 2 - 30, yc - chh / 2 + 258)], fill=VERDE + (int(al),), width=2)
                    fv, ls, lh = caja(vis, "b", 34, cw - 44, max_lineas=4)
                    for i, ln in enumerate(ls):
                        _txt(d, (xc, yc - chh / 2 + 300 + i * lh), ln, fv, BLANCO, "mm", al)
            if grieta == k and frente:
                t_c = _marca_t(marcas, n, _marca_t(marcas, n - 1, dur * .75) + .9)
                c = _eo((dt - t_c) / .35)
                if c > 0:
                    pts = [(xc - 20, caja_[1]), (xc + 14, yc - 120), (xc - 18, yc - 30), (xc + 22, yc + 60), (xc - 6, caja_[3])]
                    m = max(2, int(len(pts) * c))
                    d.line(pts[:m], fill=ROJO + (255,), width=6)
                    if c > .5:                                    # rama de la grieta
                        d.line([(xc + 14, yc - 120), (xc + 70, yc - 90)], fill=ROJO + (230,), width=4)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def palabras_prohibidas(palabras, episodios=16, titulo="BÚSQUEDA EN 16 EPISODIOS", sello="NUNCA DICHO", objetos=(),
                        cab_obj="LO QUE SÍ SALE", w=1500):
    """(c12) Terminal que ESCANEA la serie: contador EP 01 → `episodios` y, por palabra, una barra que busca (parpadea) y
    se queda vacía con «0»; al acabar (marca 0) cae el `sello`. `objetos` = utilería que sí aparece (textos cortos) en
    un inventario del Pip-Boy a la derecha, uno por marca (marcas 1…n). Para «nadie dice synth, ni Instituto…»."""
    fc = fuente("b", 32, "Bold Condensed")
    fp = fuente("mb", 40)
    fm = fuente("m", 30)
    fse = fuente("b", 54, "Bold Condensed")
    fo = fuente("b", 34, "Bold Condensed")
    np_ = len(palabras)
    izq = w if not objetos else int(w * .60)
    h = 180 + np_ * 78 + 40

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.88)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, M + izq - 20, titulo.upper(), fc, 255, _eo(dt / .45), engrane=False)
        t_fin = _marca_t(marcas, 0, dur * .45)
        esc = min(1.0, max(0.0, (dt - .4) / max(.3, t_fin - .4)))
        ep = max(1, min(episodios, int(1 + esc * (episodios - 1) + .001)))
        _txt(d, (x0 + 10, M + 84), f"EP {ep:02d}/{episodios}", fm, VERDE_T, "lm", 255)
        bx0, bx1 = x0 + 230, M + izq - 60
        d.rectangle((bx0, M + 72, bx1, M + 96), outline=VERDE + (200,), width=2)
        d.rectangle((bx0 + 3, M + 75, bx0 + 3 + (bx1 - bx0 - 6) * esc, M + 93), fill=VERDE + (200,))
        for k, p in enumerate(palabras):
            y = M + 160 + k * 78
            uk = _eo((dt - .3 - .1 * k) / .3)
            if uk <= 0:
                continue
            _txt(d, (x0 + 10, y), p.upper(), fp, VERDE, "lm", 255 * uk)
            gx0, gx1 = x0 + 360, M + izq - 150
            d.rectangle((gx0, y - 16, gx1, y + 16), outline=VERDE + (int(200 * uk),), width=2)
            if esc < 1:
                xs = gx0 + (gx1 - gx0) * ((dt * 1.7 + k * .23) % 1)
                d.rectangle((xs - 18, y - 13, xs + 18, y + 13), fill=VERDE + (110,))
                _txt(d, (gx1 + 60, y), "…", fp, VERDE_T, "mm", 200)
            else:
                _txt(d, (gx1 + 60, y), "0", fp, ROJO, "mm", 255)
        if dt > t_fin + .25:
            s = _eo((dt - t_fin - .25) / .18)
            if (dt - t_fin) > .8 or int((dt - t_fin) * 9) % 2 == 0:
                tw = _ancho(sello, fse) / 2 + 24
                cx, cy = M + izq / 2 + 60, M + h - 70
                d.rectangle((cx - tw, cy - 34, cx + tw, cy + 34), fill=ROJO + (int(235 * s),))
                d.text((cx, cy + 1), sello, font=fse, fill=BLANCO + (int(255 * s),), anchor="mm")
        if objetos:
            ox0 = M + izq + 10
            uo = _eo((dt - .5) / .4)
            _cabecera(d, ox0, M + 18, x1, cab_obj.upper(), fc, 255 * uo, uo, engrane=False)
            for k, o in enumerate(objetos):
                t_o = _marca_t(marcas, k + 1, t_fin + .8 + .7 * k)
                a = _eo((dt - t_o) / .3)
                if a <= 0:
                    continue
                y = M + 100 + k * 62
                _txt(d, (ox0 + 20, y), o.upper(), fo, VERDE, "lm", 255 * a)
                _txt(d, (x1 - 20, y), "1", fo, VERDE_T, "rm", 255 * a)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def matriz_finales(filas, columnas, valores, quedan=(), titulo="¿QUÉ FINAL ENCAJA CON LA SERIE?", remate=None, w=1400):
    """(c13) Tabla de compatibilidad: `filas` = finales (o (ruta_emblema, nombre)), `columnas` = preguntas, `valores[i][j]` =
    True/False/None («?»). Cada fila se llena en su marca (marcas 0…n-1); en la marca n se TACHAN en rojo las filas que no
    están en `quedan` (índices) y las que quedan se encienden; `remate` (texto) cae al final (marca n+1)."""
    fc = fuente("b", 32, "Bold Condensed")
    fcol = fuente("b", 30, "Bold Condensed")
    ff = fuente("b", 40, "Bold Condensed")
    fv = fuente("b", 52, "Bold Condensed")
    fr = fuente("b", 40, "Bold Condensed")
    nf, nc = len(filas), len(columnas)
    rh = 88
    h = 170 + nf * rh + (80 if remate else 30)
    emb = []
    for f in filas:
        emb.append(_foto(f[0], 64, 64) if isinstance(f, tuple) and f[0] else None)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.88)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo.upper(), fc, 255, _eo(dt / .45), engrane=False)
        cx0 = x0 + 520
        cwid = (x1 - cx0) / nc
        for j, c in enumerate(columnas):
            uj = _eo((dt - .2 - .1 * j) / .3)
            fcj, ls, lh = caja(c.upper(), "b", 30, cwid - 20, max_lineas=2)
            for i, ln in enumerate(ls):
                _txt(d, (cx0 + cwid * (j + .5), M + 82 + i * lh - (len(ls) - 1) * lh / 2), ln, fcj, VERDE_T, "mm", 255 * uj)
        t_tacha = _marca_t(marcas, nf, dur * .7)
        for i, f in enumerate(filas):
            nom = f[1] if isinstance(f, tuple) else f
            y = M + 160 + i * rh
            t_f = _marca_t(marcas, i, dur * (.15 + .45 * i / max(1, nf)))
            ui = _eo((dt - t_f) / .3)
            if ui <= 0:
                continue
            a = 255 * ui
            vive = i in quedan
            tach = dt > t_tacha and not vive
            if dt > t_tacha and vive:
                d.rectangle((x0, y - rh / 2 + 6, x1, y + rh / 2 - 6), fill=VERDE + (int(34 * _eo((dt - t_tacha) / .3)),))
            col = TACHADO if tach else VERDE
            xt = x0 + 14
            if emb[i] is not None:
                im.alpha_composite(emb[i], (int(xt), int(y - 32)))
                xt += 84
            _txt(d, (xt, y), nom.upper(), ajustar(nom.upper(), "b", 40, cx0 - xt - 20, peso="Bold Condensed"), col, "lm", a)
            for j in range(nc):
                uv = _eo((dt - t_f - .15 - .12 * j) / .2)
                if uv <= 0:
                    continue
                v = valores[i][j]
                s, c = ("✓", VERDE) if v is True else (("✗", ROJO) if v is False else ("?", VERDE_T))
                xc = cx0 + cwid * (j + .5)
                if s == "✓":
                    d.line([(xc - 18, y), (xc - 4, y + 16), (xc + 22, y - 18)], fill=(TACHADO if tach else c) + (int(255 * uv),), width=7)
                elif s == "✗":
                    for sg in (-1, 1):
                        d.line([(xc - 18, y - 18 * sg), (xc + 18, y + 18 * sg)], fill=(TACHADO if tach else c) + (int(255 * uv),), width=7)
                else:
                    _txt(d, (xc, y), s, fv, TACHADO if tach else c, "mm", 255 * uv)
            if tach:
                u = _eo((dt - t_tacha - .08 * i) / .3)
                d.line([(x0, y), (x0 + (x1 - x0) * u, y)], fill=ROJO + (255,), width=8)
            d.line([(x0, y + rh / 2), (x1, y + rh / 2)], fill=VERDE + (int(60 * ui),), width=1)
        if remate:
            t_r = _marca_t(marcas, nf + 1, t_tacha + 1.2)
            r = _eo((dt - t_r) / .35)
            if r > 0:
                _txt(d, (M + w / 2, M + h - 52), remate.upper(), ajustar(remate.upper(), "b", 44, w - 140, peso="Bold Condensed"),
                     BLANCO, "mm", 255 * r)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def hermanos(a, b, enlace, revela=None, onda=None, titulo="REGISTRO FAMILIAR", w=1400):
    """(c4/c5) Dos fichas de personaje enlazadas: `a`/`b` = (ruta, nombre, sub, cara) con cara = (cx, cy, zoom) o None.
    El enlace (línea doble con `enlace` en medio) se tiende en la marca 0. `revela` = (0|1, «SYNTH») → esa ficha se
    glitchea y le cae el sello en la marca 1 (el hermano no era su hermano). `onda` = texto («MISMA VOZ») → en la marca 1
    (o 2 si hay `revela`) una onda de voz común viaja por el enlace entre las dos fichas."""
    fc = fuente("b", 32, "Bold Condensed")
    fn_ = fuente("b", 44, "Bold Condensed")
    fs = fuente("b", 28)
    fe = fuente("b", 34, "Bold Condensed")
    fse = fuente("b", 50, "Bold Condensed")
    fw_, fh_ = 330, 360
    h = fh_ + 230
    fotos = [_foto(p[0], fw_, fh_, p[3]) for p in (a, b)]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.88)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo.upper(), fc, 255, _eo(dt / .45))
        xs = [x0 + 60, x1 - 60 - fw_]
        yf = M + 90
        t_l = _marca_t(marcas, 0, dur * .3)
        t_r = _marca_t(marcas, 1, t_l + 1.6)
        t_o = _marca_t(marcas, 2 if revela else 1, t_l + 1.6)
        for k, (p, xf) in enumerate(zip((a, b), xs)):
            u = _eo((dt - .2 - .25 * k) / .4)
            if u <= 0:
                continue
            foto = fotos[k]
            if revela and revela[0] == k and dt > t_r:
                g = dt - t_r
                if g < .6 and int(g * 20) % 2 == 0:            # glitch: franjas desplazadas
                    arr = np.array(foto)
                    for yy in range(0, arr.shape[0], 24):
                        arr[yy:yy + 12] = np.roll(arr[yy:yy + 12], int(30 * math.sin(yy + g * 40)), axis=1)
                    foto = Image.fromarray(arr)
                foto = _foto(p[0], fw_, fh_, p[3], verde=min(.85, g * 1.4))
            fo = foto.copy()
            fo.putalpha(Image.eval(fo.getchannel("A"), lambda v: int(v * u)))
            im.alpha_composite(fo, (int(xf), int(yf + (1 - u) * 30)))
            d.rectangle((xf - 4, yf - 4, xf + fw_ + 4, yf + fh_ + 4), outline=VERDE + (int(255 * u),), width=4)
            _txt(d, (xf + fw_ / 2, yf + fh_ + 40), p[1].upper(), ajustar(p[1].upper(), "b", 44, fw_ + 60, peso="Bold Condensed"),
                 VERDE, "mm", 255 * u)
            if p[2]:
                _txt(d, (xf + fw_ / 2, yf + fh_ + 82), p[2], fs, VERDE_T, "mm", 230 * u)
            if revela and revela[0] == k and dt > t_r + .45:
                s = _eo((dt - t_r - .45) / .18)
                tw = _ancho(revela[1], fse) / 2 + 20
                cx, cy = xf + fw_ / 2, yf + fh_ * .84   # sello sobre el pecho, no sobre los ojos (rev. 9-dic)
                d.rectangle((cx - tw, cy - 32, cx + tw, cy + 32), fill=ROJO + (int(235 * s),))
                d.text((cx, cy + 1), revela[1], font=fse, fill=BLANCO + (int(255 * s),), anchor="mm")
        la, lb = xs[0] + fw_ + 14, xs[1] - 14
        yl = yf + fh_ / 2
        u = _eo((dt - t_l) / .6)
        if u > 0:
            xm = la + (lb - la) * u
            d.line([(la, yl - 8), (xm, yl - 8)], fill=VERDE + (255,), width=4)
            d.line([(la, yl + 8), (xm, yl + 8)], fill=VERDE + (255,), width=4)
            if u > .9:
                tw = _ancho(enlace.upper(), fe) / 2 + 18
                cx = (la + lb) / 2
                d.rectangle((cx - tw, yl - 64, cx + tw, yl - 24), fill=FONDO + (240,), outline=VERDE + (255,), width=2)
                _txt(d, (cx, yl - 44), enlace.upper(), fe, VERDE, "mm", 255 * _eo((u - .9) / .1))
        if onda and dt > t_o:
            g = dt - t_o
            amp = 26 * min(1.0, g / .4)
            pts = []
            for i in range(int(lb - la)):
                x = la + i
                env = math.sin(math.pi * i / max(1, lb - la))
                pts.append((x, yl + 50 + amp * env * math.sin(i * .21 - g * 14) * (0.6 + .4 * math.sin(i * .05 + g * 3))))
            d.line(pts, fill=BLANCO + (230,), width=3)
            _txt(d, ((la + lb) / 2, yl + 110), onda.upper(), fe, BLANCO, "mm", 255 * min(1.0, g / .4))
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ================================================================== (10-dic, fo_nv_enemigos) 4 animaciones NUEVAS (R48)
def _recorte(ruta, alto, verde=0.0):
    """Pegatina recortada (PNG con alfa) escalada a `alto` px; `verde` = tinte de fósforo (silueta «normal»)."""
    im = Image.open(ruta).convert("RGBA")
    bb = im.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox()
    if bb:
        im = im.crop(bb)
    w = max(1, int(im.width * alto / max(1, im.height)))
    im = im.resize((w, int(alto)), Image.LANCZOS)
    if verde > 0:
        g = im.convert("L")
        t = Image.merge("RGB", (g.point(lambda v: int(v * VERDE[0] / 255)), g, g.point(lambda v: int(v * VERDE[2] / 255))))
        t.putalpha(im.getchannel("A"))
        im = Image.blend(im, t, verde)
    return im


def tamanos(titulo, figuras, nota=None, cab="ESCALA DEL YERMO", w=1360, h=640):
    """(10-dic) COMPARADOR DE TAMAÑO: las criaturas (pegatinas recortadas) paradas sobre una regla graduada, a escala.
    `figuras` = [(ruta, escala 0-1 del alto máximo, etiqueta, tinte)] (tinte=True → silueta verde «la normal»); entran una por
    marca creciendo desde el suelo; la más alta deja una cota vertical con `nota` («×2», «1,5-2×»)."""
    fc = fuente("b", 30, "Bold Condensed")
    ft = ajustar(titulo.upper(), "b", 50, w - 160, peso="Bold Condensed")
    fe = fuente("b", 40, "Bold Condensed")
    fno = fuente("b", 64, "Bold Condensed")
    alto_max = h - 260
    imgs = [_recorte(r, alto_max * esc, .85 if tin else 0.0) for r, esc, _, tin in figuras]
    n = len(figuras)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 14, M + 82), titulo.upper(), ft, VERDE, "lm", 255 * _eo((dt - .1) / .3))
        ys = M + h - 70                                         # suelo
        xr = x0 + 50                                            # regla a la izquierda
        u = _eo((dt - .2) / .5)
        d.line([(xr, ys), (xr, ys - alto_max * u)], fill=VERDE + (255,), width=3)
        for k in range(11):
            yk = ys - alto_max * k / 10
            if yk < ys - alto_max * u - 1:
                break
            d.line([(xr - (16 if k % 5 == 0 else 8), yk), (xr, yk)], fill=VERDE + (230,), width=2)
        d.line([(xr, ys), (xr + (x1 - xr - 20) * u, ys)], fill=VERDE + (255,), width=3)
        zona = (x1 - xr - 80) / n
        for i, (img, (_, esc, lab, tin)) in enumerate(zip(imgs, figuras)):
            t_i = _marca_t(marcas, i, .6 + i * .9)
            k = _eo((dt - t_i) / .55)
            if k <= 0:
                continue
            cx = xr + 60 + zona * (i + .5)
            sc = .82 + .18 * k if k < 1 else 1.0
            fw, fh = max(1, int(img.width * sc)), max(1, int(img.height * k))
            p = img.resize((fw, fh), Image.LANCZOS)
            sombra = Image.new("RGBA", (fw + 40, 26), (0, 0, 0, 0))
            ImageDraw.Draw(sombra).ellipse((0, 0, fw + 40, 26), fill=(0, 0, 0, int(120 * k)))
            im.alpha_composite(sombra, (int(cx - fw / 2 - 20), int(ys - 13)))
            im.alpha_composite(p, (int(cx - fw / 2), int(ys - fh)))
            _txt(d, (cx, ys + 30), lab.upper(), fe, VERDE if not tin else VERDE_T, "mm", 255 * k)
        if nota:
            t_n = _marca_t(marcas, n, .6 + n * .9)
            k = _eo((dt - t_n) / .4)
            if k > 0:
                i_max = max(range(n), key=lambda i: figuras[i][1])
                hm = alto_max * figuras[i_max][1]
                xc = xr + 60 + zona * (i_max + .5) + imgs[i_max].width / 2 + 34
                xc = min(xc, x1 - 60)
                d.line([(xc, ys), (xc, ys - hm * k)], fill=BLANCO + (240,), width=4)
                for yy in (ys, ys - hm * k):
                    d.line([(xc - 14, yy), (xc + 14, yy)], fill=BLANCO + (240,), width=4)
                tw = _ancho(nota, fno) / 2 + 18
                cy = ys - hm * k / 2
                cxn = min(xc + tw + 12, x1 - tw)
                d.rectangle((cxn - tw, cy - 40, cxn + tw, cy + 40), fill=VERDE + (int(235 * k),))
                d.text((cxn, cy + 2), nota, font=fno, fill=OSCURO + (int(255 * k),), anchor="mm")
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def interruptor(con, sin, rasgo="YERMO SALVAJE", sub="Wild Wasteland", enciende=True, titulo="RASGOS", w=1300):
    """(10-dic) EL INTERRUPTOR DEL RASGO: la fila del rasgo en la pantalla de creación con su casilla y, debajo, dos
    columnas: CON EL RASGO / SIN EL RASGO. Con `enciende` la casilla se marca ✓ en la 1.ª marca y la columna CON se enciende
    renglón por renglón (marcas siguientes) mientras SIN se apaga y se tacha; con enciende=False ocurre al revés."""
    fc = fuente("b", 30, "Bold Condensed")
    fr = fuente("b", 54, "Bold Condensed")
    fs = fuente("b", 28)
    fh = fuente("b", 30, "Bold Condensed")
    fi = fuente("b", 34)
    filas = max(len(con), len(sin))
    h = 250 + 60 * filas + 40

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo, fc, 255, _eo(dt / .45))
        t_on = _marca_t(marcas, 0, .9)
        on = dt >= t_on
        estado = on if enciende else not on
        yb, bh = M + 66, 86
        k0 = _eo((dt - .15) / .4)
        d.rectangle((x0, yb, x0 + (x1 - x0) * k0, yb + bh), fill=VERDE + (int(225 * k0),))
        cx, cy = x0 + 50, yb + bh / 2
        d.rectangle((cx - 20, cy - 20, cx + 20, cy + 20), outline=OSCURO + (255,), width=5)
        if estado:
            pul = 1.0 + .25 * max(0.0, 1 - (dt - t_on) / .3) if on else 1.0
            d.line([(cx - 13 * pul, cy), (cx - 3, cy + 12 * pul), (cx + 16 * pul, cy - 15 * pul)], fill=OSCURO + (255,), width=7)
        if k0 > .5:
            d.text((x0 + 96, cy - 4), rasgo, font=fr, fill=OSCURO + (255,), anchor="lm")
            d.text((x1 - 24, cy), sub, font=fs, fill=OSCURO + (230,), anchor="rm")
        cols = [("CON EL RASGO", con, True), ("SIN EL RASGO", sin, False)]
        cw = (x1 - x0 - 40) / 2
        for j, (cab_c, items, es_con) in enumerate(cols):
            xc = x0 + j * (cw + 40)
            viva = estado == es_con
            yh = yb + bh + 44
            col = VERDE if viva else APAGADO
            _txt(d, (xc + 6, yh), cab_c, fh, col, "lm", 255 * _eo((dt - .4) / .3))
            d.line([(xc, yh + 24), (xc + cw, yh + 24)], fill=col + (200,), width=2)
            for i, s in enumerate(items):
                t_i = _marca_t(marcas, 1 + i, t_on + .35 + .45 * i) if viva and on else .55 + .12 * i
                if viva and not on:
                    t_i = .55 + .12 * i
                k = _eo((dt - t_i) / .3)
                if k <= 0:
                    continue
                yi = yh + 62 + i * 60
                _txt(d, (xc + 36, yi), s, fi, (BLANCO if viva else APAGADO), "lm", 255 * k)
                d.rectangle((xc + 8, yi - 7, xc + 22, yi + 7), fill=(VERDE if viva else APAGADO) + (int(255 * k),))
                if not viva and on and dt > t_on:
                    u = _eo((dt - t_on - .1 - .08 * i) / .35)
                    if u > 0:
                        tw = _ancho(s, fi)
                        d.line([(xc + 30, yi), (xc + 36 + tw * u, yi)], fill=ROJO + (230,), width=4)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def brujula(conocidas, oculta, rumbo_de=0, rumbo_a=None, texto="SIN MARCADOR", w=1500):
    """(10-dic) BRÚJULA DEL HUD sin marcador: la barra de brújula de New Vegas (N, NE, E…) que gira de `rumbo_de` a
    `rumbo_a`; los lugares `conocidas` = [(rumbo°, nombre)] llevan su marcador ▼ y nombre; en la 1.ª marca, donde está
    `oculta` = (rumbo°, nombre) aparece un «?» que late en rojo con `texto` (no sale en el Pip-Boy)."""
    fl = fuente("b", 56, "Bold Condensed")
    fm = fuente("b", 40, "Bold Condensed")
    fq = fuente("b", 74, "Bold Condensed")
    ft = fuente("b", 42, "Bold Condensed")
    h = 300   # 11-dic: letra legible en el celular (antes 230 / 26-40 px)
    ra = oculta[0] if rumbo_a is None else rumbo_a
    cards = [(0, "N"), (45, "NE"), (90, "E"), (135, "SE"), (180, "S"), (225, "SO"), (270, "O"), (315, "NO")]

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.66)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 30, M + w - 30
        xm = (x0 + x1) / 2
        t_q = _marca_t(marcas, 0, dur * .45)
        rumbo = rumbo_de + (ra - rumbo_de) * _eo((dt - .3) / max(.4, t_q - .4))
        px = (x1 - x0) / 160.0                                  # 160° visibles
        yb = M + 170
        a0 = _eo(dt / .3)
        d.line([(x0, yb), (x1, yb)], fill=VERDE + (int(230 * a0),), width=3)
        for g in range(-90, 91, 5):
            ang = round(rumbo) + g - (round(rumbo) % 5)
            x = xm + (ang - rumbo) * px
            if x0 < x < x1:
                d.line([(x, yb), (x, yb - (16 if ang % 45 == 0 else 8))], fill=VERDE + (int(200 * a0),), width=2)
        for ang, c in cards:
            dif = (ang - rumbo + 180) % 360 - 180
            x = xm + dif * px
            if x0 + 20 < x < x1 - 20:
                _txt(d, (x, yb + 50), c, fl, VERDE, "mm", 255 * a0)
        for ang, nom in conocidas:
            dif = (ang - rumbo + 180) % 360 - 180
            x = xm + dif * px
            if x0 + 30 < x < x1 - 30:
                d.polygon([(x - 12, yb - 54), (x + 12, yb - 54), (x, yb - 30)], fill=VERDE + (int(255 * a0),))
                _txt(d, (x, yb - 92), nom.upper(), fm, VERDE_T, "mm", 230 * a0)
        if dt > t_q:
            dif = (oculta[0] - rumbo + 180) % 360 - 180
            x = xm + dif * px
            k = _eo((dt - t_q) / .25)
            lat = .5 + .5 * math.sin((dt - t_q) * 8)
            col = ROJO
            d.ellipse((x - 46 * k, yb - 50 - 46 * k, x + 46 * k, yb - 50 + 46 * k), outline=col + (int(255 * k),), width=4)
            d.ellipse((x - (60 + 18 * lat) * k, yb - 50 - (60 + 18 * lat) * k, x + (60 + 18 * lat) * k,
                       yb - 50 + (60 + 18 * lat) * k), outline=col + (int(110 * k),), width=2)
            _txt(d, (x, yb - 50), "?", fq, col, "mm", 255 * k)
            t2 = _marca_t(marcas, 1, t_q + .7)
            k2 = _eo((dt - t2) / .3)
            if k2 > 0:
                s = f"{oculta[1].upper()}  ·  {texto}"
                tw = _ancho(s, ft) / 2 + 20
                xx = min(max(x, x0 + tw), x1 - tw)
                d.rectangle((xx - tw, M + 4, xx + tw, M + 56), fill=ROJO + (int(225 * k2),))
                d.text((xx, M + 30), s, font=ft, fill=(20, 4, 2, int(255 * k2)), anchor="mm")
        return _crt(im, dt, dur)
    return fn


def ramas(origen, opciones, cab="DECISIÓN FINAL", w=1500):
    """(10-dic) ÁRBOL DE CONSECUENCIAS: el nodo `origen` arriba y sus ramas abajo; cada rama = (etiqueta, destino, ruta_foto
    o None, viva) se dibuja con una línea que baja (una por marca); las `viva`=False quedan apagadas con «NADA»."""
    fc = fuente("b", 30, "Bold Condensed")
    fo = ajustar(origen.upper(), "b", 46, w * .6, peso="Bold Condensed")
    fe = fuente("b", 38, "Bold Condensed")
    fd = fuente("b", 38)
    n = len(opciones)
    fw_, fh_ = 250, 200
    h = 640

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        xm = (x0 + x1) / 2
        k0 = _eo((dt - .15) / .35)
        tw = _ancho(origen.upper(), fo) / 2 + 26
        yo = M + 100
        d.rectangle((xm - tw * k0, yo - 34, xm + tw * k0, yo + 34), fill=VERDE + (int(235 * k0),))
        if k0 > .6:
            d.text((xm, yo + 2), origen.upper(), font=fo, fill=OSCURO + (255,), anchor="mm")
        paso = (x1 - x0) / n
        for i, (lab, dest, foto, viva) in enumerate(opciones):
            t_i = _marca_t(marcas, i, .7 + i * .8)
            k = _eo((dt - t_i) / .5)
            if k <= 0:
                continue
            xc = x0 + paso * (i + .5)
            col = VERDE if viva else APAGADO
            ya, yb_ = yo + 34, M + 210
            xa = xm + (xc - xm) * min(1, k * 1.6)
            d.line([(xm, ya), (xm, ya + 20), (xa, ya + 20), (xa, ya + 20 + (yb_ - ya - 20) * k)], fill=col + (255,), width=4)
            if k < .5:
                continue
            k2 = _eo((k - .5) / .5)
            _txt(d, (xc, yb_ + 26), lab.upper(), fe, col, "mm", 255 * k2)
            yf = yb_ + 64
            if foto:
                ph = _foto(foto, fw_, fh_)
                if not viva:
                    ph = Image.blend(ph, Image.new("RGBA", ph.size, (10, 30, 12, 255)), .6)
                ph.putalpha(Image.eval(ph.getchannel("A"), lambda v: int(v * k2)))
                im.alpha_composite(ph, (int(xc - fw_ / 2), int(yf)))
                d.rectangle((xc - fw_ / 2, yf, xc + fw_ / 2, yf + fh_), outline=col + (int(255 * k2),), width=3)
                yd = yf + fh_ + 32
            else:
                yd = yf + 40
            for j, ln in enumerate(_partir(dest, fd, paso - 30)[:2]):
                _txt(d, (xc, yd + j * 36), ln, fd, BLANCO if viva else APAGADO, "mm", 255 * k2)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ================================================================== NUEVAS (fo_lugares_perturbadores, 15-dic-2026; R48)
def _sello(d_im, texto, cx, cy, k, color=ROJO, tam=58, giro=-9):
    """Sello de goma que CAE: entra grande (×1,7) y se asienta con un temblor; `k` 0-1 = avance desde el golpe."""
    if k <= 0:
        return
    f = fuente("b", tam, "Bold Condensed")
    tw = int(_ancho(texto, f)) + 44
    th = tam + 34
    s = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    ds.rectangle((3, 3, tw - 4, th - 4), outline=color + (255,), width=6)
    ds.text((tw / 2, th / 2 + 2), texto, font=f, fill=color + (255,), anchor="mm")
    esc = 1.0 + .7 * (1 - _eo(k / .35))
    s = s.resize((max(2, int(tw * esc)), max(2, int(th * esc))), Image.BICUBIC).rotate(giro, expand=True, resample=Image.BICUBIC)
    a = np.array(s)
    a[..., 3] = (a[..., 3] * min(1.0, k / .12) * .92).astype(np.uint8)
    s = Image.fromarray(a)
    tb = int(round(4 * math.sin(k * 60) * max(0.0, 1 - k / .5))) if k > .35 else 0
    d_im.alpha_composite(s, (int(cx - s.width / 2 + tb), int(cy - s.height / 2)))


def expediente(titulo, sujetos, censura=(), cab="ARCHIVO DE SUJETOS", w=1320):
    """(15-dic) EXPEDIENTE CON SELLOS: fichas de sujetos (código, descripción, veredicto) que se teclean una por marca y, al
    terminar cada una, su veredicto CAE como sello de goma rojo (DESECHADO / ELIMINADA). `censura` = índices cuya
    descripción se tapa con una barra negra que barre de izquierda a derecha («[CENSURADO POR EL DIRECTOR]»)."""
    fc = fuente("b", 30, "Bold Condensed")
    ft = ajustar(titulo.upper(), "b", 44, w - 120, peso="Bold Condensed")
    fk = fuente("mb", 36)
    fd = fuente("m", 30)
    fila = 96
    h = 150 + fila * len(sujetos) + 30

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 10, M + 84), titulo.upper(), ft, BLANCO, "lm", 255 * _eo((dt - .2) / .3))
        for i, (cod, desc, ver) in enumerate(sujetos):
            t_i = _marca_t(marcas, i, .6 + 1.1 * i)
            if dt < t_i:
                continue
            y = M + 140 + i * fila
            d.line([(x0, y + fila - 14), (x1, y + fila - 14)], fill=APAGADO + (160,), width=2)
            _txt(d, (x0 + 10, y + 30), cod, fk, VERDE, "lm", 255)
            vis = int((dt - t_i) * 60)
            xd = x0 + 10 + _ancho(cod, fk) + 30
            _txt(d, (xd, y + 30), desc[:vis], fd, VERDE_T, "lm", 255)
            if i in censura:
                u = _eo((dt - t_i - .5) / .45)
                if u > 0:
                    xr = xd + (x1 - 300 - xd) * u
                    d.rectangle((xd - 6, y + 10, xr, y + 52), fill=(0, 0, 0, 245))
                    if u >= 1:
                        _txt(d, ((xd + xr) / 2, y + 31), "[CENSURADO POR EL DIRECTOR]", fuente("mb", 24), ROJO, "mm", 255,
                             brillo=False)
            t_s = t_i + max(.45, len(desc) / 60) + .15
            if ver and dt >= t_s:
                _sello(im, ver, x1 - 150, y + 32, min(1.0, (dt - t_s) / .9), tam=44, giro=-7 + 5 * (i % 2))
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def test_safe(preguntas, resultado="SINTÉTICO PROBABLE", barra=.87, cab="TEST S.A.F.E. · COVENANT", w=1300):
    """(15-dic) EL TEST DE LA PUERTA: preguntas con opciones A/B/C; en cada marca se escribe una pregunta y el cursor elige
    una opción (la fila se llena de fósforo). Tras la última, la barra PROBABILIDAD se llena hasta `barra` en rojo y
    `resultado` cae como sello. `preguntas` = [(texto, [opciones], elegida)]."""
    fc = fuente("b", 30, "Bold Condensed")
    fq = fuente("b", 36, "Bold Condensed")
    fo = fuente("b", 30)
    fb = fuente("b", 28, "Bold Condensed")
    alto_q = [56 + 46 * len(o) + 20 for _, o, _ in preguntas]
    h = 90 + sum(alto_q) + 130

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        y = M + 76
        fin = .6
        for i, (q, ops, eleg) in enumerate(preguntas):
            t_i = _marca_t(marcas, i, .6 + 1.6 * i)
            if dt >= t_i:
                vis = int((dt - t_i) * 55)
                _txt(d, (x0 + 10, y + 22), f"{i + 1}. " + q[:vis], fq, BLANCO, "lm", 255)
                t_e = t_i + len(q) / 55 + .45
                for j, o in enumerate(ops):
                    k = _eo((dt - t_i - .25 - .1 * j) / .25)
                    if k <= 0:
                        continue
                    yo = y + 66 + j * 46
                    sel = j == eleg and dt >= t_e
                    if sel:
                        u = _eo((dt - t_e) / .25)
                        d.rectangle((x0 + 30, yo - 20, x0 + 30 + (x1 - x0 - 60) * u, yo + 20), fill=VERDE + (230,))
                    _txt(d, (x0 + 46, yo), f"{'ABC'[j]})  {o}", fo, OSCURO if sel else VERDE_T, "lm", 255 * k, brillo=not sel)
                fin = t_e + .5
            y += alto_q[i]
        t_b = _marca_t(marcas, len(preguntas), fin)
        if dt >= t_b and dt >= .6 + 1.6 * (len(preguntas) - 1):
            u = _eo((dt - t_b) / 1.1)
            _txt(d, (x0 + 10, y + 24), "PROBABILIDAD DE SINTÉTICO", fb, VERDE, "lm", 255)
            bx0, bx1 = x0 + 340, x1 - 20
            d.rectangle((bx0, y + 8, bx1, y + 40), outline=VERDE + (255,), width=3)
            d.rectangle((bx0 + 4, y + 12, bx0 + 4 + (bx1 - bx0 - 8) * barra * u, y + 36), fill=ROJO + (235,))
            _txt(d, (bx1 - 10, y + 24), f"{int(barra * 100 * u)} %", fb, BLANCO, "rm", 255)
            if u >= 1:
                _sello(im, resultado, (x0 + x1) / 2, y + 86, min(1.0, (dt - t_b - 1.1) / .9), tam=50)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def informe(titulo, barras, nota=None, cab="INFORME TRIMESTRAL", w=1300):
    """(15-dic) INFORME DE VENTAS de una empresa de antes de la guerra: barras horizontales que crecen una por marca desde la
    línea base del año anterior (gris) hasta la nueva (fósforo), con la cifra «+24 %» que rueda al lado. `barras` =
    [(etiqueta, antes 0-1, despues 0-1, texto_cifra)]. `nota` = línea al pie subrayada en rojo."""
    fc = fuente("b", 30, "Bold Condensed")
    ft = ajustar(titulo.upper(), "b", 42, w - 120, peso="Bold Condensed")
    fe = fuente("b", 32)
    fn_ = fuente("mb", 44)
    fno = ajustar(nota or "", "b", 34, w - 100, peso="Bold Condensed")
    fila = 110
    h = 150 + fila * len(barras) + (80 if nota else 20)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 10, M + 82), titulo.upper(), ft, BLANCO, "lm", 255 * _eo((dt - .2) / .3))
        bx0, bx1 = x0 + 20, x1 - 220
        fin = .6
        for i, (et, a, b, cifra) in enumerate(barras):
            t_i = _marca_t(marcas, i, .7 + 1.2 * i)
            y = M + 140 + i * fila
            k = _eo((dt - .4 - .1 * i) / .3)
            _txt(d, (bx0, y + 14), et, fe, VERDE_T, "lm", 255 * k)
            d.rectangle((bx0, y + 38, bx0 + (bx1 - bx0) * a * k, y + 74), fill=APAGADO + (int(170 * k),))
            if dt >= t_i:
                u = _eo((dt - t_i) / .9)
                xa = bx0 + (bx1 - bx0) * a
                xb = xa + (bx1 - bx0) * (b - a) * u
                d.rectangle((xa, y + 38, xb, y + 74), fill=VERDE + (240,))
                d.polygon([(xb + 4, y + 30), (xb + 26, y + 56), (xb + 4, y + 82)], fill=VERDE + (240,))
                _txt(d, (bx1 + 40, y + 56), cifra, fn_, BLANCO if u < 1 else VERDE, "lm", 255 * min(1.0, u * 2))
                fin = t_i + 1.0
        if nota:
            t_n = _marca_t(marcas, len(barras), fin + .3)
            if dt >= t_n:
                vis = nota[:int((dt - t_n) * 50)]
                yn = M + h - 52
                _txt(d, (x0 + 10, yn), vis, fno, BLANCO, "lm", 255)
                if len(vis) == len(nota):
                    u = _eo((dt - t_n - len(nota) / 50) / .4)
                    d.line([(x0 + 10, yn + 24), (x0 + 10 + _ancho(nota, fno) * u, yn + 24)], fill=ROJO + (240,), width=5)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


def hilo(nodos, titulo="EL CÍRCULO", cierra=True, sello=None, w=1500, h=760):
    """(15-dic) TABLERO DE PISTAS en el Pip-Boy: fotos reales (enmarcadas en fósforo, con su etiqueta) que aparecen una por
    marca y un hilo ROJO que va de la anterior a la nueva, tenso y con un pequeño vaivén; con `cierra` el último tramo vuelve
    a la primera y late el círculo. `nodos` = [(ruta_png, etiqueta, sub, (fx, fy))] con fx, fy en 0-1 del panel.
    `sello` = texto que cae al cerrarse."""
    fc = fuente("b", 30, "Bold Condensed")
    fe = fuente("b", 32, "Bold Condensed")
    fs = fuente("b", 24)
    fotos = []
    for ruta, et, sub, _p in nodos:
        try:
            f = Image.open(ruta).convert("RGBA")
            f.thumbnail((300, 210), Image.LANCZOS)
        except Exception:
            f = Image.new("RGBA", (280, 190), FONDO + (255,))
        fotos.append(f)

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 20, M + w - 20
        _cabecera(d, x0, M + 18, x1, titulo.upper(), fc, 255, _eo(dt / .45))
        pts = [(M + 60 + (w - 120) * fx, M + 90 + (h - 170) * fy) for *_r, (fx, fy) in nodos]
        tiempos = [_marca_t(marcas, i, .5 + 1.2 * i) for i in range(len(nodos))]
        # hilos (debajo de las fotos)
        tramos = [(i - 1, i, tiempos[i]) for i in range(1, len(nodos))]
        if cierra:
            tramos.append((len(nodos) - 1, 0, _marca_t(marcas, len(nodos), tiempos[-1] + 1.0)))
        for a, b, t in tramos:
            if dt < t:
                continue
            u = _eo((dt - t) / .7)
            (xa, ya), (xb, yb) = pts[a], pts[b]
            xm, ym = xa + (xb - xa) * u, ya + (yb - ya) * u
            sag = 18 * math.sin(dt * 2.3 + a) * (1 - u * .6)
            n = 16
            lin = [(xa + (xm - xa) * s / n, ya + (ym - ya) * s / n + sag * math.sin(math.pi * s / n)) for s in range(n + 1)]
            d.line(lin, fill=(170, 20, 20, 255), width=7)
            d.line(lin, fill=(240, 60, 50, 255), width=3)
        for i, ((ruta, et, sub, _p), f) in enumerate(zip(nodos, fotos)):
            if dt < tiempos[i]:
                continue
            k = _eo((dt - tiempos[i]) / .35)
            fx_, fy_ = pts[i]
            fw, fh = f.size
            esc = .6 + .4 * k
            ff = f.resize((max(2, int(fw * esc)), max(2, int(fh * esc))), Image.BICUBIC)
            px, py = int(fx_ - ff.width / 2), int(fy_ - ff.height / 2)
            d.rectangle((px - 6, py - 6, px + ff.width + 6, py + ff.height + 6), fill=FONDO + (240,), outline=VERDE + (255,),
                        width=3)
            a = np.array(ff)
            a[..., 3] = (a[..., 3] * k).astype(np.uint8)
            im.alpha_composite(Image.fromarray(a), (px, py))
            d.ellipse((fx_ - 11, py - 17, fx_ + 11, py + 5), fill=(220, 40, 35, 255), outline=(90, 0, 0, 255), width=2)
            _txt(d, (fx_, py + ff.height + 30), et, fe, BLANCO, "mm", 255 * k)
            if sub:
                _txt(d, (fx_, py + ff.height + 62), sub, fs, VERDE_T, "mm", 255 * k)
        if cierra and sello:
            t_c = _marca_t(marcas, len(nodos), tiempos[-1] + 1.0) + .8
            if dt >= t_c:
                cx = sum(p[0] for p in pts) / len(pts)
                cy = sum(p[1] for p in pts) / len(pts)
                _sello(im, sello, cx, cy, min(1.0, (dt - t_c) / .9), tam=56, giro=-6)
        _pie(d, x0, M + h - 10, x1, 220)
        return _crt(im, dt, dur)
    return fn


# ================================================================== (19-dic, fo_armas_nunca) 4 animaciones NUEVAS (§R48)
_GRIS = (214, 218, 214)
_GRIS_T = (150, 158, 150)


def consola(lineas, sello=None, cab=None, w=1500, vel=34):
    """CONSOLA DE DESARROLLO de Bethesda (la tecla º/~): franja negra translúcida que BAJA desde arriba, texto blanco en
    Consolas, el comando se teclea en la línea de entrada «]» con cursor y, al dar Enter, sube al historial con su
    respuesta en gris debajo. `lineas` = [(comando, respuesta)], uno por marca. `sello` (p. ej. «SOLO CONSOLA») cae al final
    en rojo sobre la franja. Nada de verde: es la consola del motor, no el Pip-Boy."""
    fm = fuente("m", 34)
    fr = fuente("m", 30)
    fc = fuente("b", 26, "Bold Condensed")
    lh = 46
    h = int(70 + lh * (2 * len(lineas) + 1) + 30)
    M = 30

    def fn(dt, dur, marcas):
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((M, M, M + w, M + h), fill=(0, 0, 0, 196))
        d.line([(M, M + h), (M + w, M + h)], fill=_GRIS + (230,), width=3)
        if cab:
            _txt(d, (M + 24, M + 30), cab, fc, _GRIS_T, "lm", 230)
        # cuándo arranca cada comando y cuándo se «envía»
        t_ini = [_marca_t(marcas, k, .45 + 2.2 * k) for k in range(len(lineas))]
        hist = []
        entrada, cur_t = "", 0.0
        for k, (cmd, resp) in enumerate(lineas):
            t0 = t_ini[k]
            t_env = t0 + len(cmd) / vel + .35
            if dt >= t_env:
                hist.append(("] " + cmd, _GRIS))
                if resp and dt >= t_env + .25:
                    hist.append((resp, _GRIS_T))
            elif dt >= t0:
                entrada = cmd[:int((dt - t0) * vel)]
        y_in = M + h - 46
        y = y_in - lh
        for s, col in reversed(hist):                         # el historial crece hacia arriba
            if y < M + 54:
                break
            _txt(d, (M + 28, y), s, fm if col == _GRIS else fr, col, "lm", 255, brillo=False)
            y -= lh
        d.line([(M + 14, y_in - 26), (M + w - 14, y_in - 26)], fill=_GRIS_T + (90,), width=1)
        s = "] " + entrada
        _txt(d, (M + 28, y_in), s, fm, (255, 255, 255), "lm", 255, brillo=False)
        if _cursor(dt):
            xc = M + 28 + _ancho(s, fm) + 4
            d.rectangle((xc, y_in - 17, xc + 18, y_in + 17), fill=(255, 255, 255, 230))
        if sello:
            t_s = _marca_t(marcas, len(lineas), t_ini[-1] + len(lineas[-1][0]) / vel + 1.0)
            _sello(im, sello, M + w - 260, M + h / 2 + 6, (dt - t_s) / .9, tam=64, giro=-7)
        u = _eo(dt / .35)                                     # baja desde arriba como la consola real
        out = Image.new("RGBA", im.size, (0, 0, 0, 0))
        out.alpha_composite(im, (0, int(-(1 - u) * (h + M))))
        q = dur - dt
        return _bgra(out, min(1.0, q / .3) if q < .3 else 1.0)
    return fn


def desborde(titulo, normal, raro, unidad="DAÑO POR DISPARO", cab="COMPARADOR · INV", w=1300, escala=5.0):
    """FUERA DE ESCALA: dos barras de daño sobre la misma regla. La normal (`normal` = (nombre, valor)) se llena a 1/`escala`
    de la regla; la rara (`raro`) crece, llega al borde del panel, lo RAJA y se sale por la derecha con temblor mientras su
    cifra rueda; cae el rótulo rojo «×N FUERA DE ESCALA». Marca 0 = barra normal, marca 1 = barra rara."""
    fc = fuente("b", 30, "Bold Condensed")
    ft = ajustar(titulo, "b", 50, w - 80, peso="Bold Condensed")
    fn_ = fuente("b", 36)
    fv = fuente("mb", 44)
    fx = fuente("b", 46, "Bold Condensed")
    h = 430
    SAL = 300                                                 # lienzo extra a la derecha: por ahí se sale la barra
    tope = normal[1] * escala
    factor = raro[1] / max(1e-6, normal[1])

    def fn(dt, dur, marcas):
        base, M = _panel(w, h)
        im = Image.new("RGBA", (base.width + SAL, base.height), (0, 0, 0, 0))
        im.alpha_composite(base)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 10, M + 84), titulo, ft, VERDE, "lm", 255 * _eo((dt - .1) / .3))
        xb, xe = x0 + 10, x1 - 10                             # regla
        L = xe - xb
        for k in range(6):                                    # marcas de la regla
            xx = xb + L * k / 5
            d.line([(xx, M + h - 70), (xx, M + h - 56)], fill=APAGADO + (255,), width=2)
        d.line([(xb, M + h - 63), (xe, M + h - 63)], fill=APAGADO + (255,), width=2)
        filas = [(normal, _marca_t(marcas, 0, .45), False), (raro, _marca_t(marcas, 1, 1.3), True)]
        for k, ((nom, val), t0, es_raro) in enumerate(filas):
            y = M + 150 + k * 110
            u = (dt - t0) / (1.6 if es_raro else .6)
            if u <= 0:
                continue
            _txt(d, (xb, y), nom, fn_, VERDE_T if not es_raro else BLANCO, "lm", 255 * _eo(u * 3))
            yb = y + 34
            if not es_raro:
                ln = L * (val / tope) * _eo(u)
                d.rectangle((xb, yb, xb + ln, yb + 34), fill=VERDE + (235,))
                _txt(d, (xb + ln + 14, yb + 17), f"{int(round(val * _eo(u))):,}".replace(",", " "), fv, VERDE, "lm", 255)
                continue
            k_v = min(1.0, u) ** 2.2                          # arranca lento y se dispara
            v = val * k_v
            ln = L * v / tope
            tb = 0
            if ln > L:                                        # se sale: tiembla y raja el borde
                tb = int(5 * math.sin(dt * 70))
                ln = L + (SAL + 60) * _eo((ln - L) / (L * 3))
                xr = M + w
                for j in range(5):
                    yy = yb - 30 + j * 22
                    d.line([(xr - 10 + (j % 2) * 18, yy), (xr + 8 - (j % 2) * 16, yy + 22)], fill=ROJO + (255,), width=4)
            d.rectangle((xb, yb + tb, xb + ln, yb + 34 + tb), fill=ROJO + (240,))
            d.rectangle((xb, yb + tb, xb + min(ln, L * normal[1] / tope), yb + 34 + tb), fill=VERDE + (235,))
            sv = f"{int(round(v)):,}".replace(",", " ")
            _txt(d, (min(xb + ln + 14, xe - _ancho(sv, fv)), yb - 26 + tb), sv, fv, BLANCO, "lm", 255)
            if u > 1.05:
                kx = _eo((u - 1.05) / .25)
                sx = f"×{factor:,.0f}  FUERA DE ESCALA".replace(",", " ")
                _txt(d, (xe, M + h - 26), sx, fx, ROJO, "rm", 255 * kx)
        return _crt(im, dt, dur)
    return fn


def cadencia(nombre, por_s, normal, titulo="UN SEGUNDO DE FUEGO", cab="CADENCIA", w=1400, barrido=1.8):
    """UN SEGUNDO, A CÁMARA LENTA: regla de 0 a 1 s y un cabezal que la barre en `barrido` s. En la fila del arma normal
    (`normal` = (nombre, disparos/s)) caen pocos casquillos; en la del arma rara caen `por_s` rayas tan juntas que se vuelven
    una franja que vibra; los contadores suben al paso del cabezal. Marca 0 = arranca el barrido."""
    fc = fuente("b", 30, "Bold Condensed")
    ft = ajustar(titulo, "b", 48, w - 80, peso="Bold Condensed")
    fn_ = fuente("b", 34)
    fv = fuente("mb", 52)
    h = 470

    def fn(dt, dur, marcas):
        im, M = _panel(w, h)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 24, M + w - 24
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .45))
        _txt(d, (x0 + 10, M + 82), titulo, ft, VERDE, "lm", 255 * _eo((dt - .1) / .3))
        xb, xe = x0 + 10, x1 - 200
        L = xe - xb
        t0 = _marca_t(marcas, 0, .7)
        p = max(0.0, min(1.0, (dt - t0) / barrido))
        yr = M + h - 60
        d.line([(xb, yr), (xe, yr)], fill=APAGADO + (255,), width=2)
        for k in range(11):
            d.line([(xb + L * k / 10, yr - (12 if k % 5 == 0 else 6)), (xb + L * k / 10, yr)], fill=APAGADO + (255,), width=2)
        f_r = fuente("b", 24)
        _txt(d, (xb, yr + 22), "0 s", f_r, APAGADO_LEE, "lm", 255)
        _txt(d, (xe, yr + 22), "1 s", f_r, APAGADO_LEE, "rm", 255)
        for k, (nom, n, col) in enumerate([(normal[0], normal[1], VERDE_T), (nombre, por_s, BLANCO)]):
            y = M + 150 + k * 120
            _txt(d, (xb, y), nom, fn_, col, "lm", 255 * _eo((dt - .2 - .15 * k) / .3))
            yb = y + 30
            d.rectangle((xb, yb, xe, yb + 50), outline=APAGADO + (200,), width=1)
            vistos = int(n * p + 1e-6)
            for j in range(vistos):
                xx = xb + L * (j + .5) / n
                if n > 40:
                    jit = int(3 * math.sin(dt * 90 + j))
                    d.line([(xx, yb + 4 + jit), (xx, yb + 46 + jit)], fill=VERDE + (255,), width=2)
                else:
                    d.rectangle((xx - 7, yb + 8, xx + 7, yb + 42), fill=VERDE_T + (255,))
            sv = f"{vistos}"
            _txt(d, (x1 - 20, yb + 25), sv, fv, BLANCO if (k == 1 and 0 < p < 1) else VERDE, "rm", 255 * _eo((dt - .3) / .3))
        if 0 < p < 1:                                         # cabezal
            xc = xb + L * p
            d.line([(xc, M + 160), (xc, yr)], fill=BLANCO + (230,), width=3)
        if p >= 1:
            kx = _eo((dt - t0 - barrido) / .3)
            _txt(d, (xe, M + 82), f"×{por_s / normal[1]:.0f}", fuente("b", 56, "Bold Condensed"), ROJO, "rm", 255 * kx)
        return _crt(im, dt, dur)
    return fn


def ventana(titulo, accion, quien, exito=True, resultado=None, fallo="DESAPARECIDO", cab="OPORTUNIDAD ÚNICA", w=1100):
    """VENTANA DE SEGUNDOS: el aviso de lo que se acaba («TERRY SE LEVANTA»), una barra que se VACÍA y el botón de acción
    «[E] ROBAR» que late. Con `exito` el botón se pulsa en la marca 0 (se llena, la barra se congela y se teclea
    `resultado`); sin él la barra llega a cero y cae el sello `fallo`. `quien` = a quién se le roba (línea de debajo)."""
    fc = fuente("b", 28, "Bold Condensed")
    ft = ajustar(titulo, "b", 50, w - 80, peso="Bold Condensed")
    fq = ajustar(quien, "b", 32, w - 80)
    fb = fuente("b", 42, "Bold Condensed")
    fr = ajustar(resultado or "", "b", 34, w - 80)
    h = 380

    def fn(dt, dur, marcas):
        im, M = _panel(w, h, alfa=.8)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 22, M + w - 22
        _cabecera(d, x0, M + 18, x1, cab, fc, 255, _eo(dt / .4), engrane=False)
        _txt(d, (x0 + 10, M + 82), titulo, ft, VERDE, "lm", 255 * _eo((dt - .1) / .3))
        _txt(d, (x0 + 10, M + 130), quien, fq, VERDE_T, "lm", 255 * _eo((dt - .25) / .3))
        t_p = _marca_t(marcas, 0, dur * .55) if exito else 1e9
        t_fin = dur * .78
        tt = min(dt, t_p)
        resto = max(0.0, 1 - max(0.0, tt - .3) / max(.1, t_fin - .3))
        yb = M + 180
        col = VERDE if resto > .35 else ROJO
        d.rectangle((x0 + 10, yb, x1 - 10, yb + 34), outline=APAGADO + (255,), width=2)
        d.rectangle((x0 + 12, yb + 2, x0 + 12 + (x1 - x0 - 24) * resto, yb + 32), fill=col + (235,))
        pulsado = dt >= t_p
        bw, bh = 300, 70
        bx, by = (x0 + x1) / 2 - bw / 2, yb + 62
        late = 1 + .06 * math.sin(dt * 12) if not pulsado else 1.0
        bw2, bh2 = bw * late, bh * late
        bx2, by2 = bx - (bw2 - bw) / 2, by - (bh2 - bh) / 2
        d.rectangle((bx2, by2, bx2 + bw2, by2 + bh2), outline=VERDE + (255,), width=4,
                    fill=(VERDE + (255,)) if pulsado else (10, 52, 16, 220))
        _txt(d, (bx2 + bw2 / 2, by2 + bh2 / 2), accion, fb, OSCURO if pulsado else VERDE, "mm", 255, brillo=not pulsado)
        if exito and pulsado and resultado:
            _txt(d, (x0 + 10, M + h - 30), resultado[:int((dt - t_p - .2) * 50)], fr, BLANCO, "lm", 255)
        if not exito:
            _sello(im, fallo, (x0 + x1) / 2, yb + 96, (dt - t_fin) / .9, tam=70, giro=-6)
        return _crt(im, dt, dur)
    return fn
