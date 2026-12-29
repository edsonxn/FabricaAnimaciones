# -*- coding: utf-8 -*-
"""MOTION GRAPHICS «interfaz de Skyrim» por código (Crónicas de Tamriel; primer uso `tes_misiones_daedricas`, 13-oct-2026).
Hermano de nucleo/mg_wow.py con la estética de los menús de The Elder Scrolls V: humo negro de bordes difuminados (no caja
con marco), separadores color hueso que se desvanecen en los extremos con un rombo al centro, letra condensada en
MAYÚSCULAS espaciadas (Bahnschrift Condensed, lo más parecido a la Futura Condensed del juego en Windows) y el rojo sangre
para lo daédrico. CERO cifras inventadas: solo números que el guion ya dice.

Uso desde videos/<v>/efectos.py (FX `mg` de nucleo/secuencia_fx.py; acepta de/a o en/dur):
    import mg_tes as T
    FX = [dict(tipo="mg", fn=T.mision("Misión iniciada", "La llamada de Boethiah"), en="Y llegamos al número uno", dur=4.0,
               y=.16, sale=.4)]
  mision(arriba, titulo)                       aviso de misión del juego (arriba al centro, sin panel)
  objeto(nombre, efecto, origen=None)          ficha de objeto del inventario: nombre, separador, efecto con las cifras del guion
  rejilla(titulo, n, encendidas, remate)       n casillas que se llenan en la marca 0; `encendidas` se vuelven rojas en la marca 1
  traiciones(titulo, n, ini, paso, cada, etiqueta)   n siluetas; desde la marca 1 caen una a una (hasta la marca 2) y el
                                               número sube `paso` cada `cada` caídas (Hoja de Ébano: 10 -> 30)
  reloj(titulo, minutos, remate)               anillo que se vacía de mm:00 a 0:00 entre las marcas 0 y 1; remate en la 2
  contadores(titulo, [(etiqueta, valor, i_ini, i_fin), ...], remate=(texto, i))   como mg_wow.contadores, sin íconos
  pegatina(ruta, titulo=None, tam=360)         imagen REAL (wiki) de lo que se nombra como pegatina con borde blanco que rebota y flota
  Con retratos REALES de la wiki (tes_misiones_nunca, 20-oct-2026):
  rehenes(titulo, [(ruta, etiqueta)], arriba, dudas, tachar)   la cabaña: quien está sobre el armario arriba, «?» rojos, aspa
  sospechosos(titulo, pista, falso, culpable)  tablero con hilo rojo: ARRESTADO → el hilo se corta, INOCENTE → EL CARNICERO
  cadena(titulo, [(texto, ruta)])              pasos unidos por eslabones en serpiente; el último eslabón se rompe y arde
  balanza(titulo, izq, [der], remate)          lo que te pagan contra lo que pierdes: cada cosa cae al plato y lo inclina
  tes_cosas_inutiles (23-oct-2026):
  agenda(titulo, [(h0, h1, etiqueta, color)], retrato, remate)   reloj de 24 h con los tramos del día de un PNJ
  lena(titulo, tronco, casa, precio, meta, nombre_casa, remate)  troncos apilados y contador hasta el precio de la casa
  salud(titulo, chico, grande, n_chicos)       barras de salud: lo poco que cura uno contra otro, y cuántos hacen falta
  receta(titulo, [(ruta, nombre)], resultado, efecto, remate)    ingredientes que se funden en el resultado
  trato(titulo, perro, premio_a, premio_b, condiciones, datos, sello)   bifurcación de un trato daédrico
  compraventa(titulo, objeto, [(texto, delta)], remate)          línea de tiempo de compras/ventas con el balance
  tes_armas_poderosas (23-oct-2026):
  ruleta(titulo, [(etiqueta, color)], paradas)   rueda del Wabbajack: en cada marca gira y frena en paradas[k]; lista de resultados
  barras(titulo, [(ruta, etiqueta, valor, i, color)], refs, unidad, remate)   barras comparadas + líneas de referencia punteadas
  niveles(titulo, [(rango, valor)], notas)     escalera del arma nivelada; notas enmarcan la trampa de un nivel
  golpes(titulo, objetivo, salud, [(ruta, arma, a, b)], fases, remate)   golpes para tumbar a X en dos fases (fuego / escarcha)
  tes_cosas_nunca (27-oct-2026):
  plazo(titulo, horas, retrato, avisos, curas, final, remate)   cuenta atrás en una línea de días (sol/luna), avisos del juego
                                               en su hora, remedios que se tachan al acabar (Sanguinare Vampiris, Lydia 72 h)
  paciencia(titulo, retrato, golpes, aviso, estallido, remate)  casillas de aviso que se llenan golpe a golpe y el PNJ se
                                               pone rojo: HOSTIL (fuego amigo)
  escalado(titulo, objeto, contador, niveles_, tu, hitos, remate)   contador que sube tu nivel mientras tu arma se queda; lo
                                               que el mundo trae a cada nivel aparece en la regla (dagas de hierro / dragones)
  reinicio(titulo, objetos, dias, seguro, remate)   cofre con tu botín, calendario que se tacha y todo desaparece; tu casa SEGURO
  tes_misiones_imperdibles (28-oct-2026):
  inversion(titulo, socio, [(monto, motivo)], nota, despierta, remate)   pilas de monedas que crecen pago a pago, «INVERTIDO»
                                               suma, la carta final cae como sello y el que despierta pasa de gris a rojo (Ralis/Ahzidal)
  versiones(titulo, izq, der, veredicto, remate)   dos testimonios enfrentados con retrato, «PRUEBAS: 0» y sello «SIN PRUEBAS»
  fragmentos(titulo, padre, objeto, [(ruta, nombre, lugar)], bono, remate)   un objeto que se parte entre varios: los trozos
                                               vuelan a cada uno, vuelven, se recompone y los portadores se tachan (Gauldur)
  tes_sentinel_teaser (3-nov-2026):
  cifrado(titulo, pares, palabra, remate)      números que giran y dejan su letra (Starfield 19 05 14… = SENTINEL)
  ceguera(titulo, retrato, [(texto, i)], remate)   la barra VISTA de un Sacerdote de la Polilla baja lectura a lectura
  lecturas(titulo, cita, [(nombre, texto, i)]) una cita y sus interpretaciones, la activa encendida y las demás en gris
  narrador(nombre, lema, n=None, de=None)      placa pequeña «NARRA» + nombre de la voz (videos a varias voces; n/de = turno)
  votacion(titulo, nombres, remate)            papeleta: cada marca i enciende el nombre i (quien pide el voto); el remate al final
  tes_reina_loba (13-nov-2026):
  arbol(titulo, personas, lazos, pasos)        árbol genealógico con medallones; marcas que revelan, foco, tachado de muertos
  red(titulo, personas, nexos, pasos)          RELACIONES E INTENCIONES: medallones con «QUIERE: …», nexos animados por tipo
                                               (alianza, odio, traición con daga, manipula con hilo de títere, lealtad,
                                               matrimonio), iconos, cámara que se acerca al foco, «rompe» y «cambia»
  tes_armaduras_poderosas (18-nov-2026): tope(...) · conjunto(...)
  tes_pierdes_siempre (26-nov-2026):
  perdido(titulo, ruta, nombre, causa, evitar, sello, remate)   ficha «LO QUE PIERDES»: qué, cómo; en la marca 2 el retrato
                                               se apaga, candado rojo en la esquina y sello PERDIDO PARA SIEMPRE; marca 3 = cómo evitarlo
  bifurcacion(titulo, raiz, [(ruta, nombre, [cosas]), …], elige, sello, remate)   decisión con dos ramas: la elegida en oro,
                                               la otra gris, tachada y con sello PERDIDO
  tes_haces_mal (30-nov-2026):
  mal_bien(titulo, (ruta, mal), (ruta, bien), dato, remate)   LO QUE HACES (aspa + sello MAL) / HAZLO ASÍ (oro + palomita)
  multiplicador(titulo, base, [(etiqueta, mult, i)], unidad)  el número que se dispara ×N en cada marca y tiembla al llegar
  carrera(titulo, [(etiqueta, bonus_pct, color)], meta)       barras de experiencia que corren a la vez; la más rápida, PRIMERO
  carga(titulo, maximo, [(nombre, peso, i)], sin_peso)        la mochila: contador de peso, SOBRECARGADO; lo que no pesa en oro
  tes_ia_tiempo_real (1-dic-2026, gameplay propio con IA en tiempo real):
  relevos(titulo, [(etiqueta, sub)], directo=(etiqueta, sub), remate)   carrera de relevos (cada estación espera a la anterior);
                                               `directo` = una sola línea con onda continua debajo (la «llamada»)
  nota(titulo, [(campo, valor)], pie)          nota a máquina con cursor: lo que el juego le manda a la IA / la página de un PNJ
  cronometro(titulo, t_ini, t_fin, sello, sub)  cronómetro que arranca en t_ini y se congela en t_fin (s desde `en`) + sello
  latencias(titulo, [(etiqueta, s)], mediana, remate)   barras de tiempos ordenadas, la peor en rojo, línea de mediana
  tira_tiempos(titulo, [(etiqueta, sub, [s], color)], tope, remate)   cada fila un grupo: los puntos caen y se apilan, rombo
                                               en la mediana; fila k en la marca k (modo listo vs modo rápido)
  creditos(titulo, total, por_min, sello, remate)   saldo que se vacía mientras el reloj de plática sube; sello SALDO AGOTADO
  tes_tesoros_escondidos (9-dic-2026):
  ficha_oculta(nombre, visibles, oculta, origen, sello)   la ficha que miente: un barrido rojo destapa la línea que el juego calla
  diario(titulo, lineas, final)                página a mano con resaltador línea a línea; al final, corte de la mina: cascada,
                                               flecha que la cruza y el nicho con el oro y el cráneo
  bendicion(titulo, retrato, por, paso, ini, tope)   anillo por tramos alrededor del objeto + contador de presas con muescas
  cerradura(titulo, gema, n, necesarias, pasos, arenas)   pedestal de n huecos que se llenan, arenas que se encienden, reja que se abre
  cortina(titulo, antes, despues, rotulos, aspa)   niebla que cruza la foto y deja la otra versión del lugar (+ aspa donde estaba)
  tes_dialogos_cambian (11-dic-2026):
  dialogo(npc, retrato, linea, condicion, opciones, elegida)   caja de diálogo: pastilla roja «SI …», frase letra a letra y menú
                                               de respuestas con la barra de oro en la elegida
  selector(titulo, [(etiqueta, frase, i)], retrato, nota)   pastillas de variante (raza, oro, voz): la activa en oro y su frase
  pasaporte(titulo, retrato, nombre, antes, despues, campos, sello)   salvoconducto: colmillos, raza tachada, la nueva a mano, sello
  curriculum(titulo, retrato, [(mérito, i)], rechazo, remate)   solicitud palomeada; la fila rechazada se tacha, la hoja se raja + sello
  tes_parejas_nunca (17-dic-2026):
  votos(titulo, retrato, nombre, [(k, nota, i)], remate)   medallón de la pareja + tarjetas TIENDA/COMIDA/CAMA; la perdida se
                                               apaga, raya roja, candado y nota (la regla visual que se repite por puesto)
  triangulo(titulo, centro, nombre, [(ruta, nombre, rótulo, i, rojo)], corazon_roto=i)   TÚ ♥ pareja --- los que vienen en el
                                               paquete (Aerin, exnovios, Viola), rótulo en placa; el corazón puede partirse
  dote(titulo, [(ruta, concepto, precio, i, rojo)], total=(texto, i))   recibo de boda que se desenrolla; TOTAL con sello
  tes_builds_trampa (18-dic-2026):
  build(titulo, (ruta, raza), [(ruta, nombre, efecto, i)], total=(valor, unidad, i))   ficha de build: medallón de la raza,
                                               ranuras de runas que giran unidas por vetas de oro, contador del daño final
  suma_mal(titulo, [(etiqueta, sub, objetivo, i)], debe=(v, texto, i), da=(v, texto, i), sello)   velocímetro de velocidad de
                                               ataque: la aguja se pasa de «lo justo» a la zona roja, tiembla y cae el sello
  filtro(titulo, entrada, [(etiqueta, «-80 %», resultado, i)], unidad, remate)   lluvia de daño que cada reja corta; lo que
                                               queda, en oro (de cada 1 000 te entran 6)
  recarga(titulo, base, [(etiqueta, fracción, i)], ciclo=(dura, pausa, i))   anillo de recarga al que se le caen tajadas; con
                                               ciclo, DURA (oro) / PAUSA (rojo) y manecilla que no para
  tes_nivel_mal (24-dic-2026):
  inerte(titulo, golpe, coste=(antes, después, i))   la habilidad corre de 15 a 100 y cada impacto marca la misma cifra
  monton(titulo, n, i_todo, i_uno, i_fin)            pila entera = 1 venta · de uno en uno = n ventas
  esfuerzo(titulo, (rótulo, premio), (rótulo, premio), veces)   muralla de bloques (uso) contra monedas (premio)
  clases(titulo, n, i_quema)                         velas que el viento apaga al subir de nivel
  solo_base(titulo, ruta, nombre, base, [(etiqueta, valor, i)], i_corte)   la cuchilla corta todo menos el daño base
  relleno(titulo, i_sube)                            salud, magia y aguante casi vacíos que se llenan de golpe
  tes_seguidores_nunca (25-dic-2026):
  tope_seguidor(numero, nombre, retrato, tope, fijo)   ficha por puesto: cara, vara de nivel que choca con su tope (None = SIN TOPE)
  cartel(retrato, lema, precio, izq, der, …)         anuncio de mercenario en papel: se paga, se rasga la mitad que no era verdad
  grimorio(titulo, ruta, escuela, …)                 libro que se abre y pasa páginas en blanco: 0 HECHIZOS
  borrado(titulo, retrato, nombre, [(ruta, nombre)], i_borra)   el inventario se deshace en ceniza casilla a casilla
  voz_muda(titulo, retrato, nombre, [(orden, i)])    pistas de audio planas con el altavoz tachado
  umbral(titulo, retrato, nombre, [(ruta, nombre, i)], i_dispara)   tubo de recompensa que pasa la raya y cruza un virote
  ordenes(titulo, retrato, nombre, [(orden, i, cumple)])   órdenes que vuelan y rebotan; solo entra la que cumple
  opcion_borrada(titulo, retrato, nombre, opciones, borra, i_borra)   la respuesta del menú se apaga letra a letra
  salon(titulo, [(ruta, nombre, tope, fijo)])        tablero de topes a dos columnas (para captura)
  tes_enemigos_mal (29-dic-2026):
  bestiario(numero, nombre, ruta, mal, bien, elem=[("fuego", 1), "dato"])   página por puesto: lo que haces (tachado) y lo que funciona
  tablon(titulo, [(ruta, foco)], i_sello, sello)     los enemigos caen como páginas clavadas y un sello rojo las golpea
  una_de_diez(titulo, ruta, nombre, i_cura, i_decima)   diez espadazos, nueve se rompen, y su salud sube
  oido(titulo, ruta, nombre, [(etiqueta, alcance, i)])   ondas de ruido que llegan o no al enemigo ciego
  vuelve(titulo, ruta, nombre, i_pegas, i_te_vas, i_fuego)   gráfica viva de la salud que regresa cuando descansas
  escaner(titulo, ruta, i_pega, i_hechizo)           dos estatuas iguales; la Trampa de alma delata a la viva
  rebote(titulo, ruta, nombre, i_golpe, i_vuelve, i_flecha)   tu ataque poderoso regresa; las flechas no
  desde_arriba(titulo, i_frente, i_muerde, i_lado)   plano cenital del dragón: rojo delante, oro al costado
  cazados(titulo, [(ruta, foco, nombre, clave)])     los 15 y su clave en una página (para captura)
"""
import math
import os

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HUESO, BLANCO, GRIS, SANGRE, ORO = (236, 230, 214), (255, 255, 255), (150, 146, 138), (196, 38, 30), (214, 186, 120)
SANGRE_LETRA = (244, 84, 66)
_fc, _bc = {}, {}


def fuente(estilo, tam):
    """estilo = variación de Bahnschrift («Condensed», «SemiBold Condensed», «Bold Condensed», «Light Condensed»)."""
    k = (estilo, tam)
    if k not in _fc:
        f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", tam)
        try:
            f.set_variation_by_name(estilo)
        except Exception:
            pass
        _fc[k] = f
    return _fc[k]


def _pop(dt, dur=0.35):
    if dt <= 0:
        return 0.0
    u = dt / dur
    return 1.0 if u >= 1.6 else 1 - math.exp(-6 * u) * math.cos(9 * u)


def _eo(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def _texto(d, xy, s, f, color, ancla="la", alfa=255, track=0):
    """Texto con sombra suave; track = espacio extra entre letras (px)."""
    if tuple(color[:3]) == SANGRE:                        # 24-dic (§R72): el rojo sangre no se lee como LETRA sobre negro; como mancha sí
        color = SANGRE_LETRA
    a = int(max(0, min(255, alfa)))
    if a <= 0:
        return
    if not track:
        d.text((xy[0] + 2, xy[1] + 2), s, font=f, fill=(0, 0, 0, int(a * .85)), anchor=ancla)
        d.text(xy, s, font=f, fill=tuple(color) + (a,), anchor=ancla)
        return
    ancho = sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1)
    x = xy[0] - (ancho / 2 if ancla[0] == "m" else ancho if ancla[0] == "r" else 0)
    for c in s:
        d.text((x + 2, xy[1] + 2), c, font=f, fill=(0, 0, 0, int(a * .85)), anchor="l" + ancla[1])
        d.text((x, xy[1]), c, font=f, fill=tuple(color) + (a,), anchor="l" + ancla[1])
        x += d.textlength(c, font=f) + track


def _ancho_track(d, s, f, track):
    return sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1)


def separador(d, cx, y, medio, alfa=255, color=HUESO, rombo=True):
    """Línea fina que se desvanece hacia los extremos, con rombo al centro (separador de los menús)."""
    a = alfa / 255
    pasos = 60
    for i in range(pasos):
        u0, u1 = i / pasos, (i + 1) / pasos
        k = (1 - u0) ** 1.4
        for s in (-1, 1):
            d.line([(cx + s * (8 + u0 * medio), y), (cx + s * (8 + u1 * medio), y)], fill=color + (int(230 * k * a),), width=2)
    if rombo:
        d.polygon([(cx - 7, y), (cx, y - 7), (cx + 7, y), (cx, y + 7)], outline=color + (int(255 * a),), fill=(0, 0, 0, int(160 * a)))
        d.polygon([(cx - 3, y), (cx, y - 3), (cx + 3, y), (cx, y + 3)], fill=color + (int(255 * a),))


def _humo(w, h, titulo=None):
    """Panel de humo negro con bordes difuminados + título espaciado con separador debajo (se calcula una vez)."""
    k = (w, h, titulo)
    if k not in _bc:
        M = 60
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((M + 10, M + 10, M + w - 10, M + h - 10), 40, fill=232)  # 30-nov-2026: 205 dejaba pasar el HUD del juego
        m = m.filter(ImageFilter.GaussianBlur(26))
        negro = Image.new("RGBA", im.size, (6, 6, 8, 255))
        negro.putalpha(m)
        im.alpha_composite(negro)
        d = ImageDraw.Draw(im)
        if titulo:
            f = fuente("SemiBold Condensed", 40)
            _texto(d, (M + w / 2, M + 48), titulo.upper(), f, HUESO, "mm", track=5)
            separador(d, M + w / 2, M + 84, min(w * .42, _ancho_track(d, titulo.upper(), f, 5) / 2 + 120))
        _bc[k] = (im, M)
    im, M = _bc[k]
    return im.copy(), M


def _salida(im, dt, pop=True):
    s = _pop(dt, .45) if pop else _eo(dt / .35)
    if s <= 0.02:
        return np.zeros((2, 2, 4), np.uint8)
    if pop and abs(s - 1) > .004:
        im = im.resize((max(2, int(im.width * s)), max(2, int(im.height * s))), Image.BILINEAR)
    elif not pop and s < 1:
        a = np.array(im)
        a[..., 3] = (a[..., 3] * s).astype(np.uint8)
        return a[..., [2, 1, 0, 3]].copy()
    return np.array(im)[..., [2, 1, 0, 3]].copy()


# ------------------------------------------------------------------ aviso de misión
def mision(arriba, titulo, ancho=1500, color_titulo=HUESO):
    """«MISIÓN INICIADA» chico y espaciado entre dos separadores; debajo el nombre de la misión, que entra cerrando el
    espaciado (como el aviso del juego). Sin panel: solo una sombra difusa detrás para que se lea sobre cualquier clip."""
    h = 190
    f1, f2 = fuente("Condensed", 34), fuente("SemiBold Condensed", 70)

    def fn(dt, dur, marcas):
        M = 40
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle((M + ancho * .12, M + 14, M + ancho * .88, M + h - 4), 60, fill=215)  # 30-nov-2026: 150 dejaba leer el texto del clip
        sombra = Image.new("RGBA", im.size, (0, 0, 0, 255))
        sombra.putalpha(sh.filter(ImageFilter.GaussianBlur(30)))
        im.alpha_composite(sombra)
        d = ImageDraw.Draw(im)
        a = 255 * _eo(dt / .5)
        cx = M + ancho / 2
        s1 = arriba.upper()
        _texto(d, (cx, M + 50), s1, f1, GRIS, "mm", a, track=6)
        mitad = _ancho_track(d, s1, f1, 6) / 2
        for s in (-1, 1):                               # separadores a los lados del rótulo chico
            x0 = cx + s * (mitad + 24)
            for i in range(40):
                u0, u1 = i / 40, (i + 1) / 40
                d.line([(x0 + s * u0 * 240, M + 50), (x0 + s * u1 * 240, M + 50)], fill=HUESO + (int(a * .9 * (1 - u0)),), width=2)
        tr = 4 + 26 * (1 - _eo(dt / .9))                # el título entra cerrando el espaciado
        _texto(d, (cx, M + 128), titulo.upper(), f2, color_titulo, "mm", a, track=tr)
        sale = max(0.0, min(1.0, (dur - dt) / .45))
        arr = np.array(im)
        arr[..., 3] = (arr[..., 3] * sale).astype(np.uint8)
        return arr[..., [2, 1, 0, 3]].copy()
    return fn


# ------------------------------------------------------------------ ficha de objeto
def _partir(d, s, f, ancho):
    lineas, cur = [], ""
    for w in s.split():
        prueba = (cur + " " + w).strip()
        if d.textlength(prueba, font=f) <= ancho or not cur:
            cur = prueba
        else:
            lineas.append(cur)
            cur = w
    return lineas + [cur] if cur else lineas


def objeto(nombre, efecto, origen=None, ancho=780, rojo=False):
    """Ficha del inventario: `origen` gris arriba (p. ej. «Artefacto de Mephala»), nombre en mayúsculas, separador y el
    efecto centrado. En `efecto`, lo que va entre *asteriscos* sale en blanco y negrita (las cifras, como en el juego)."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    fe, fb = fuente("Condensed", 36), fuente("Bold Condensed", 36)
    lineas = _partir(tmp, efecto.replace("*", ""), fe, ancho - 110)
    fn_ = fuente("SemiBold Condensed", 56)
    nombres = _partir(tmp, nombre.upper(), fn_, ancho - 160)      # nombre largo (un título de video) en dos líneas
    h = (60 if origen else 20) + 96 + 66 * (len(nombres) - 1) + 40 + len(lineas) * 50 + 40

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h)
        d = ImageDraw.Draw(im)
        y = M + 30
        if origen:
            _texto(d, (M + ancho / 2, y + 16), origen.upper(), fuente("Condensed", 30), GRIS, "mm", track=4)
            y += 48
        for k, ln in enumerate(nombres):
            _texto(d, (M + ancho / 2, y + 40 + 66 * k), ln, fn_, SANGRE if rojo else HUESO, "mm", track=3)
        y += 92 + 66 * (len(nombres) - 1)
        separador(d, M + ancho / 2, y, ancho * .40)
        y += 34
        # efecto: reparte las palabras con su estilo (normal gris claro / *negrita blanca*)
        palabras, neg, pegado = [], False, False
        for trozo in efecto.split("*"):
            ws = trozo.split()
            if ws and pegado and not trozo[0].isspace():     # «*10*.»: el punto va con la palabra en negrita
                palabras[-1] = (palabras[-1][0] + ws[0], palabras[-1][1])
                ws = ws[1:]
            for w in ws:
                palabras.append((w, neg))
            pegado = bool(trozo) and not trozo[-1].isspace() and bool(palabras)
            neg = not neg
        i = 0
        for ln in lineas:
            n = len(ln.split())
            tramo = palabras[i:i + n]
            i += n
            anchos = [d.textlength(w, font=fb if b else fe) for w, b in tramo]
            esp = d.textlength(" ", font=fe)
            x = M + ancho / 2 - (sum(anchos) + esp * (len(tramo) - 1)) / 2
            for (w, b), aw in zip(tramo, anchos):
                _texto(d, (x, y + 25), w, fb if b else fe, BLANCO if b else (205, 200, 190), "lm")
                x += aw + esp
            y += 50
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ rejilla de probabilidad
def rejilla(titulo, n=100, encendidas=2, remate=None, cols=20, ancho=1180):
    """n casillas (cols por fila) que aparecen en barrido desde la marca 0; en la marca 1 `encendidas` casillas (repartidas)
    se vuelven rojo sangre con destello; remate = (texto, i_marca) en grande abajo."""
    T, G = 40, 9
    filas_ = math.ceil(n / cols)
    w_rej = cols * T + (cols - 1) * G
    h = 110 + filas_ * (T + G) + (96 if remate else 30)
    rojas = set(range(n)) if encendidas >= n else {int(round((k + .5) * n / encendidas + 7)) % n for k in range(encendidas)}

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .3
        t1 = marcas[1] if len(marcas) > 1 else t0 + 2
        x0, y0 = M + (ancho - w_rej) / 2, M + 112
        for i in range(n):
            r, c = divmod(i, cols)
            u = dt - t0 - (r + c) * .025
            if u <= 0:
                continue
            a = 255 * _eo(u / .25)
            x, y = x0 + c * (T + G), y0 + r * (T + G)
            roja = i in rojas and dt >= t1
            if roja:
                v = dt - t1
                s = _pop(v, .3)
                e = int((T / 2) * (1 - s))
                d.rectangle((x - 3, y - 3, x + T + 3, y + T + 3), outline=SANGRE + (int(255 * max(0, 1 - v)),), width=3)
                d.rectangle((x + e, y + e, x + T - e, y + T - e), fill=SANGRE + (255,))
            else:
                d.rectangle((x, y, x + T, y + T), fill=(30, 29, 27, int(a * .9)), outline=HUESO + (int(a * .45),), width=1)
        if remate and len(marcas) > remate[1] and dt >= marcas[remate[1]]:
            s = _pop(dt - marcas[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 52), remate[0].upper(), fuente("Bold Condensed", max(8, int(56 * s))), SANGRE, "mm", track=3)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ siluetas que caen (Hoja de Ébano)
def _silueta(d, x, y, t, color, a):
    """Busto simple: cabeza y hombros."""
    r = t * .17
    d.ellipse((x + t / 2 - r, y + t * .04, x + t / 2 + r, y + t * .04 + 2 * r), fill=color + (int(a),))
    d.pieslice((x + t * .12, y + t * .46, x + t * .88, y + t * 1.3), 180, 360, fill=color + (int(a),))


def traiciones(titulo, n=10, ini=10, paso=4, cada=2, etiqueta="Absorber salud", ancho=1360):
    """n siluetas hueso aparecen en la marca 0; entre las marcas 1 y 2 caen una a una (se vuelven rojo sangre con una
    tachadura) y el número de la derecha sube `paso` cada `cada` caídas, de `ini` a ini + paso * n / cada."""
    T, G = 74, 18
    w_s = n * T + (n - 1) * G
    h = 110 + T + 30 + 70

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .3
        t1 = marcas[1] if len(marcas) > 1 else t0 + 1.5
        t2 = marcas[2] if len(marcas) > 2 else t1 + 3
        x0, y0 = M + 60, M + 116
        caidas = 0
        for i in range(n):
            u = dt - t0 - i * .06
            if u <= 0:
                continue
            x = x0 + i * (T + G)
            tc = t1 + (t2 - t1) * i / max(1, n - 1) if n > 1 else t1
            if dt >= tc:
                caidas += 1
                v = dt - tc
                _silueta(d, x, y0 + 6 * _eo(v / .3), T, SANGRE, 255)
                k = _eo(v / .2)
                d.line([(x + 6, y0 + 8), (x + 6 + (T - 12) * k, y0 + 8 + (T - 4) * k)], fill=(10, 8, 8, 255), width=6)
            else:
                _silueta(d, x, y0, T, HUESO, 255 * _eo(u / .25))
        valor = ini + paso * (caidas // cada)
        xr = M + 60 + w_s + 40
        _texto(d, (xr + (ancho - 60 - w_s - 100) / 2 + 20, y0 + 18), etiqueta.upper(), fuente("Condensed", 26), GRIS, "mm", track=3)
        _texto(d, (xr + (ancho - 60 - w_s - 100) / 2 + 20, y0 + 68), str(valor), fuente("Bold Condensed", 78),
               SANGRE if caidas >= n else BLANCO, "mm")
        _texto(d, (M + ancho / 2, M + h - 40), f"{caidas} DE {n}", fuente("SemiBold Condensed", 34),
               SANGRE if caidas else GRIS, "mm", track=4)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ reloj que se vacía (Anillo de Namira)
def reloj(titulo, minutos=5, remate=None, ancho=760):
    """Anillo hueso lleno con «m:00» en la marca 0; entre las marcas 0 y 1 se vacía a 0:00 (el último tramo en rojo);
    remate = (texto, i_marca)."""
    R = 128
    h = 110 + 2 * R + 40 + (80 if remate else 10)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t0 = marcas[0] if marcas else .3
        t1 = marcas[1] if len(marcas) > 1 else t0 + 3
        u = 0.0 if dt < t0 else min(1.0, (dt - t0) / max(.3, t1 - t0))
        resto = minutos * 60 * (1 - u)
        cx, cy = M + ancho / 2, M + 110 + R + 10
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(60, 58, 54, 255), width=16)
        col = SANGRE if u > .8 else HUESO
        if u < 1:
            d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * (1 - u), fill=col + (255,), width=16)
        _texto(d, (cx, cy), f"{int(resto // 60)}:{int(resto % 60):02d}", fuente("Bold Condensed", 96), SANGRE if u >= 1 else BLANCO, "mm")
        if remate and len(marcas) > remate[1] and dt >= marcas[remate[1]]:
            s = _pop(dt - marcas[remate[1]], .35)
            _texto(d, (cx, M + h - 46), remate[0].upper(), fuente("Bold Condensed", max(8, int(46 * s))), SANGRE, "mm", track=3)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ contadores
def contadores(titulo, filas_, remate=None, ancho=1100):
    """filas_ = [(etiqueta, valor, i_ini, i_fin), ...]: la fila aparece en la marca i_ini (None = desde el inicio) y su número
    corre de 0 a `valor` hasta la marca i_fin. remate = (texto, i_marca) en rojo sangre."""
    AF = 84
    h = 110 + len(filas_) * AF + (80 if remate else 20)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        for k, (et, valor, i0, i1) in enumerate(filas_):
            t0 = marcas[i0] if i0 is not None and i0 < len(marcas) else 0.0
            t1 = marcas[i1] if i1 is not None and i1 < len(marcas) else t0 + 2.0
            if dt < t0:
                continue
            y = M + 120 + k * AF
            a = 255 * _eo((dt - t0) / .3)
            _texto(d, (M + 70, y + 30), et.upper(), fuente("Condensed", 40), HUESO, "lm", a, track=3)
            u = (dt - t0) / max(.3, t1 - t0)
            v = valor if u >= 1 else int(round(valor * (1 - (1 - max(0.0, u)) ** 2.2)))
            _texto(d, (M + ancho - 70, y + 30), str(max(v, 0)), fuente("Bold Condensed", 66), BLANCO, "rm", a)
            if k < len(filas_) - 1:
                separador(d, M + ancho / 2, y + 74, ancho * .38, a * .5, rombo=False)
        if remate and len(marcas) > remate[1] and dt >= marcas[remate[1]]:
            s = _pop(dt - marcas[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 50), remate[0].upper(), fuente("Bold Condensed", max(8, int(48 * s))), SANGRE, "mm", track=3)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ pegatina (17-oct-2026, petición del usuario)
def _base_pegatina(ruta, tam, borde=12):
    """Recorte con borde blanco y sombra. Render con fondo transparente (íconos de la wiki) -> contorno blanco que sigue la
    silueta; foto opaca (retratos de PNJ) -> rectángulo de esquinas redondeadas con marco blanco."""
    im = Image.open(ruta).convert("RGBA")
    a = np.array(im)[..., 3]
    recorte = (a < 10).mean() > .12
    if recorte:
        im = im.crop(im.getbbox())
    esc = tam / max(im.size)
    im = im.resize((max(2, int(im.width * esc)), max(2, int(im.height * esc))), Image.LANCZOS)
    P = borde * 3
    lienzo = Image.new("RGBA", (im.width + 2 * P, im.height + 2 * P), (0, 0, 0, 0))
    if recorte:
        al = Image.new("L", lienzo.size, 0)
        al.paste(im.getchannel("A"), (P, P))
        al = al.point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(2 * borde + 1)).filter(ImageFilter.GaussianBlur(1.2))
    else:
        al = Image.new("L", lienzo.size, 0)
        ImageDraw.Draw(al).rounded_rectangle((P - borde, P - borde, P + im.width + borde, P + im.height + borde), radius=borde * 2, fill=255)
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=borde, fill=255)
        im.putalpha(m)
    sombra = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
    sombra.putalpha(al.point(lambda v: int(v * .55)).filter(ImageFilter.GaussianBlur(9)))
    lienzo.alpha_composite(sombra, (6, 10))
    blanco = Image.new("RGBA", lienzo.size, (250, 247, 238, 0))
    blanco.putalpha(al)
    lienzo.alpha_composite(blanco)
    lienzo.alpha_composite(im, (P, P))
    return lienzo


def pegatina(ruta, titulo=None, tam=360, giro=-6.0):
    """Imagen REAL de lo que nombra la voz (objeto, ropa, personaje) como pegatina: entra con rebote girando hasta quedar
    inclinada `giro` grados, se balancea y flota suave mientras está en pantalla; `titulo` en una píldora hueso debajo.
    La salida la hace el FX (`sale=`). Imágenes: la wiki de Fandom (elderscrolls.fandom.com, prop=pageimages)."""
    base = _base_pegatina(ruta, tam)
    if titulo:
        f = fuente("Bold Condensed", 34)
        tw = int(_ancho_track(ImageDraw.Draw(base), titulo.upper(), f, 2)) + 44
        alto = base.height + 40
        lien = Image.new("RGBA", (max(base.width, tw + 20), alto), (0, 0, 0, 0))
        lien.alpha_composite(base, ((lien.width - base.width) // 2, 0))
        d = ImageDraw.Draw(lien)
        cx, y0 = lien.width / 2, base.height - 46
        d.rounded_rectangle((cx - tw / 2, y0, cx + tw / 2, y0 + 52), radius=26, fill=(18, 16, 14, 235), outline=HUESO + (255,), width=2)
        _texto(d, (cx, y0 + 26), titulo.upper(), f, HUESO, "mm", track=2)
        base = lien

    def fn(dt, dur, marcas):
        s = _pop(dt, .42)
        if s <= 0.02:
            return np.zeros((2, 2, 4), np.uint8)
        ang = giro * min(1.0, dt / .5) + (1 - min(1.0, dt / .5)) * -22 + 2.2 * math.sin(dt * 2.1)
        im = base.rotate(ang, resample=Image.BICUBIC, expand=True)
        k = s * (1 + .025 * math.sin(dt * 3.0))
        im = im.resize((max(2, int(im.width * k)), max(2, int(im.height * k))), Image.BILINEAR)
        a = np.array(im)[..., [2, 1, 0, 3]]
        fl = int(round(7 * math.sin(dt * 1.7)))           # flota: margen arriba/abajo que se desplaza
        out = np.zeros((a.shape[0] + 16, a.shape[1], 4), np.uint8)
        out[8 + fl:8 + fl + a.shape[0]] = a
        return out
    return fn


# ======================================================================= MG nuevos de `tes_misiones_nunca` (19/20-oct-2026)
# Retratos REALES (pegatinas/<slug>.png de la wiki) dentro del humo de la interfaz, animados por las marcas de la voz.
_rc = {}


def _retrato(ruta, w, h, gris=0.0):
    """Recorte w×h de la parte alta de la imagen (las caras de los PNJ están arriba) con esquinas redondeadas y filete hueso.
    gris 0..1 = desaturado y oscurecido (el que sale de la historia)."""
    k = (ruta, w, h)
    if k not in _rc:
        im = Image.open(ruta).convert("RGBA")
        if (np.array(im)[..., 3] < 10).mean() > .12:            # objeto con fondo transparente: entero, centrado sobre oscuro
            im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
            esc = min((w - 24) / im.width, (h - 24) / im.height)
            im = im.resize((max(2, int(im.width * esc)), max(2, int(im.height * esc))), Image.LANCZOS)
            fondo = Image.new("RGBA", (w, h), (86, 78, 66, 255))  # 30-nov-2026: sobre (30,28,26) el objeto oscuro y en gris desaparecía
            fondo.alpha_composite(im, ((w - im.width) // 2, (h - im.height) // 2))
            im = fondo
        else:
            if im.height > im.width * 1.2:                      # retrato de cuerpo entero: cabeza y torso
                im = im.crop((int(im.width * .14), 0, int(im.width * .86), int(im.height * .58)))
            esc = max(w / im.width, h / im.height)
            im = im.resize((max(w, int(im.width * esc)), max(h, int(im.height * esc))), Image.LANCZOS)
            x0 = (im.width - w) // 2
            y0 = int(min(im.height - h, im.height * .03)) if im.height > im.width else (im.height - h) // 2
            im = im.crop((x0, y0, x0 + w, y0 + h))
            a = np.array(im).astype(np.float32)               # fotos oscuras del juego (Astrid): subir la luz
            lum = a[..., :3].mean()
            if lum < 80:
                a[..., :3] = 255 * (a[..., :3] / 255) ** (math.log(80 / 255) / math.log(max(lum, 8) / 255))
                im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=14, fill=255)
        im.putalpha(m)
        _rc[k] = im
    im = _rc[k].copy()
    if gris > 0:
        a = np.array(im).astype(np.float32)
        l = a[..., :3].mean(axis=2, keepdims=True)
        a[..., :3] = (a[..., :3] * (1 - gris) + l * gris) * (1 - .45 * gris)
        im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im


def _marco(d, x, y, w, h, color, a, ancho=3):
    d.rounded_rectangle((x - 4, y - 4, x + w + 4, y + h + 4), radius=17, outline=tuple(color) + (int(a),), width=ancho)


def _tacha(d, x, y, w, h, u, color=SANGRE, ancho=12):
    """Aspa roja que se dibuja en dos trazos (u 0..1)."""
    u1, u2 = min(1.0, u * 2), max(0.0, u * 2 - 1)
    if u1 > 0:
        d.line([(x + 10, y + 10), (x + 10 + (w - 20) * u1, y + 10 + (h - 20) * u1)], fill=color + (255,), width=ancho)
    if u2 > 0:
        d.line([(x + w - 10, y + 10), (x + w - 10 - (w - 20) * u2, y + 10 + (h - 20) * u2)], fill=color + (255,), width=ancho)


def _sello(im, cx, cy, texto, u, color=SANGRE, giro=-12, tam=58):
    """Sello de tinta que cae desde grande (u 0..1) y se queda torcido."""
    if u <= 0:
        return
    f = fuente("Bold Condensed", tam)
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    tw = int(_ancho_track(tmp, texto, f, 4)) + 50
    th = tam + 34
    s = Image.new("RGBA", (tw + 20, th + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.rounded_rectangle((10, 10, tw + 10, th + 10), radius=8, outline=color + (255,), width=6)
    d.rounded_rectangle((18, 18, tw + 2, th + 2), radius=5, outline=color + (170,), width=2)
    _texto(d, (10 + tw / 2, 10 + th / 2 + 2), texto, f, color, "mm", track=4)
    k = 1 + 1.4 * (1 - _eo(u / .6))
    s = s.rotate(giro, resample=Image.BICUBIC, expand=True)
    s = s.resize((max(2, int(s.width * k)), max(2, int(s.height * k))), Image.BILINEAR)
    a = np.array(s)
    a[..., 3] = (a[..., 3] * min(1.0, u / .25)).astype(np.uint8)
    im.alpha_composite(Image.fromarray(a), (int(cx - s.width / 2), int(cy - s.height / 2)))


# ------------------------------------------------------------------ la cabaña (rehenes)
def rehenes(titulo, personas, arriba=None, dudas=None, tachar=(), ancho=1500):
    """La cabaña abandonada. personas = [(ruta, etiqueta), ...]; `arriba` = índice de quien está sentado encima del armario
    (más grande, arriba al centro, con filete rojo). Cada persona entra con su marca (marca i = persona i). `dudas` = marca en la
    que aparece un «?» rojo sobre cada uno de los demás (cuál tiene el contrato). tachar = [(índice, marca), ...]: aspa roja y
    el retrato se apaga; si es el de `arriba`, el título se vuelve rojo. Puerta cerrada dibujada a la derecha."""
    RW, RH = 230, 300
    otros = [i for i in range(len(personas)) if i != arriba]
    h = 110 + (RH + 90 if arriba is not None else 0) + RH + 110

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (len(personas) + 4)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        tach = {i: mk[m] if m < len(mk) else 99 for i, m in tachar}
        y_fila = M + 120 + (RH + 90 if arriba is not None else 0)
        xs = {}
        sep = 70
        w_f = len(otros) * RW + (len(otros) - 1) * sep
        for k, i in enumerate(otros):
            xs[i] = (M + (ancho - w_f) / 2 - 90 + k * (RW + sep), y_fila)
        if arriba is not None:
            xs[arriba] = (M + ancho / 2 - 90 - RW / 2, M + 116)
        # puerta cerrada a la derecha (tablones + barra)
        px, py = M + ancho - 250, y_fila - 40
        a_p = 255 * _eo((dt - mk[0]) / .5)
        for t in range(4):
            d.rectangle((px + t * 42, py, px + t * 42 + 38, py + RH + 40), fill=(52, 40, 30, int(a_p)), outline=(20, 15, 10, int(a_p)))
        d.rectangle((px - 8, py + RH * .45, px + 176, py + RH * .45 + 26), fill=(90, 70, 50, int(a_p)))
        _texto(d, (px + 84, py + RH + 74), "CERRADA", fuente("SemiBold Condensed", 32), GRIS, "mm", a_p, track=4)
        for i, (ruta, et) in enumerate(personas):
            t0 = mk[i]
            if dt < t0:
                continue
            u = _eo((dt - t0) / .45)
            x, y = xs[i]
            y += 30 * (1 - u)
            ut = _eo((dt - tach.get(i, 99)) / .5)
            r = _retrato(ruta, RW, RH, gris=.85 * ut)
            if u < 1:
                a = np.array(r)
                a[..., 3] = (a[..., 3] * u).astype(np.uint8)
                r = Image.fromarray(a)
            im.alpha_composite(r, (int(x), int(y)))
            col = SANGRE if i == arriba else HUESO
            _marco(d, x, y, RW, RH, col, 255 * u, 4 if i == arriba else 2)
            _texto(d, (x + RW / 2, y + RH + 34), et.upper(), fuente("SemiBold Condensed", 34),
                   SANGRE if (i == arriba or ut > .5) else HUESO, "mm", 255 * u, track=3)
            if ut > 0:
                _tacha(d, x, y, RW, RH, ut)
            if dudas is not None and i != arriba and ut <= 0 and dt >= mk[dudas]:
                s = _pop(dt - mk[dudas] - .12 * otros.index(i), .35)
                if s > .02:
                    cx, cy = x + RW - 16, y + 14
                    rr = 34 * s
                    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=SANGRE + (255,), outline=BLANCO + (255,), width=3)
                    _texto(d, (cx, cy + 2), "?", fuente("Bold Condensed", max(8, int(52 * s))), BLANCO, "mm")
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ el tablero del Carnicero
def sospechosos(titulo, pista, falso, culpable, ancho=1500):
    """Tablero de corcho en humo. pista/falso/culpable = (ruta, etiqueta). marca 0: la pista (amuleto) al centro · marca 1:
    el sospechoso falso a la izquierda, unido por hilo rojo · marca 2: sello ARRESTADO sobre él · marca 3: el hilo se corta y
    el sello cambia a INOCENTE · marca 4: el culpable a la derecha, hilo nuevo y sello EL CARNICERO."""
    RW, RH = 300, 380
    h = 110 + RH + 120

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        y = M + 118
        cx = M + ancho / 2
        xs = {"pista": cx - 140, "falso": M + 90, "culpable": M + ancho - 90 - RW}
        pw = 280
        u_p = _eo((dt - mk[0]) / .45)
        u_f = _eo((dt - mk[1]) / .45)
        u_c = _eo((dt - mk[4]) / .45)
        corte = _eo((dt - mk[3]) / .35)
        # hilos rojos (se dibujan antes de los retratos)
        pc = (cx, y + 120)
        if u_f > 0:
            pf = (xs["falso"] + RW / 2, y + 40)
            k = u_f
            if corte <= 0:
                d.line([pc, (pc[0] + (pf[0] - pc[0]) * k, pc[1] + (pf[1] - pc[1]) * k)], fill=SANGRE + (230,), width=4)
            else:                                           # se corta: dos trozos que caen
                mx, my = (pc[0] + pf[0]) / 2, (pc[1] + pf[1]) / 2
                caida = 60 * corte
                d.line([pc, (mx + 20, my + caida)], fill=SANGRE + (int(230 * (1 - corte * .7)),), width=4)
                d.line([pf, (mx - 20, my + caida)], fill=SANGRE + (int(230 * (1 - corte * .7)),), width=4)
        if u_c > 0:
            pq = (xs["culpable"] + RW / 2, y + 40)
            d.line([pc, (pc[0] + (pq[0] - pc[0]) * u_c, pc[1] + (pq[1] - pc[1]) * u_c)], fill=SANGRE + (255,), width=5)
        for clave, (ruta, et), u, w_, h_ in (("pista", pista, u_p, pw, pw), ("falso", falso, u_f, RW, RH),
                                              ("culpable", culpable, u_c, RW, RH)):
            if u <= 0:
                continue
            x = xs[clave]
            yy = y + (40 if clave == "pista" else 0) + 26 * (1 - u)
            r = _retrato(ruta, w_, h_, gris=.6 * corte if clave == "falso" else 0)
            if u < 1:
                a = np.array(r)
                a[..., 3] = (a[..., 3] * u).astype(np.uint8)
                r = Image.fromarray(a)
            im.alpha_composite(r, (int(x), int(yy)))
            _marco(d, x, yy, w_, h_, SANGRE if clave == "culpable" else HUESO, 255 * u, 4 if clave == "culpable" else 2)
            d.ellipse((x + w_ / 2 - 11, yy - 15, x + w_ / 2 + 11, yy + 7), fill=SANGRE + (int(255 * u),),
                      outline=(40, 0, 0, int(255 * u)), width=2)       # chincheta
            _texto(d, (x + w_ / 2, yy + h_ + 36), et.upper(), fuente("SemiBold Condensed", 34),
                   SANGRE if clave == "culpable" else HUESO, "mm", 255 * u, track=3)
        if dt >= mk[2] and u_f > 0:
            u_s = (dt - mk[2]) if dt < mk[3] else 1.0
            _sello(im, xs["falso"] + RW / 2, y + RH * .55, "INOCENTE" if corte > .5 else "ARRESTADO", min(1.0, u_s),
                   color=GRIS if corte > .5 else SANGRE, giro=-12)
        if u_c > 0 and dt >= mk[4] + .5:
            _sello(im, xs["culpable"] + RW / 2, y + RH * .55, "EL CARNICERO", min(1.0, dt - mk[4] - .5), giro=10)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ la cadena de la Hermandad
def cadena(titulo, pasos, ancho=1760):
    """pasos = [(texto, ruta|None), ...] en dos filas de 3. Marca i = entra el paso i (retrato chico arriba, texto debajo) con un
    eslabón que lo une al anterior. Marca len(pasos): el último eslabón se rompe (las dos mitades se separan con chispas) y el
    último paso arde en rojo. Lo usé para boda → Emperador → sopa → doble → traición → santuario en llamas."""
    n = len(pasos)
    por_fila = math.ceil(n / 2)
    CW, CH, IMG = 380, 250, 150
    h = 110 + 2 * CH + 70

    def _eslabon(d, x0, y0, x1, y1, u, a, roto=0.0):
        """Dos óvalos entrelazados entre (x0,y0) y (x1,y1); roto 0..1 los separa."""
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        vert = abs(y1 - y0) > abs(x1 - x0)
        for s in (-1, 1):
            off = s * (16 + 22 * roto)
            if vert:
                c = (mx + 4 * s * roto, my + off)
                bb = (c[0] - 14, c[1] - 22, c[0] + 14, c[1] + 22)
            else:
                c = (mx + off, my + 4 * s * roto)
                bb = (c[0] - 22, c[1] - 14, c[0] + 22, c[1] + 14)
            col = SANGRE if roto > 0 else ORO
            d.ellipse(bb, outline=col + (int(a * u),), width=6)
        col = HUESO + (int(170 * u * (1 - roto)),)
        if vert:
            d.line([(x0, y0), (mx, my - 38)], fill=col, width=3)
            d.line([(mx, my + 38), (x1, y1)], fill=col, width=3)
        else:
            d.line([(x0, y0), (mx - 38, my)], fill=col, width=3)
            d.line([(mx + 38, my), (x1, y1)], fill=col, width=3)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 2)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        pos = []
        x_ini = M + (ancho - (por_fila * CW + (por_fila - 1) * 150)) / 2
        for i in range(n):
            fila, col = divmod(i, por_fila)
            if fila % 2:                                   # la segunda fila va de derecha a izquierda (serpiente)
                col = por_fila - 1 - col
            pos.append((x_ini + col * (CW + 150), M + 116 + fila * (CH + 40)))
        rompe = _eo((dt - mk[n]) / .5)
        for i in range(1, n):                              # eslabones entre pasos
            u = _eo((dt - mk[i]) / .4)
            if u <= 0:
                continue
            (xa, ya), (xb, yb) = pos[i - 1], pos[i]
            if ya == yb:
                p0 = (xa + CW if xb > xa else xa, ya + CH / 2)
                p1 = (xb if xb > xa else xb + CW, yb + CH / 2)
            else:
                p0, p1 = (xa + CW / 2, ya + CH), (xb + CW / 2, yb)
            _eslabon(d, p0[0], p0[1], p1[0], p1[1], u, 255, roto=rompe if i == n - 1 else 0)
        for i, (txt, ruta) in enumerate(pasos):
            u = _eo((dt - mk[i]) / .45)
            if u <= 0:
                continue
            x, y = pos[i]
            ultimo = i == n - 1
            arde = ultimo and rompe > 0
            fondo = (60, 12, 10) if arde else (22, 21, 20)
            d.rounded_rectangle((x, y, x + CW, y + CH), radius=16, fill=fondo + (int(220 * u),),
                                outline=(SANGRE if arde else HUESO) + (int(200 * u),), width=3 if arde else 2)
            if ruta:
                r = _retrato(ruta, IMG, IMG)
                if u < 1:
                    a = np.array(r)
                    a[..., 3] = (a[..., 3] * u).astype(np.uint8)
                    r = Image.fromarray(a)
                im.alpha_composite(r, (int(x + (CW - IMG) / 2), int(y + 18)))
            f = fuente("Bold Condensed" if arde else "SemiBold Condensed", 38)
            lineas = _partir(d, txt.upper(), f, CW - 30)
            for k, ln in enumerate(lineas[:2]):
                _texto(d, (x + CW / 2, y + (IMG + 50 if ruta else CH / 2 - 20) + 42 * k), ln, f,
                       SANGRE if arde else HUESO, "mm", 255 * u, track=2)
            _texto(d, (x + 28, y + 26), str(i + 1), fuente("Bold Condensed", 34), ORO, "mm", 255 * u)
            if arde:                                       # llamas: chispas que suben
                for c in range(18):
                    fase = (dt * .9 + c * .137) % 1
                    cxp = x + 20 + (c * 53) % (CW - 40) + 6 * math.sin(dt * 5 + c)
                    cyp = y + CH - 10 - fase * (CH - 20)
                    rr = 5 * (1 - fase) + 1
                    d.ellipse((cxp - rr, cyp - rr, cxp + rr, cyp + rr), fill=(255, 140 + int(80 * (1 - fase)), 40, int(230 * (1 - fase) * rompe)))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ la balanza
def balanza(titulo, izq, der, remate=None, ancho=1700):
    """Balanza de dos platos. izq = (texto, ruta|None) en la marca 0. der = [(texto, ruta|None), ...]: cada cosa cae al plato
    derecho en la marca 1+k y la balanza se inclina más hacia ese lado. remate = (texto, i_marca) en rojo abajo."""
    n = len(der)
    h = 110 + 520 + (80 if remate else 20)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 4)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cx, top = M + ancho * .34, M + 150
        llegados = sum(1 for k in range(n) if dt >= mk[1 + k])
        frac = 0.0
        for k in range(n):
            frac += _eo((dt - mk[1 + k]) / .6)
        ang = math.radians(-4 + 16 * frac / max(1, n))   # izquierda un poco más pesada al principio; luego gana la derecha
        a0 = 255 * _eo(dt / .4)
        # poste y base
        d.line([(cx, top), (cx, top + 400)], fill=ORO + (int(a0),), width=8)
        d.polygon([(cx - 90, top + 420), (cx + 90, top + 420), (cx + 40, top + 392), (cx - 40, top + 392)], fill=ORO + (int(a0),))
        d.ellipse((cx - 16, top - 16, cx + 16, top + 16), fill=ORO + (int(a0),))
        L = ancho * .20
        pts = {}
        for s in (-1, 1):
            ex = cx + s * L * math.cos(ang)
            ey = top + s * L * math.sin(ang)
            pts[s] = (ex, ey)
        d.line([pts[-1], pts[1]], fill=ORO + (int(a0),), width=8)
        for s in (-1, 1):                                  # cuerdas y plato
            ex, ey = pts[s]
            py = ey + 150
            d.line([(ex, ey), (ex - 120, py)], fill=HUESO + (int(a0 * .8),), width=2)
            d.line([(ex, ey), (ex + 120, py)], fill=HUESO + (int(a0 * .8),), width=2)
            d.chord((ex - 150, py - 30, ex + 150, py + 40), 0, 180, fill=(70, 58, 40, int(a0)), outline=ORO + (int(a0),), width=3)
        # plato izquierdo: lo que te pagan
        u = _eo((dt - mk[0]) / .45)
        ex, ey = pts[-1]
        py = ey + 150
        if u > 0:
            if izq[1]:
                r = _retrato(izq[1], 120, 120)
                im.alpha_composite(r, (int(ex - 60), int(py - 128 - 20 * (1 - u))))
            _texto(d, (ex, py + 74), izq[0].upper(), fuente("Bold Condensed", 46), BLANCO, "mm", 255 * u, track=2)
        # plato derecho: lo que pierdes, se apila
        ex, ey = pts[1]
        py = ey + 150
        for k, (txt, ruta) in enumerate(der):
            uk = _eo((dt - mk[1 + k]) / .45)
            if uk <= 0:
                continue
            col, fila = k % 3, k // 3
            xk = ex - 150 + col * 104
            yk = py - 116 - fila * 110 - 80 * (1 - uk)
            if ruta:
                r = _retrato(ruta, 98, 98)
                a = np.array(r)
                a[..., 3] = (a[..., 3] * uk).astype(np.uint8)
                im.alpha_composite(Image.fromarray(a), (int(xk), int(yk)))
                _marco(d, xk, yk, 98, 98, HUESO, 255 * uk, 2)
        # lista de lo perdido a la derecha del todo
        for k, (txt, ruta) in enumerate(der):
            uk = _eo((dt - mk[1 + k]) / .4)
            if uk <= 0:
                continue
            _texto(d, (M + ancho * .64, M + 160 + k * 64), "- " + txt.upper(), fuente("SemiBold Condensed", 36), HUESO, "lm", 255 * uk, track=2)
        if remate and dt >= mk[remate[1]]:
            s = _pop(dt - mk[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 50), remate[0].upper(), fuente("Bold Condensed", max(8, int(52 * s))), SANGRE, "mm", track=3)
        return _salida(im, dt)
    return fn


# ================================================================== tes_cosas_inutiles (23-oct-2026): 6 MG nuevos
def _pega(im, r, x, y, u):
    """Pega la imagen RGBA r con opacidad u (0..1)."""
    if u <= 0:
        return
    if u < 1:
        a = np.array(r)
        a[..., 3] = (a[..., 3] * u).astype(np.uint8)
        r = Image.fromarray(a)
    im.alpha_composite(r, (int(x), int(y)))


def _redondo(ruta, D):
    """Retrato recortado en círculo (medallón)."""
    r = _retrato(ruta, D, D)
    m = Image.new("L", (D, D), 0)
    ImageDraw.Draw(m).ellipse((0, 0, D - 1, D - 1), fill=255)
    r.putalpha(Image.fromarray(np.minimum(np.array(r)[..., 3], np.array(m))))
    return r


def agenda(titulo, tramos, retrato=None, remate=None, ancho=1500):
    """Reloj de 24 h (0 arriba) cuyos sectores se pintan con la marca de cada tramo. tramos = [(h_ini, h_fin, etiqueta,
    color), ...]; a la derecha la lista «20:00 - 08:00  POSADA». Retrato en medallón al centro. remate = (texto, i_marca).
    Primer uso: la agenda de Nazeem (posada 12 h, mercado 4 h, paseo, posada otra vez)."""
    R = 215
    h = 110 + 2 * R + 90 + (70 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (len(tramos) + 3)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cx, cy = M + ancho * .29, M + 120 + R + 10
        a0 = 255 * _eo(dt / .4)
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(70, 66, 60, int(a0)), width=52)
        for hh in range(24):                               # marcas de las horas
            ang = math.radians(hh * 15 - 90)
            r0, r1 = R + 34, R + (48 if hh % 6 == 0 else 40)
            d.line([(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)), (cx + r1 * math.cos(ang), cy + r1 * math.sin(ang))],
                   fill=HUESO + (int(a0 * (1 if hh % 6 == 0 else .5)),), width=3 if hh % 6 == 0 else 2)
        for hh in (0, 6, 12, 18):
            ang = math.radians(hh * 15 - 90)
            _texto(d, (cx + (R + 74) * math.cos(ang), cy + (R + 74) * math.sin(ang)), f"{hh}:00", fuente("SemiBold Condensed", 28),
                   GRIS, "mm", a0)
        aguja = None
        for k, (h0, h1, et, col) in enumerate(tramos):
            u = _eo((dt - mk[k]) / .9)
            if u <= 0:
                continue
            span = (h1 - h0) % 24 or 24
            a_ini = h0 * 15 - 90
            a_fin = a_ini + span * 15 * u
            d.arc((cx - R, cy - R, cx + R, cy + R), a_ini, a_fin, fill=tuple(col) + (255,), width=50)
            aguja = a_fin
            yl = M + 150 + k * 92
            al = 255 * _eo((dt - mk[k]) / .35)
            xl = M + ancho * .58
            d.rounded_rectangle((xl, yl - 16, xl + 32, yl + 16), radius=6, fill=tuple(col) + (int(al),))
            _texto(d, (xl + 56, yl), f"{h0:02d}:00 - {h1:02d}:00", fuente("Condensed", 34), GRIS, "lm", al, track=2)
            _texto(d, (xl + 300, yl), et.upper(), fuente("SemiBold Condensed", 44), HUESO, "lm", al, track=3)
        if retrato:
            D = 2 * R - 90
            _pega(im, _redondo(retrato, D), cx - D / 2, cy - D / 2, _eo(dt / .5))
            d.ellipse((cx - D / 2 - 3, cy - D / 2 - 3, cx + D / 2 + 3, cy + D / 2 + 3), outline=HUESO + (int(a0),), width=3)
        if aguja is not None:
            ang = math.radians(aguja)
            d.line([(cx + (R - 30) * math.cos(ang), cy + (R - 30) * math.sin(ang)),
                    (cx + (R + 30) * math.cos(ang), cy + (R + 30) * math.sin(ang))], fill=SANGRE + (255,), width=8)
        if remate and dt >= mk[remate[1]]:
            s = _pop(dt - mk[remate[1]], .35)
            _texto(d, (M + ancho * .58 + 260, M + h - 70), remate[0].upper(), fuente("Bold Condensed", max(8, int(54 * s))),
                   SANGRE, "mm", track=3)
        return _salida(im, dt)
    return fn


def lena(titulo, tronco, casa, precio, meta, nombre_casa, remate=None, ancho=1560):
    """La cuenta de la leña. marca 0: cae el primer tronco «1 TRONCO = precio MONEDAS» · marca 1: aparece la casa con su
    precio y la barra vacía · entre las marcas 2 y 3 los troncos se apilan, el contador corre hasta meta/precio troncos y la
    barra se llena hasta la casa · remate = (texto, i_marca) en rojo."""
    n_meta = meta // precio
    h = 110 + 470 + (70 if remate else 10)
    TW, TH = 120, 72

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        r_t = _retrato(tronco, TW, TH)
        u0 = _eo((dt - mk[0]) / .5)
        t2 = mk[2]
        t3 = mk[3] if mk[3] < 99 else t2 + 3
        u = 0.0 if dt < t2 else min(1.0, (dt - t2) / max(.5, t3 - t2))
        u = u ** 2.2                                          # empieza tronco a tronco y luego se dispara
        n = 1 if u0 > 0 else 0
        if u > 0:
            n = max(1, int(round(n_meta * u)))
        bx, by = M + 70, M + 540                              # pila en pirámide (15 visibles)
        k = 0
        for f_i, cnt in enumerate([5, 4, 3, 2, 1]):
            for c in range(cnt):
                if k >= min(15, n):
                    break
                _pega(im, r_t, bx + f_i * TW / 2 + c * TW, by - (f_i + 1) * (TH - 6), u0)
                k += 1
        xr = M + ancho * .50
        _texto(d, (xr, M + 160), "TRONCOS", fuente("Condensed", 32), GRIS, "lm", 255 * u0, track=4)
        _texto(d, (xr + 380, M + 160), f"{n:,}".replace(",", " "), fuente("Bold Condensed", 70), BLANCO, "rm", 255 * u0)
        _texto(d, (xr, M + 250), "MONEDAS", fuente("Condensed", 32), GRIS, "lm", 255 * u0, track=4)
        _texto(d, (xr + 380, M + 250), f"{n * precio:,}".replace(",", " "), fuente("Bold Condensed", 70), ORO, "rm", 255 * u0)
        if u0 > 0 and dt < t2:
            _texto(d, (xr + 190, M + 340), f"1 TRONCO = {precio} MONEDAS", fuente("SemiBold Condensed", 36), HUESO, "mm",
                   255 * u0, track=3)
        u1 = _eo((dt - mk[1]) / .5)
        if u1 > 0:
            cw, ch = 300, 190
            cxs, cys = M + ancho - 60 - cw, M + 110
            _pega(im, _retrato(casa, cw, ch), cxs, cys + 20 * (1 - u1), u1)
            _marco(d, cxs, cys, cw, ch, ORO, 255 * u1, 2)
            _texto(d, (cxs + cw / 2, cys + ch + 34), nombre_casa.upper(), fuente("SemiBold Condensed", 30), HUESO, "mm",
                   255 * u1, track=3)
            _texto(d, (cxs + cw / 2, cys + ch + 76), f"{meta:,}".replace(",", " ") + " MONEDAS", fuente("Bold Condensed", 40),
                   ORO, "mm", 255 * u1, track=2)
            x0, x1, yb = xr, M + ancho - 60, M + 450
            d.rounded_rectangle((x0, yb, x1, yb + 30), radius=15, fill=(40, 38, 34, int(235 * u1)),
                                outline=HUESO + (int(150 * u1),), width=2)
            fr = min(1.0, n * precio / meta)
            if fr > 0:
                d.rounded_rectangle((x0, yb, x0 + max(30, (x1 - x0) * fr), yb + 30), radius=15, fill=ORO + (255,))
        if remate and dt >= mk[remate[1]]:
            s = _pop(dt - mk[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 50), remate[0].upper(), fuente("Bold Condensed", max(8, int(50 * s))), SANGRE, "mm",
                   track=3)
        return _salida(im, dt)
    return fn


def salud(titulo, chico, grande, n_chicos, ancho=1400):
    """Barras de salud rojas. chico/grande = (ruta, etiqueta, puntos). marca 0: fila del chico · marca 1: fila del grande ·
    entre las marcas 2 y 3 aparecen n_chicos iconos del chico y su barra crece hasta igualar al grande."""
    h = 110 + 3 * 140 + 30
    IC = 110

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        maxp = grande[2]
        x0, x1 = M + 330, M + ancho - 170

        def barra(y, et, pts, u, rojo_final=False):
            _texto(d, (x0, y - 42), et.upper(), fuente("SemiBold Condensed", 32), HUESO, "lm", 255 * u, track=3)
            d.rectangle((x0, y - 10, x1, y + 22), fill=(30, 10, 8, int(235 * u)), outline=HUESO + (int(120 * u),), width=2)
            w = (x1 - x0) * pts / maxp * u
            if w > 6:
                d.rectangle((x0 + 3, y - 7, x0 + w - 3, y + 19), fill=SANGRE + (255,))
            _texto(d, (x1 + 24, y + 6), f"+{int(round(pts * u))}", fuente("Bold Condensed", 54),
                   SANGRE if rojo_final else BLANCO, "lm", 255 * u)

        u = _eo((dt - mk[0]) / .5)
        if u > 0:
            _pega(im, _retrato(chico[0], IC, IC), M + 90, M + 170 - IC / 2, u)
            barra(M + 170, chico[1], chico[2], u)
        u = _eo((dt - mk[1]) / .5)
        if u > 0:
            _pega(im, _retrato(grande[0], IC, IC), M + 90, M + 310 - IC / 2, u)
            barra(M + 310, grande[1], grande[2], u)
        if dt >= mk[2]:
            t3 = mk[3] if mk[3] < 99 else mk[2] + 2.5
            v = min(1.0, (dt - mk[2]) / max(.5, t3 - mk[2]))
            k = max(1, min(n_chicos, int(v * n_chicos) + 1))
            y = M + 450
            for i in range(k):
                _pega(im, _retrato(chico[0], 70, 70), M + 40 + i * 50, y - 35, 1.0)
            barra(y, f"{k} × {chico[1]}", k * chico[2] * 1.0, 1.0, rojo_final=k == n_chicos)
        return _salida(im, dt)
    return fn


def receta(titulo, ingredientes, resultado, efecto, remate=None, ancho=1640):
    """ingredientes = [(ruta, nombre)]: entran uno por marca (0..n-1) en fila; en la marca n se juntan hacia el centro y sale
    resultado = (ruta, nombre) grande con `efecto` («+5 DE SALUD»); remate = (texto, i_marca)."""
    n = len(ingredientes)
    IW = 200
    h = 110 + 300 + 220 + (60 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 4)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        sep = (ancho - 120 - n * IW) / max(1, n - 1)
        junta = _eo((dt - mk[n]) / .7)
        cx = M + ancho / 2
        for k, (ruta, nom) in enumerate(ingredientes):
            u = _eo((dt - mk[k]) / .45)
            if u <= 0:
                continue
            x = M + 60 + k * (IW + sep)
            y = M + 130 + 30 * (1 - u)
            x += (cx - IW / 2 - x) * junta
            y += 120 * junta
            a = u * (1 - junta)
            _pega(im, _retrato(ruta, IW, IW), x, y, a)
            _marco(d, x, y, IW, IW, HUESO, 255 * a, 2)
            if junta < .05:                                    # al juntarse, los nombres se amontonarían
                _texto(d, (x + IW / 2, y + IW + 30), nom.upper(), fuente("SemiBold Condensed", 32), HUESO, "mm", 255 * a, track=3)
            if k < n - 1 and junta <= 0:
                _texto(d, (x + IW + sep / 2, y + IW / 2), "+", fuente("Bold Condensed", 60), ORO, "mm", 255 * u)
        if junta > 0:
            s = _pop(dt - mk[n] - .4, .45)
            if s > .02:
                D = max(2, int(260 * s))
                _pega(im, _retrato(resultado[0], D, D), cx - D / 2, M + 120, 1.0)
                _texto(d, (cx, M + 120 + 260 + 40), resultado[1].upper(), fuente("SemiBold Condensed", 40), HUESO, "mm", track=4)
                _texto(d, (cx, M + 120 + 260 + 100), efecto.upper(), fuente("Bold Condensed", 64), SANGRE, "mm", track=3)
        if remate and dt >= mk[remate[1]]:
            s = _pop(dt - mk[remate[1]], .35)
            _texto(d, (cx, M + h - 46), remate[0].upper(), fuente("Bold Condensed", max(8, int(46 * s))), ORO, "mm", track=3)
        return _salida(im, dt)
    return fn


def trato(titulo, perro, premio_a, premio_b, condiciones, datos, sello=None, ancho=1700):
    """Bifurcación del trato daédrico. perro = (ruta, nombre). marca 0: camino A (el perro vivo → premio_a = (ruta, nombre),
    texto condiciones[0]) · marca 1: camino B (el perro con aspa → premio_b, condiciones[1]) y el A se apaga · marcas 2..: una
    línea de `datos` por marca bajo el camino B · sello = (texto, i_marca) sobre el premio B."""
    RW, RH = 210, 250
    h = 110 + RH + 130 + len(datos) * 52 + 30

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (len(datos) + 6)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ua, ub = _eo((dt - mk[0]) / .5), _eo((dt - mk[1]) / .5)
        apaga = .75 * ub
        y = M + 150
        for lado, u, prem, cond, tach in ((0, ua, premio_a, condiciones[0], False), (1, ub, premio_b, condiciones[1], True)):
            if u <= 0:
                continue
            x0 = M + 50 + lado * ancho / 2
            gris = apaga if lado == 0 else 0
            ut = _eo((dt - mk[1] - .4) / .5) if tach else 0
            _pega(im, _retrato(perro[0], RW, RH, gris=max(gris, .8 * ut)), x0, y, u)
            _marco(d, x0, y, RW, RH, HUESO, 255 * u, 2)
            if ut > 0:
                _tacha(d, x0, y, RW, RH, ut)
            _texto(d, (x0 + RW / 2, y + RH + 30), perro[1].upper(), fuente("SemiBold Condensed", 30),
                   SANGRE if ut > .5 else HUESO, "mm", 255 * u, track=3)
            ax = x0 + RW + 24
            k = _eo((dt - mk[lado] - .3) / .5)
            colf = SANGRE if tach else ORO
            if k > 0:
                d.line([(ax, y + RH / 2), (ax + 130 * k, y + RH / 2)], fill=colf + (255,), width=6)
            if k > .9:
                d.polygon([(ax + 130, y + RH / 2 - 16), (ax + 156, y + RH / 2), (ax + 130, y + RH / 2 + 16)], fill=colf + (255,))
            px = ax + 176
            if k > 0:
                _pega(im, _retrato(prem[0], RW, RH, gris=gris), px, y, k)
                _marco(d, px, y, RW, RH, colf, 255 * k, 3)
                _texto(d, (px + RW / 2, y + RH + 30), prem[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * k,
                       track=3)
            _texto(d, ((x0 + px + RW) / 2, y - 34), cond.upper(), fuente("Condensed", 30), GRIS if gris > .3 else HUESO, "mm",
                   255 * u, track=3)
        xb = M + 50 + ancho / 2
        for i, txt in enumerate(datos):
            u = _eo((dt - mk[2 + i]) / .35)
            if u <= 0:
                continue
            yy = y + RH + 92 + i * 52
            _texto(d, (xb, yy), "- " + txt.upper(), fuente("SemiBold Condensed", 36), HUESO, "lm", 255 * u, track=2)
        if sello and dt >= mk[sello[1]]:
            _sello(im, xb + RW + 176 + RW / 2, y + RH * .55, sello[0], min(1.0, dt - mk[sello[1]]), giro=-10, tam=40)
        return _salida(im, dt)
    return fn


def compraventa(titulo, objeto, pasos, remate=None, ancho=1700):
    """Libro de cuentas en línea de tiempo. objeto = (ruta, nombre) arriba al centro. pasos = [(texto, delta|None), ...]: el nodo
    i entra en la marca i con su texto y su movimiento (+2 000 en oro, -4 000 en rojo); abajo «TU BALANCE» corre con cada
    movimiento. remate = (texto, i_marca)."""
    n = len(pasos)
    h = 110 + 200 + 250 + (60 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 4)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        ow, oh = 520, 120
        _pega(im, _retrato(objeto[0], ow, oh), M + ancho / 2 - ow / 2, M + 112, a0)
        y = M + 350
        x0, x1 = M + 170, M + ancho - 170
        d.line([(x0, y), (x1, y)], fill=(70, 66, 60, int(255 * a0)), width=6)
        bal = 0.0
        for i, (txt, delta) in enumerate(pasos):
            u = _eo((dt - mk[i]) / .5)
            x = x0 + (x1 - x0) * i / max(1, n - 1)
            if i > 0 and u > 0:
                xa = x0 + (x1 - x0) * (i - 1) / max(1, n - 1)
                d.line([(xa, y), (xa + (x - xa) * u, y)], fill=HUESO + (255,), width=6)
            if u <= 0:
                d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(30, 30, 30, int(230 * a0)), outline=GRIS + (int(220 * a0),), width=3)
                continue
            col = ORO if (delta or 0) > 0 else SANGRE if (delta or 0) < 0 else HUESO
            r = 12 + 10 * min(1.0, _pop(dt - mk[i], .35))
            d.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,), outline=BLANCO + (255,), width=3)
            for k, ln in enumerate(_partir(d, txt.upper(), fuente("SemiBold Condensed", 30), 320)[:3]):
                _texto(d, (x, y + 50 + 36 * k), ln, fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * u, track=2)
            if delta:
                _texto(d, (x, y - 50), ("+" if delta > 0 else "-") + f"{abs(delta):,}".replace(",", " "),
                       fuente("Bold Condensed", 50), col, "mm", 255 * u)
                bal += delta * min(1.0, (dt - mk[i]) / .8)
        yb = M + h - (110 if remate else 55)
        _texto(d, (M + ancho / 2 - 20, yb), "TU BALANCE", fuente("Condensed", 30), GRIS, "rm", 255 * a0, track=4)
        _texto(d, (M + ancho / 2 + 20, yb), ("-" if bal < 0 else "") + f"{abs(int(bal)):,}".replace(",", " "),
               fuente("Bold Condensed", 56), SANGRE if bal < 0 else ORO, "lm", 255 * a0)
        if remate and dt >= mk[remate[1]]:
            s = _pop(dt - mk[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 44), remate[0].upper(), fuente("Bold Condensed", max(8, int(44 * s))), SANGRE, "mm",
                   track=3)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ tes_armas_poderosas (23-oct-2026)
def _num(v):
    """1980 -> «1 980» (separador de miles con espacio, como el resto del canal)."""
    if isinstance(v, float) and not v.is_integer() and abs(v) < 100:
        return f"{v:.3f}".rstrip("0").replace(".", ",")   # 1,045 sin redondear: 1,08 y 1,03 no pueden salir iguales
    return f"{int(round(v)):,}".replace(",", " ")


_rul = {}
_ic = {}


def _icono(ruta, w, h):
    """Como _retrato, pero un arma larga con fondo transparente (espada, arco) se tumba en horizontal para llenar un icono
    apaisado en vez de quedar como una astilla."""
    k = (ruta, w, h)
    if k not in _ic:
        im = Image.open(ruta).convert("RGBA")
        if (np.array(im)[..., 3] < 10).mean() > .12:
            im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox())
            if im.height > im.width * 1.6:
                im = im.rotate(-90, expand=True, resample=Image.BICUBIC)
            esc = min((w - 16) / im.width, (h - 16) / im.height)
            im = im.resize((max(2, int(im.width * esc)), max(2, int(im.height * esc))), Image.LANCZOS)
            fondo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            m = Image.new("L", (w, h), 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=255)
            fondo.paste(Image.new("RGBA", (w, h), (30, 28, 26, 235)), (0, 0), m)
            ImageDraw.Draw(fondo).rounded_rectangle((0, 0, w - 1, h - 1), 14, outline=HUESO + (150,), width=2)
            fondo.alpha_composite(im, ((w - im.width) // 2, (h - im.height) // 2))
            _ic[k] = fondo
        else:
            _ic[k] = _retrato(ruta, w, h)
    return _ic[k]


def ruleta(titulo, opciones, paradas, ancho=1560):
    """Ruleta del Wabbajack: rueda con un sector por opción [(etiqueta, color)] que gira despacio y, en cada marca k, da
    dos vueltas y frena con `paradas[k]` (índice de opción) bajo el puntero de arriba; cada resultado se apunta en la lista
    de la derecha (el último en su color). Primer uso: «Puede lanzar fuego… o en un bollo dulce» (n.º 14)."""
    n = len(opciones)
    h = 760
    R = 270
    paso = 360 / n

    def rueda():
        k = (titulo, n)
        if k not in _rul:
            D = 2 * R + 20
            im = Image.new("RGBA", (D, D), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            c = D / 2
            for i in range(n):
                base = (34, 30, 28) if i % 2 == 0 else (18, 16, 15)
                d.pieslice((c - R, c - R, c + R, c + R), i * paso, (i + 1) * paso, fill=base + (245,))
            for i in range(n):                                   # radios color hueso
                a = math.radians(i * paso)
                d.line([(c, c), (c + R * math.cos(a), c + R * math.sin(a))], fill=HUESO + (200,), width=3)
            d.ellipse((c - R, c - R, c + R, c + R), outline=HUESO + (255,), width=5)
            d.ellipse((c - R + 14, c - R + 14, c + R - 14, c + R - 14), outline=(120, 112, 100, 160), width=2)
            f = fuente("SemiBold Condensed", 30)
            for i, (et, col) in enumerate(opciones):             # etiqueta radial, leyendo hacia fuera
                s = et.upper()
                tw = int(_ancho_track(d, s, f, 2)) + 10
                t = Image.new("RGBA", (tw, 44), (0, 0, 0, 0))
                _texto(ImageDraw.Draw(t), (tw / 2, 22), s, f, col, "mm", track=2)
                ang = (i + .5) * paso
                t = t.rotate(-ang, expand=True, resample=Image.BICUBIC)
                rr = R * .60
                x = c + rr * math.cos(math.radians(ang)) - t.width / 2
                y = c + rr * math.sin(math.radians(ang)) - t.height / 2
                im.alpha_composite(t, (int(x), int(y)))
            d.ellipse((c - 46, c - 46, c + 46, c + 46), fill=(10, 10, 12, 255), outline=HUESO + (255,), width=4)
            d.polygon([(c - 12, c), (c, c - 12), (c + 12, c), (c, c + 12)], fill=SANGRE + (255,))
            _rul[k] = im
        return _rul[k]

    def durs(mk):                                                 # giros seguidos más cortos (nunca se pisan)
        return [max(.6, min(1.6, mk[k + 1] - mk[k] - .15)) if mk[k + 1] < 99 else 1.6 for k in range(len(paradas))]

    def angulo(dt, mk):
        a = 18.0 * min(dt, mk[0])                                 # deriva lenta antes del primer giro
        ds = durs(mk)
        for k, idx in enumerate(paradas):
            if dt < mk[k]:
                break
            meta = (idx + .5) * paso + 90                         # sector idx bajo el puntero (arriba)
            fin = a + ((meta - a) % 360) + (720 if ds[k] > 1.2 else 360)
            u = _eo((dt - mk[k]) / ds[k])
            a = a + (fin - a) * u
            if u < 1:
                break
        return a

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (len(paradas) + 2)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        rw = rueda()
        cx, cy = M + 90 + R + 10, M + 120 + R + 10
        r = rw.rotate(angulo(dt, mk), resample=Image.BICUBIC)
        im.alpha_composite(r, (int(cx - r.width / 2), int(cy - r.height / 2)))
        d.polygon([(cx - 22, cy - R - 34), (cx + 22, cy - R - 34), (cx, cy - R + 6)], fill=HUESO + (255,),
                  outline=(0, 0, 0, 255))                          # puntero
        ds = durs(mk)
        hechos = [k for k in range(len(paradas)) if dt >= mk[k] + ds[k]]
        if hechos:                                                 # el sector ganador brilla bajo el puntero
            k = hechos[-1]
            et, col = opciones[paradas[k]]
            br = .55 + .45 * math.sin((dt - mk[k]) * 6)
            d.pieslice((cx - R, cy - R, cx + R, cy + R), 270 - paso / 2, 270 + paso / 2, outline=col + (int(255 * br),),
                       width=6)
        xl = M + 2 * R + 190
        _texto(d, (xl, M + 150), "RESULTADOS", fuente("Condensed", 30), GRIS, "lm", track=5)
        for j, k in enumerate(hechos[-9:]):
            et, col = opciones[paradas[k]]
            u = _eo((dt - mk[k] - ds[k]) / .35)
            y = M + 210 + j * 58
            _texto(d, (xl + 40 * (1 - u), y), et.upper(), fuente("Bold Condensed", 46), col if k == hechos[-1] else HUESO, "lm",
                   255 * u, track=2)
        return _salida(im, dt)
    return fn


def barras(titulo, filas, refs=(), unidad="", remate=None, ancho=1660):
    """Barras horizontales comparadas. filas = [(ruta|None, etiqueta, valor, i_marca, color)]: cada barra crece en su marca
    y su número corre. refs = [(etiqueta, valor, i_marca)]: líneas verticales punteadas de referencia (salud de un dragón).
    La escala la fija el mayor de todos los valores. remate = (texto, i_marca). Primer uso: «Una sola puñalada» (n.º 1)."""
    AF = 104
    h = 200 + len(filas) * AF + (90 if remate else 40)
    vmax = max([f[2] for f in filas] + [r[1] for r in refs]) * 1.04
    IW, IC = 170, 84

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 12
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 560, M + ancho - 200
        ytop = M + 190
        for k, (ruta, et, v, i, col) in enumerate(filas):
            t0 = mk[i]
            if dt < t0:
                continue
            u = _eo((dt - t0) / .9)
            y = ytop + k * AF + AF / 2
            a = 255 * _eo((dt - t0) / .3)
            if ruta:
                _pega(im, _icono(ruta, IW, IC), M + 50, y - IC / 2, a / 255)
            lns = _partir(d, et.upper(), fuente("SemiBold Condensed", 30), 230)[:2]
            for j, ln in enumerate(lns):
                _texto(d, (M + 240, y + 32 * j - 16 * (len(lns) - 1)), ln, fuente("SemiBold Condensed", 30), HUESO, "lm", a,
                       track=2)
            d.rectangle((x0, y - 20, x1, y + 20), fill=(24, 20, 18, int(.8 * a)))
            w = (x1 - x0) * v / vmax * u
            if w > 4:
                d.rectangle((x0, y - 16, x0 + w, y + 16), fill=col + (255,))
                d.rectangle((x0, y - 16, x0 + w, y - 9), fill=tuple(min(255, c + 40) for c in col) + (255,))
            _texto(d, (min(x0 + w + 18, x1 + 10), y + 2), _num((round(v * u, 1) if isinstance(v, float) and not v.is_integer() else round(v * u)) if u < 1 else v) + unidad, fuente("Bold Condensed", 48),
                   BLANCO, "lm", a)
        for kr, (et, v, i) in enumerate(refs):
            if dt < mk[i]:
                continue
            a = 255 * _eo((dt - mk[i]) / .4)
            x = x0 + (x1 - x0) * v / vmax
            yb = ytop + len(filas) * AF
            for yy in range(int(ytop - 6 - 32 * (kr % 2)), int(yb), 18):
                d.line([(x, yy), (x, yy + 10)], fill=SANGRE + (int(a),), width=4)
            _texto(d, (min(x, M + ancho - 250), ytop - 26 - 32 * (kr % 2)),f"{et.upper()} · {_num(v)}", fuente("SemiBold Condensed", 28),
                   SANGRE, "mm", a, track=2)
        if remate and dt >= mk[remate[1]]:
            s = _pop(dt - mk[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 48), remate[0].upper(), fuente("Bold Condensed", max(8, int(46 * s))), ORO, "mm",
                   track=3)
        return _salida(im, dt)
    return fn


def niveles(titulo, pasos, notas=(), unidad="", ancho=1500):
    """Escalera del arma que «sube contigo»: pasos = [(rango de nivel, valor)] que aparecen uno a uno entre las marcas 0 y 1
    (columna alta según el valor). notas = [(i_paso, texto, color, i_marca)]: en su marca la columna se enmarca en ese color
    con el texto encima (la trampa: «NO SE MEJORA», «PROMETE 30, HACE 20»). Primer uso: Hoja de Ruiseñor y Azote de dragones."""
    n = len(pasos)
    h = 700
    vmax = max(v for _, v in pasos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t0, t1 = mk[0], (mk[1] if mk[1] < 99 else mk[0] + 2.5)
        x0, x1 = M + 110, M + ancho - 110
        yb, hmax = M + h - 100, h - 400
        cw = (x1 - x0) / n
        d.line([(x0 - 20, yb), (x1 + 20, yb)], fill=HUESO + (200,), width=3)
        for i, (rango, v) in enumerate(pasos):
            ti = t0 + (t1 - t0) * i / max(1, n - 1) if n > 1 else t0
            if dt < ti:
                continue
            u = _eo((dt - ti) / .5)
            xa, xb = x0 + i * cw + 18, x0 + (i + 1) * cw - 18
            hh = hmax * (.25 + .75 * v / vmax) * u
            d.rectangle((xa, yb - hh, xb, yb), fill=(46, 40, 34, 235), outline=HUESO + (150,), width=2)
            d.rectangle((xa + 4, yb - hh + 4, xb - 4, yb - hh + 16), fill=ORO + (220,))
            _texto(d, ((xa + xb) / 2, yb + 40), "NIV. " + rango, fuente("SemiBold Condensed", 32), GRIS, "mm", 255 * u, track=2)
            _texto(d, ((xa + xb) / 2, yb - hh - 40), "+" + _num(v) + unidad, fuente("Bold Condensed", 56), BLANCO, "mm", 255 * u)
        for i, txt, col, im_ in notas:
            if dt < mk[im_]:
                continue
            rango, v = pasos[i]
            xa, xb = x0 + i * cw + 18, x0 + (i + 1) * cw - 18
            hh = hmax * (.25 + .75 * v / vmax)
            br = .65 + .35 * math.sin((dt - mk[im_]) * 5)
            d.rectangle((xa - 6, yb - hh - 6, xb + 6, yb + 6), outline=col + (int(255 * br),), width=6)
            s = _pop(dt - mk[im_], .35)
            lns = _partir(d, txt.upper(), fuente("Bold Condensed", 34), cw + 30)[:2]
            for j, ln in enumerate(lns):
                _texto(d, ((xa + xb) / 2, yb - hh - 100 - 38 * (len(lns) - 1 - j)), ln,
                       fuente("Bold Condensed", max(8, int(34 * s))), col, "mm", track=2)
        return _salida(im, dt)
    return fn


def golpes(titulo, objetivo, salud, filas, fases=("Dragón de fuego", "Dragón de escarcha"), remate=None, ancho=1500):
    """¿Cuántos golpes para tumbar a X? objetivo = (ruta, nombre); salud = su vida. filas = [(ruta, arma, golpes_a, golpes_b)].
    marca 0: la barra de salud se vacía y los contadores corren hasta golpes_a (fase A) · marca 1: la fase pasa a la B y los
    contadores ruedan hasta golpes_b; la fila con menos golpes se pone en oro y las que suben en rojo · remate = (texto, i)."""
    AF = 130
    h = 330 + len(filas) * AF + (80 if remate else 20)
    IC = 100

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        _pega(im, _retrato(objetivo[0], 220, 124), M + 70, M + 120, a0)
        fase_b = dt >= mk[1]
        _texto(d, (M + 320, M + 150), (fases[1] if fase_b else fases[0]).upper(), fuente("Bold Condensed", 46),
               (150, 200, 255) if fase_b else (255, 150, 90), "lm", 255 * a0, track=3)
        bx0, bx1, by = M + 320, M + ancho - 260, M + 205
        ua = (dt - mk[0]) / 2.2 if dt >= mk[0] else 0.0
        vida = 1.0 - min(1.0, max(0.0, ua)) if not fase_b else 1.0 - min(1.0, (dt - mk[1]) / 2.2)
        d.rectangle((bx0, by, bx1, by + 30), fill=(30, 10, 8, int(235 * a0)), outline=HUESO + (int(140 * a0),), width=2)
        if vida > .003:
            d.rectangle((bx0 + 3, by + 3, bx0 + 3 + (bx1 - bx0 - 6) * vida, by + 27), fill=SANGRE + (255,))
        _texto(d, (bx1 + 24, by + 15), _num(salud * vida), fuente("Bold Condensed", 44), BLANCO, "lm", 255 * a0)
        mejor = min(f[3] for f in filas)
        for k, (ruta, arma, ga, gb) in enumerate(filas):
            y = M + 290 + k * AF
            _pega(im, _icono(ruta, 190, IC), M + 70, y, a0)
            _texto(d, (M + 290, y + IC / 2), arma.upper(), fuente("SemiBold Condensed", 40), HUESO, "lm", 255 * a0, track=3)
            if dt < mk[0]:
                continue
            if not fase_b:
                v, col = ga * min(1.0, max(0.0, ua)), BLANCO
            else:
                ub = _eo((dt - mk[1]) / 1.6)
                v = ga + (gb - ga) * ub
                col = ORO if gb == mejor and ub >= 1 else SANGRE if gb > ga and ub >= 1 else BLANCO
            _texto(d, (M + ancho - 90, y + IC / 2), f"{int(round(v))} GOLPES", fuente("Bold Condensed", 60), col, "rm", 255,
                   track=2)
        if remate and dt >= mk[remate[1]]:
            s = _pop(dt - mk[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 46), remate[0].upper(), fuente("Bold Condensed", max(8, int(46 * s))), ORO, "mm",
                   track=3)
        return _salida(im, dt)
    return fn


# ================================================================== tes_cosas_nunca (27-oct-2026): 4 MG nuevos
def _remate(d, M, ancho, h, remate, dt, mk, color=SANGRE, tam=50):
    if remate and dt >= mk[remate[1]]:
        s = _pop(dt - mk[remate[1]], .35)
        _texto(d, (M + ancho / 2, M + h - 48), remate[0].upper(), fuente("Bold Condensed", max(8, int(tam * s))), color, "mm",
               track=3)


def _sol(d, x, y, r, a, noche=False):
    """Iconito de sol (rayos) o de luna (creciente) para la línea de los días."""
    if noche:
        d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 205, 230, int(a)))
        d.ellipse((x - r + r * .55, y - r - r * .15, x + r + r * .55, y + r - r * .15), fill=(6, 6, 8, int(a)))
        return
    for k in range(8):
        ang = k * math.pi / 4
        d.line([(x + r * 1.35 * math.cos(ang), y + r * 1.35 * math.sin(ang)),
                (x + r * 1.8 * math.cos(ang), y + r * 1.8 * math.sin(ang))], fill=ORO + (int(a),), width=3)
    d.ellipse((x - r, y - r, x + r, y + r), fill=ORO + (int(a),))


def plazo(titulo, horas, retrato, avisos=(), curas=(), final=None, remate=None, ancho=1600):
    """Cuenta atrás de un plazo del juego en una línea de días (sol/luna). retrato = (ruta, nombre) en medallón a la izquierda.
    marca 0: el marcador echa a andar · avisos = [(hora, texto)]: salen bajo la línea cuando el marcador pasa por esa hora ·
    curas = [(ruta, nombre)]: fila de remedios que se tachan cuando el plazo se acaba · final = (texto, i_marca): el plazo
    llega a `horas` en esa marca, el medallón se pone rojo con el texto · remate = (texto, i). Primer uso: Sanguinare Vampiris
    (72 h, los dos avisos del juego, las curas tachadas) y el seguidor que se cansa de esperar (72 h)."""
    h = 110 + 300 + 46 * max(0, len(avisos) - 1) + (150 if curas else 0) + (70 if remate else 10)
    D = 210

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        t_fin = mk[final[1]] if final else dur - .8
        u = 0.0 if dt < mk[0] else min(1.0, (dt - mk[0]) / max(.6, t_fin - mk[0]))
        acabado = final and dt >= t_fin
        cx, cy = M + 60 + D / 2, M + 120 + D / 2
        _pega(im, _redondo(retrato[0], D), cx - D / 2, cy - D / 2, a0)
        d.ellipse((cx - D / 2 - 4, cy - D / 2 - 4, cx + D / 2 + 4, cy + D / 2 + 4),
                  outline=(SANGRE if acabado else HUESO) + (int(255 * a0),), width=6 if acabado else 3)
        if not acabado:
            _texto(d, (cx, cy + D / 2 + 34), retrato[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * a0, track=3)
        x0, x1, yl = M + 380, M + ancho - 90, M + 205
        d.rounded_rectangle((x0, yl - 12, x1, yl + 12), radius=12, fill=(40, 38, 34, int(235 * a0)),
                            outline=HUESO + (int(120 * a0),), width=2)
        dias = max(1, int(round(horas / 24)))
        for k in range(dias + 1):                               # divisiones por día, con sol (amanecer) y luna (anochecer)
            xk = x0 + (x1 - x0) * k / dias
            d.line([(xk, yl - 26), (xk, yl + 26)], fill=HUESO + (int(200 * a0),), width=3)
            _texto(d, (xk, yl - 54), f"{k * 24} H", fuente("Condensed", 28), GRIS, "mm", 255 * a0, track=2)
            if k < dias:
                _sol(d, xk + (x1 - x0) / dias * .25, yl + 56, 11, 230 * a0)
                _sol(d, xk + (x1 - x0) / dias * .75, yl + 56, 11, 230 * a0, noche=True)
        if u > 0:
            xm = x0 + (x1 - x0) * u
            d.rounded_rectangle((x0 + 2, yl - 9, max(x0 + 20, xm), yl + 9), radius=9, fill=(SANGRE if acabado else ORO) + (255,))
            d.polygon([(xm - 14, yl - 40), (xm + 14, yl - 40), (xm, yl - 16)], fill=BLANCO + (255,))
            _texto(d, (xm, yl - 92), f"{int(round(horas * u))} H", fuente("Bold Condensed", 46), BLANCO, "mm", 255)
        for k, (hh, txt) in enumerate(avisos):                   # los avisos del juego, cuando el marcador pasa por su hora
            if u * horas >= hh:
                ua = _eo((u * horas - hh) / (horas * .06))
                _texto(d, ((x0 + x1) / 2, yl + 112 + 46 * k), "« " + txt.upper() + " »",
                       fuente("SemiBold Condensed", 34), HUESO, "mm", 255 * ua, track=2)
        if curas:
            yc = M + 110 + 300 + 20 + 46 * max(0, len(avisos) - 1)
            n = len(curas)
            paso = (x1 - x0) / n
            for k, (ruta, nom) in enumerate(curas):
                xk = x0 + paso * k + 20
                _pega(im, _retrato(ruta, 96, 96), xk, yc, a0)
                _texto(d, (xk + 116, yc + 48), nom.upper(), fuente("SemiBold Condensed", 32), HUESO, "lm", 255 * a0, track=2)
                if acabado:
                    ux = _eo((dt - t_fin - .25 * k) / .3)
                    if ux > 0:
                        x_e = xk + (paso - 40) * ux
                        d.line([(xk - 6, yc + 48), (x_e, yc + 48)], fill=SANGRE + (255,), width=7)
        if acabado:
            s = _pop(dt - t_fin, .35)
            _texto(d, (cx, cy + D / 2 + 40), final[0].upper(), fuente("Bold Condensed", max(8, int(52 * s))), SANGRE, "mm", track=4)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def paciencia(titulo, retrato, golpes=3, aviso="Aviso", estallido="Hostil", remate=None, ancho=1100):
    """La paciencia de un PNJ: medallón y `golpes` casillas; en cada marca 0..golpes-1 un golpe llena una casilla
    («AVISO») con un temblor; en la marca `golpes` el medallón se tiñe de rojo, tiembla y sale `estallido`.
    Primer uso: el fuego amigo con Lydia (más de tres golpes y se vuelve hostil)."""
    h = 110 + 330 + (70 if remate else 10)
    D = 230

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (golpes + 4)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        roto = dt >= mk[golpes]
        sac = 0.0
        for k in range(golpes + 1):                           # temblor corto en cada golpe
            if 0 <= dt - mk[k] < .35:
                sac = (1 - (dt - mk[k]) / .35) * (16 if k == golpes else 7)
        sx = sac * math.sin(dt * 90)
        cx, cy = M + 90 + D / 2 + sx, M + 130 + D / 2
        r = _redondo(retrato[0], D)
        if roto:
            a = np.array(r).astype(np.float32)
            v = min(1.0, (dt - mk[golpes]) / .4)
            a[..., 0] = a[..., 0] * (1 - .35 * v) + 200 * .35 * v
            a[..., 1] *= 1 - .45 * v
            a[..., 2] *= 1 - .45 * v
            r = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        _pega(im, r, cx - D / 2, cy - D / 2, a0)
        d.ellipse((cx - D / 2 - 4, cy - D / 2 - 4, cx + D / 2 + 4, cy + D / 2 + 4),
                  outline=(SANGRE if roto else HUESO) + (int(255 * a0),), width=7 if roto else 3)
        _texto(d, (cx, cy + D / 2 + 36), retrato[1].upper(), fuente("SemiBold Condensed", 32), HUESO, "mm", 255 * a0, track=3)
        bw, gap = 190, 28
        x0 = M + 90 + D + 90
        for k in range(golpes):
            xk, yk = x0 + k * (bw + gap), M + 150
            lleno = dt >= mk[k]
            d.rounded_rectangle((xk, yk, xk + bw, yk + 110), radius=14, fill=(30, 26, 22, int(220 * a0)),
                                outline=(ORO if lleno else GRIS) + (int(220 * a0),), width=3)
            if lleno:
                s = _pop(dt - mk[k], .3)
                _texto(d, (xk + bw / 2, yk + 46), f"{k + 1}", fuente("Bold Condensed", max(8, int(64 * s))), ORO, "mm")
                _texto(d, (xk + bw / 2, yk + 92), aviso.upper(), fuente("SemiBold Condensed", 26), HUESO, "mm", 255, track=3)
        if roto:
            s = _pop(dt - mk[golpes], .35)
            _texto(d, (x0 + (golpes * (bw + gap) - gap) / 2, M + 340), estallido.upper(),
                   fuente("Bold Condensed", max(8, int(84 * s))), SANGRE, "mm", track=8)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def escalado(titulo, objeto, contador, niveles_, tu, hitos, remate=None, ancho=1700):
    """Subir de nivel sin pelear. objeto = (ruta, nombre) del objeto que se fabrica; contador = (n_fin, etiqueta).
    niveles_ = (nivel_ini, nivel_fin): entre las marcas 0 y 1 el contador corre hasta n_fin y TU NIVEL sube de nivel_ini a
    nivel_fin en una regla de niveles (0-80); tu = (ruta, etiqueta): tu arma, que se queda clavada en nivel_ini, en gris ·
    hitos = [(nivel, ruta, texto, i_marca)]: lo que el mundo trae a ese nivel aparece sobre la regla en su marca (en rojo) ·
    remate = (texto, i). Primer uso: cien dagas de hierro, dragones de escarcha (27) y legendarios (78)."""
    h = 110 + 620 + (70 if remate else 10)
    NMAX = 80

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        u = 0.0 if dt < mk[0] else min(1.0, (dt - mk[0]) / max(.6, mk[1] - mk[0] if mk[1] < 99 else 3.0))
        u = 1 - (1 - u) ** 2
        _pega(im, _icono(objeto[0], 150, 150), M + 70, M + 130, a0)
        _texto(d, (M + 145, M + 310), f"{int(round(contador[0] * u))}", fuente("Bold Condensed", 76), BLANCO, "mm", 255 * a0)
        _texto(d, (M + 145, M + 362), contador[1].upper(), fuente("SemiBold Condensed", 26), GRIS, "mm", 255 * a0, track=3)
        x0, x1 = M + 330, M + ancho - 110
        yr = M + 560
        d.line([(x0, yr), (x1, yr)], fill=HUESO + (int(200 * a0),), width=3)
        for nv in range(0, NMAX + 1, 10):
            xn = x0 + (x1 - x0) * nv / NMAX
            d.line([(xn, yr - 12), (xn, yr + 12)], fill=HUESO + (int(200 * a0),), width=2)
            _texto(d, (xn, yr + 38), str(nv), fuente("Condensed", 28), GRIS, "mm", 255 * a0)
        _texto(d, (x0, yr + 80), "NIVEL", fuente("SemiBold Condensed", 26), GRIS, "lm", 255 * a0, track=4)

        def xn(nv):
            return x0 + (x1 - x0) * nv / NMAX
        n_tu = niveles_[0] + (niveles_[1] - niveles_[0]) * u
        yb1, yb2 = M + 150, M + 250                                 # dos barras: tu personaje y tu arma
        _texto(d, (x0, yb1 - 32), "TU PERSONAJE", fuente("SemiBold Condensed", 30), HUESO, "lm", 255 * a0, track=3)
        d.rounded_rectangle((x0, yb1, x1, yb1 + 34), radius=17, fill=(40, 38, 34, int(230 * a0)))
        d.rounded_rectangle((x0, yb1, max(x0 + 34, xn(n_tu)), yb1 + 34), radius=17, fill=ORO + (int(255 * a0),))
        _texto(d, (xn(n_tu) + 16, yb1 + 17), f"NIVEL {int(round(n_tu))}", fuente("Bold Condensed", 36), BLANCO, "lm", 255 * a0)
        _texto(d, (x0, yb2 - 32), tu[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "lm", 255 * a0, track=3)
        d.rounded_rectangle((x0, yb2, x1, yb2 + 34), radius=17, fill=(40, 38, 34, int(230 * a0)))
        d.rounded_rectangle((x0, yb2, xn(niveles_[0]), yb2 + 34), radius=17, fill=GRIS + (int(255 * a0),))
        _texto(d, (xn(niveles_[0]) + 16, yb2 + 17), f"NIVEL {niveles_[0]}", fuente("Bold Condensed", 36), GRIS, "lm", 255 * a0)
        for nv, ruta, txt, i in hitos:                               # lo que trae el mundo a cada nivel
            uh = _eo((dt - mk[i]) / .45)
            if uh <= 0:
                continue
            xh = xn(nv)
            d.line([(xh, yb1 - 10), (xh, yr)], fill=SANGRE + (int(220 * uh),), width=4)
            iw = 170
            _pega(im, _retrato(ruta, iw, 96), xh - iw / 2, yr - 140 - 30 * (1 - uh), uh)
            _marco(d, xh - iw / 2, yr - 140 - 30 * (1 - uh), iw, 96, SANGRE, 255 * uh, 3)
            _texto(d, (min(xh, x1 - 110), yr + 80), txt.upper(), fuente("Bold Condensed", 32), SANGRE, "mm", 255 * uh, track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def reinicio(titulo, objetos, dias, seguro, remate=None, ancho=1700):
    """El cofre que se reinicia. objetos = [(ruta, nombre)]: entran al cofre uno por marca (0..n-1) · marca n: el calendario
    de `dias` casillas se tacha día a día hasta la marca n+1, y en ella los objetos se desvanecen uno tras otro y queda
    «VACÍO» · seguro = (ruta, texto, i_marca): a la derecha tu casa con un sello verde «SEGURO» · remate = (texto, i)."""
    n = len(objetos)
    h = 110 + 520 + (70 if remate else 10)
    VERDE = (120, 210, 120)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 6)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        cx0, cy0, cw, ch = M + 70, M + 120, 820, 330                # el «cofre»: rejilla de inventario
        d.rounded_rectangle((cx0, cy0, cx0 + cw, cy0 + ch), radius=18, fill=(34, 26, 18, int(235 * a0)),
                            outline=ORO + (int(220 * a0),), width=4)
        _texto(d, (cx0 + cw / 2, cy0 + 34), "COFRE CUALQUIERA", fuente("SemiBold Condensed", 30), ORO, "mm", 255 * a0, track=4)
        t_vacio = mk[n + 1]
        cols = 4
        for k, (ruta, nom) in enumerate(objetos):
            uk = _eo((dt - mk[k]) / .4)
            if dt >= t_vacio:
                uk *= 1 - _eo((dt - t_vacio - .22 * k) / .35)
            if uk <= 0:
                continue
            c, f = k % cols, k // cols
            xk, yk = cx0 + 40 + c * 195, cy0 + 70 + f * 128
            _pega(im, _icono(ruta, 112, 96), xk, yk - 20 * (1 - uk), uk)
            _texto(d, (xk + 56, yk + 112), nom.upper(), fuente("Condensed", 22), HUESO, "mm", 255 * uk, track=1)
        if dt >= t_vacio + .22 * n + .2:
            s = _pop(dt - (t_vacio + .22 * n + .2), .35)
            _texto(d, (cx0 + cw / 2, cy0 + ch / 2 + 20), "VACÍO", fuente("Bold Condensed", max(8, int(110 * s))), SANGRE, "mm",
                   track=12)
        # calendario de días
        yc = cy0 + ch + 40
        cwd = (cw - (dias - 1) * 10) / dias
        uc = 0.0 if dt < mk[n] else min(1.0, (dt - mk[n]) / max(.6, t_vacio - mk[n] if t_vacio < 99 else 3.0))
        for k in range(dias):
            xk = cx0 + k * (cwd + 10)
            d.rounded_rectangle((xk, yc, xk + cwd, yc + 70), radius=8, fill=(30, 28, 24, int(220 * a0)),
                                outline=HUESO + (int(140 * a0),), width=2)
            _texto(d, (xk + cwd / 2, yc + 35), str(k + 1), fuente("SemiBold Condensed", 32), GRIS, "mm", 255 * a0)
            if dt >= mk[n] and uc * dias >= k + 1:
                d.line([(xk + 10, yc + 10), (xk + cwd - 10, yc + 60)], fill=SANGRE + (255,), width=6)
                d.line([(xk + cwd - 10, yc + 10), (xk + 10, yc + 60)], fill=SANGRE + (255,), width=6)
        _texto(d, (cx0 + cw / 2, yc + 104), f"{dias} DÍAS Y SE REINICIA", fuente("SemiBold Condensed", 30), HUESO, "mm",
               255 * _eo((dt - mk[n]) / .4), track=3)
        if seguro:
            us = _eo((dt - mk[seguro[2]]) / .45)
            sx0, sw, sh = cx0 + cw + 90, ancho - cw - 230, 300
            if us < 1:                                          # la casa, apagada, hasta que la voz la nombra
                _pega(im, _retrato(seguro[0], int(sw), sh, gris=1.0), sx0, cy0, a0 * .55 * (1 - us))
                _texto(d, (sx0 + sw / 2, cy0 + sh / 2), "?", fuente("Bold Condensed", 120), HUESO, "mm", 200 * a0 * (1 - us))
            if us > 0:
                _pega(im, _retrato(seguro[0], int(sw), sh), sx0, cy0 + 20 * (1 - us), us)
                _marco(d, sx0, cy0 + 20 * (1 - us), sw, sh, VERDE, 255 * us, 3)
                _texto(d, (sx0 + sw / 2, cy0 + sh + 50), seguro[1].upper(), fuente("SemiBold Condensed", 32), HUESO, "mm",
                       255 * us, track=3)
                s = _pop(dt - mk[seguro[2]] - .3, .35)
                _texto(d, (sx0 + sw / 2, cy0 + sh + 110), "SEGURO", fuente("Bold Condensed", max(8, int(70 * s))), VERDE, "mm",
                       track=8)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ tes_misiones_imperdibles (28-oct-2026)
def _monedas(d, cx, base, n, a, r=34):
    """Pila de n monedas de oro (elipses apiladas) con la base en `base`."""
    for k in range(n):
        y = base - k * 13
        d.ellipse((cx - r, y - 11, cx + r, y + 11), fill=(150, 116, 46, int(a)), outline=(90, 66, 22, int(a)), width=2)
        d.ellipse((cx - r + 5, y - 9, cx + r - 5, y + 5), fill=ORO + (int(a),))


def inversion(titulo, socio, pagos, nota=None, despierta=None, remate=None, ancho=1700):
    """Lo que le vas pagando a alguien. socio = (ruta, nombre) en medallón a la izquierda · pagos = [(monto, motivo)]: la pila
    i de monedas crece en la marca i con su cifra y su motivo; «INVERTIDO» suma · nota = (texto, i_marca): la carta del
    final cae al centro como sello · despierta = (ruta, nombre, i_marca): a la derecha, el que despierta (gris → rojo, con
    «DESPIERTA») · remate = (texto, i). Primer uso: Ralis Sedarys y Ahzidal (1 000 + 2 000 + 3 000 + 5 000)."""
    n = len(pagos)
    h = 110 + 430 + (70 if remate else 10)
    D = 200
    tope = max(m for m, _ in pagos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 6)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        cx, cy = M + 60 + D / 2, M + 150 + D / 2
        _pega(im, _redondo(socio[0], D), cx - D / 2, cy - D / 2, a0)
        d.ellipse((cx - D / 2 - 4, cy - D / 2 - 4, cx + D / 2 + 4, cy + D / 2 + 4), outline=HUESO + (int(255 * a0),), width=3)
        _texto(d, (cx, cy + D / 2 + 36), socio[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * a0, track=3)
        x0, x1 = M + 360, M + (ancho - 330 if despierta else ancho - 80)
        base = M + 420
        d.line([(x0 - 20, base + 16), (x1 + 20, base + 16)], fill=(70, 66, 60, int(255 * a0)), width=4)
        total = 0.0
        for i, (monto, motivo) in enumerate(pagos):
            u = _eo((dt - mk[i]) / .7)
            if u <= 0:
                continue
            xc = x0 + (x1 - x0) * (i + .5) / n
            nmon = max(1, int(round(16 * monto / tope * u)))
            _monedas(d, xc, base, nmon, 255)
            ytop = base - (nmon - 1) * 13 - 40
            _texto(d, (xc, ytop - 18), _num(monto * u), fuente("Bold Condensed", 46), ORO, "mm", 255)
            for k, ln in enumerate(_partir(d, motivo.upper(), fuente("Condensed", 24), (x1 - x0) / n - 20)[:2]):
                _texto(d, (xc, base + 48 + 28 * k), ln, fuente("Condensed", 24), HUESO, "mm", 255 * u, track=1)
            total += monto * u
        _texto(d, (M + 110, M + 118), "INVERTIDO", fuente("Condensed", 26), GRIS, "lm", 255 * a0, track=4)
        _texto(d, (M + 110 + 150, M + 118), _num(total), fuente("Bold Condensed", 48), ORO, "lm", 255 * a0)
        if despierta:
            us = _eo((dt - mk[despierta[2]]) / .5)
            dx, dy = M + ancho - 60 - D / 2, M + 150 + D / 2
            _pega(im, _redondo(despierta[0], D), dx - D / 2, dy - D / 2 + 30 * (1 - us), .35 * a0 + .65 * us)
            col = tuple(int(GRIS[j] + (SANGRE[j] - GRIS[j]) * us) for j in range(3))
            d.ellipse((dx - D / 2 - 4, dy - D / 2 - 4, dx + D / 2 + 4, dy + D / 2 + 4), outline=col + (int(255 * a0),),
                      width=3 + int(4 * us))
            if us <= 0:
                _texto(d, (dx, dy), "?", fuente("Bold Condensed", 110), HUESO, "mm", 210 * a0)
            else:
                _texto(d, (dx, dy + D / 2 + 36), despierta[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * us,
                       track=3)
                s = _pop(dt - mk[despierta[2]] - .3, .35)
                _texto(d, (dx, dy - D / 2 - 30), "DESPIERTA", fuente("Bold Condensed", max(8, int(46 * s))), SANGRE, "mm", track=5)
        if nota and dt >= mk[nota[1]]:
            _sello(im, (x0 + x1) / 2, M + 200, "« " + nota[0].upper() + " »", min(1.0, (dt - mk[nota[1]]) / .6), color=HUESO,
                   giro=-6, tam=50)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def versiones(titulo, izq, der, veredicto=None, remate=None, ancho=1760, pie="PRUEBAS: 0"):
    """Dos versiones de la misma historia, enfrentadas. izq/der = (ruta, nombre, [líneas], i_marca): la tarjeta entra en su marca
    y sus líneas aparecen una tras otra (0,7 s); debajo, «PRUEBAS: 0» · veredicto = (texto, i_marca): sello rojo cruzado sobre
    las dos (p. ej. «SIN PRUEBAS») · remate = (texto, i) · pie = línea bajo cada tarjeta (None = sin ella).
    Primer uso: Saadia contra los alik'r (ninguna versión se demuestra)."""
    RW, RH = 250, 310
    h = 110 + 520 + (70 if remate else 10)
    HUECO = 130                                                 # hueco central para el «VS» y el sello

    def lado(im, d, dt, mk, M, datos, x, w):
        ruta, nombre, lineas, i = datos
        u = _eo((dt - mk[i]) / .45)
        if u <= 0:
            return
        y = M + 120 + 20 * (1 - u)
        _pega(im, _retrato(ruta, RW, RH), x, y, u)
        _marco(d, x, y, RW, RH, HUESO, 200 * u, 2)
        _texto(d, (x + RW / 2, M + 120 + RH + 34), nombre.upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * u, track=3)
        tx, ty = x + RW + 30, M + 140
        f = fuente("SemiBold Condensed", 42)
        k = 0
        for j, ln in enumerate(lineas):
            ul = _eo((dt - mk[i] - .5 - .7 * j) / .4)
            for sub in _partir(d, "— " + ln, f, w - RW - 40):
                _texto(d, (tx, ty + 54 * k), sub, f, HUESO, "la", 255 * ul)
                k += 1
        if pie:
            _texto(d, (tx, M + 120 + RH - 10), pie, fuente("Bold Condensed", 40), SANGRE, "lm",
                   255 * _eo((dt - mk[i] - .6 - .7 * len(lineas)) / .4), track=3)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        xm = M + ancho / 2
        mitad = ancho / 2 - HUECO / 2 - 30
        lado(im, d, dt, mk, M, izq, M + 30, mitad)
        lado(im, d, dt, mk, M, der, xm + HUECO / 2, mitad)
        d.line([(xm, M + 130), (xm, M + 230)], fill=HUESO + (int(110 * a0),), width=2)
        d.line([(xm, M + 370), (xm, M + 470)], fill=HUESO + (int(110 * a0),), width=2)
        _texto(d, (xm, M + 300), "VS", fuente("Bold Condensed", 56), ORO, "mm", 255 * _eo((dt - mk[der[3]]) / .4))
        if veredicto and dt >= mk[veredicto[1]]:
            _sello(im, xm, M + 120 + RH + 110, veredicto[0].upper(), min(1.0, (dt - mk[veredicto[1]]) / .6), tam=64, giro=-5)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


_lb = {}


def _libre(ruta, w, h):
    """El objeto recortado por su contorno, sin fondo ni giro, cabiendo en w×h (amuletos, joyas)."""
    k = (ruta, w, h)
    if k not in _lb:
        im = Image.open(ruta).convert("RGBA")
        bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
        if bb:
            im = im.crop(bb)
        esc = min(w / im.width, h / im.height)
        _lb[k] = im.resize((max(2, int(im.width * esc)), max(2, int(im.height * esc))), Image.LANCZOS)
    return _lb[k]


def fragmentos(titulo, padre, objeto, hijos, bono=None, remate=None, ancho=1600):
    """Un objeto partido entre varios. padre = (ruta, nombre) en medallón arriba a la izquierda (apagado hasta la reunión) ·
    objeto = (ruta, nombre) arriba al centro · hijos = [(ruta, nombre, lugar)]: marca 0 = el objeto se parte y cada trozo vuela
    hacia su hijo; marcas 1..n = cada hijo aparece con su lugar · marca n+1 = los trozos vuelven y el objeto se recompone (el
    padre se enciende) · marca n+2 = los hijos se tachan y se apagan · bono = (texto, i_marca) en oro junto al objeto ·
    remate = (texto, i). Primer uso: el Amuleto de Gauldur y sus tres hijos."""
    n = len(hijos)
    RW, RH = 220, 250
    h = 110 + 260 + RH + 120 + (70 if remate else 10)
    D = 170

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * (n + 6)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        t_par, t_jun, t_fin = mk[0], mk[n + 1], mk[n + 2]
        up = _eo((dt - t_jun) / .5)
        px, py = M + 70 + D / 2, M + 120 + D / 2
        _pega(im, _redondo(padre[0], D), px - D / 2, py - D / 2, a0 * (.4 + .6 * up))
        d.ellipse((px - D / 2 - 4, py - D / 2 - 4, px + D / 2 + 4, py + D / 2 + 4),
                  outline=(ORO if up > .5 else GRIS) + (int(255 * a0),), width=3 + int(3 * up))
        _texto(d, (px, py + D / 2 + 32), padre[1].upper(), fuente("SemiBold Condensed", 28), HUESO, "mm", 255 * a0, track=3)
        ox, oy, ow = M + ancho / 2, M + 220, 210
        ico = _libre(objeto[0], ow, ow)
        ys = M + 110 + 260 + 30
        xs = [M + ancho / 2 + (k - (n - 1) / 2) * (RW + 150) for k in range(n)]
        if dt < t_par:
            _pega(im, ico, ox - ow / 2, oy - ow / 2, a0)
        elif dt < t_jun:
            for k in range(n):
                u = _eo((dt - t_par - .15 * k) / .9)
                tx = ox + (xs[k] + RW / 2 + 40 - ox) * u
                ty = oy + (ys + 30 - oy) * u
                tr = _libre(objeto[0], 110, 110).rotate(25 * (k - 1) * u, resample=Image.BICUBIC, expand=True)
                _pega(im, tr, tx - tr.width / 2, ty - tr.height / 2, 1)
        else:
            uj = _eo((dt - t_jun) / .8)
            if uj < 1:
                for k in range(n):
                    tx = xs[k] + RW / 2 + 40 + (ox - xs[k] - RW / 2 - 40) * uj
                    ty = ys + 30 + (oy - ys - 30) * uj
                    _pega(im, _libre(objeto[0], 110, 110), tx - 55, ty - 55, 1)
            else:
                s = _pop(dt - t_jun - .8, .4)
                big = ico.resize((max(2, int(ow * s)), max(2, int(ow * s))), Image.BILINEAR)
                _pega(im, big, ox - big.width / 2, oy - big.height / 2, 1)
        _texto(d, (ox, oy + ow / 2 + 26), objeto[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * a0, track=3)
        if bono and dt >= mk[bono[1]]:
            s = _pop(dt - mk[bono[1]], .35)
            for k, ln in enumerate(bono[0].upper().split(" · ")):
                _texto(d, (ox + 400, oy - 50 + 52 * k), ln, fuente("Bold Condensed", max(8, int(44 * s))), ORO, "mm", track=2)
        for k, (ruta, nom, lugar) in enumerate(hijos):
            u = _eo((dt - mk[k + 1]) / .45)
            if u <= 0:
                d.rounded_rectangle((xs[k] - RW / 2, ys, xs[k] + RW / 2, ys + RH), radius=14, outline=GRIS + (int(140 * a0),),
                                    width=2)
                _texto(d, (xs[k], ys + RH / 2), "?", fuente("Bold Condensed", 90), GRIS, "mm", 180 * a0)
                continue
            apaga = _eo((dt - t_fin - .25 * k) / .4) if dt >= t_fin else 0
            _pega(im, _retrato(ruta, RW, RH, gris=apaga), xs[k] - RW / 2, ys + 20 * (1 - u), u)
            _marco(d, xs[k] - RW / 2, ys + 20 * (1 - u), RW, RH, HUESO, 200 * u, 2)
            _texto(d, (xs[k], ys + RH + 30), nom.upper(), fuente("SemiBold Condensed", 28), HUESO, "mm", 255 * u, track=2)
            _texto(d, (xs[k], ys + RH + 64), lugar.upper(), fuente("Condensed", 24), GRIS, "mm", 255 * u, track=2)
            if apaga > 0:
                _tacha(d, xs[k] - RW / 2, ys, RW, RH, apaga)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def nombre(titulo, retrato, partes, remate=None, ancho=1560):
    """Un nombre que se parte y confiesa lo que significa. partes = [(trozo, significado, i_marca)]: el nombre entra junto, se
    separa en su primera marca y bajo cada trozo cae su significado; el último, en rojo. Primer uso: Paar-Thur-Nax."""
    RW, RH = 280, 360
    h = 110 + 420 + (80 if remate else 20)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        _pega(im, _retrato(retrato, RW, RH), M + 40, M + 125, a0)
        _marco(d, M + 40, M + 125, RW, RH, HUESO, 200 * a0, 2)
        x0, w = M + 370, ancho - 410
        n = len(partes)
        f = fuente("Bold Condensed", 112)
        f2 = fuente("SemiBold Condensed", 46)
        anchos = [d.textlength(p[0].upper(), font=f) for p in partes]
        xj = x0 + w / 2 - sum(anchos) / 2
        s = _eo((dt - mk[partes[0][2]]) / .8)
        for i, (trozo, sig, k) in enumerate(partes):
            junto = xj + sum(anchos[:i]) + anchos[i] / 2
            x = junto + (x0 + w * (i + .5) / n - junto) * s
            u = _eo((dt - mk[k] - .35) / .45)
            color = SANGRE if i == n - 1 and u > 0 else HUESO
            _texto(d, (x, M + 215), trozo.upper(), f, color, "mm", 255 * a0)
            if u > 0:
                d.line([(x, M + 285), (x, M + 285 + 46 * u)], fill=ORO + (int(210 * u),), width=2)
                for j, sub in enumerate(_partir(d, sig, f2, w / n - 16)):
                    _texto(d, (x, M + 372 + 54 * j), sub, f2, color, "mm", 255 * u)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def cordura(titulo, retrato, paginas, final=None, ancho=1600):
    """Un diario que se desquicia. paginas = [(línea, i_marca)]: cada línea entra más roja y tiembla más que la anterior, y la
    barra de cordura baja a la vez (sin cifras) · final = (texto, i): sello rojo que la deja a cero. Primer uso: Cicerón."""
    RW, RH = 260, 330
    n = len(paginas)
    h = max(110 + 92 * n + 110, 110 + RH + 200)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        _pega(im, _retrato(retrato, RW, RH), M + 40, M + 120, a0)
        _marco(d, M + 40, M + 120, RW, RH, HUESO, 200 * a0, 2)
        hecho = sum(_eo((dt - mk[k]) / .6) for _, k in paginas) / (n + 1)
        if final:
            hecho += _eo((dt - mk[final[1]]) / .6) / (n + 1)
        by = M + 120 + RH + 56
        _texto(d, (M + 40, by - 24), "CORDURA", fuente("SemiBold Condensed", 28), HUESO, "lm", 230 * a0, track=4)
        d.rectangle([M + 40, by, M + 40 + RW, by + 22], outline=HUESO + (int(170 * a0),), width=2)
        rest = max(0.0, 1 - hecho)
        if rest > 0:
            d.rectangle([M + 43, by + 3, M + 43 + (RW - 6) * rest, by + 19], fill=(SANGRE if rest < .4 else ORO) + (int(240 * a0),))
        f = fuente("SemiBold Condensed", 46)
        for j, (ln, k) in enumerate(paginas):
            u = _eo((dt - mk[k]) / .45)
            if u <= 0:
                continue
            nv = j / max(1, n - 1)
            color = tuple(int(a + (b - a) * nv) for a, b in zip(HUESO, SANGRE))
            am = 9 * nv ** 2
            x = M + 350 + am * math.sin(dt * 23 + j * 2.1)
            y = M + 150 + 92 * j + am * .5 * math.sin(dt * 31 + j)
            if nv > .55:
                _texto(d, (x + 5 * nv, y + 3), ln, f, SANGRE, "lm", 90 * u)
            _texto(d, (x, y), ln, f, color, "lm", 255 * u)
        if final and dt >= mk[final[1]]:
            _sello(im, M + ancho * .62, M + h - 44, final[0].upper(), min(1.0, (dt - mk[final[1]]) / .6), tam=50, giro=-3)
        return _salida(im, dt)
    return fn


def informe(titulo, sujeto, campos, sello=None, remate=None, ancho=1560):
    """Expediente clasificado: cada dato empieza tachado con una barra negra que se retira en su marca. sujeto = (ruta, nombre) ·
    campos = [(etiqueta, valor, i_marca)] · sello = (texto, i). Primer uso: los informes thalmor de Ulfric y Esbern."""
    RW, RH = 280, 350
    n = len(campos)
    h = max(110 + 112 * n + 40, 110 + RH + 90) + (70 if remate else 10)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        _pega(im, _retrato(sujeto[0], RW, RH), M + 40, M + 120, a0)
        _marco(d, M + 40, M + 120, RW, RH, HUESO, 200 * a0, 2)
        _texto(d, (M + 40 + RW / 2, M + 120 + RH + 32), sujeto[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * a0, track=3)
        fe, fv = fuente("SemiBold Condensed", 28), fuente("SemiBold Condensed", 42)
        x, w = M + 360, ancho - 410
        for j, (et, val, k) in enumerate(campos):
            y = M + 130 + 112 * j
            _texto(d, (x, y), et.upper(), fe, ORO, "la", 235 * a0, track=4)
            lineas = _partir(d, val, fv, w)[:2]
            for q, ln in enumerate(lineas):
                _texto(d, (x, y + 34 + 46 * q), ln, fv, HUESO, "la", 255 * a0)
            u = _eo((dt - mk[k]) / .5)
            if u < 1:
                x1 = x + w
                d.rectangle([x + (w + 8) * u - 4, y + 38, x1 + 4, y + 36 + 46 * len(lineas)], fill=(9, 8, 8, int(250 * a0)))
        if sello and dt >= mk[sello[1]]:
            _sello(im, M + ancho * .66, h - (150 if remate else 90), sello[0].upper(), min(1.0, (dt - mk[sello[1]]) / .6), tam=62, giro=-7)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def aguante(titulo, comida, minutos, remate=None, ancho=1500):
    """La barra de aguante vacía que nunca llega a cero: late al mínimo, cada ataque poderoso la vacía y la comida la devuelve,
    mientras corre la cuenta atrás. comida = (ruta, nombre) · remate = (texto, i). Primer uso: la sopa de verduras."""
    h = 110 + 330 + (80 if remate else 20)
    VERDE = (86, 170, 104)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        ic = _libre(comida[0], 250, 230)
        _pega(im, ic, M + 50 + (250 - ic.width) / 2, M + 125, a0)
        _texto(d, (M + 175, M + 385), comida[1].upper(), fuente("SemiBold Condensed", 30), HUESO, "mm", 255 * a0, track=3)
        x, y, w = M + 370, M + 215, ancho - 440
        t0 = mk[0]
        ciclo = ((dt - t0) % 1.3) / 1.3 if dt >= t0 else 1.0
        nivel = .012 + .05 * min(1.0, ciclo / .8)
        _texto(d, (x, y - 34), "AGUANTE", fuente("SemiBold Condensed", 32), HUESO, "lm", 240 * a0, track=5)
        d.rectangle([x, y, x + w, y + 34], outline=HUESO + (int(190 * a0),), width=2)
        d.rectangle([x + 3, y + 3, x + 3 + (w - 6) * nivel, y + 31], fill=VERDE + (int(255 * a0),))
        if dt >= t0 and ciclo < .34:
            _texto(d, (x + w / 2, y + 86), "ATAQUE PODEROSO", fuente("Bold Condensed", 66), SANGRE, "mm",
                   255 * (1 - ciclo / .34), track=4)
        fr = max(0.0, 1 - max(0.0, dt - t0) / max(.1, dur - t0 - .6))
        seg = int(round(minutos * 60 * fr))
        _texto(d, (x + w, y - 40), f"{seg // 60:02d}:{seg % 60:02d}", fuente("Bold Condensed", 62), ORO, "rm", 255 * a0, track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ======================================================================= MG nuevos de `tes_secretos_40` rehecho (30-oct-2026)
def barra_vida(titulo, seguro, peligro, ancho=1400):
    """Dos barras de salud que se acaban: la que el juego protege y la que no. seguro/peligro = (nombre, texto final).
    marca 0: el efecto seguro se apaga y deja un punto · marca 1: entra la bendición · marca 2: se apaga y la barra llega a cero."""
    h = 110 + 390

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x, w = M + 90, ancho - 180
        for k, (nombre, final) in enumerate((seguro, peligro)):
            y = M + 170 + k * 170
            t0 = mk[0] if k == 0 else mk[2]
            a = _eo(dt / .4) if k == 0 else _eo((dt - mk[1]) / .35)
            if a <= .01:
                continue
            u = _eo((dt - t0) / .9)
            nivel = (.26 + (.008 - .26) * u) if k == 0 else (.2 * (1 - u))
            _texto(d, (x, y - 34), nombre.upper(), fuente("SemiBold Condensed", 36), HUESO, "lm", 245 * a, track=4)
            d.rectangle([x, y, x + w, y + 40], outline=HUESO + (int(190 * a),), width=2)
            if nivel > .001:
                d.rectangle([x + 3, y + 3, x + 3 + (w - 6) * nivel, y + 37], fill=(176, 36, 30, int(255 * a)))
            if u > .75:
                c = ORO if k == 0 else SANGRE
                _texto(d, (x + w, y - 34), final.upper(), fuente("Bold Condensed", 46), c, "rm", 255 * _eo((u - .75) / .25), track=3)
        return _salida(im, dt)
    return fn


def deteccion(titulo, retrato, vida, muerte, ancho=1320):
    """El mismo retrato visto con dos hechizos. vida/muerte = (nombre del hechizo, resultado). marca 0: Detectar vida no la ve
    (figura gris) · marca 1: Detectar muerte la ve (figura que arde en rojo)."""
    import peg_estilos as PE
    h = 110 + 560
    FW, FH = 330, 460
    fig = PE.recorte(retrato)
    fig = fig.crop((0, 0, fig.width, int(fig.height * .72)))
    k = min(FW / fig.width, FH / fig.height)
    fig = fig.resize((int(fig.width * k), int(fig.height * k)), Image.LANCZOS)
    L = fig.convert("L")
    gris = Image.merge("RGBA", (*Image.merge("RGB", (L, L, L)).point(lambda v: int(v * .55)).split(), fig.getchannel("A")))
    M0 = 40
    aura = Image.new("RGBA", (fig.width + 2 * M0, fig.height + 2 * M0), (0, 0, 0, 0))
    m = Image.new("L", aura.size, 0)
    m.paste(fig.getchannel("A"), (M0, M0))
    aura.paste(SANGRE + (255,), mask=m.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(18)))
    rojo = Image.merge("RGBA", (L.point(lambda v: min(255, int(v * 1.5) + 60)), L.point(lambda v: int(v * .4)), L.point(lambda v: int(v * .35)),
                                fig.getchannel("A")))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 3
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        for j, (cx, (hechizo, res)) in enumerate(((M + ancho * .27, vida), (M + ancho * .73, muerte))):
            a = _eo((dt - mk[j]) / .4)
            if a <= .01:
                continue
            x, y = int(cx - fig.width / 2), M + 120
            if j == 1:
                lat = .72 + .28 * math.sin(dt * 5)
                _pega(im, aura, x - M0, y - M0, a * lat)
                _pega(im, rojo, x, y, a)
            else:
                _pega(im, gris, x, y, a * .8)
            d = ImageDraw.Draw(im)
            _texto(d, (cx, M + 610), hechizo.upper(), fuente("Condensed", 34), HUESO, "mm", 240 * a, track=3)
            _texto(d, (cx, M + 652), res.upper(), fuente("Bold Condensed", 42), SANGRE if j else GRIS, "mm", 255 * a, track=3)
        return _salida(im, dt)
    return fn


def semana(titulo, ideas, tachada=None, ancho=1640):
    """Siete días de plazo y lo que salió de ellos. ideas = [(texto, ruta|None, i_marca)] · tachada = (texto, i_marca): lo que se
    quedó fuera. Primer uso: la semana libre de Bethesda."""
    cols = 3
    CW, CH = 480, 214
    filas_ = math.ceil((len(ideas) + (1 if tachada else 0)) / cols)
    h = 110 + 74 + filas_ * (CH + 18) + 20

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        u = _eo(dt / 1.0)
        for k in range(7):                                    # los siete días se llenan de corrido
            x = M + ancho / 2 + (k - 3) * 92
            on = u * 7 > k
            d.rounded_rectangle((x - 36, M + 112, x + 36, M + 166), 8, outline=HUESO + (190,), width=2, fill=(ORO + (60,)) if on else None)
            _texto(d, (x, M + 139), "LMXJVSD"[k], fuente("SemiBold Condensed", 30), HUESO, "mm", 240)
        todo = list(ideas) + ([(tachada[0], None, tachada[1])] if tachada else [])
        for k, (texto, ruta, i) in enumerate(todo):
            a = _eo((dt - mk[i]) / .35)
            if a <= .01:
                continue
            x = M + (ancho - cols * CW - (cols - 1) * 18) / 2 + k % cols * (CW + 18)
            y = M + 184 + k // cols * (CH + 18)
            d.rounded_rectangle((x, y, x + CW, y + CH), 14, fill=(14, 13, 12, int(190 * a)), outline=HUESO + (int(120 * a),), width=2)
            if ruta:
                ic = _libre(ruta, 190, 180)
                _pega(im, ic, x + 12 + (190 - ic.width) / 2, y + (CH - ic.height) / 2, a)
                d = ImageDraw.Draw(im)
            tx = x + (214 if ruta else 20)
            lin = _partir(d, texto.upper(), fuente("Bold Condensed", 40), CW - (tx - x) - 16)
            for j, ln in enumerate(lin):
                _texto(d, (tx, y + CH / 2 + (j - (len(lin) - 1) / 2) * 46), ln, fuente("Bold Condensed", 40), HUESO, "lm", 255 * a, track=1)
            if tachada and k == len(todo) - 1:
                _tacha(d, x + 10, y + 10, CW - 20, CH - 20, _eo((dt - mk[i] - .3) / .35))
        return _salida(im, dt)
    return fn


def estrellas(titulo, constelaciones, ancho=1400):
    """Cielo nocturno que se dibuja solo. constelaciones = [(nombre, [(x, y)...] en 0..1, [(a, b)...] líneas, i_marca)]."""
    import random
    h = 110 + 560
    rnd = random.Random(21)
    polvo = [(rnd.random(), rnd.random(), rnd.uniform(1, 2.6), rnd.uniform(0, 6.28)) for _ in range(170)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        X, Y, W, H = M + 60, M + 112, ancho - 120, 530
        a0 = _eo(dt / .5)
        for x, y, r, f in polvo:
            br = int((110 + 90 * math.sin(dt * 2 + f)) * a0)
            px, py = X + x * W, Y + y * H
            d.ellipse((px - r, py - r, px + r, py + r), fill=(205, 212, 232, max(0, br)))
        for nombre, pts, lineas, i in constelaciones:
            u = _eo((dt - mk[i]) / .9)
            if u <= .01:
                continue
            P = [(X + a * W, Y + b * H) for a, b in pts]
            for k, (a, b) in enumerate(lineas):
                v = min(1.0, max(0.0, u * len(lineas) - k))
                if v > 0:
                    d.line((P[a], (P[a][0] + (P[b][0] - P[a][0]) * v, P[a][1] + (P[b][1] - P[a][1]) * v)), fill=ORO + (235,), width=3)
            for px, py in P:
                d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=BLANCO + (int(255 * u),))
            cx = sum(p[0] for p in P) / len(P)
            _texto(d, (cx, max(p[1] for p in P) + 42), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", 255 * u, track=4)
        return _salida(im, dt)
    return fn


def soldados(titulo, n, remate=None, cols=20, ancho=1400):
    """n siluetas en formación. marca 0: aparecen · marca 1: caen en ola y se apagan en rojo. Primer uso: el pozo de Forel."""
    T = 56
    filas_ = math.ceil(n / cols)
    h = 110 + filas_ * (T + 18) + (100 if remate else 30)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0 = M + (ancho - cols * (T + 6)) / 2
        for k in range(n):
            a = _eo((dt - mk[0] - k * .012) / .25)
            if a <= .01:
                continue
            c = k % cols
            u = _eo((dt - mk[1] - k * .035) / .35)
            col = tuple(int(HUESO[j] + (SANGRE[j] - HUESO[j]) * u) for j in range(3))
            _silueta(d, x0 + c * (T + 6), M + 112 + k // cols * (T + 18) + u * 12, T, col, (245 - 150 * u) * a)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def cronologia(titulo, hitos, ancho=1500):
    """Línea de tiempo sobria. hitos = [(fecha, texto, i_marca)]; el último queda dorado. Primer uso: Erik West (sin sarcasmo)."""
    h = 110 + 300

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1, y = M + 130, M + ancho - 130, M + 240
        paso = (x1 - x0) / max(1, len(hitos) - 1)
        u = _eo(dt / .5)
        d.line((x0, y, x0 + (x1 - x0) * u, y), fill=HUESO + (170,), width=3)
        for k, (fecha, texto, i) in enumerate(hitos):
            a = _eo((dt - mk[i]) / .4)
            if a <= .01:
                continue
            x = x0 + k * paso
            ult = k == len(hitos) - 1
            d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(ORO if ult else HUESO) + (int(255 * a),))
            _texto(d, (x, y - 60), fecha, fuente("Bold Condensed", 58), ORO if ult else HUESO, "mm", 255 * a, track=2)
            for j, ln in enumerate(_partir(d, texto, fuente("Condensed", 34), paso - 24)):
                _texto(d, (x, y + 50 + j * 40), ln, fuente("Condensed", 34), HUESO, "mm", 240 * a)
        return _salida(im, dt)
    return fn


def vela(titulo, antes, despues, ancho=1000):
    """Figura encapuchada a oscuras. marca 0: una vela se acerca y la luz le destapa la cara · marca 1: ojos rojos, colmillos y
    el rótulo cambia de `antes` a `despues` con sello. Primer uso: el sacerdote de «Sangre inmortal»."""
    h = 110 + 500
    C = 900
    yy, xx = np.mgrid[0:C, 0:C]
    g = np.clip(1 - np.hypot(xx - C / 2, yy - C / 2) / (C / 2), 0, 1) ** 1.8
    luz = np.zeros((C, C, 4), np.uint8)
    luz[..., :3] = (255, 176, 92)
    luz[..., 3] = (g * 200).astype(np.uint8)
    luz = Image.fromarray(luz, "RGBA")

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 3
        im, M = _humo(ancho, h, titulo)
        cx, cy = M + ancho / 2, M + 300
        u = _eo((dt - mk[0]) / 1.3)
        v = _eo((dt - mk[1]) / .22)
        vx, vy = cx + 300 - 195 * u, cy + 170 - 120 * u + 5 * math.sin(dt * 2.2)
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        k = .14 + .86 * u                                     # cuánta luz recibe la figura
        tela = tuple(int(c * k) for c in (64, 50, 44))
        d.polygon([(cx - 230, M + 590), (cx - 150, cy + 30), (cx - 104, cy - 120), (cx, cy - 190), (cx + 104, cy - 120),
                   (cx + 150, cy + 30), (cx + 230, M + 590)], fill=tela + (255,))
        d.ellipse((cx - 112, cy - 150, cx + 112, cy + 90), fill=tuple(int(c * k * .45) for c in (64, 50, 44)) + (255,))
        piel = tuple(int(c * k) for c in (176, 136, 112))
        d.ellipse((cx - 72, cy - 112, cx + 72, cy + 72), fill=piel + (255,))
        d.ellipse((cx - 44, cy - 28, cx - 12, cy - 12), fill=(20, 14, 12, 255))
        d.ellipse((cx + 12, cy - 28, cx + 44, cy - 12), fill=(20, 14, 12, 255))
        d.line((cx - 26, cy + 34, cx + 26, cy + 34), fill=(32, 20, 18, 255), width=4)
        if v > 0:
            for s in (-1, 1):
                ex = cx + s * 28
                d.ellipse((ex - 12, cy - 28, ex + 12, cy - 12), fill=(236, 34, 24, int(255 * v)))
                d.polygon([(cx + s * 8, cy + 36), (cx + s * 20, cy + 36), (cx + s * 14, cy + 36 + 26 * v)], fill=BLANCO + (255,))
        for x0, x1 in ((vx - 13, vx + 13),):                  # la vela
            d.rectangle((x0, vy, x1, vy + 170), fill=(226, 214, 186, 255))
            d.polygon([(vx, vy - 54 - 7 * math.sin(dt * 9)), (vx - 13, vy - 12), (vx + 13, vy - 12)], fill=(255, 208, 110, 255))
        im.alpha_composite(capa)
        r = int(340 + 150 * u + 10 * math.sin(dt * 7))
        hal = luz.resize((r * 2, r * 2), Image.BILINEAR)
        ax, ay = int(vx - r), int(vy - 30 - r)
        sx, sy = max(0, -ax), max(0, -ay)
        ex, ey = min(hal.width, sx + im.width - max(0, ax)), min(hal.height, sy + im.height - max(0, ay))
        hal = hal.crop((sx, sy, ex, ey))
        a = np.array(hal)
        a[..., 3] = (a[..., 3] * .42 * np.array(im)[max(0, ay):max(0, ay) + a.shape[0], max(0, ax):max(0, ax) + a.shape[1], 3].astype(np.float32) / 255).astype(np.uint8)
        im.alpha_composite(Image.fromarray(a, "RGBA"), (max(0, ax), max(0, ay)))
        d = ImageDraw.Draw(im)
        _texto(d, (cx - 250, M + 530), (despues if v > .5 else antes).upper(), fuente("Bold Condensed", 58), SANGRE if v > .5 else HUESO, "mm", 255, track=4)
        if v > 0:
            _sello(im, cx + 250, M + 220, "VAMPIRO", v)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ tes_sentinel_teaser (3-nov-2026)
def cifrado(titulo, pares, palabra, remate=None, ancho=1640):
    """Número que se descifra. pares = ["19", "05", ...]; palabra = letras resultantes (mismo largo). marca 0: los pares entran en
    fila · entre las marcas 1 y 2 cada par gira y deja su letra debajo · marca 3: la palabra queda en oro. Primer uso: el número
    de empleado de Starfield (19 05 14 20 09 14 05 12 = SENTINEL)."""
    n = len(pares)
    h = 110 + 330 + (80 if remate else 20)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        paso = (ancho - 160) / n
        fn_, fl = fuente("Bold Condensed", 74), fuente("Bold Condensed", 110)
        oro = dt >= mk[3]
        for k, (p, l) in enumerate(zip(pares, palabra)):
            x = M + 80 + paso * (k + .5)
            a = _eo((dt - mk[0] - k * .12) / .3)
            if a <= .01:
                continue
            t_l = mk[1] + (mk[2] - mk[1]) * k / max(1, n)
            u = _eo((dt - t_l) / .35)
            _texto(d, (x, M + 175), p, fn_, GRIS if u > .5 else HUESO, "mm", 255 * a)
            if u > .01:
                d.line((x - 18, M + 230, x + 18, M + 230), fill=HUESO + (int(150 * u),), width=2)
                _texto(d, (x, M + 312 - 20 * (1 - u)), l, fl, ORO if oro else BLANCO, "mm", 255 * u)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def ceguera(titulo, retrato, lecturas_, remate=None, ancho=1300):
    """La vista de un Sacerdote de la Polilla: retrato que se va apagando y un ojo que se cierra. lecturas_ = [(texto, i_marca)]:
    cada lectura aparece en su marca y quita un tramo de la barra «VISTA» (la última la deja a cero y el retrato en negro)."""
    RW, RH = 300, 380
    n = len(lecturas_)
    h = 110 + 440 + (80 if remate else 20)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        hechas = sum(1 for _, i in lecturas_ if dt >= mk[i])
        u_ult = max([_eo((dt - mk[i]) / .6) for _, i in lecturas_ if dt >= mk[i]] or [0])
        vista = max(0.0, 1 - (hechas - 1 + u_ult) / n) if hechas else 1.0
        r = _retrato(retrato, RW, RH, gris=1 - vista)
        a = np.array(r).astype(np.float32)
        a[..., :3] *= .25 + .75 * vista
        im.alpha_composite(Image.fromarray(a.astype(np.uint8)), (M + 50, M + 120))
        cx, cy = M + 50 + RW // 2, M + 120 + RH + 0
        x0 = M + 420
        _texto(d, (x0, M + 150), "VISTA", fuente("SemiBold Condensed", 38), HUESO, "lm", track=4)
        bw = ancho - 520
        d.rectangle((x0, M + 185, x0 + bw, M + 215), outline=HUESO + (160,), width=2)
        d.rectangle((x0 + 3, M + 188, x0 + 3 + int((bw - 6) * vista), M + 212), fill=(SANGRE if vista < .34 else HUESO) + (230,))
        for k, (txt, i) in enumerate(lecturas_):
            al = _eo((dt - mk[i]) / .35)
            if al > .01:
                _texto(d, (x0, M + 270 + k * 64), f"{k + 1}.  {txt}", fuente("Condensed", 40), SANGRE if k == n - 1 else HUESO, "lm", 255 * al)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def lecturas(titulo, cita, opciones, ancho=1760):
    """La misma frase leída de varias maneras. cita = [líneas] (entra en la marca 0) · opciones = [(nombre, texto, i_marca)]:
    cada lectura entra en su marca y queda encendida mientras las anteriores se apagan a gris."""
    n = len(opciones)
    h = 110 + 70 * len(cita) + 330

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 8
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo((dt - mk[0]) / .5)
        for j, ln in enumerate(cita):
            _texto(d, (M + ancho / 2, M + 140 + j * 64), ln, fuente("Light Condensed", 52), HUESO, "mm", 255 * a0)
        y = M + 140 + 64 * len(cita) + 30
        separador(d, M + ancho / 2, y, ancho * .4, 255 * a0)
        col = (ancho - 120) / n
        activa = max([k for k, (_, _, i) in enumerate(opciones) if dt >= mk[i]] or [-1])
        for k, (nom, txt, i) in enumerate(opciones):
            al = _eo((dt - mk[i]) / .4)
            if al <= .01:
                continue
            x = M + 60 + col * (k + .5)
            c = (SANGRE if k == n - 1 else ORO) if k == activa else GRIS
            _texto(d, (x, y + 60), nom.upper(), fuente("Bold Condensed", 50), c, "mm", 255 * al, track=3)
            for j, ln in enumerate(_partir(d, txt, fuente("Condensed", 36), col - 50)):
                _texto(d, (x, y + 120 + j * 42), ln, fuente("Condensed", 36), HUESO if k == activa else GRIS, "mm", 255 * al)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ varias voces (tes_sentinel_teaser, 3-nov-2026)
def narrador(nombre, lema, n=None, de=None, ancho=600):
    """Placa pequeña de quién narra (videos con varias voces que compiten): «NARRA · VOZ 3 DE 7» chico y gris, el nombre grande que
    entra cerrando el espaciado y un lema en gris debajo. Panel de humo; va abajo a la izquierda para no tapar el clip."""
    h = 200

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h)
        d = ImageDraw.Draw(im)
        cx = M + ancho / 2
        arriba = "NARRA" + (f"  ·  VOZ {n} DE {de}" if n else "")
        _texto(d, (cx, M + 42), arriba, fuente("Condensed", 28), GRIS, "mm", track=5)
        tr = 3 + 20 * (1 - _eo(dt / .8))
        _texto(d, (cx, M + 96), nombre.upper(), fuente("SemiBold Condensed", 62), ORO, "mm", track=tr)
        separador(d, cx, M + 136, ancho * .32)
        _texto(d, (cx, M + 166), lema, fuente("Condensed", 30), (205, 200, 190), "mm", 255 * _eo((dt - .4) / .5))
        return _salida(im, dt)
    return fn


def votacion(titulo, nombres, remate=None, ancho=1180):
    """Papeleta de la votación: los nombres en dos columnas con su casilla; la marca k enciende el nombre k (dorado, casilla
    marcada con un golpe) cuando esa voz pide el voto, en cualquier orden; los ya marcados quedan en hueso. Con `remate`, la marca
    len(nombres) lo saca.
    MIDE cada nombre (13-nov-2026, tes_reina_loba: «HISTORIAS DE LORE COMO ESTA» se montaba sobre «SOLO LISTAS Y TOPS»):
    en dos columnas solo si TODOS caben en su columna (letra 50 → 40); si no, una sola columna (y si aún no cabe, letra menor)."""
    _d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    UP = [n.upper() for n in nombres]
    colw = ancho * .42 - 70                                   # de la casilla de la col. 0 (14 %) a la col. 1 (58 %), con aire
    tam, cols = None, 2
    if len(nombres) > 1:
        for t_ in (50, 46, 42, 40):
            if max(_ancho_track(_d, s, fuente("SemiBold Condensed", t_), 3) for s in UP) <= colw:
                tam = t_
                break
    if tam is None:                                            # no caben en dos columnas: una sola, a lo ancho
        cols = 1
        for t_ in (50, 46, 42, 38, 34, 30):
            tam = t_
            if max(_ancho_track(_d, s, fuente("SemiBold Condensed", t_), 3) for s in UP) <= ancho * .80 - 70:
                break
    filas = (len(nombres) + 1) // 2 if cols == 2 else len(nombres)
    paso = 92 if tam >= 46 else 80
    h = 150 + filas * paso + (90 if remate else 30)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = list(marcas[:len(nombres)]) + [None] * max(0, len(nombres) - len(marcas))
        on_ = [m is not None and dt >= m for m in ms]
        activa = max((k for k in range(len(nombres)) if on_[k]), key=lambda k: ms[k], default=-1)
        f = fuente("SemiBold Condensed", tam)
        for k, nom in enumerate(nombres):
            col, fila = k // filas, k % filas
            x = M + (ancho * .14 if col == 0 else ancho * .58)
            y = M + 150 + fila * paso
            on = on_[k]
            c = ORO if k == activa else HUESO if on else GRIS
            d.rectangle((x, y - 22, x + 44, y + 22), outline=c + (255,), width=3)
            if on:
                u = _pop(dt - marcas[k], .35)
                r = 18 * u
                d.line([(x + 22 - r, y), (x + 22 - r * .3, y + r * .8), (x + 22 + r, y - r)], fill=c + (255,), width=6)
            _texto(d, (x + 70, y), nom.upper(), f, c, "lm", track=3)
        mr = marcas[len(nombres)] if remate and len(marcas) > len(nombres) else None
        if mr is not None and dt >= mr:
            _texto(d, (M + ancho / 2, M + h - 52), remate, fuente("Condensed", 38), BLANCO, "mm", 255 * _eo((dt - mr) / .5))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ destello (la desaparición de los dwemer, 4-nov-2026)
def destello(titulo, n=60, remate=None, cols=20, ancho=1400):
    """n siluetas de bronce. marca 0: aparecen en barrido · marca 1: destello blanco que llena el panel y TODAS se borran a la
    vez; donde estaban queda ceniza que cae y se apaga. remate = (texto, i_marca). Primer uso: los dwemer en 1E 700."""
    T = 56
    filas_ = math.ceil(n / cols)
    h = 110 + filas_ * (T + 18) + (100 if remate else 30)
    rng = np.random.default_rng(700)
    ceniza = [(rng.uniform(.1, .9), rng.uniform(.2, 1.0), rng.uniform(.6, 1.6)) for _ in range(n * 4)]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0 = M + (ancho - cols * (T + 6)) / 2
        t1 = mk[1]
        for k in range(n):
            x, y = x0 + k % cols * (T + 6), M + 112 + k // cols * (T + 18)
            if dt < t1:
                a = _eo((dt - mk[0] - k * .012) / .25)
                if a > .01:
                    _silueta(d, x, y, T, ORO, 235 * a)
            else:
                v = dt - t1
                for j in range(4):
                    fx, fy, vel = ceniza[k * 4 + j]
                    cy = y + T * fy + v * 26 * vel
                    a = 200 * max(0.0, 1 - v / 2.6)
                    if a > 4:
                        r = 2.2
                        d.ellipse((x + T * fx - r, cy - r, x + T * fx + r, cy + r), fill=GRIS + (int(a),))
        if dt >= t1:
            v = dt - t1
            fl = max(0.0, 1 - v / .45)
            if fl > 0:
                capa = Image.new("RGBA", im.size, BLANCO + (int(235 * fl),))
                im.alpha_composite(capa)
                d = ImageDraw.Draw(im)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ escalera y cosmología («Los 20 seres más poderosos», 5-nov-2026)
def escalera(titulo, peldanos, ancho=760):
    """Escala de poder vertical. peldanos = [etiqueta, ...] de abajo arriba. La marca k lleva el rombo dorado al peldaño k (sube
    con rebote): los de abajo quedan en hueso, el actual en oro con su etiqueta grande, los de arriba en gris. Sin marcas: peldaño 0."""
    n = len(peldanos)
    PH = 74
    h = 110 + n * PH + 30

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None]
        k = max([i for i, m in enumerate(ms) if dt >= m] or [0])
        prev = max([i for i, m in enumerate(ms) if dt >= m][:-1] or [0]) if k else 0
        u = _eo((dt - ms[k]) / .6) if ms and dt >= ms[k] else 1.0
        pos = prev + (k - prev) * u
        xl, xr = M + 70, M + ancho - 50
        for i, et in enumerate(peldanos):
            y = M + 110 + (n - 1 - i) * PH + PH / 2
            c = ORO if i == k else HUESO if i < k else GRIS
            a = 255 * _eo((dt - i * .06) / .3)
            d.line([(xl, y + 26), (xr, y + 26)], fill=c + (int(a * .5),), width=2)
            _texto(d, (xl + 46, y), et.upper(), fuente("SemiBold Condensed" if i == k else "Condensed", 44 if i == k else 34),
                   c, "lm", a, track=3)
        yy = M + 110 + (n - 1 - pos) * PH + PH / 2
        r = 15
        d.polygon([(xl, yy - r), (xl + r, yy), (xl, yy + r), (xl - r, yy)], fill=ORO + (255,))
        d.line([(xl, M + 120), (xl, M + 110 + n * PH - 20)], fill=HUESO + (90,), width=2)
        return _salida(im, dt)
    return fn


def cosmologia(titulo, anillos, ancho=1500):
    """Cosmología en anillos concéntricos. anillos = [(nombre, sub), ...] de dentro afuera (Mundus → Oblivion → Aetherius → el
    vacío → el Soñador). La marca k dibuja el anillo k (círculo que se cierra) con su nombre a la derecha; el último encendido va en
    oro y los anteriores en hueso tenue. El centro late como un punto de luz (Nirn)."""
    n = len(anillos)
    h = 110 + 640

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cx, cy = M + ancho * .34, M + 110 + 320
        R0, paso = 46, 270 / max(1, n)
        ms = list(marcas[:n]) + [None] * max(0, n - len(marcas))
        on = [m is not None and dt >= m for m in ms]
        act = max([i for i in range(n) if on[i]] or [-1])
        pul = .5 + .5 * math.sin(dt * 3.2)
        d.ellipse((cx - 14 - 4 * pul, cy - 14 - 4 * pul, cx + 14 + 4 * pul, cy + 14 + 4 * pul), fill=BLANCO + (230,))
        for i, (nom, sub) in enumerate(anillos):
            if not on[i]:
                continue
            u = _eo((dt - ms[i]) / .9)
            r = R0 + (i + 1) * paso
            c = ORO if i == act else HUESO
            a = 255 if i == act else 120
            d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * u, fill=c + (a,), width=6 if i == act else 3)
            ty = M + 150 + i * (520 / max(1, n))
            tx = M + ancho * .66
            aa = 255 * _eo((dt - ms[i] - .3) / .5) * (1 if i == act else .55)
            dy = max(-r * .96, min(r * .96, ty - cy))
            d.line([(cx + math.sqrt(r * r - dy * dy), cy + dy), (tx - 20, ty)], fill=c + (int(aa * .5),), width=2)
            _texto(d, (tx, ty), nom.upper(), fuente("SemiBold Condensed", 46 if i == act else 36), c, "lm", aa, track=4)
            if sub:
                _texto(d, (tx, ty + 42), sub, fuente("Condensed", 30), (205, 200, 190), "lm", aa)
        return _salida(im, dt)
    return fn


def bucle(titulo, pasos, valores, unidad="%", remate=None, ancho=1100):
    """Bucle que se alimenta solo (tes_builds_rotas, 10-nov-2026: Reforzar restauración y el crafteo encadenado). pasos = [texto]
    (3-4) en círculo; un rombo dorado da la vuelta sin parar y cada nodo se enciende al pasar. valores = [número] por marca: el
    contador del centro corre al valor de la marca alcanzada (crece a saltos, en oro; el último en rojo sangre si hay remate).
    remate = (texto, i_marca) debajo del círculo. Sin marcas: valores[0]."""
    n = len(pasos)
    R = 300
    h = 140 + 2 * R + 140 + (90 if remate else 0)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None]
        k = max([i for i, m in enumerate(ms) if dt >= m] or [0])
        cx, cy = M + ancho / 2, M + 120 + R + 40
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=HUESO + (110,), width=3)
        vel = 1.0 + .5 * k                                    # cada vuelta más rápida
        ang = (dt * vel * 2 * math.pi / 2.6) % (2 * math.pi)
        for i, t in enumerate(pasos):
            a_i = -math.pi / 2 + i * 2 * math.pi / n
            x, y = cx + R * math.cos(a_i), cy + R * math.sin(a_i)
            dif = abs(((ang - (a_i + math.pi / 2)) + math.pi) % (2 * math.pi) - math.pi)
            c = ORO if dif < .5 else HUESO
            al = 255 * _eo((dt - i * .12) / .35)
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=c + (int(al),))
            ox = 0 if abs(math.cos(a_i)) < .3 else (40 if math.cos(a_i) > 0 else -40)
            oy = -46 if math.sin(a_i) < -.5 else (46 if math.sin(a_i) > .5 else 0)
            anc = "mm" if ox == 0 else ("lm" if ox > 0 else "rm")
            _texto(d, (x + ox, y + oy), t.upper(), fuente("SemiBold Condensed", 38), c, anc, al, track=2)
        a_r = ang - math.pi / 2
        rx, ry = cx + R * math.cos(a_r), cy + R * math.sin(a_r)
        r = 16
        d.polygon([(rx, ry - r), (rx + r, ry), (rx, ry + r), (rx - r, ry)], fill=ORO + (255,))
        v0 = valores[k - 1] if k and dt >= ms[k] else 0
        v1 = valores[min(k, len(valores) - 1)]
        u = _eo((dt - ms[k]) / .8) if ms and dt >= ms[k] else _eo(dt / .8)
        v = v0 + (v1 - v0) * u
        txt = f"{v:,.0f}".replace(",", ".") + unidad
        rojo = remate and k >= remate[1]
        _texto(d, (cx, cy), txt, fuente("Bold Condensed", 120), SANGRE if rojo else ORO, "mm", 255)
        if remate and k >= remate[1]:
            _texto(d, (cx, cy + R + 120), remate[0].upper(), fuente("SemiBold Condensed", 46), SANGRE, "mm",
                   255 * _eo((dt - ms[remate[1]]) / .4), track=4)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ árbol genealógico (tes_reina_loba, 13-nov-2026)
_arb = {}


def _cara(ruta, D, foco):
    """Medallón D×D de la cara: foco = (cx, cy, zoom) sobre la imagen (zoom 1 = el lado corto entero)."""
    k = (ruta, D, foco)
    if k not in _arb:
        im = Image.open(ruta).convert("RGBA")
        cx, cy, z = foco
        lado = min(im.size) / max(1.0, z)
        x0 = min(max(0, cx * im.width - lado / 2), im.width - lado)
        y0 = min(max(0, cy * im.height - lado / 2), im.height - lado)
        c = im.crop((int(x0), int(y0), int(x0 + lado), int(y0 + lado))).resize((D, D), Image.LANCZOS)
        fondo = Image.new("RGBA", (D, D), (24, 22, 20, 255))
        fondo.alpha_composite(c)
        m = Image.new("L", (D * 4, D * 4), 0)
        ImageDraw.Draw(m).ellipse((0, 0, D * 4 - 1, D * 4 - 1), fill=255)
        fondo.putalpha(m.resize((D, D), Image.LANCZOS))
        _arb[k] = fondo
    return _arb[k]


def _gris(im, k):
    """k 0..1: desatura y oscurece (muerto o fuera de foco)."""
    if k <= 0:
        return im
    a = np.array(im).astype(np.float32)
    g = a[..., :3].mean(axis=2, keepdims=True)
    a[..., :3] = (a[..., :3] * (1 - k) + g * k) * (1 - .35 * k)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def _polilinea(d, pts, u, color, ancho=3, punteado=False):
    """Dibuja la fracción u (0..1) del recorrido pts; punteado = trazos de 12 px."""
    largos = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(largos) or 1
    resta = total * max(0.0, min(1.0, u))
    for (a, b), L in zip(zip(pts, pts[1:]), largos):
        if resta <= 0:
            break
        f = min(1.0, resta / L) if L else 1
        fin = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        if punteado:
            n = max(1, int(L * f / 12))
            for i in range(0, n, 2):
                p0 = (a[0] + (fin[0] - a[0]) * i / n, a[1] + (fin[1] - a[1]) * i / n)
                p1 = (a[0] + (fin[0] - a[0]) * min(n, i + 1) / n, a[1] + (fin[1] - a[1]) * min(n, i + 1) / n)
                d.line([p0, p1], fill=color, width=ancho)
        else:
            d.line([a, fin], fill=color, width=ancho)
        resta -= L


def arbol(titulo, personas, lazos, pasos, ancho=1760, alto=950, D=124):
    """ÁRBOL GENEALÓGICO con retratos en medallón, para no perderse en una historia de familia (el usuario, 13-nov-2026:
    «pon un árbol genealógico… cuando se requiera para no perdernos en la historia»). Se usa VARIAS veces en el video,
    creciendo con la historia: cada aparición enseña lo que ya se sabe y añade lo nuevo con sus marcas.
      personas = {id: dict(n=nombre, s=subtítulo, img=ruta, x=0..1, fila=0..2, foco=(cx, cy, zoom))}
      lazos = [dict(t="pareja", a=id, b=id) | dict(t="hijos", de=[id] o [id, id], a=[ids], punteado=False, nota=None,
               lado=False (sale por el costado del padre: medio hermano de otra esposa), nivel=0 (px, separa barras))]
      pasos = una entrada por marca: dict(ver=[ids], foco=[ids] (los demás se apagan; [] = nadie), tacha=[ids] (muertos),
              nota="texto abajo"). La marca k aplica el paso k; lo visto, tachado y el último foco se acumulan.
    Un lazo se dibuja cuando sus dos extremos ya se ven, creciendo en 0,6 s."""
    top = 128
    filah = (alto - top - 92) / 3                            # ≥ 240: nombre + subtítulo + barra sin cruzarse

    def pos(pid):
        p = personas[pid]
        return (60 + p["x"] * ancho, 60 + top + p["fila"] * filah + D / 2)

    def fn(dt, dur, marcas):
        mk = list(marcas[:len(pasos)]) + [99.0] * max(0, len(pasos) - len(marcas))
        visto, tachado, foco, nota = {}, {}, None, None
        for m, p in zip(mk, pasos):
            if dt < m:
                break
            for i in p.get("ver", []):
                visto.setdefault(i, m)
            for i in p.get("tacha", []):
                tachado.setdefault(i, m)
            if "foco" in p:
                foco = (set(p["foco"]), m)
            if p.get("nota"):
                nota = (p["nota"], m)
        im, M = _humo(ancho, alto, titulo)
        d = ImageDraw.Draw(im)

        def apag(pid):
            if foco is None or not foco[0] or pid in foco[0]:
                return 0.0
            return min(1.0, (dt - foco[1]) / .4)

        for lz in lazos:
            # hijos: basta con los padres y UN hijo a la vista; se dibuja hacia los que ya se ven (13-nov: si no, Potema
            # salía suelta en el árbol hasta que nacían Céforo y Magnus)
            hv = [h for h in lz["a"] if h in visto] if lz["t"] == "hijos" else []
            ids = [lz["a"], lz["b"]] if lz["t"] == "pareja" else list(lz["de"]) + hv
            if not all(i in visto for i in ids) or (lz["t"] == "hijos" and not hv):
                continue
            t0 = max(visto[i] for i in ids)
            u = _eo((dt - t0) / .6)
            ap = min(apag(i) for i in ids)
            col = tuple(int(c * (1 - .55 * ap)) for c in ORO) + (255,)
            if lz["t"] == "pareja":
                (xa, ya), (xb, yb) = pos(lz["a"]), pos(lz["b"])
                xa, xb = min(xa, xb) + D / 2 + 4, max(xa, xb) - D / 2 - 4
                xm = (xa + xb) / 2
                _polilinea(d, [(xm, ya), (xa, ya)], u, col, 4)
                _polilinea(d, [(xm, ya), (xb, ya)], u, col, 4)
                if u > .6:                                       # anillos de boda
                    for dx in (-7, 7):
                        d.ellipse((xm + dx - 9, ya - 9, xm + dx + 9, ya + 9), outline=col, width=3)
                continue
            padres = [pos(i) for i in lz["de"]]
            if len(padres) == 2:
                x0, y0 = (padres[0][0] + padres[1][0]) / 2, padres[0][1]
            elif lz.get("lado"):
                x0, y0 = padres[0][0] - D / 2 - 4, padres[0][1]
            else:
                x0, y0 = padres[0][0], padres[0][1] + D / 2 + 64
            for h in hv:
                xh, yh = pos(h)
                yt = yh - D / 2 - 6
                if lz.get("lado"):
                    pts = [(x0, y0), (xh, y0), (xh, yt)]
                else:
                    yb = yt - 34 - lz.get("nivel", 0)
                    pts = [(x0, y0), (x0, yb), (xh, yb), (xh, yt)]
                uh = _eo((dt - max(t0, visto[h])) / .6)
                _polilinea(d, pts, uh, col, 3, lz.get("punteado", False))
            if lz.get("nota") and u > .5 and lz["a"][0] in visto:
                xh = pos(lz["a"][0])[0]
                if lz.get("lado"):
                    tx, ty = (x0 + xh) / 2, y0 - 18
                else:
                    tx, ty = (x0 + xh) / 2, pos(lz["a"][0])[1] - D / 2 - 62 - lz.get("nivel", 0)
                _texto(d, (tx, ty), lz["nota"], fuente("Condensed", 22), GRIS, "mm", 255 * _eo((u - .5) / .5))

        fN, fS = fuente("SemiBold Condensed", 30), fuente("Condensed", 22)
        for pid, p in personas.items():
            if pid not in visto:
                continue
            s = _pop(dt - visto[pid], .45)
            if s <= .02:
                continue
            x, y = pos(pid)
            ap = apag(pid)
            mu = min(1.0, (dt - tachado[pid]) / .4) if pid in tachado else 0.0
            en_foco = foco is not None and bool(foco[0]) and pid in foco[0]
            med = _gris(_cara(p["img"], D, p.get("foco", (.5, .33, 2.4))), max(ap * .5, mu * .75))
            anillo = Image.new("RGBA", (D + 16, D + 16), (0, 0, 0, 0))
            if en_foco:                                          # halo
                glow = Image.new("RGBA", (D + 16, D + 16), (0, 0, 0, 0))
                ImageDraw.Draw(glow).ellipse((0, 0, D + 15, D + 15), fill=ORO + (150,))
                anillo.alpha_composite(glow.filter(ImageFilter.GaussianBlur(6)))
            anillo.alpha_composite(med, (8, 8))
            da = ImageDraw.Draw(anillo)
            cr = ORO if en_foco else HUESO
            k_ap = 1 - .45 * ap
            da.ellipse((6, 6, D + 9, D + 9), outline=tuple(int(c * k_ap) for c in cr) + (255,), width=4 if en_foco else 3)
            if mu > 0:                                           # tachado: cruz roja
                r = D * .30 * mu
                c0 = D / 2 + 8
                for sg in (1, -1):
                    da.line([(c0 - r, c0 - r * sg), (c0 + r, c0 + r * sg)], fill=SANGRE + (230,), width=7)
            if abs(s - 1) > .01:
                anillo = anillo.resize((max(2, int(anillo.width * s)), max(2, int(anillo.height * s))), Image.BILINEAR)
            im.alpha_composite(anillo, (int(x - anillo.width / 2), int(y - anillo.height / 2)))
            a_t = 255 * min(1.0, s) * (1 - .4 * ap)
            _texto(d, (x, y + D / 2 + 22), p["n"].upper(), fN, ORO if en_foco else HUESO, "mm", a_t, track=2)
            if p.get("s"):
                _texto(d, (x, y + D / 2 + 50), p["s"], fS, GRIS, "mm", a_t)
        if nota:
            _texto(d, (M + ancho / 2, M + alto - 34), nota[0], fuente("Condensed", 36), BLANCO, "mm",
                   255 * _eo((dt - nota[1]) / .5))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ red de relaciones e intenciones (tes_reina_loba, 13-nov-2026)
# El usuario (13-nov): «se pierde el hilo de la historia, sobre todo de los personajes, de saber quién es quién y las
# intenciones de cada quien». Hermano de `arbol`: mismos medallones, pero lo que une a la gente no es la sangre sino lo que
# quiere cada quien y lo que se hacen entre sí.
MORADO, ACERO = (178, 122, 226), (134, 180, 226)
_TIPOS = {   # tipo: (color, grosor, puntas (0 ninguna, 1 a→b, 2 ambas), trazo)
    "alianza": (ORO, 4, 2, "linea"),
    "odio": (SANGRE, 4, 2, "rayo"),
    "rivalidad": (SANGRE, 4, 2, "rayo"),
    "traicion": (SANGRE, 4, 1, "punteado"),
    "manipula": (MORADO, 3, 1, "hilo"),
    "lealtad": (ACERO, 3, 1, "linea"),
    "matrimonio": (ORO, 3, 0, "doble"),
    "hecho": (HUESO, 3, 1, "linea"),        # una acción sin bando: «la vigila», «le paga»
}
_ICONO_TIPO = {"traicion": "daga", "matrimonio": "anillos"}
_silc = {}


def _silueta_med(D):
    """Medallón de quien no tiene imagen real (Lord Thone, el embajador): busto en sombra, nunca una cara inventada."""
    if D not in _silc:
        S = max(8, D * 4)
        im = Image.new("RGBA", (S, S), (24, 22, 20, 255))
        d = ImageDraw.Draw(im)
        c = (66, 62, 57, 255)
        d.ellipse((S * .35, S * .17, S * .65, S * .51), fill=c)
        d.rectangle((S * .44, S * .45, S * .56, S * .62), fill=c)
        d.ellipse((S * .13, S * .57, S * .87, S * 1.2), fill=c)
        _texto(d, (S * .5, S * .34), "?", fuente("Bold Condensed", int(S * .2)), (28, 26, 24), "mm")
        m = Image.new("L", (S, S), 0)
        ImageDraw.Draw(m).ellipse((0, 0, S - 1, S - 1), fill=255)
        im.putalpha(m)
        _silc[D] = im.resize((D, D), Image.LANCZOS)
    return _silc[D]


def _rot(pts, ang, cx, cy, z):
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + (x * c - y * s) * z, cy + (x * s + y * c) * z) for x, y in pts]


def _ico(d, tipo, cx, cy, z, k=1.0):
    """Iconos dibujados por código (z = lado en px; k = brillo 0..1 para lo apagado): daga, contrato, carta, moneda,
    corona, anillos (boda), anillo (uno, con piedra), titere (la cruceta del titiritero)."""
    def c(col):
        return tuple(int(v * k) for v in col) + (255,)
    w = max(1, int(z * .06))
    if tipo == "daga":
        g = math.radians(40)
        d.polygon(_rot([(0, -.52), (-.08, .05), (.08, .05)], g, cx, cy, z), fill=c((218, 222, 230)), outline=c((110, 114, 124)))
        d.line(_rot([(0, -.44), (0, .03)], g, cx, cy, z), fill=c((140, 144, 152)), width=max(1, w // 2))
        d.polygon(_rot([(-.23, .05), (.23, .05), (.23, .13), (-.23, .13)], g, cx, cy, z), fill=c(ORO))
        d.polygon(_rot([(-.05, .13), (.05, .13), (.05, .37), (-.05, .37)], g, cx, cy, z), fill=c((120, 34, 26)))
        px, py = _rot([(0, .43)], g, cx, cy, z)[0]
        r = z * .07
        d.ellipse((px - r, py - r, px + r, py + r), fill=c(ORO))
    elif tipo == "contrato":
        d.rectangle((cx - z * .3, cy - z * .36, cx + z * .3, cy + z * .36), fill=c((228, 214, 182)))
        for yy in (-.4, .4):
            d.ellipse((cx - z * .36, cy + z * yy - z * .08, cx + z * .36, cy + z * yy + z * .08), fill=c((196, 176, 136)),
                      outline=c((120, 96, 64)))
        for i in range(4):
            yy = cy - z * .2 + i * z * .1
            d.line([(cx - z * .2, yy), (cx + z * (.2 if i < 3 else .02), yy)], fill=c((120, 104, 84)), width=max(1, w // 2))
        d.ellipse((cx + z * .06, cy + z * .12, cx + z * .26, cy + z * .32), fill=c(SANGRE))
    elif tipo == "carta":
        d.rectangle((cx - z * .42, cy - z * .28, cx + z * .42, cy + z * .28), fill=c((228, 214, 182)), outline=c((120, 96, 64)))
        d.line([(cx - z * .42, cy - z * .28), (cx, cy + z * .06), (cx + z * .42, cy - z * .28)], fill=c((120, 96, 64)), width=w)
        d.ellipse((cx - z * .1, cy - z * .04, cx + z * .1, cy + z * .16), fill=c(SANGRE))
    elif tipo == "moneda":
        d.ellipse((cx - z * .4, cy - z * .4, cx + z * .4, cy + z * .4), fill=c(ORO), outline=c((130, 100, 50)), width=w)
        d.ellipse((cx - z * .26, cy - z * .26, cx + z * .26, cy + z * .26), outline=c((150, 118, 60)), width=w)
    elif tipo == "corona":
        d.polygon([(cx - z * .42, cy + z * .28), (cx - z * .42, cy - z * .16), (cx - z * .21, cy + z * .04), (cx, cy - z * .34),
                   (cx + z * .21, cy + z * .04), (cx + z * .42, cy - z * .16), (cx + z * .42, cy + z * .28)], fill=c(ORO))
        d.rectangle((cx - z * .42, cy + z * .16, cx + z * .42, cy + z * .28), fill=c((170, 136, 70)))
        d.ellipse((cx - z * .07, cy + z * .15, cx + z * .07, cy + z * .29), fill=c(SANGRE))
    elif tipo == "anillos":
        for dx in (-.13, .13):
            d.ellipse((cx + z * (dx - .24), cy - z * .24, cx + z * (dx + .24), cy + z * .24), outline=c(ORO), width=max(2, w))
    elif tipo == "anillo":
        d.ellipse((cx - z * .3, cy - z * .16, cx + z * .3, cy + z * .44), outline=c(ORO), width=max(2, int(z * .1)))
        d.polygon([(cx - z * .14, cy - z * .14), (cx, cy - z * .42), (cx + z * .14, cy - z * .14), (cx, cy - z * .02)], fill=c((214, 60, 40)))
    elif tipo == "titere":
        madera = c((168, 124, 78))
        d.line([(cx - z * .44, cy), (cx + z * .44, cy)], fill=madera, width=max(2, int(z * .1)))
        d.line([(cx, cy - z * .34), (cx, cy + z * .34)], fill=madera, width=max(2, int(z * .1)))


def _bez(a, c, b, n=48):
    return [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1])
            for t in (i / (n - 1) for i in range(n))]


def _largos(pts):
    acc = [0.0]
    for p, q in zip(pts, pts[1:]):
        acc.append(acc[-1] + math.dist(p, q))
    return acc


def _en(pts, acc, f):
    """Punto y dirección a la fracción f (por longitud) del recorrido."""
    L = acc[-1] * max(0.0, min(1.0, f))
    for i in range(len(pts) - 1):
        if acc[i + 1] >= L or i == len(pts) - 2:
            seg = acc[i + 1] - acc[i] or 1
            u = (L - acc[i]) / seg
            p, q = pts[i], pts[i + 1]
            dx, dy = q[0] - p[0], q[1] - p[1]
            n = math.hypot(dx, dy) or 1
            return (p[0] + dx * u, p[1] + dy * u), (dx / n, dy / n)
    return pts[-1], (1.0, 0.0)


def _tramo(pts, acc, f0, f1):
    """Sub-recorrido entre las fracciones f0 y f1."""
    if f1 <= f0:
        return []
    L0, L1 = acc[-1] * f0, acc[-1] * f1
    out = [_en(pts, acc, f0)[0]]
    out += [p for p, l in zip(pts, acc) if L0 < l < L1]
    out.append(_en(pts, acc, f1)[0])
    return out


def _trazo(d, pts, col, ancho, raya=None):
    """Línea gruesa con juntas redondas; raya = (lleno, hueco) en px para el punteado."""
    if len(pts) < 2:
        return
    if not raya:
        d.line(pts, fill=col, width=ancho, joint="curve")
        return
    acc = _largos(pts)
    L, (a, b) = acc[-1], raya
    s = 0.0
    while s < L:
        tr = _tramo(pts, acc, s / L, min(L, s + a) / L)
        if len(tr) >= 2:
            d.line(tr, fill=col, width=ancho, joint="curve")
        s += a + b


def _punta(d, p, v, col, z):
    nx, ny = -v[1], v[0]
    d.polygon([(p[0] + v[0] * z * .2, p[1] + v[1] * z * .2), (p[0] - v[0] * z + nx * z * .55, p[1] - v[1] * z + ny * z * .55),
               (p[0] - v[0] * z * .62, p[1] - v[1] * z * .62), (p[0] - v[0] * z - nx * z * .55, p[1] - v[1] * z - ny * z * .55)],
              fill=col)


def _mezcla(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def red(titulo, personas, nexos, pasos, ancho=1760, alto=950, D=128, zoom=1.35, rejilla=False):
    """RED DE RELACIONES E INTENCIONES con retratos: quién es quién, qué QUIERE cada quien y qué se hacen entre sí
    (alianzas, odios, traiciones, manipulaciones, lealtades, bodas). Mismo acabado que `arbol` (humo, medallones, oro).
      personas = {id: dict(n=nombre, s=subtítulo, img=ruta|None (None = busto en sombra, nunca una cara inventada),
                  x=0..1, y=0..1 (posición del medallón dentro del área útil), foco=(cx, cy, zoom) del retrato,
                  q="el trono para Uriel" | ("TEME", "…")  → etiqueta de INTENCIÓN bajo el nombre (prefijo QUIERE por defecto))}
      nexos = [dict(a=id, b=id, t=tipo, r="rótulo corto", icono="daga|contrato|carta|moneda|corona|anillos" o ruta PNG
               (o (ruta, foco)), id="…" (por defecto «a-b»), curva=None (auto: esquiva medallones y textos) o -0.5..0.5,
               rota="texto al quebrarse", punteado=False (trazo punteado en cualquier tipo: lo que solo se rumorea))]
        tipos: alianza (oro, doble punta) · odio / rivalidad (rojo en rayo que vibra) · traicion (rojo punteado + daga)
               manipula (morado, hilo de títere con su cruceta) · lealtad (acero) · matrimonio (doble línea + anillos)
               hecho (hueso: una acción sin bando)
      pasos = una entrada por marca (como `arbol`; lo visto, tachado, roto y cambiado se acumulan):
        dict(ver=[ids de personas y de nexos], foco=[ids] (personas y/o nexos; [] = nadie), zoom=1.0 (tope de
             acercamiento en ese paso; 1.0 = plano general), nota="texto abajo", tacha=[ids],
             rompe=[ids de nexo] (el nexo se quiebra: chispas, grieta y se apaga), cambia={id: "nueva intención" | (PREF, txt)})
      Un nexo SIN `id` (lo de fondo: familia, bandos) aparece solo en cuanto se ven sus dos extremos, salvo que un paso lo
      nombre («a-b»); uno CON `id` (lo que pasa: la traición, el robo) sale únicamente cuando un paso lo pide en `ver`.
    CÁMARA: en cada paso se acerca (hasta `zoom`) a lo que ya está en escena y se corre hacia el foco, siempre con
    TODOS los visibles dentro del cuadro (con dos medallones va de cerca; al entrar más gente se abre).
    La geometría (anclas, curvas y rótulos) se calcula UNA vez esquivando medallones, nombres y etiquetas; lo que no
    cabe queda en `fn.avisos` (revisar antes del render). rejilla=True dibuja las huellas (solo para depurar)."""
    top, pie = 122, 86
    X0, Y0, X1, Y1 = 36.0, float(top), ancho - 36.0, float(alto - pie)
    CX, CY = (X0 + X1) / 2, (Y0 + Y1) / 2
    med = ImageDraw.Draw(Image.new("L", (8, 8)))
    F = dict(n=("SemiBold Condensed", 30), s=("Condensed", 22), p=("SemiBold Condensed", 17), q=("Condensed", 23),
             r=("SemiBold Condensed", 22))

    def fnt(k, s=1.0):
        e, t = F[k]
        return fuente(e, max(8, int(round(t * s))))

    R = D / 2 + 8
    nexos = [dict(nx, id=nx.get("id", f"{nx['a']}-{nx['b']}"), _auto="id" not in nx) for nx in nexos]
    NX = {nx["id"]: nx for nx in nexos}
    for p_ in pasos:
        for i in list(p_.get("ver", [])) + list(p_.get("foco", []) or []) + list(p_.get("tacha", [])) + list(p_.get("rompe", [])):
            if i not in personas and i not in NX:
                raise KeyError(f"red «{titulo}»: «{i}» no es persona ni nexo")

    def _q(v):
        if v is None:
            return None
        return ("QUIERE", v) if isinstance(v, str) else (v[0], v[1])

    quiere = {pid: [_q(p.get("q"))] for pid, p in personas.items()}
    for p_ in pasos:
        for pid, v in (p_.get("cambia") or {}).items():
            quiere[pid].append(_q(v))

    _td, _tl, _gc, _glc = {}, {}, {}, {}                    # cachés por red (cada cuadro reusaba medidas y desenfoques)

    def tag_dim(q, s=1.0):
        if not q:
            return 0, 0, []
        if q not in _td:
            lin = _partir(med, q[1], fnt("q"), 300)
            w = max([_ancho_track(med, q[0].upper(), fnt("p"), 3)] + [med.textlength(l_, font=fnt("q")) for l_ in lin]) + 30
            _td[q] = (w, 38 + 26 * len(lin), lin)
        w, h, lin = _td[q]
        return w * s, h * s, lin

    def largo(t):
        if t not in _tl:
            _tl[t] = med.textlength(t, font=fnt("r"))
        return _tl[t]

    # ---------------- huella de cada persona (a escala 1, coordenadas del panel sin el margen M)
    pos, huella, bloque = {}, {}, {}
    for pid, p in personas.items():
        tw = max(_ancho_track(med, p["n"].upper(), fnt("n"), 2), med.textlength(p.get("s", ""), font=fnt("s")),
                 *[tag_dim(q)[0] for q in quiere[pid] if q], 2 * R)
        th = max([tag_dim(q)[1] for q in quiere[pid] if q] + [0])
        off = D / 2 + (70 if p.get("s") else 44)
        bloque[pid] = off
        abajo = off + th + 4 if th else D / 2 + (64 if p.get("s") else 40)
        huella[pid] = (tw, abajo)
    hw = max(v[0] for v in huella.values()) / 2 + 2       # columnas y filas alineadas: el más ancho y el más alto mandan
    ab = max(v[1] for v in huella.values()) + 2
    for pid, p in personas.items():
        tw, abajo = huella[pid]
        x = X0 + hw + p["x"] * (X1 - X0 - 2 * hw)
        y = Y0 + R + 2 + p["y"] * (Y1 - ab - Y0 - R - 2)
        pos[pid] = (x, y)
        huella[pid] = [(x - R, y - R, x + R, y + R), (x - tw / 2, y + R - 2, x + tw / 2, y + abajo)]

    def dentro(pt, rects, inf=10):
        return any(r[0] - inf <= pt[0] <= r[2] + inf and r[1] - inf <= pt[1] <= r[3] + inf for r in rects)

    def toca(pt, gente, inf=8):
        """¿El punto pisa a alguien? El medallón es un CÍRCULO (no su caja) y el texto, su rectángulo."""
        return any(math.dist(pt, pos[i]) < R + inf or dentro(pt, huella[i][1:], inf) for i in gente)

    def choca(a, b, inf=8):
        return a[0] - inf < b[2] and b[0] - inf < a[2] and a[1] - inf < b[3] and b[1] - inf < a[3]

    avisos = []
    ids = list(personas)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if any(choca(r1, r2, 14) for r1 in huella[a] for r2 in huella[b]):
                avisos.append(f"personas encimadas: {a} / {b}")
        bb = (min(r[0] for r in huella[a]), min(r[1] for r in huella[a]), max(r[2] for r in huella[a]), max(r[3] for r in huella[a]))
        if bb[0] < X0 or bb[2] > X1 or bb[1] < Y0 - 2 or bb[3] > Y1:
            avisos.append(f"{a} se sale del área útil {tuple(int(v) for v in bb)}")

    def ancla(pid, hacia):
        """Punto de salida del nexo: borde del medallón, debajo de la etiqueta o a un costado del texto, el que no cruce
        el propio nombre ni la intención."""
        (x, y), cir, txt = pos[pid], huella[pid][0], huella[pid][1]
        cands = []
        ang = math.atan2(hacia[1] - y, hacia[0] - x)
        cands.append((x + math.cos(ang) * (R + 4), y + math.sin(ang) * (R + 4)))
        cands.append((x, txt[3] + 22))
        for sg in (-1, 1):                                # a un costado del texto, con aire para la punta de flecha
            cands.append((x + sg * (txt[2] - x + 24), (txt[1] + txt[3]) / 2))
        mejor, pm = None, 1e18
        for c in cands:
            n = 24
            malos = sum(toca((c[0] + (hacia[0] - c[0]) * k / n, c[1] + (hacia[1] - c[1]) * k / n), [pid], 3)
                        for k in range(1, n + 1))
            pen = malos * 1000 + math.dist(c, hacia) + (0 if c is cands[0] else 90)
            if pen < pm:
                mejor, pm = c, pen
        return mejor

    # ---------------- recorrido de cada nexo (curva que esquiva) y lugar del rótulo
    geo, rotulos, rutas = {}, [], []
    for nx in nexos:
        a, b = nx["a"], nx["b"]
        col, gro, puntas, trazo = _TIPOS[nx["t"]]
        icono = nx.get("icono", _ICONO_TIPO.get(nx["t"]))
        par = [o for o in nexos if {o["a"], o["b"]} == {a, b}]
        cands = [nx["curva"]] if nx.get("curva") is not None else [0, .14, -.14, .26, -.26, .38, -.38, .5, -.5]
        if trazo == "hilo" and nx.get("curva") is None:
            cands = [.18, -.18, .3, -.3, .42, -.42]
        if len(par) > 1 and nx.get("curva") is None:          # dos nexos entre la misma pareja: el 1.º recto, el 2.º
            cands = [0, .08, -.08] if par.index(nx) == 0 else [.24, -.24, .32, -.32, .42, -.42]   # se abre por el lado libre
        mejor, pm = None, 1e18
        for cv in cands:
            A, B = ancla(a, pos[b]), ancla(b, pos[a])
            for _ in range(2):
                L = math.dist(A, B) or 1
                nxv, nyv = -(B[1] - A[1]) / L, (B[0] - A[0]) / L
                C = ((A[0] + B[0]) / 2 + nxv * cv * L, (A[1] + B[1]) / 2 + nyv * cv * L)
                A, B = ancla(a, C), ancla(b, C)
            pts = _bez(A, C, B)
            pen = sum(toca(p_, [o for o in personas if o not in (a, b)], 8) for p_ in pts) * 50
            pen += sum(toca(p_, [a, b], 1) for p_ in pts[2:-2]) * 50
            pen += sum(not (X0 <= p_[0] <= X1 and Y0 - 4 <= p_[1] <= Y1) for p_ in pts) * 20
            pen += sum(any(math.dist(p_, q_) < 16 for q_ in rr[::3]) for rr in rutas for p_ in pts[4:-4:2]) * 3
            pen += abs(cv) * 6
            if pen < pm:
                mejor, pm = (pts, cv), pen
        pts, cv = mejor
        acc = _largos(pts)
        if pm >= 50:
            avisos.append(f"nexo {nx['id']}: el trazo pasa por encima de alguien (curva {cv})")
        rutas.append(pts)
        # rótulo: el más ancho de sus textos (normal / roto) y el icono
        fr = fnt("r")
        tw = max(med.textlength(nx.get("r", ""), font=fr), med.textlength(nx.get("rota", ""), font=fr))
        png = isinstance(icono, (tuple, list)) or (isinstance(icono, str) and icono.lower().endswith(".png"))
        hi = 58 if png else 36
        wl = (tw + 26 if nx.get("r") or nx.get("rota") else 0) + (52 if png else 34 if icono else 0)
        lab = None
        if wl:
            pr = None
            for f in (.5, .42, .58, .34, .66, .27, .73, .2, .8):
                (px, py), _ = _en(pts, acc, f)
                rc = (px - wl / 2, py - hi / 2, px + wl / 2, py + hi / 2)
                pen = sum(choca(rc, r, 10) for o in personas for r in huella[o]) * 100
                pen += sum(choca(rc, r2, 8) for r2 in rotulos) * 100
                pen += (rc[0] < X0 or rc[2] > X1 or rc[1] < Y0 or rc[3] > Y1) * 100
                pen += sum(rc[0] - 4 < q_[0] < rc[2] + 4 and rc[1] - 4 < q_[1] < rc[3] + 4 for rr in rutas[:-1] for q_ in rr) * 2
                pen += abs(f - .5) * 4
                if pr is None or pen < pr[0]:
                    pr = (pen, f, rc)
            if pr[0] >= 100:
                avisos.append(f"rótulo de {nx['id']} choca con algo")
            lab = (pr[1], wl, hi, png)
            rotulos.append(pr[2])
        # punto de quiebre: lejos del rótulo y de las puntas, para que la grieta no pise el texto
        fb, mejor_d = .5, -1.0
        if lab:
            (lx, ly), _ = _en(pts, acc, lab[0])
            for f in (.3, .7, .24, .76, .36, .64, .18, .82):
                (bx, by), _ = _en(pts, acc, f)
                dd = min(abs(bx - lx) - lab[1] / 2, abs(by - ly) - lab[2] / 2) if abs(bx - lx) < lab[1] / 2 + 40 and abs(by - ly) < lab[2] / 2 + 40 else 99
                if dd >= 40:
                    fb = f
                    break
                if dd > mejor_d:
                    fb, mejor_d = f, dd
        geo[nx["id"]] = dict(pts=pts, acc=acc, lab=lab, icono=icono, col=col, gro=gro, puntas=puntas, trazo=trazo, fb=fb)

    # ---------------- línea de tiempo de la cámara (se acerca al foco sin enseñar nada fuera del área útil)
    def objetivo(vistos, fo, z):
        """Cámara: se acerca a lo que hay en escena (al principio, con dos medallones, va de cerca; según entra gente se
        abre) y se corre hacia el foco, pero SIEMPRE con todos los visibles dentro del cuadro: nada queda cortado."""
        if not vistos:
            return (CX, CY, 1.0)
        rv = [r for i in vistos for r in huella[i]]
        vx0, vy0 = min(r[0] for r in rv), min(r[1] for r in rv)
        vx1, vy1 = max(r[2] for r in rv), max(r[3] for r in rv)
        s = max(1.0, min(z, (X1 - X0) / (vx1 - vx0 + 70), (Y1 - Y0) / (vy1 - vy0 + 56)))
        fp = [i for i in fo if i in personas and i in vistos]
        rs = [r for i in fp for r in huella[i]] or rv
        fx, fy = (min(r[0] for r in rs) + max(r[2] for r in rs)) / 2, (min(r[1] for r in rs) + max(r[3] for r in rs)) / 2
        hw, hh = (X1 - X0) / (2 * s), (Y1 - Y0) / (2 * s)

        def encaja(f, v0, v1, h, a0, a1):
            lo, hi = v1 - h, v0 + h                       # todos los visibles dentro
            c = min(max(f, lo), hi) if lo <= hi else (v0 + v1) / 2
            return min(max(c, a0 + h), a1 - h)            # y sin enseñar fuera del área útil
        return (encaja(fx, vx0, vx1, hw, X0, X1), encaja(fy, vy0, vy1, hh, Y0, Y1), s)

    mascara = {}

    def fn(dt, dur, marcas):
        mk = list(marcas[:len(pasos)]) + [99.0] * max(0, len(pasos) - len(marcas))
        visto, vn, tachado, rotos, cambios = {}, {}, {}, {}, {}
        foco, nota, camev = None, None, []
        listados = {i for p_ in pasos for i in p_.get("ver", []) if i in NX}
        for m, p_ in zip(mk, pasos):
            if dt < m:
                break
            for i in p_.get("ver", []):
                (vn if i in NX else visto).setdefault(i, m)
            for i in p_.get("tacha", []):
                tachado.setdefault(i, m)
            for i in p_.get("rompe", []):
                rotos.setdefault(i, m)
            for pid, v in (p_.get("cambia") or {}).items():
                cambios.setdefault(pid, []).append((m, _q(v)))
            if "foco" in p_:
                foco = (set(p_["foco"] or []), m)
            camev.append((m, objetivo(set(visto), foco[0] if foco else (), p_.get("zoom", zoom))))
            if p_.get("nota"):
                nota = (p_["nota"], m)
        # cámara
        de_, a_, t_ = (CX, CY, 1.0), (CX, CY, 1.0), -99.0
        for t_ev, obj in camev:
            k = _eo((t_ev - t_) / .9)
            de_, a_, t_ = tuple(u + (v - u) * k for u, v in zip(de_, a_)), obj, t_ev
        k = _eo((dt - t_) / .9)
        cx, cy, s = (u + (v - u) * k for u, v in zip(de_, a_))
        im, M = _humo(ancho, alto, titulo)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)

        def T(p):
            return (M + CX + (p[0] - cx) * s, M + CY + (p[1] - cy) * s)

        VX0, VY0, VX1, VY1 = M + X0, M + Y0, M + X1, M + Y1

        def vis_rect(r):
            a0, b0 = T((r[0], r[1]))
            a1, b1 = T((r[2], r[3]))
            sobra = max(0.0, VX0 - a0, a1 - VX1, VY0 - 6 - b0, b1 - VY1 - 6)
            return max(0.0, 1 - sobra / 26)

        def apag(pid):
            if foco is None or not foco[0] or pid in foco[0]:
                return 0.0
            return min(1.0, (dt - foco[1]) / .4)

        def apag_n(nid):
            nx = NX[nid]
            if foco is None or not foco[0] or nid in foco[0] or (nx["a"] in foco[0] and nx["b"] in foco[0]):
                return 0.0
            return min(1.0, (dt - foco[1]) / .4)

        # ---- nexos
        etiquetas = []
        for nx in nexos:
            nid, g = nx["id"], geo[nx["id"]]
            if nx["a"] not in visto or nx["b"] not in visto:
                continue
            ext = max(visto[nx["a"]], visto[nx["b"]]) + .35
            if not nx["_auto"] or nid in listados:
                if nid not in vn:
                    continue
                tn = max(vn[nid], ext)
            else:
                tn = ext
            if dt < tn:
                continue
            u = _eo((dt - tn) / .7)
            ap = apag_n(nid)
            ub = _eo((dt - rotos[nid]) / .5) if nid in rotos and dt >= rotos[nid] else 0.0
            colb = _mezcla(g["col"], tuple(int(v * .62) for v in GRIS), ub)
            col = tuple(int(v * (1 - .55 * ap)) for v in colb) + (255,)
            w = max(2, int(round(g["gro"] * s)))
            pts = [T(p) for p in g["pts"]]
            if g["trazo"] == "rayo":                          # zigzag que vibra
                acc0 = _largos(pts)
                zz = []
                for i, (p, l) in enumerate(zip(pts, acc0)):
                    if 0 < i < len(pts) - 1:
                        _, v = _en(pts, acc0, l / acc0[-1])
                        amp = 6 * s * (1 + .3 * math.sin(dt * 13 + i)) * (1 if (i // 2) % 2 else -1) * (1 - ub)
                        zz.append((p[0] - v[1] * amp, p[1] + v[0] * amp))
                    else:
                        zz.append(p)
                pts = zz
            elif g["trazo"] == "hilo":                        # el hilo se mece
                acc0 = _largos(pts)
                pts = [(p[0] + math.sin(math.pi * l / acc0[-1]) * math.sin(dt * 2.1) * 7 * s * (1 - ub),
                        p[1] + math.sin(math.pi * l / acc0[-1]) * math.cos(dt * 1.7) * 4 * s * (1 - ub)) for p, l in zip(pts, acc0)]
            acc = _largos(pts)
            raya = (16 * s, 10 * s) if (g["trazo"] == "punteado" or nx.get("punteado")) else None
            if g["trazo"] == "hilo":
                w = max(2, int(round(2.4 * s)))
            # quiebre: el tramo se parte lejos del rótulo
            fb = g["fb"]
            tramos = [(0.0, u)]
            if ub > 0:
                hueco = (14 + 20 * ub) * s / (acc[-1] or 1)
                tramos = [(0.0, min(u, fb - hueco)), (fb + hueco, u)]
            for f0, f1 in tramos:
                tr = _tramo(pts, acc, f0, f1)
                if ub > 0 and tr:                             # las mitades caen un poco
                    pb, vb = _en(pts, acc, fb)
                    tr = [(q[0], q[1] + 9 * s * ub * max(0.0, 1 - math.dist(q, pb) / (160 * s))) for q in tr]
                if g["trazo"] == "doble":
                    for sg in (-1, 1):
                        trs = []
                        for i, q in enumerate(tr):
                            _, v = _en(tr, _largos(tr), i / max(1, len(tr) - 1))
                            trs.append((q[0] - v[1] * 3.5 * s * sg, q[1] + v[0] * 3.5 * s * sg))
                        _trazo(d, trs, col, max(2, w - 1))
                else:
                    _trazo(d, tr, col, w, raya)
            if u < .999:                                      # la punta que dibuja
                p, _ = _en(pts, acc, u)
                r = 6 * s
                d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=_mezcla(col[:3], BLANCO, .55) + (255,))
            else:
                z = 20 * s
                if g["puntas"] >= 1 and ub < 1:
                    p, v = _en(pts, acc, 1.0)
                    if g["trazo"] == "hilo":                  # el gancho del hilo, sin pisar el anillo del medallón
                        r = 6 * s
                        p = (p[0] - v[0] * 9 * s, p[1] - v[1] * 9 * s)
                        d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), outline=col, width=max(2, int(2.5 * s)))
                    else:
                        _punta(d, p, v, col, z)
                if g["puntas"] == 2 and ub < 1:
                    p, v = _en(pts, acc, 0.0)
                    _punta(d, p, (-v[0], -v[1]), col, z)
                if ub == 0 and dt > tn + .9:                  # pulso que recorre el nexo
                    ciclo = (dt - tn - .9) / 2.3
                    f = ciclo % 1
                    if g["puntas"] == 2 and int(ciclo) % 2:
                        f = 1 - f
                    if .03 < f < .97:
                        p, _ = _en(pts, acc, f)
                        for rr, kk in ((9 * s, .25), (5.5 * s, .75)):
                            d.ellipse((p[0] - rr, p[1] - rr, p[0] + rr, p[1] + rr), fill=_mezcla(col[:3], BLANCO, kk) + (255,))
            if g["trazo"] == "hilo" and u > .2:               # la cruceta del titiritero sobre quien manipula
                p, v = _en(pts, acc, .1)
                _ico(d, "titere", p[0] - v[1] * 22 * s, p[1] + v[0] * 22 * s - 6 * s, 38 * s, 1 - .5 * ap)
                d.line([(p[0] - v[1] * 22 * s, p[1] + v[0] * 22 * s - 6 * s), p], fill=col, width=max(1, int(1.5 * s)))
            if ub > 0:                                        # grieta y chispas
                pb, vb = _en(pts, acc, fb)
                nxv, nyv = -vb[1], vb[0]
                if ub > .3:
                    zz = [(pb[0] + nxv * k1 * s + vb[0] * k2 * s, pb[1] + nyv * k1 * s + vb[1] * k2 * s)
                          for k1, k2 in ((-18, -4), (-6, 6), (6, -6), (18, 4))]
                    d.line(zz, fill=SANGRE + (255,), width=max(2, int(4 * s)), joint="curve")
                ks = (dt - rotos[nid]) / .7
                if 0 < ks < 1:
                    for i in range(10):
                        an = i * 2 * math.pi / 10 + .3
                        r0, r1 = (8 + 26 * ks) * s, (14 + 46 * ks) * s
                        d.line([(pb[0] + math.cos(an) * r0, pb[1] + math.sin(an) * r0), (pb[0] + math.cos(an) * r1, pb[1] + math.sin(an) * r1)],
                               fill=_mezcla(ORO, BLANCO, .5) + (int(255 * (1 - ks)),), width=max(1, int(3 * s)))
            if g["lab"] and u > .55:
                etiquetas.append((nx, g, tn, ap, ub))

        # ---- rótulos de los nexos (sobre las líneas)
        for nx, g, tn, ap, ub in etiquetas:
            f, wl, hi, png = g["lab"]
            sp = _pop(dt - tn - .4, .4)
            if sp <= .02:
                continue
            (px, py), _ = _en(g["pts"], g["acc"], f)
            rc = (px - wl / 2, py - hi / 2, px + wl / 2, py + hi / 2)
            vi = vis_rect(rc)
            if vi <= .02:
                continue
            k = s * sp
            px, py = T((px, py))
            texto = nx.get("rota") if (ub > .5 and nx.get("rota")) else nx.get("r", "")
            wt = (largo(texto) + 26 if texto else 0) + (52 if png else 34 if g["icono"] else 0)
            W_, H_ = wt * k, (36 if not png else 40) * k           # el ancho del texto que se ve (el roto puede ser otro)
            x0 = px - W_ / 2
            colr = _mezcla(g["col"], GRIS, ub)
            colr = tuple(int(v * (1 - .5 * ap)) for v in colr)
            a = int(255 * vi)
            xi = x0
            if png:
                ruta, fo = (g["icono"] if isinstance(g["icono"], (tuple, list)) else (g["icono"], (.5, .5, 1.15)))
                Di = max(8, int(56 * k) // 2 * 2)
                th = _gris(_cara(ruta, Di, tuple(fo)), .5 * ap + .6 * ub)
                if vi < 1:
                    th = th.copy()
                    th.putalpha(th.getchannel("A").point(lambda v: int(v * vi)))
                if texto:
                    d.rounded_rectangle((x0 + Di * .6, py - H_ / 2, x0 + W_, py + H_ / 2), int(10 * k), fill=(16, 13, 12, int(232 * vi)),
                                        outline=colr + (a,), width=max(1, int(2 * k)))
                lay.alpha_composite(th, (int(x0), int(py - Di / 2)))
                ImageDraw.Draw(lay).ellipse((x0, py - Di / 2, x0 + Di - 1, py + Di / 2 - 1), outline=colr + (a,), width=max(2, int(3 * k)))
                xi = x0 + Di + 6 * k
            else:
                d.rounded_rectangle((x0, py - H_ / 2, x0 + W_, py + H_ / 2), int(10 * k), fill=(16, 13, 12, int(232 * vi)),
                                    outline=colr + (a,), width=max(1, int(2 * k)))
                if g["icono"]:
                    _ico(d, g["icono"], x0 + 19 * k, py, 28 * k, (1 - .5 * ap) * (1 - .4 * ub))
                    xi = x0 + 36 * k
                else:
                    xi = x0 + 13 * k
            if texto:
                fr = fnt("r", k)
                tcol = SANGRE if (ub > .5 and nx.get("rota")) else _mezcla(HUESO, GRIS, ub)
                tcol = tuple(int(v * (1 - .4 * ap)) for v in tcol)
                _texto(d, (xi, py + 1), texto, fr, tcol, "lm", a)
                if ub > .5 and not nx.get("rota"):
                    tw = d.textlength(texto, font=fr)
                    d.line([(xi - 3, py + 1), (xi + (tw + 6) * min(1, (ub - .5) * 2), py + 1)], fill=SANGRE + (a,), width=max(2, int(3 * k)))

        # ---- personas
        for pid, p in personas.items():
            if pid not in visto:
                continue
            sp = _pop(dt - visto[pid], .45)
            if sp <= .02:
                continue
            bb = (min(r[0] for r in huella[pid]), min(r[1] for r in huella[pid]), max(r[2] for r in huella[pid]), max(r[3] for r in huella[pid]))
            vi = vis_rect(bb)
            if vi <= .02:
                continue
            x, y = T(pos[pid])
            ap = apag(pid)
            mu = min(1.0, (dt - tachado[pid]) / .4) if pid in tachado else 0.0
            en_foco = foco is not None and bool(foco[0]) and pid in foco[0]
            Ds = max(8, int(round(D * s / 2)) * 2)
            pad = max(4, int(8 * s))
            base = _cara(p["img"], Ds, tuple(p.get("foco", (.5, .33, 2.4)))) if p.get("img") else _silueta_med(Ds)
            kg = round(max(ap * .5, mu * .75) * 24) / 24
            kk = (pid, Ds, kg)
            if kk not in _gc:
                _gc[kk] = _gris(base, kg)
            medl = _gc[kk]
            anillo = Image.new("RGBA", (Ds + 2 * pad, Ds + 2 * pad), (0, 0, 0, 0))
            if en_foco:
                if anillo.size not in _glc:
                    glow = Image.new("RGBA", anillo.size, (0, 0, 0, 0))
                    ImageDraw.Draw(glow).ellipse((0, 0, anillo.width - 1, anillo.height - 1), fill=ORO + (150,))
                    _glc[anillo.size] = glow.filter(ImageFilter.GaussianBlur(6))
                anillo.alpha_composite(_glc[anillo.size])
            anillo.alpha_composite(medl, (pad, pad))
            da = ImageDraw.Draw(anillo)
            cr = ORO if en_foco else HUESO
            k_ap = 1 - .45 * ap
            da.ellipse((pad - 2, pad - 2, pad + Ds + 1, pad + Ds + 1), outline=tuple(int(c * k_ap) for c in cr) + (255,),
                       width=4 if en_foco else 3)
            if mu > 0:
                r = Ds * .30 * mu
                c0 = Ds / 2 + pad
                for sg in (1, -1):
                    da.line([(c0 - r, c0 - r * sg), (c0 + r, c0 + r * sg)], fill=SANGRE + (230,), width=max(3, int(7 * s)))
            if abs(sp - 1) > .01:
                anillo = anillo.resize((max(2, int(anillo.width * sp)), max(2, int(anillo.height * sp))), Image.BILINEAR)
            if vi < 1:
                anillo.putalpha(anillo.getchannel("A").point(lambda v: int(v * vi)))
            lay.alpha_composite(anillo, (int(x - anillo.width / 2), int(y - anillo.height / 2)))
            a_t = 255 * min(1.0, sp) * (1 - .4 * ap) * vi
            _texto(d, (x, y + (D / 2 + 24) * s), p["n"].upper(), fnt("n", s), ORO if en_foco else HUESO, "mm", a_t, track=max(1, int(2 * s)))
            if p.get("s"):
                _texto(d, (x, y + (D / 2 + 52) * s), p["s"], fnt("s", s), GRIS, "mm", a_t)
            # etiqueta de intención (entra deslizándose; si cambia, la vieja sube y se va, la nueva cae, el borde destella)
            hist = [(visto[pid], quiere[pid][0])] + cambios.get(pid, [])
            tq, q = hist[-1]
            q_prev = hist[-2][1] if len(hist) > 1 else None
            kc = (dt - tq) / .6 if len(hist) > 1 else 1.0
            mostrar, desp, a_q = q, 0.0, 1.0
            if len(hist) == 1:
                kq = _eo((dt - visto[pid] - .35) / .45)
                desp, a_q = 14 * (1 - kq), kq
            elif kc < .5:
                mostrar, desp, a_q = q_prev, -12 * (kc * 2), 1 - kc * 2
            elif kc < 1:
                desp, a_q = 12 * (1 - (kc - .5) * 2), (kc - .5) * 2
            if mostrar and a_q > .02:
                tw, th, lin = tag_dim(mostrar, s)
                ty = y + (bloque[pid] + desp) * s
                flash = max(0.0, 1 - (dt - tq) / 1.4) if len(hist) > 1 else 0.0
                bc = _mezcla(_mezcla(ORO, (120, 104, 76), .45), SANGRE, flash)
                bc = tuple(int(c * (1 - .45 * ap)) for c in bc)
                aa = a_t * a_q
                d.rounded_rectangle((x - tw / 2, ty, x + tw / 2, ty + th), int(9 * s), fill=(14, 12, 12, int(220 * aa / 255)),
                                    outline=bc + (int(aa),), width=max(1, int((2 + 2 * flash) * s)))
                _texto(d, (x, ty + 18 * s), mostrar[0].upper(), fnt("p", s), _mezcla(ORO, SANGRE, flash), "mm", aa, track=max(1, int(3 * s)))
                for i, l_ in enumerate(lin):
                    _texto(d, (x, ty + (44 + 26 * i) * s), l_, fnt("q", s), BLANCO if en_foco else HUESO, "mm", aa)
        if rejilla:
            for pid in personas:
                for r in huella[pid]:
                    d.rectangle([*T(r[:2]), *T(r[2:])], outline=(0, 255, 0, 200))
        # máscara del área útil: lo que la cámara saca del cuadro se desvanece en el borde, nunca se corta contra el título
        km = lay.size
        if km not in mascara:
            m = Image.new("L", km, 0)
            ImageDraw.Draw(m).rounded_rectangle((M + X0 - 26, M + Y0 - 16, M + X1 + 26, M + Y1 + 26), 30, fill=255)
            mascara[km] = m.filter(ImageFilter.GaussianBlur(9))
        lay.putalpha(ImageChops.multiply(lay.getchannel("A"), mascara[km]))
        im.alpha_composite(lay)
        if nota:
            d2 = ImageDraw.Draw(im)
            _texto(d2, (M + ancho / 2, M + alto - 38), nota[0], fuente("Condensed", 36), BLANCO, "mm", 255 * _eo((dt - nota[1]) / .5))
        return _salida(im, dt)

    fn.avisos = avisos
    fn.geo, fn.huella = geo, huella
    return fn


# ------------------------------------------------------------------ armaduras (tes_armaduras_poderosas, 18-nov-2026)
def tope(titulo, filas, tope_=567, maximo=900, remate=None, ancho=1600):
    """Tope de armadura de Skyrim: barras horizontales de valor de armadura (0..maximo) con una línea vertical en `tope_`
    («TOPE · 80 %»). filas = [(nombre, valor, texto_derecha)], una por marca. Lo que pasa del tope se pinta en rojo rayado
    («DESPERDICIO») y el texto de la derecha (p. ej. «80 %») se queda en oro. remate = (texto, i_marca)."""
    n = len(filas)
    fila_h = 96
    top = 150
    h = top + n * fila_h + 70 + (90 if remate else 0)
    _d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    _lab = max(_ancho_track(_d, f[0].upper(), fuente("SemiBold Condensed", 36), 2) for f in filas)
    x0r, x1r = max(330, int(_lab) + 90), ancho - 230   # tramo de las barras: mide la etiqueta más larga

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * (n + 2)
        X = lambda v: M + x0r + (x1r - x0r) * min(v, maximo) / maximo
        xt = X(tope_)
        a0 = 255 * _eo(dt / .4)
        for yy in range(int(M + top - 20), int(M + top + n * fila_h), 14):     # línea del tope, punteada
            d.line([(xt, yy), (xt, yy + 7)], fill=ORO + (int(a0),), width=4)
        _texto(d, (xt, M + top - 34), f"TOPE {tope_} · 80 %", fuente("SemiBold Condensed", 34), ORO, "mm", a0, track=3)
        for i, (nom, val, der) in enumerate(filas):
            t0 = mk[i]
            if dt < t0:
                continue
            u = _eo((dt - t0) / 1.1)
            y = M + top + i * fila_h + 18
            al = 255 * _eo((dt - t0) / .3)
            _texto(d, (M + x0r - 24, y + 24), nom.upper(), fuente("SemiBold Condensed", 36), HUESO, "rm", al, track=2)
            d.rounded_rectangle([M + x0r, y, M + x1r, y + 48], 8, outline=HUESO + (int(al * .45),), width=2)
            v = val * u
            xb = X(v)
            d.rounded_rectangle([M + x0r + 3, y + 3, min(xb, xt), y + 45], 6, fill=HUESO + (int(al * .9),))
            if xb > xt:                                  # lo que sobra: rojo rayado
                d.rectangle([xt, y + 3, xb, y + 45], fill=SANGRE + (int(al * .85),))
                for xx in range(int(xt), int(xb), 18):
                    d.line([(xx, y + 45), (min(xx + 18, xb), y + 3)], fill=(20, 8, 8, int(al * .6)), width=5)
                if u > .95 and xb - xt > 200:
                    _texto(d, ((xt + xb) / 2, y + 24), "DESPERDICIO", fuente("Bold Condensed", 30), BLANCO, "mm",
                           255 * _eo((dt - t0 - 1.0) / .3), track=3)
            _texto(d, (M + x1r + 20, y + 24), f"{v:,.0f}".replace(",", "."), fuente("Bold Condensed", 44),
                   SANGRE if val > tope_ and u > .95 else ORO, "lm", al)
            if der and u > .95:
                _texto(d, (M + x1r + 130, y + 24), der.upper(), fuente("SemiBold Condensed", 32), HUESO, "lm",
                       255 * _eo((dt - t0 - 1.0) / .3), track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def conjunto(titulo, piezas, bonus=None, ancho=1500):
    """Conjunto pieza a pieza: silueta de guerrero en el centro y una casilla por pieza a los lados, unida con un hilo a su
    sitio del cuerpo. piezas = [(ranura, nombre, ruta_imagen|None)], ranuras: casco, coraza, guanteletes, botas, escudo, anillo,
    amuleto; una pieza se enciende por marca (icono real + nombre). bonus = (texto, i_marca) en oro bajo la silueta (bonus de
    conjunto) cuando llega su marca."""
    h = 900
    cx = ancho / 2
    PUNTO = {"casco": (0, -300), "amuleto": (0, -205), "coraza": (0, -110), "guanteletes": (-150, -30), "anillo": (150, -30),
             "botas": (-45, 270), "escudo": (165, 40)}
    izq = [p for p in piezas if p[0] in ("casco", "guanteletes", "botas")]
    der = [p for p in piezas if p not in izq]
    W, H = 300, 150

    def caja(lado, j, nlado):
        paso = (h - 260) / max(1, nlado)
        y = 170 + paso * j + (paso - H) / 2
        x = 70 if lado == 0 else ancho - 70 - W
        return x, y

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * (len(piezas) + 2)
        oy = M + 500
        a0 = int(150 * _eo(dt / .4))
        X = lambda dx: M + cx + dx
        d.ellipse([X(-48), oy - 360, X(48), oy - 255], outline=HUESO + (a0,), width=5)           # cabeza
        d.polygon([(X(-120), oy - 240), (X(120), oy - 240), (X(90), oy + 40), (X(-90), oy + 40)], outline=HUESO + (a0,), width=5)
        d.line([(X(-120), oy - 235), (X(-175), oy + 10)], fill=HUESO + (a0,), width=5)
        d.line([(X(120), oy - 235), (X(175), oy + 10)], fill=HUESO + (a0,), width=5)
        d.line([(X(-60), oy + 40), (X(-60), oy + 300)], fill=HUESO + (a0,), width=6)
        d.line([(X(60), oy + 40), (X(60), oy + 300)], fill=HUESO + (a0,), width=6)
        for i, (ran, nom, ruta) in enumerate(piezas):
            t0 = mk[i]
            lado, lista = (0, izq) if (ran, nom, ruta) in izq else (1, der)
            x, y = caja(lado, lista.index((ran, nom, ruta)), len(lista))
            x, y = M + x, M + y
            on = dt >= t0
            al = 255 * (_eo((dt - t0) / .35) if on else .35)
            d.rounded_rectangle([x, y, x + W, y + H], 14, outline=(ORO if on else HUESO) + (int(al),), width=3)
            px, py = PUNTO.get(ran, (0, 0))
            px, py = X(px), oy + py
            ex = x + W if lado == 0 else x
            if on:
                u = _eo((dt - t0) / .5)
                d.line([(ex, y + H / 2), (ex + (px - ex) * u, y + H / 2 + (py - y - H / 2) * u)], fill=ORO + (int(al),), width=3)
                if u > .98:
                    d.ellipse([px - 12, py - 12, px + 12, py + 12], fill=ORO + (255,))
                if ruta and os.path.exists(ruta):
                    ic = _icono(ruta, 120, 120)
                    _pega(im, ic, int(x + 14), int(y + 15), _eo((dt - t0) / .35))
                    _texto(d, (x + 150, y + H / 2), nom.upper(), fuente("SemiBold Condensed", 30), HUESO, "lm", al, track=1)
                else:
                    _texto(d, (x + W / 2, y + H / 2), nom.upper(), fuente("SemiBold Condensed", 32), HUESO, "mm", al, track=1)
            else:
                _texto(d, (x + W / 2, y + H / 2), ran.upper(), fuente("SemiBold Condensed", 30), GRIS, "mm", al, track=3)
        if bonus and dt >= mk[bonus[1]]:
            s = _pop(dt - mk[bonus[1]], .35)
            _texto(d, (M + cx, M + h - 46), bonus[0].upper(), fuente("Bold Condensed", max(8, int(46 * s))), ORO, "mm", track=3)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ tes_pierdes_siempre (26-nov-2026)
def _candado(d, cx, cy, s, u, color=SANGRE):
    """Candado que cae y se cierra (u 0..1): el arco baja en la segunda mitad."""
    if u <= 0:
        return
    k = 1 + 1.2 * (1 - _eo(u / .5))
    s = s * k
    a = int(255 * min(1.0, u / .2))
    bw, bh = 1.0 * s, .78 * s
    cierre = _eo((u - .5) / .3)
    ay = cy - bh * .5 - .42 * s * (1 - cierre) * .6
    d.arc([cx - .34 * s, ay - .46 * s, cx + .34 * s, ay + .30 * s], 180, 360, fill=color + (a,), width=max(3, int(.11 * s)))
    d.line([(cx - .34 * s, ay - .08 * s), (cx - .34 * s, cy - bh * .5)], fill=color + (a,), width=max(3, int(.11 * s)))
    d.line([(cx + .34 * s, ay - .08 * s), (cx + .34 * s, cy - bh * .5 + (1 - cierre) * -.25 * s)], fill=color + (a,),
           width=max(3, int(.11 * s)))
    d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], int(.12 * s), fill=color + (a,))
    d.ellipse([cx - .09 * s, cy - .14 * s, cx + .09 * s, cy + .04 * s], fill=(20, 8, 8, a))
    d.rectangle([cx - .035 * s, cy, cx + .035 * s, cy + .2 * s], fill=(20, 8, 8, a))


def perdido(titulo, ruta, nombre, causa, evitar=None, sello="PERDIDO PARA SIEMPRE", remate=None, ancho=1500):
    """LO QUE PIERDES PARA SIEMPRE: retrato real a la izquierda; a la derecha, en una marca cada una, «QUÉ PIERDES» (nombre),
    «CÓMO SE PIERDE» (causa) y, en la marca 2, el retrato se apaga a gris, cae un candado rojo y el sello `sello`.
    evitar = texto en oro «CÓMO EVITARLO» en la marca 3 (opcional). remate = (texto, i_marca)."""
    h = 640 + (70 if evitar else 0) + (80 if remate else 0)
    RW, RH = 420, 470
    fm, fb = fuente("SemiBold Condensed", 30), fuente("Bold Condensed", 50)
    fc = fuente("SemiBold Condensed", 40)
    tx0 = 70 + RW + 70
    tw = ancho - tx0 - 70

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * 6
        x, y = M + 70, M + 130
        g = _eo((dt - mk[2]) / .8) if dt >= mk[2] else 0.0
        if ruta and os.path.exists(ruta):
            _pega(im, _retrato(ruta, RW, RH, gris=g), x, y, _eo(dt / .4))
        _marco(d, x, y, RW, RH, SANGRE if g > .5 else HUESO, 255 * _eo(dt / .4))
        yy = y + 10
        for i, (eti, txt, f, col) in enumerate((("QUÉ PIERDES", nombre, fb, HUESO), ("CÓMO SE PIERDE", causa, fc, HUESO))):
            if dt < mk[i]:
                continue
            al = 255 * _eo((dt - mk[i]) / .35)
            _texto(d, (M + tx0, yy), eti, fm, ORO, "la", al, track=4)
            yy += 44
            for ln in _partir(d, txt, f, tw):
                _texto(d, (M + tx0, yy), ln, f, col, "la", al)
                yy += int(f.size * 1.18)
            yy += 30
        if dt >= mk[2]:
            u = (dt - mk[2]) / .9
            _candado(d, x + RW - 70, y + RH - 72, 104, min(1.0, u))      # en la esquina: la cara se sigue viendo (R44)
            _sello(im, M + tx0 + tw / 2, max(yy + 70, y + RH - 40), sello, min(1.0, (dt - mk[2] - .35) / .8), tam=56)
        if evitar and dt >= mk[3]:
            al = 255 * _eo((dt - mk[3]) / .35)
            _texto(d, (M + ancho / 2, M + 130 + RH + 60), "CÓMO EVITARLO · " + evitar.upper(), fuente("SemiBold Condensed", 36),
                   ORO, "mm", al, track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def bifurcacion(titulo, raiz, ramas, elige=0, sello="PERDIDO", remate=None, ancho=1700, tacha_foto=False):
    """Dos caminos que salen de una decisión: arriba `raiz` (texto); abajo dos ramas [(ruta|None, nombre, [lo que da, …])].
    Marca 0: crecen las dos ramas y sus casillas; marca 1: la rama `elige` se enciende en oro y la otra se apaga a gris, se
    tacha y recibe el sello `sello`; remate = (texto, i_marca)."""
    h = 780 + (80 if remate else 0)
    W, RH = 560, 280
    fr = fuente("Bold Condensed", 46)
    fn_, fi = fuente("Bold Condensed", 40), fuente("SemiBold Condensed", 32)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * 4
        cx = M + ancho / 2
        a0 = 255 * _eo(dt / .4)
        _texto(d, (cx, M + 150), raiz.upper(), fr, HUESO, "mm", a0, track=3)
        d.ellipse([cx - 9, M + 196, cx + 9, M + 214], fill=HUESO + (int(a0),))
        dec = dt >= mk[1]
        ud = _eo((dt - mk[1]) / .6) if dec else 0.0
        for j, (ruta, nom, cosas) in enumerate(ramas[:2]):
            u = _eo((dt - mk[0]) / .8)
            bx = M + (ancho / 4 if j == 0 else 3 * ancho / 4)
            by = M + 300
            elegida = j == elige
            col = ORO if (dec and elegida) else (GRIS if dec else HUESO)
            al = 255 * (1 - .45 * ud) if (dec and not elegida) else 255
            pts = _bez((cx, M + 214), (bx, M + 214), (bx, by), 40)
            n = max(2, int(len(pts) * u))
            d.line(pts[:n], fill=col + (int(al),), width=6 if (dec and elegida) else 4)
            if u < .98:
                continue
            x0 = bx - W / 2
            ir = 0
            if ruta and os.path.exists(ruta):
                r = _retrato(ruta, 190, 230, gris=ud if (dec and not elegida) else 0.0)
                _pega(im, r, x0, by + 10, _eo((dt - mk[0] - .8) / .3))
                _marco(d, x0, by + 10, 190, 230, col, al)
                ir = 220
            _texto(d, (x0 + ir, by + 30), nom.upper(), fn_, col, "la", al, track=2)
            yy = by + 90
            for c in cosas:
                for ln in _partir(d, "· " + c, fi, W - ir):
                    _texto(d, (x0 + ir, yy), ln, fi, HUESO if not (dec and not elegida) else GRIS, "la", al)
                    yy += 40
            if dec and not elegida:
                if tacha_foto and ir:                          # solo la foto: el letrero se sigue leyendo
                    _tacha(d, x0 - 6, by + 4, 202, 242, min(1.0, (dt - mk[1]) / .5))
                else:
                    _tacha(d, x0 - 10, by, W + 20, RH, min(1.0, (dt - mk[1]) / .5))
                _sello(im, bx, by + RH + 70, sello, min(1.0, (dt - mk[1] - .3) / .8), tam=50)
            if dec and elegida:
                _texto(d, (bx, by + RH + 70), "TU ELECCIÓN", fuente("Bold Condensed", 40), ORO, "mm", 255 * ud, track=4)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ tes_haces_mal (30-nov-2026)
def _palomita(d, x, y, s, u, color=ORO, ancho=12):
    """Palomita (check) que se dibuja en dos trazos (u 0..1)."""
    if u <= 0:
        return
    p0, p1, p2 = (x, y + .55 * s), (x + .35 * s, y + .9 * s), (x + s, y + .1 * s)
    u1 = min(1.0, u / .4)
    d.line([p0, (p0[0] + (p1[0] - p0[0]) * u1, p0[1] + (p1[1] - p0[1]) * u1)], fill=color + (255,), width=ancho)
    if u > .4:
        u2 = min(1.0, (u - .4) / .6)
        d.line([p1, (p1[0] + (p2[0] - p1[0]) * u2, p1[1] + (p2[1] - p1[1]) * u2)], fill=color + (255,), width=ancho)


def mal_bien(titulo, mal, bien, dato=None, remate=None, ancho=1700):
    """LO QUE HACES / HAZLO ASÍ: dos columnas. mal = (ruta|None, texto), bien = (ruta|None, texto).
    Marca 0: columna izquierda «LO QUE HACES» (retrato + texto) · marca 1: aspa roja encima y sello «MAL» ·
    marca 2: columna derecha «HAZLO ASÍ» en oro con palomita · marca 3: `dato` (la cifra del guion) abajo en oro.
    remate = (texto, i_marca)."""
    h = 660 + (70 if dato else 0) + (80 if remate else 0)
    W = (ancho - 3 * 70) / 2
    RW, RH = 260, 300
    fe, ft = fuente("SemiBold Condensed", 34), fuente("Bold Condensed", 54)

    def col(im, d, x0, y0, ruta, txt, eti, color, al, gris=0.0):
        _texto(d, (x0, y0), eti, fe, color, "la", al, track=4)
        yy = y0 + 54
        tx = x0
        if ruta and os.path.exists(ruta):
            _pega(im, _retrato(ruta, RW, RH, gris=gris), x0, yy, al / 255)
            _marco(d, x0, yy, RW, RH, color, al)
            tx = x0 + RW + 30
        ty = yy + 10
        for ln in _partir(d, txt, ft, W - (tx - x0)):
            _texto(d, (tx, ty), ln, ft, HUESO, "la", al)
            ty += 64
        return yy, max(ty, yy + RH)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * 6
        x0, y0 = M + 70, M + 130
        a0 = 255 * _eo(dt / .4)
        g = _eo((dt - mk[1]) / .6) if dt >= mk[1] else 0.0
        yy, yb = col(im, d, x0, y0, mal[0], mal[1], "LO QUE HACES", SANGRE if g > .5 else HUESO, a0, gris=g)
        if dt >= mk[1]:
            # 30-nov-2026: el aspa tacha el RETRATO; el texto queda delante y se lee (antes el aspa lo tapaba)
            if mal[0] and os.path.exists(mal[0]):
                _tacha(d, x0 - 10, yy - 10, RW + 20, RH + 20, min(1.0, (dt - mk[1]) / .5))
            else:
                _tacha(d, x0 - 10, yy - 10, W + 20, yb - yy + 20, min(1.0, (dt - mk[1]) / .5))
                ty = yy + 10
                for ln in _partir(d, mal[1], ft, W):
                    _texto(d, (x0, ty), ln, ft, HUESO, "la", a0)
                    ty += 64
            _sello(im, x0 + W / 2, yb + 50, "MAL", min(1.0, (dt - mk[1] - .3) / .8), tam=64)
        x1 = M + 70 + W + 70
        sep_a = 255 * _eo((dt - mk[2]) / .4) if dt >= mk[2] else 0
        if sep_a:
            d.line([(x1 - 35, y0), (x1 - 35, y0 + RH + 80)], fill=HUESO + (int(sep_a * .5),), width=2)
            yy2, yb2 = col(im, d, x1, y0, bien[0], bien[1], "HAZLO ASÍ", ORO, sep_a)
            _palomita(d, x1 + W - 110, yb2 + 10, 80, min(1.0, (dt - mk[2] - .3) / .6))
        if dato and dt >= mk[3]:
            al = 255 * _eo((dt - mk[3]) / .35)
            _texto(d, (M + ancho / 2, M + h - (130 if remate else 52)), dato.upper(), fuente("Bold Condensed", 46), ORO, "mm", al,
                   track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def multiplicador(titulo, base, filas, unidad="DE DAÑO", remate=None, ancho=1500):
    """El número que se dispara: `base` (p. ej. el daño de tu daga) grande a la derecha; filas = [(etiqueta, mult, i_marca)]:
    en cada marca entra la fila «etiqueta ×mult» a la izquierda, el número cuenta hasta base×mult y tiembla al llegar.
    El multiplicador más alto que ya entró manda (en oro). remate = (texto, i_marca)."""
    h = max(560, 200 + 92 * len(filas) + (90 if remate else 0))
    fe, fx = fuente("SemiBold Condensed", 38), fuente("Bold Condensed", 46)
    fg = fuente("Bold Condensed", 170)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * (len(filas) + 4)
        a0 = 255 * _eo(dt / .4)
        x0, y = M + 70, M + 140
        actual, desde, t_ult = 1, 1, None
        dentro = [m for e, m, j in filas if dt >= mk[j]]
        top = max(dentro) if dentro else None
        for k, (eti, mult, i) in enumerate(filas):
            if dt < mk[i]:
                continue
            al = 255 * _eo((dt - mk[i]) / .3)
            col = ORO if mult == top else HUESO
            _texto(d, (x0, y + 92 * k), eti.upper(), fe, col, "la", al, track=2)
            _texto(d, (x0 + ancho * .52 - 70, y + 92 * k - 4), "×" + _num(mult), fx, col, "ra", al)
            if mult >= actual:
                desde, actual, t_ult = actual, mult, mk[i]
        u = _eo((dt - t_ult) / .9) if t_ult is not None else 1.0
        v = base * (desde + (actual - desde) * u)
        if float(base).is_integer() and all(float(f[1]).is_integer() for f in filas):
            v = int(round(v))                  # contador entero mientras sube: «23,899» se leía como miles (16-dic-2026)
        sh = 0
        if t_ult is not None and 0.9 < dt - t_ult < 1.25:
            sh = int(10 * math.sin((dt - t_ult) * 80) * (1.25 - (dt - t_ult)) / .35)
        cx, cy = M + ancho * .78 + sh, M + h / 2 - 10
        _texto(d, (cx, cy), _num(v), fg, SANGRE if actual >= 3 else HUESO, "mm", a0)
        _texto(d, (cx - sh, cy + 110), unidad.upper(), fe, GRIS, "mm", a0, track=4)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def carrera(titulo, filas, meta="SUBES DE NIVEL", remate=None, ancho=1660):
    """Carrera de barras de experiencia: filas = [(etiqueta, bonus_pct, color|None)]. Entre las marcas 0 y 1 todas se llenan a
    la vez, cada una a velocidad 1 + bonus/100; la más rápida llega a la meta justo en la marca 1 y se lleva «PRIMERO»; las
    demás se quedan donde van, con su «+bonus %». remate = (texto, i_marca)."""
    h = 200 + 120 * len(filas) + (90 if remate else 0)
    fe, fb = fuente("SemiBold Condensed", 36), fuente("Bold Condensed", 40)
    top = max(1 + b / 100 for e, b, c in filas)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * 4
        a0 = 255 * _eo(dt / .4)
        L = 470
        x0, x1 = M + 70 + L, M + ancho - 230
        y = M + 150
        T = max(.5, mk[1] - mk[0])
        u = max(0.0, min(1.0, (dt - mk[0]) / T)) if dt >= mk[0] else 0.0
        _texto(d, (x1, y - 40), meta, fuente("SemiBold Condensed", 28), ORO, "mm", a0, track=3)
        d.line([(x1, y - 20), (x1, y + 120 * len(filas) - 40)], fill=ORO + (int(a0 * .7),), width=3)
        for k, (eti, b, c) in enumerate(filas):
            yy = y + 120 * k
            vel = (1 + b / 100) / top
            p = min(1.0, u * vel)
            col = c or HUESO
            gan = abs(vel - 1) < 1e-6
            _texto(d, (M + 70, yy + 24), eti.upper(), fe, ORO if (gan and u >= 1) else HUESO, "lm", a0, track=1)
            d.rounded_rectangle([x0, yy, x1, yy + 48], 10, outline=HUESO + (int(a0 * .45),), width=2)
            if p > 0:
                d.rounded_rectangle([x0 + 4, yy + 4, x0 + 4 + (x1 - x0 - 8) * p, yy + 44], 8, fill=col + (int(a0),))
            if dt >= mk[0]:
                _texto(d, (x1 + 30, yy + 24), ("+" + _num(b) + " %") if b else "BASE", fb, ORO if gan else GRIS, "lm", a0)
            if gan and u >= 1:
                s = _pop(dt - mk[1], .35)
                _texto(d, (x1 + 150, yy - 18), "PRIMERO", fuente("Bold Condensed", max(8, int(30 * s))), ORO, "mm", track=3)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def carga(titulo, maximo, objetos, sin_peso=(), remate=None, ancho=1500):
    """Tu mochila: objetos = [(nombre, peso, i_marca)] entran a la lista y suben el contador «x / maximo» con su barra; al
    pasar del máximo la barra se pone roja y cae el sello «SOBRECARGADO». sin_peso = [(nombre, i_marca)]: entran en oro con
    «0 · NO PESA» y la barra NO se mueve. remate = (texto, i_marca)."""
    n = len(objetos) + len(sin_peso)
    h = max(560, 230 + 64 * n + (90 if remate else 0))
    fe, fp = fuente("SemiBold Condensed", 36), fuente("Bold Condensed", 38)
    fg = fuente("Bold Condensed", 96)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = [m for m in marcas if m is not None] or [0.0]
        mk = ms + [ms[-1]] * (n + 4)
        a0 = 255 * _eo(dt / .4)
        x0, y = M + 70, M + 140
        filas_ = [(o, p, i, False) for o, p, i in objetos] + [(o, 0, i, True) for o, i in sin_peso]
        filas_.sort(key=lambda r: r[2])
        total, k, t_sobre = 0.0, 0, None
        for nom, p, i, libre in filas_:
            if dt < mk[i]:
                continue
            al = 255 * _eo((dt - mk[i]) / .3)
            u = _eo((dt - mk[i]) / .6)
            prev = total
            total += p * u
            if p and prev + p > maximo >= prev and t_sobre is None:
                t_sobre = mk[i] + .4
            col = ORO if libre else HUESO
            _texto(d, (x0, y + 64 * k), nom.upper(), fe, col, "la", al, track=1)
            _texto(d, (x0 + ancho * .5 - 70, y + 64 * k), _num(p) if not libre else "0 · NO PESA", fp, col, "ra", al)
            k += 1
        sobre = total > maximo
        cx = M + ancho * .76
        col = SANGRE if sobre else HUESO
        _texto(d, (cx, M + 190), "CARGA", fe, GRIS, "mm", a0, track=4)
        _texto(d, (cx, M + 280), f"{_num(total)} / {_num(maximo)}", fg, col, "mm", a0)
        bw = ancho * .36
        bx = cx - bw / 2
        d.rounded_rectangle([bx, M + 350, bx + bw, M + 386], 8, outline=HUESO + (int(a0 * .5),), width=2)
        p = min(1.0, total / maximo) if maximo else 0
        if p > 0:
            d.rounded_rectangle([bx + 3, M + 353, bx + 3 + (bw - 6) * p, M + 383], 6, fill=col + (int(a0),))
        if sobre and t_sobre is not None:
            _sello(im, cx, M + 470, "SOBRECARGADO", min(1.0, (dt - t_sobre) / .8), tam=50)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ================================================================== tes_ia_tiempo_real (1-dic-2026): IA conversacional en Skyrim
def _mk(marcas, i, defecto):
    return marcas[i] if i < len(marcas) else defecto


def relevos(titulo, pasos, directo=None, remate=None, ancho=1700):
    """CARRERA DE RELEVOS contra LLAMADA. pasos = [(etiqueta, sub)]: en la marca k se enciende la estación k y el testigo viaja
    desde la anterior (cada corredor espera al de antes). directo = (etiqueta, sub): en la marca len(pasos) aparece debajo una sola
    línea con una onda que fluye sin parar de punta a punta (escucha, piensa y habla en un solo lugar). remate = (texto, i)."""
    n = len(pasos)
    h = 520 + (40 if remate else 0)
    fe, fs, fg = fuente("SemiBold Condensed", 38), fuente("Condensed", 28), fuente("Bold Condensed", 44)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 170, M + ancho - 170
        xs = [x0 + (x1 - x0) * k / max(1, n - 1) for k in range(n)]
        y = M + 190
        R = 46
        for k in range(n - 1):                                   # pista entre estaciones
            d.line([(xs[k] + R + 8, y), (xs[k + 1] - R - 8, y)], fill=GRIS + (110,), width=3)
        for k, (et, sub) in enumerate(pasos):
            t = _mk(marcas, k, 9e9)
            on = dt >= t
            a = 255 if on else 90
            col = ORO if on else GRIS
            if on and k > 0:                                     # el testigo llega desde la estación anterior
                u = _eo((dt - t) / .7)
                if u < 1:
                    bx = xs[k - 1] + (xs[k] - xs[k - 1]) * u
                    d.ellipse((bx - 11, y - 11, bx + 11, y + 11), fill=ORO + (255,))
            s = 1 + .12 * max(0.0, 1 - (dt - t) / .4) if on else 1
            r = R * s
            d.ellipse((xs[k] - r, y - r, xs[k] + r, y + r), outline=col + (a,), width=4, fill=(10, 10, 12, 230))
            _texto(d, (xs[k], y), str(k + 1), fg, col, "mm", a)
            _texto(d, (xs[k], y + R + 34), et.upper(), fe, HUESO if on else GRIS, "mm", a, track=2)
            _texto(d, (xs[k], y + R + 70), sub, fs, GRIS, "mm", a * .9)
        if directo:
            t = _mk(marcas, n, 9e9)
            if dt >= t:
                a = 255 * _eo((dt - t) / .5)
                yy = M + 440
                u = _eo((dt - t) / .9)
                xa, xb = x0 - 40, x0 - 40 + (x1 - x0 + 80) * u
                pts = [(x, yy + 14 * math.sin((x - xa) / 38 - (dt - t) * 9)) for x in np.arange(xa, xb, 6)]
                if len(pts) > 1:
                    d.line(pts, fill=ORO + (int(a),), width=5)
                _texto(d, (M + ancho / 2, yy - 52), directo[0].upper(), fe, ORO, "mm", a, track=3)
                _texto(d, (M + ancho / 2, yy + 50), directo[1], fs, HUESO, "mm", a)
        _remate(d, M, ancho, h, remate, dt, marcas + [9e9] * 8)
        return _salida(im, dt)
    return fn


def cronometro(titulo, t_ini, t_fin, sello="RESPONDE", sub=None, ancho=820):
    """Cronómetro sobre una grabación: en 0,00 hasta t_ini (s desde que entra el MG; el jugador termina de hablar), corre hasta
    t_fin (el NPC empieza a hablar) y se congela en oro con el sello. La cifra es t_fin - t_ini exacta (medida en la onda)."""
    h = 300 + (40 if sub else 0)
    fg, fu, fs = fuente("Bold Condensed", 150), fuente("SemiBold Condensed", 56), fuente("Condensed", 30)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        v = min(max(0.0, dt - t_ini), t_fin - t_ini)
        corre = t_ini <= dt < t_fin
        hecho = dt >= t_fin
        cx, cy = M + ancho / 2 - 40, M + 190
        col = ORO if hecho else (BLANCO if corre else GRIS)
        _texto(d, (cx, cy), f"{v:.2f}".replace(".", ","), fg, col, "mm")
        _texto(d, (cx + d.textlength(f"{v:.2f}", font=fg) / 2 + 18, cy + 30), "s", fu, col, "lm")
        if corre and int(dt * 4) % 2 == 0:                       # punto rojo de «grabando»
            d.ellipse((M + 70, cy - 14, M + 98, cy + 14), fill=SANGRE + (255,))
        if not hecho and dt < t_ini:
            _texto(d, (M + ancho / 2, M + h - 46), "ESPERANDO A QUE TERMINES DE HABLAR", fs, GRIS, "mm", track=2)
        if hecho:
            _sello(im, M + ancho - 135, cy + 62, sello, min(1.0, (dt - t_fin) / .6), tam=34)
            if sub:
                _texto(d, (M + ancho / 2, M + h - 46), sub.upper(), fs, HUESO, "mm", 255 * _eo((dt - t_fin) / .4), track=2)
        return _salida(im, dt)
    return fn


def latencias(titulo, filas, mediana, remate=None, unidad=" s", ancho=1500):
    """BITÁCORA DE TIEMPOS: filas = [(etiqueta, segundos)] (se ordenan de menor a mayor); desde la marca 0 cada barra crece una
    tras otra; la más rápida en oro y la más lenta en rojo; en la marca 1 cae la línea punteada de la MEDIANA; remate = (texto, i)."""
    fil = sorted(filas, key=lambda f: f[1])
    n = len(fil)
    AF = 56
    h = 140 + n * AF + 70 + (60 if remate else 0)
    mx = max(v for _, v in fil) * 1.08
    fe, fv, fm = fuente("Condensed", 32), fuente("Bold Condensed", 38), fuente("SemiBold Condensed", 32)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        xl, xr = M + 420, M + ancho - 150
        t0 = _mk(marcas, 0, .4)
        for k, (et, v) in enumerate(fil):
            tk = t0 + k * .16
            if dt < tk:
                continue
            y = M + 130 + k * AF
            a = 255 * _eo((dt - tk) / .3)
            u = _eo((dt - tk) / .6)
            col = ORO if k == 0 else (SANGRE if k == n - 1 else HUESO)
            _texto(d, (xl - 24, y + AF / 2 - 4), et.upper(), fe, HUESO if col == HUESO else col, "rm", a, track=1)
            w = (xr - xl) * v / mx * u
            d.rounded_rectangle([xl, y + 10, xl + max(4, w), y + AF - 16], 6, fill=col + (int(a * .85),))
            _texto(d, (xl + w + 14, y + AF / 2 - 4), f"{v * u:.2f}".replace(".", ",") + unidad, fv, col, "lm", a)
        tm = _mk(marcas, 1, 9e9)
        if dt >= tm:
            a = 255 * _eo((dt - tm) / .4)
            xm = xl + (xr - xl) * mediana / mx
            y0, y1 = M + 116, M + 130 + n * AF + 4
            yy = y0
            while yy < y1:
                d.line([(xm, yy), (xm, min(y1, yy + 12))], fill=BLANCO + (int(a),), width=3)
                yy += 22
            _texto(d, (xm, y1 + 30), "MEDIANA " + f"{mediana:.1f}".replace(".", ",") + unidad, fm, BLANCO, "mm", a, track=2)
        _remate(d, M, ancho, h, remate, dt, marcas + [9e9] * 8)
        return _salida(im, dt)
    return fn


def tira_tiempos(titulo, grupos, tope=6.0, remate=None, unidad=" s", ancho=1600):
    """TIRA DE TIEMPOS POR MODO (tes_ia_tiempo_real, 1-dic-2026): una regla de 0 a `tope` segundos y, desde la marca k, la fila del
    grupo k: grupos = [(etiqueta, sub, [segundos…], color)]; cada respuesta cae como una gota en su segundo (las repetidas se apilan),
    y al final de la fila se clava un rombo en la MEDIANA con su cifra. Sirve para comparar modos/modelos sin una barra por turno."""
    import statistics
    n = len(grupos)
    AF = 150
    h = 150 + n * AF + 80 + (60 if remate else 0)
    fe, fs, fv, fr = fuente("Bold Condensed", 40), fuente("Condensed", 28), fuente("Bold Condensed", 44), fuente("Condensed", 26)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        xl, xr = M + 330, M + ancho - 90
        X = lambda s: xl + (xr - xl) * min(s, tope) / tope  # noqa: E731
        yr = M + 120 + n * AF + 10
        d.line([(xl, yr), (xr, yr)], fill=HUESO + (150,), width=2)
        for s in range(int(tope) + 1):
            d.line([(X(s), yr), (X(s), yr + 12)], fill=HUESO + (150,), width=2)
            _texto(d, (X(s), yr + 34), f"{s}{unidad}", fr, HUESO, "mm", 170)
        for k, (et, sub, vals, col) in enumerate(grupos):
            tk = _mk(marcas, k, .4 + 2.2 * k)
            if dt < tk:
                continue
            y = M + 120 + k * AF + AF / 2
            a = 255 * _eo((dt - tk) / .35)
            _texto(d, (xl - 30, y - 18), et.upper(), fe, col, "rm", a, track=2)
            if sub:
                _texto(d, (xl - 30, y + 22), sub, fs, HUESO, "rm", a * .8)
            d.line([(xl, y + 30), (xr, y + 30)], fill=col + (int(a * .35),), width=2)
            pila = {}
            orden = sorted(vals)
            for j, v in enumerate(orden):
                tj = tk + .25 + j * min(.09, 1.4 / max(1, len(orden)))
                if dt < tj:
                    continue
                cx = round(X(v) / 14) * 14
                lvl = pila.get(cx, 0)
                pila[cx] = lvl + 1
                cae = _eo((dt - tj) / .25)
                cy = (y + 18 - lvl * 22) - (1 - cae) * 60
                d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=col + (int(220 * cae),), outline=(10, 10, 10, int(160 * cae)), width=2)
            tm = tk + .25 + len(orden) * min(.09, 1.4 / max(1, len(orden))) + .2
            if dt >= tm:
                med = statistics.median(vals)
                am = 255 * _eo((dt - tm) / .35)
                xm = X(med)
                yd = y - 22 - max(pila.values() or [1]) * 22          # el rombo, por encima de la pila más alta
                d.polygon([(xm, yd - 28), (xm + 14, yd - 14), (xm, yd), (xm - 14, yd - 14)], fill=BLANCO + (int(am),))
                _texto(d, (xm + 26, yd - 16), f"{med:.2f}".rstrip("0").rstrip(",.").replace(".", ",") + unidad, fv, BLANCO, "lm", am)
        _remate(d, M, ancho, h, remate, dt, marcas + [9e9] * 8)
        return _salida(im, dt)
    return fn


def creditos(titulo, total, por_min, sello="SALDO AGOTADO", remate=None, ancho=1400):
    """SALDO que se vacía: barra llena con `total` créditos en la marca 0; entre las marcas 0 y 1 baja a 0 mientras el reloj de
    plática sube (total / por_min minutos, en h y min); en la marca 2 el sello rojo. Cifras = las del guion."""
    h = 440 + (50 if remate else 0)
    fg, fe, fs = fuente("Bold Condensed", 96), fuente("SemiBold Condensed", 36), fuente("Condensed", 30)
    minutos = total / por_min

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t0, t1 = _mk(marcas, 0, .4), _mk(marcas, 1, 4.0)
        u = 0.0 if dt < t0 else min(1.0, (dt - t0) / max(.3, t1 - t0))
        resto = total * (1 - u)
        mins = minutos * u
        bx, bw, by = M + 90, ancho - 180, M + 290
        d.rounded_rectangle([bx, by, bx + bw, by + 50], 10, outline=HUESO + (140,), width=2)
        if resto > 0:
            col = SANGRE if u > .85 else ORO
            d.rounded_rectangle([bx + 4, by + 4, bx + 4 + (bw - 8) * (1 - u), by + 46], 8, fill=col + (235,))
        _texto(d, (bx, by - 110), _num(resto), fg, ORO if u < .85 else SANGRE, "lm")
        _texto(d, (bx, by - 30), "CRÉDITOS DE VOZ", fe, GRIS, "lm", track=3)
        hh, mm = int(mins // 60), int(round(mins % 60))
        if mm == 60:
            hh, mm = hh + 1, 0
        _texto(d, (bx + bw, by - 110), f"{hh} h {mm:02d} min", fg, BLANCO, "rm")
        _texto(d, (bx + bw, by - 30), f"DE PLÁTICA · {_num(por_min)} POR MINUTO", fe, GRIS, "rm", track=3)
        t2 = _mk(marcas, 2, 9e9)
        if dt >= t2:
            _sello(im, M + ancho / 2, by + 110, sello, min(1.0, (dt - t2) / .7), tam=54)
        _remate(d, M, ancho, h, remate, dt, marcas + [9e9] * 8)
        return _salida(im, dt)
    return fn


def nota(titulo, lineas, pie=None, ancho=1500):
    """LA NOTA QUE EL JUEGO LE MANDA A LA IA: lineas = [(campo, valor)] reales; desde la marca k se escribe la línea k a máquina
    (cursor parpadeante), el campo en gris y el valor en hueso. pie = texto chico abajo (de dónde sale la nota)."""
    AF = 62
    h = 130 + len(lineas) * AF + (70 if pie else 30)
    fc, fv, fp = fuente("SemiBold Condensed", 34), fuente("Condensed", 36), fuente("Condensed", 26)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x = M + 80
        for k, (campo, valor) in enumerate(lineas):
            t = _mk(marcas, k, .4 + k * 1.0)
            if dt < t:
                break
            y = M + 140 + k * AF
            _texto(d, (x, y), campo.upper() + ":", fc, GRIS, "lm", track=2)
            cw = _ancho_track(d, campo.upper() + ":", fc, 2) + 22
            nch = int((dt - t) * 34)
            s = valor[:nch]
            _texto(d, (x + cw, y), s, fv, HUESO, "lm")
            if nch < len(valor) or (k == len(lineas) - 1 and int(dt * 2.5) % 2 == 0):
                cx = x + cw + d.textlength(s, font=fv) + 6
                d.rectangle([cx, y - 18, cx + 14, y + 18], fill=ORO + (220,))
        if pie:
            _texto(d, (M + ancho / 2, M + h - 40), pie, fp, GRIS, "mm", track=1)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ tes_tesoros_escondidos (9-dic-2026, R48: 5 nuevas)
_FMANO = "C:/Windows/Fonts/segoepr.ttf"


def _mano(tam):
    k = ("mano", tam)
    if k not in _fc:
        try:
            _fc[k] = ImageFont.truetype(_FMANO, tam)
        except OSError:
            _fc[k] = fuente("Light Condensed", tam)
    return _fc[k]


def ficha_oculta(nombre, visibles, oculta, origen=None, sello="NO LO DICE", ancho=860):
    """LA FICHA QUE MIENTE: ficha del inventario con sus líneas `visibles`; en la marca 0 un barrido rojo de arriba abajo
    destapa la línea `oculta` (que el juego no enseña) en rojo sangre con un temblor; sello en la marca 1.
    Primer uso: Espina sangrienta (atrapa almas y además drena salud)."""
    fe, fo, fn_ = fuente("Condensed", 38), fuente("Bold Condensed", 42), fuente("SemiBold Condensed", 56)
    h = (60 if origen else 20) + 96 + 40 + len(visibles) * 52 + 70 + 120

    def fn(dt, dur, marcas):
        m0, m1 = _mk(marcas, 0, .8), _mk(marcas, 1, 2.2)
        im, M = _humo(ancho, h)
        d = ImageDraw.Draw(im)
        cx, y = M + ancho / 2, M + 30
        if origen:
            _texto(d, (cx, y + 16), origen.upper(), fuente("Condensed", 30), GRIS, "mm", track=4)
            y += 48
        _texto(d, (cx, y + 40), nombre.upper(), fn_, HUESO, "mm", track=3)
        y += 92
        separador(d, cx, y, ancho * .40)
        y += 40
        for ln in visibles:
            _texto(d, (cx, y + 20), ln, fe, (205, 200, 190), "mm")
            y += 52
        yo = y + 34
        u = _eo((dt - m0) / .9)                               # el barrido baja desde arriba
        if dt < m0:                                           # antes: solo un hueco que parpadea, como si no hubiera nada
            for k in range(3):
                d.ellipse((cx - 30 + k * 30 - 4, yo - 4, cx - 30 + k * 30 + 4, yo + 4), fill=GRIS + (int(70 + 50 * math.sin(dt * 5 + k)),))
        else:
            ybar = M + 20 + u * (h - 40)
            if u < 1:
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(capa)
                for j in range(26):
                    dc.line((M + 30, ybar - j * 2, M + ancho - 30, ybar - j * 2), fill=SANGRE + (int(150 * (1 - j / 26)),), width=2)
                im.alpha_composite(capa)
            if ybar >= yo - 10:
                v = _eo((dt - m0 - .9 * (yo - M - 20) / (h - 40)) / .35)
                tx = cx + (6 * math.sin(dt * 60) * (1 - v) if v < 1 else 0)
                _texto(d, (tx, yo), oculta.upper(), fo, SANGRE, "mm", 255 * max(.25, v), track=3)
                ww = _ancho_track(d, oculta.upper(), fo, 3) / 2 + 30
                d.line((cx - ww, yo + 30, cx + ww, yo + 30), fill=SANGRE + (int(200 * v),), width=3)
        _sello(im, M + ancho - 170, M + h - 90, sello, _eo((dt - m1) / .3), tam=46)
        return _salida(im, dt)
    return fn


def diario(titulo, lineas, final=None, ancho=1600):
    """EL DIARIO QUE SE RESALTA: página de pergamino con `lineas` escritas a mano; la marca k pasa el resaltador por la
    línea k. `final` = (texto, i_marca): la página se corre a la izquierda y aparece el corte de la mina: la cascada, una
    flecha que la atraviesa y el nicho con el oro y el esqueleto. Primer uso: el Diario del minero (Hadrir y Bern)."""
    n = len(lineas)
    fm = _mano(46)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    PW = int(ancho * .56)
    filas = [_partir(tmp, s, fm, PW - 120) for s in lineas]
    AF = 66
    h = max(600, 130 + sum(len(f) for f in filas) * AF + 40 * n + 60)

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        mf = marcas[final[1]] if final and final[1] < len(marcas) else 9e9
        corre = _eo((dt - mf) / .8)
        x0 = M + (ancho - PW) / 2 - (ancho - PW) / 2 * .92 * corre
        y0 = M + 110
        d.rounded_rectangle((x0, y0, x0 + PW, M + h - 30), 14, fill=(214, 196, 152, 255), outline=(150, 120, 80, 255), width=3)
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))         # lo translúcido va en capa aparte (sin agujeros en el papel)
        do = ImageDraw.Draw(ov)
        for k in range(6):                                     # manchas del papel viejo
            rx, ry = x0 + 40 + (k * 137) % (PW - 80), y0 + 30 + (k * 89) % (h - 200)
            do.ellipse((rx, ry, rx + 46 + k * 9, ry + 22 + k * 5), fill=(170, 140, 90, 60))
        y, txt = y0 + 40, []
        for k, fl in enumerate(filas):
            t = _mk(marcas, k, .5 + 1.2 * k)
            u = _eo((dt - t) / .7)
            for ln in fl:
                w = d.textlength(ln, font=fm)
                if u > 0:                                       # el resaltador pasa de izquierda a derecha
                    do.rounded_rectangle((x0 + 56, y + 8, x0 + 60 + w * u, y + AF - 6), 8, fill=(250, 205, 60, 120))
                txt.append((ln, y))
                y += AF
            y += 40
        im.alpha_composite(ov)
        d = ImageDraw.Draw(im)
        for ln, yy in txt:
            d.text((x0 + 60, yy), ln, font=fm, fill=(58, 40, 26, 255))
        if corre > 0:                                          # el corte de la mina: cascada, flecha y nicho
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            d2 = ImageDraw.Draw(capa)
            bx, by = M + ancho * .64, y0 + 10
            bw, bh = ancho * .32, h - 160
            d2.rounded_rectangle((bx, by, bx + bw, by + bh), 12, fill=(28, 26, 30, 255), outline=(150, 140, 120, 255), width=2)
            cxw = bx + bw * .42
            for j in range(9):                                 # agua que cae
                xx = cxw - 40 + j * 10
                pts = [(xx + 4 * math.sin((yy + dt * 260) / 18 + j), yy) for yy in range(int(by + 20), int(by + bh - 30), 8)]
                d2.line(pts, fill=(118, 160, 205, 255), width=3)
            nx, ny = bx + bw * .78, by + bh * .55               # el nicho
            d2.rounded_rectangle((nx - 70, ny - 60, nx + 70, ny + 60), 20, fill=(10, 9, 10, 255))
            for j, (gx, gy) in enumerate(((-34, 20), (0, 34), (34, 18))):
                s = _pop(dt - mf - 1.1 - .15 * j, .3)
                if s > 0:
                    r = 14 * s
                    d2.polygon([(nx + gx, ny + gy - r), (nx + gx + r, ny + gy), (nx + gx, ny + gy + r), (nx + gx - r, ny + gy)],
                               fill=ORO + (255,))
            s = _eo((dt - mf - 1.5) / .3)
            if s > 0:                                          # el cráneo de Bern
                d2.ellipse((nx - 22, ny - 46, nx + 22, ny - 6), fill=HUESO + (int(255 * s),))
                d2.ellipse((nx - 12, ny - 32, nx - 4, ny - 24), fill=(10, 9, 10, 255))
                d2.ellipse((nx + 4, ny - 32, nx + 12, ny - 24), fill=(10, 9, 10, 255))
            v = _eo((dt - mf - .5) / .7)                       # la flecha atraviesa la cascada
            if v > 0:
                ax0, ay0 = bx + 30, ny
                ax1 = ax0 + (nx - 80 - ax0) * v
                d2.line((ax0, ay0, ax1, ay0), fill=ORO + (255,), width=6)
                d2.polygon([(ax1 + 20, ay0), (ax1 - 6, ay0 - 16), (ax1 - 6, ay0 + 16)], fill=ORO + (255,))
            if corre < 1:
                capa.putalpha(capa.getchannel("A").point(lambda q: int(q * corre)))
            im.alpha_composite(capa)
            d = ImageDraw.Draw(im)
            if dt >= mf + 1.8:
                _texto(d, (bx + bw / 2, by + bh - 22), final[0].upper(), fuente("Bold Condensed", 40), ORO, "mm",
                       255 * _eo((dt - mf - 1.8) / .3), track=3)
        return _salida(im, dt)
    return fn


def bendicion(titulo, retrato, por=20, paso=5, ini=5, tope=25, etiqueta="Salud y aguante", contador="Animales cazados",
              ancho=1500):
    """EL ARCO QUE CRECE: el objeto al centro de un anillo de (tope-ini)/paso+1 tramos. Entre las marcas 0 y 1 el contador
    sube de 0 a por·(tramos-1) con una muesca por presa; cada `por` presas se enciende un tramo y el bono sube de `paso` en
    `paso` (+ini → +tope). Primer uso: el Arco de cristal del príncipe ciervo (Hircine)."""
    nt = (tope - ini) // paso + 1
    total = por * (nt - 1)
    h = 760

    def fn(dt, dur, marcas):
        m0, m1 = _mk(marcas, 0, .6), _mk(marcas, 1, 4.0)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cx, cy, R = M + ancho * .30, M + 120 + 290, 230
        u = max(0.0, min(1.0, (dt - m0) / max(.5, m1 - m0)))
        presas = int(round(total * u ** 1.15))
        tramos = 1 + presas // por
        for k in range(nt):                                   # el anillo por tramos
            a0 = -90 + k * 360 / nt + 3
            a1 = a0 + 360 / nt - 6
            on = k < tramos
            col = ORO if on else (70, 66, 60)
            d.arc((cx - R, cy - R, cx + R, cy + R), a0, a1, fill=col + (255,), width=26 if on else 16)
        ob = _libre(retrato, 300, 300)
        im.alpha_composite(ob, (int(cx - ob.width / 2), int(cy - ob.height / 2)))
        d = ImageDraw.Draw(im)
        bono = ini + paso * (tramos - 1)
        s = _pop(dt - m0 - (tramos - 1) * (m1 - m0) / max(1, nt - 1) * .9, .35) if tramos > 1 else 1
        _texto(d, (M + ancho * .72, M + 230), f"+{bono}", fuente("Bold Condensed", int(150 * max(.6, min(1.15, s)))), ORO, "mm")
        _texto(d, (M + ancho * .72, M + 330), etiqueta.upper(), fuente("SemiBold Condensed", 40), HUESO, "mm", track=4)
        separador(d, M + ancho * .72, M + 380, 220)
        _texto(d, (M + ancho * .72, M + 430), contador.upper(), fuente("Condensed", 32), GRIS, "mm", track=4)
        _texto(d, (M + ancho * .72, M + 500), f"{presas} / {total}", fuente("Bold Condensed", 70), BLANCO, "mm")
        x0, y0 = M + ancho * .46, M + 570                    # palotes de cazador: grupos de 5, ocho grupos por fila
        for g in range((total + 4) // 5):
            gx, gy = x0 + (g % 8) * 86, y0 + (g // 8) * 62
            for q in range(5):
                p = g * 5 + q
                if p >= total:
                    break
                col = ORO if p < presas else (60, 56, 52)
                if q < 4:
                    d.line((gx + q * 14, gy, gx + q * 14, gy + 42), fill=col + (255,), width=4)
                else:                                          # el quinto cruza los cuatro
                    d.line((gx - 6, gy + 34, gx + 48, gy + 8), fill=col + (255,), width=4)
        return _salida(im, dt)
    return fn


def cerradura(titulo, gema, n=5, necesarias=4, pasos=(), arenas=3, remate=None, ancho=1600):
    """CERRADURA DE 4 DE 5: pedestal con `n` huecos. pasos = [(cuántas, rótulo, i_marca)]: en cada marca entran esas gemas
    (rebotan y se encienden) con su rótulo debajo; el hueco que sobra queda con «?». Marca len(pasos): `arenas` sellos que se
    encienden uno a uno («ARENA 1…»); la marca siguiente abre la reja del fondo. Primer uso: las gemas de resonancia de Kagrumez."""
    h = 720
    np_ = len(pasos)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [9e9] * (np_ + 4)
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cx, cy = M + ancho * .34, M + 420
        d.polygon([(cx - 300, cy + 150), (cx + 300, cy + 150), (cx + 250, cy + 60), (cx - 250, cy + 60)], fill=(92, 80, 64, 255))
        d.rectangle((cx - 250, cy - 10, cx + 250, cy + 60), fill=(122, 104, 80, 255))
        huecos = [(cx - 200 + k * 100, cy + 25) for k in range(n)]
        puestas, j = [], 0
        for c, rot, i in pasos:
            puestas += [(mk[i] + .18 * q, rot) for q in range(c)]
        for k, (hx, hy) in enumerate(huecos):
            d.ellipse((hx - 34, hy - 34, hx + 34, hy + 34), fill=(30, 26, 22, 255), outline=(170, 150, 110, 255), width=3)
            if k < len(puestas) and dt >= puestas[k][0]:
                s = _pop(dt - puestas[k][0], .3)
                g = _libre(gema, int(52 * max(.3, s)), int(80 * max(.3, s)))
                gl = int(90 + 60 * math.sin(dt * 3 + k))
                d.ellipse((hx - 46, hy - 46, hx + 46, hy + 46), outline=(120, 220, 210, gl), width=6)
                im.alpha_composite(g, (int(hx - g.width / 2), int(hy - g.height / 2 - 10 * (1 - min(1, s)))))
                d = ImageDraw.Draw(im)
            elif k >= necesarias:
                _texto(d, (hx, hy), "?", fuente("Bold Condensed", 46), GRIS, "mm", 200)
        for q, (c, rot, i) in enumerate(pasos):              # rótulos de dónde salen
            if dt >= mk[i]:
                _texto(d, (cx, M + 140 + q * 52), rot.upper(), fuente("SemiBold Condensed", 38), HUESO, "mm",
                       255 * _eo((dt - mk[i]) / .4), track=3)
        _texto(d, (cx, cy + 210), f"{min(len(puestas), sum(1 for t, _ in puestas if dt >= t))} / {necesarias}",
               fuente("Bold Condensed", 56), ORO, "mm")
        ma, mp = mk[np_], mk[np_ + 1]
        rx = M + ancho * .74
        for a in range(arenas):                                # las arenas, una a una
            t = ma + a * .7
            u = _eo((dt - t) / .4)
            yy = M + 170 + a * 120
            d.rounded_rectangle((rx - 170, yy, rx + 170, yy + 90), 16, fill=(24, 22, 20, 255),
                                outline=(ORO if u > 0 else (90, 84, 76)) + (255,), width=3)
            _texto(d, (rx, yy + 45), f"ARENA {a + 1}", fuente("SemiBold Condensed", 40), ORO if u > 0 else GRIS, "mm", 255, track=4)
            if u > 0:
                _palomita(d, rx + 120, yy + 45, 22, u)
        v = _eo((dt - mp) / .9)                                # la reja se abre
        gy = M + 560
        d.rectangle((rx - 160, gy - 10, rx + 160, gy + 120), fill=(12, 11, 10, 255))
        if v > 0:
            d.rectangle((rx - 150, gy, rx + 150, gy + 110), fill=(250, 220, 140, int(160 * v)))
        for b in range(7):                                     # los barrotes suben y se esconden en el dintel
            bxb = rx - 150 + b * 50
            yt, yb = max(gy - 10, gy - 120 * v), gy + 110 - 120 * v
            if yb > yt + 2:
                d.line((bxb, yt, bxb, yb), fill=(140, 126, 100, 255), width=8)
        d.rectangle((rx - 160, gy - 22, rx + 160, gy - 8), fill=(70, 62, 50, 255))
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def cortina(titulo, antes, despues, rotulos, aspa=None, ancho=1600):
    """DOS VERSIONES DEL MISMO LUGAR: foto `antes`; en la marca 0 una cortina de niebla cruza de izquierda a derecha y deja
    la foto `despues` (más fría y oscura); el rótulo pasa de rotulos[0] a rotulos[1]. aspa = (x, y) relativo a la foto: en
    la marca 1 un círculo rojo tachado donde estaba el objeto. Primer uso: la Gruta del Hombre Hinchado con y sin la espada."""
    FW, FH = ancho - 120, int((ancho - 120) * 9 / 16)
    h = FH + 200
    k_ = ("cortina", antes, despues, FW, FH)
    if k_ not in _bc:
        def foto(r):
            f = Image.open(r).convert("RGB")
            esc = max(FW / f.width, FH / f.height)
            f = f.resize((int(f.width * esc) + 1, int(f.height * esc) + 1), Image.LANCZOS)
            return f.crop(((f.width - FW) // 2, (f.height - FH) // 2, (f.width - FW) // 2 + FW, (f.height - FH) // 2 + FH))
        a_, b_ = foto(antes), foto(despues)
        b_ = Image.fromarray((np.array(b_).astype(np.float32) * np.array([.78, .84, 1.0]) * .82).clip(0, 255).astype(np.uint8))
        _bc[k_] = (a_, b_)
    fa, fb = _bc[k_]
    yy, xx = np.mgrid[0:FH, 0:FW]
    ruido = (np.sin(yy / 23.0) * 22 + np.sin(yy / 7.0 + 1.3) * 9).astype(np.float32)

    def fn(dt, dur, marcas):
        m0, m1 = _mk(marcas, 0, .8), _mk(marcas, 1, 9e9)
        im, M = _humo(ancho, h, titulo)
        u = _eo((dt - m0) / 1.4)
        borde = -80 + (FW + 160) * u
        mez = np.clip((borde + ruido - xx) / 70.0, 0, 1)[..., None]
        foto = (np.array(fa).astype(np.float32) * (1 - mez) + np.array(fb).astype(np.float32) * mez)
        niebla = np.exp(-((xx - borde - ruido) / 46.0) ** 2)[..., None] * (0 < u < 1)
        foto = foto * (1 - .7 * niebla) + 236 * .7 * niebla
        fi = Image.fromarray(foto.clip(0, 255).astype(np.uint8)).convert("RGBA")
        mask = Image.new("L", (FW, FH), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, FW - 1, FH - 1), 22, fill=255)
        fi.putalpha(mask)
        x0, y0 = M + 60, M + 100
        im.alpha_composite(fi, (x0, y0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((x0 - 3, y0 - 3, x0 + FW + 3, y0 + FH + 3), 24, outline=HUESO + (200,), width=3)
        r = rotulos[1] if u > .5 else rotulos[0]
        _texto(d, (M + ancho / 2, y0 + FH + 52), r.upper(), fuente("Bold Condensed", 50), SANGRE if u > .5 else ORO, "mm", track=4)
        if aspa and dt >= m1:
            v = _eo((dt - m1) / .4)
            ax, ay = x0 + aspa[0] * FW, y0 + aspa[1] * FH
            d.ellipse((ax - 70, ay - 70, ax + 70, ay + 70), outline=SANGRE + (255,), width=int(10 * v) + 1)
            if v > .5:
                d.line((ax - 50, ay + 50, ax + 50, ay - 50), fill=SANGRE + (255,), width=10)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ tes_dialogos_cambian (11-dic-2026): 4 MG NUEVOS (R48)
def _chip(d, x, y, texto, f, color, a, lleno=False):
    """Pastilla con texto (condición / variante). Devuelve su ancho."""
    w = _ancho_track(d, texto, f, 3) + 48
    if lleno:
        d.rounded_rectangle((x, y, x + w, y + 58), 29, fill=tuple(color) + (int(a * .9),))
        _texto(d, (x + w / 2, y + 30), texto, f, (12, 10, 8), "mm", a, track=3)
    else:
        d.rounded_rectangle((x, y, x + w, y + 58), 29, outline=tuple(color) + (int(a),), width=3)
        _texto(d, (x + w / 2, y + 30), texto, f, color, "mm", a, track=3)
    return w


def dialogo(npc, retrato, linea, condicion=None, opciones=None, elegida=0, ancho=1560):
    """La caja de diálogo con su CONDICIÓN: medallón y nombre del PNJ; la pastilla roja «SI …» cae en la marca 0; la frase se escribe
    letra a letra desde la marca 1 (0 si no hay condición); `opciones` = el menú de respuestas del juego, que aparece en la marca 2
    y una barra de oro se posa en `elegida` (p. ej. «Estoy casado. (Mentira)»)."""
    D = 210
    fl = fuente("Light Condensed", 50)
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    ln = _partir(tmp, "«" + linea + "»", fl, ancho - D - 170)
    no = len(opciones or [])
    h = max(D + 150, 150 + 62 * len(ln)) + (40 + 66 * no if no else 20)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 6
        i_lin = 1 if condicion else 0
        im, M = _humo(ancho, h)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        _pega(im, _redondo(retrato, D), M + 50, M + 60, a0)
        d.ellipse((M + 46, M + 56, M + 54 + D, M + 64 + D), outline=ORO + (int(230 * a0),), width=4)
        x = M + D + 100
        _texto(d, (x, M + 70), npc.upper(), fuente("SemiBold Condensed", 46), ORO, "la", 255 * a0, track=5)
        if condicion and dt >= mk[0]:
            s = _pop(dt - mk[0], .35)
            fc = fuente("Bold Condensed", max(8, int(34 * s)))
            wc = _ancho_track(d, condicion.upper(), fuente("Bold Condensed", 34), 3) + 48
            _chip(d, M + ancho - 40 - wc, M + 52, condicion.upper(), fc, SANGRE, 255, lleno=True)
        if dt >= mk[i_lin]:
            txt = "\n".join(ln)
            n = int(len(txt) * min(1.0, (dt - mk[i_lin]) / max(.8, .028 * len(txt))))
            vis, k = txt[:n], 0
            for j, l in enumerate(ln):
                parte = vis[k:k + len(l)]
                k += len(l) + 1
                if parte:
                    _texto(d, (x, M + 150 + 62 * j), parte, fl, HUESO, "la")
        if no and dt >= mk[2]:
            y0 = M + max(D + 120, 130 + 62 * len(ln)) + 20
            fo = fuente("Condensed", 40)
            for q, op in enumerate(opciones):
                aq = _eo((dt - mk[2] - .12 * q) / .3)
                y = y0 + 66 * q
                if q == elegida:
                    u = _eo((dt - mk[2] - .12 * no - .3) / .45)
                    if u > 0:
                        d.rectangle((x - 20, y - 6, x - 20 + (ancho - D - 180) * u, y + 50), fill=ORO + (int(70 * u),))
                        d.polygon([(x - 44, y + 8), (x - 26, y + 22), (x - 44, y + 36)], fill=ORO + (int(255 * u),))
                _texto(d, (x, y), op, fo, HUESO if q == elegida else GRIS, "la", 255 * aq)
        return _salida(im, dt)
    return fn


def selector(titulo, variantes, retrato=None, nota=None, ancho=1700):
    """La MISMA pregunta, distinta frase según quién eres: fila de pastillas (raza, oro, voz…); en la marca de cada variante su
    pastilla se llena de oro y la frase de abajo se cambia con un barrido. variantes = [(etiqueta, frase, i_marca)] ·
    nota = (texto, i_marca) en rojo debajo."""
    D = 170
    fq = fuente("Light Condensed", 48)
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    xq = 60 + (D + 50 if retrato else 0)
    nl = max(len(_partir(tmp, "«" + f + "»", fq, ancho - xq - 60)) for _, f, _ in variantes)
    h = 250 + 60 * nl + (80 if nota else 20)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 12
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        fc = fuente("SemiBold Condensed", 32)
        anchos = [_ancho_track(d, e.upper(), fc, 3) + 48 for e, _, _ in variantes]
        sep = 16
        x = M + (ancho - sum(anchos) - sep * (len(anchos) - 1)) / 2
        activa = max([k for k, (_, _, i) in enumerate(variantes) if dt >= mk[i]] or [-1])
        for k, (e, _, i) in enumerate(variantes):
            _chip(d, x, M + 112, e.upper(), fc, ORO if k == activa else GRIS, 255 * a0, lleno=(k == activa))
            x += anchos[k] + sep
        if retrato:
            _pega(im, _redondo(retrato, D), M + 50, M + 200, a0)
        if activa >= 0:
            e, frase, i = variantes[activa]
            u = _eo((dt - mk[i]) / .45)
            lns = _partir(d, "«" + frase + "»", fq, ancho - xq - 60)
            for j, l in enumerate(lns):
                _texto(d, (M + xq + 30 * (1 - u), M + 210 + 60 * j), l, fq, HUESO, "la", 255 * u)
        if nota and dt >= mk[nota[1]]:
            s = _pop(dt - mk[nota[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 50), nota[0].upper(), fuente("Bold Condensed", max(8, int(44 * s))), SANGRE, "mm", track=3)
        return _salida(im, dt)
    return fn


def pasaporte(titulo, retrato, nombre, antes, despues, campos=(), sello="NO RECONOCIDO", ancho=1240):
    """Salvoconducto de pergamino: foto, nombre y RAZA: `antes` (marca 0). Marca 1: dos marcas de colmillo y la raza se tacha en
    rojo; encima, escrita a mano, `despues`. Marca 2: sello rojo (el PNJ ya no te reconoce)."""
    h = 620
    PAP, TINTA = (226, 210, 174), (58, 44, 30)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 4
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        x0, y0, x1, y1 = M + 50, M + 120, M + ancho - 50, M + h - 40
        d.rounded_rectangle((x0, y0, x1, y1), 18, fill=PAP + (int(250 * a0),), outline=(150, 120, 80, int(255 * a0)), width=4)
        d.rounded_rectangle((x0 + 12, y0 + 12, x1 - 12, y1 - 12), 12, outline=(170, 140, 96, int(200 * a0)), width=2)
        RW, RH = 270, 340
        _pega(im, _retrato(retrato, RW, RH), x0 + 40, y0 + 50, a0)
        xt = x0 + RW + 90
        fe, fv = fuente("SemiBold Condensed", 28), fuente("SemiBold Condensed", 50)
        filas = [("NOMBRE", nombre)] + list(campos) + [("RAZA", antes)]
        for j, (et, v) in enumerate(filas):
            y = y0 + 50 + 105 * j
            _texto(d, (xt, y), et, fe, (120, 90, 60), "la", 255 * a0, track=4)
            _texto(d, (xt, y + 32), v.upper(), fv, TINTA, "la", 255 * a0, track=2)
        yr = y0 + 50 + 105 * (len(filas) - 1) + 32
        wr = _ancho_track(d, antes.upper(), fv, 2)
        if dt >= mk[1]:
            u = _eo((dt - mk[1]) / .5)
            for cx in (x0 + 40 + RW * .40, x0 + 40 + RW * .62):        # colmillos sobre el cuello de la foto
                cy = y0 + 50 + RH * .78
                d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=SANGRE + (int(255 * u),))
                d.line((cx, cy + 8, cx, cy + 8 + 40 * u), fill=SANGRE + (int(220 * u),), width=5)
            d.line((xt - 10, yr + 30, xt - 10 + (wr + 20) * u, yr + 30), fill=SANGRE + (255,), width=9)
            if u > .6:
                v = _eo((dt - mk[1] - .3) / .5)
                f2 = fuente("Bold Condensed", 56)
                _texto(d, (xt + wr + 40, yr - 8), despues.upper(), f2, SANGRE, "la", 255 * v, track=2)
        if dt >= mk[2]:
            _sello(im, x1 - 230, y1 - 90, sello, min(1.0, (dt - mk[2]) / .6), tam=54, giro=-10)
        return _salida(im, dt)
    return fn


def curriculum(titulo, retrato, filas, rechazo=None, remate=None, ancho=1500):
    """La solicitud al puente: retrato del portero a la izquierda y una hoja con los méritos que se van palomeando (fila k en su marca).
    rechazo = (indice_fila, sello, i_marca): esa fila se tacha, la hoja se raja en diagonal y cae el sello."""
    n = len(filas)
    h = 150 + 92 * n + (130 if remate else 30)
    PAP, TINTA = (230, 220, 196), (50, 40, 30)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        RW, RH = 300, min(380, h - 200)
        _pega(im, _retrato(retrato, RW, RH), M + 40, M + 120, a0)
        x0, y0, x1 = M + RW + 90, M + 112, M + ancho - 50
        y1 = y0 + 40 + 92 * n
        rota = rechazo and dt >= mk[rechazo[2]]
        ur = _eo((dt - mk[rechazo[2]]) / .5) if rota else 0
        d.rectangle((x0, y0, x1, y1), fill=PAP + (int(245 * a0),))
        f = fuente("SemiBold Condensed", 40)
        for k, (txt, i) in enumerate(filas):
            y = y0 + 30 + 92 * k
            ak = _eo((dt - mk[i]) / .35)
            if ak <= 0:
                continue
            d.rectangle((x0 + 30, y + 6, x0 + 76, y + 52), outline=TINTA + (int(255 * ak),), width=3)
            _texto(d, (x0 + 100, y + 8), txt, f, TINTA, "la", 255 * ak)
            if rechazo and k == rechazo[0]:
                if rota:
                    wt = _ancho_track(d, txt, f, 0)
                    d.line((x0 + 96, y + 32, x0 + 96 + (wt + 12) * ur, y + 32), fill=SANGRE + (255,), width=8)
            else:
                _palomita(d, x0 + 34, y + 2, 46, _eo((dt - mk[i] - .2) / .4), color=(40, 110, 50), ancho=8)
        if rota:                                                    # la hoja se raja: grieta oscura en zigzag
            pts, yy = [], y0
            xm = x0 + (x1 - x0) * .62
            while yy < y1:
                pts.append((xm + (18 if len(pts) % 2 else -18), yy))
                yy += 34
            pts = pts[:max(2, int(len(pts) * ur))]
            d.line(pts, fill=(10, 8, 8, 255), width=7)
            _sello(im, x0 + (x1 - x0) * .56, y0 + (y1 - y0) * .55, rechazo[1].upper(), min(1.0, (dt - mk[rechazo[2]] - .25) / .6),
                   tam=58, giro=-9)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ================================================================== tes_recompensas_nunca (16-dic-2026): 3 MG nuevos (R48)
HIELO = (150, 212, 255)


def _candado(d, cx, cy, s, color, a):
    """Candado simple (cuerpo + arco) centrado en (cx, cy), alto ≈ s."""
    a = int(a)
    w = s * .78
    d.arc((cx - w * .32, cy - s * .55, cx + w * .32, cy + s * .05), 180, 360, fill=color + (a,), width=max(3, int(s * .1)))
    d.line([(cx - w * .32, cy - s * .25), (cx - w * .32, cy - s * .02)], fill=color + (a,), width=max(3, int(s * .1)))
    d.line([(cx + w * .32, cy - s * .25), (cx + w * .32, cy - s * .02)], fill=color + (a,), width=max(3, int(s * .1)))
    d.rounded_rectangle((cx - w / 2, cy - s * .05, cx + w / 2, cy + s * .45), int(s * .08), fill=color + (a,))
    d.ellipse((cx - s * .07, cy + s * .1, cx + s * .07, cy + s * .24), fill=(12, 14, 20, a))


def _escarcha(im, caja, u, semilla=3):
    """Capa de hielo sobre caja (x0, y0, x1, y1): velo azul + grietas que crecen con u (0..1)."""
    if u <= 0:
        return
    x0, y0, x1, y1 = [int(v) for v in caja]
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.rounded_rectangle((x0, y0, x1, y1), 16, fill=HIELO + (int(45 * u),), outline=HIELO + (int(235 * u),), width=4)
    rnd = np.random.RandomState(semilla)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for k in range(6):
        ang = rnd.uniform(0, 2 * math.pi)
        largo = rnd.uniform(.35, .55) * min(x1 - x0, y1 - y0) * u
        px, py = cx + rnd.uniform(-20, 20), cy + rnd.uniform(-20, 20)
        pts = [(px, py)]
        for j in range(4):
            ang += rnd.uniform(-.5, .5)
            px += math.cos(ang) * largo / 4
            py += math.sin(ang) * largo / 4
            pts.append((max(x0, min(x1, px)), max(y0, min(y1, py))))
        d.line(pts, fill=(235, 248, 255, int(130 * u)), width=2)
    im.alpha_composite(capa)


def congelado(titulo, objeto, nombre, nivel_ini, nivel_fija, nivel_fin, valor_de, valor_max, unidad="", remate=None,
              ancho=1560):
    """★ NUEVO (tes_recompensas_nunca): el nivel SIGUE y el objeto SE QUEDA. Izquierda: contador «TU NIVEL»; derecha: el objeto con su
    número. valor_de(nivel) -> valor del objeto a ese nivel. Marcas: 0 entra (nivel_ini) · 1 el contador sube hasta nivel_fija y el
    objeto lo sigue · 2 SE CONGELA (hielo + candado «SE FIJA EN NIVEL N») · 3 el nivel sigue hasta nivel_fin y el objeto no se mueve ·
    4 aparece en fantasma lo que pudo ser (valor_max) · remate=(texto, i_marca)."""
    h = 720

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        if dt < mk[1]:
            niv = nivel_ini
        elif dt < mk[2]:
            niv = nivel_ini + (nivel_fija - nivel_ini) * _eo((dt - mk[1]) / max(.3, mk[2] - mk[1] - .2))
        elif dt < mk[3]:
            niv = nivel_fija
        else:
            niv = nivel_fija + (nivel_fin - nivel_fija) * _eo((dt - mk[3]) / max(.3, min(2.4, mk[4] - mk[3] - .1)))
        niv = int(round(niv))
        fijo = dt >= mk[2]
        val = valor_de(nivel_fija if fijo else niv)
        # --- contador de nivel (izquierda)
        cx = M + ancho * .24
        _texto(d, (cx, M + 170), "TU NIVEL", fuente("SemiBold Condensed", 40), GRIS, "mm", track=6)
        _texto(d, (cx, M + 330), str(niv), fuente("Bold Condensed", 220), BLANCO, "mm")
        if dt >= mk[3]:
            u = _eo((dt - mk[3]) / .4)
            _texto(d, (cx, M + 475), "SIGUE SUBIENDO", fuente("SemiBold Condensed", 36), ORO, "mm", 255 * u, track=4)
            d.polygon([(cx - 22, M + 520), (cx + 22, M + 520), (cx, M + 498)], fill=ORO + (int(255 * u),))
        # --- flecha central
        d.line([(M + ancho * .42, M + 330), (M + ancho * .52, M + 330)], fill=HUESO + (160,), width=4)
        d.polygon([(M + ancho * .52, M + 316), (M + ancho * .52, M + 344), (M + ancho * .545, M + 330)], fill=HUESO + (160,))
        # --- el objeto (derecha)
        bx0, by0, bx1, by1 = M + ancho * .57, M + 165, M + ancho - 70, M + 525
        ic = _icono(objeto, int(bx1 - bx0), 220)
        im.alpha_composite(ic, (int(bx0), int(by0)))
        _texto(d, ((bx0 + bx1) / 2, by0 + 260), f"+{_num(val)}{unidad}", fuente("Bold Condensed", 96),
               HIELO if fijo else BLANCO, "mm")
        _texto(d, ((bx0 + bx1) / 2, by0 + 338), nombre.upper(), fuente("SemiBold Condensed", 34), HUESO, "mm", track=3)
        if fijo:
            u = _eo((dt - mk[2]) / .6)
            _escarcha(im, (bx0 - 10, by0 - 10, bx1 + 10, by0 + 300), u)
            d = ImageDraw.Draw(im)
            s = _pop(dt - mk[2], .4)
            _candado(d, bx1 - 30, by0 + 10, 70 * s, HIELO, 255)
            _texto(d, ((bx0 + bx1) / 2, by0 - 40), f"SE FIJA EN NIVEL {nivel_fija}", fuente("Bold Condensed", max(8, int(40 * s))),
                   HIELO, "mm", track=3)
        if dt >= mk[4]:
            u = _eo((dt - mk[4]) / .5)
            _texto(d, ((bx0 + bx1) / 2, by1 + 50), f"PODÍA SER +{_num(valor_max)}{unidad}", fuente("Bold Condensed", 46), HUESO, "mm",
                   255 * u, track=3)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def fijacion(titulo, pasos, recoges, fija, objeto=None, remate=None, ancho=1700):
    """★ NUEVO (tes_recompensas_nunca): DÓNDE se fija de verdad. pasos = etapas de la misión (texto) en una línea de tiempo que se
    dibujan entre las marcas 0 y 1; marca 2: chincheta gris «LO RECOGES» en el paso `recoges` (donde todos creen); marca 3: chincheta
    de hielo «SE FIJA AQUÍ» en el paso `fija`, con flecha que salta de una a otra. objeto = png que viaja colgado de la segunda.
    remate=(texto, i_marca)."""
    n = len(pasos)
    h = 640

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1, y = M + 120, M + ancho - 120, M + 400
        t0, t1 = mk[0], (mk[1] if mk[1] < 99 else mk[0] + 2.0)
        u_lin = _eo((dt - t0) / max(.4, t1 - t0))
        d.line([(x0, y), (x0 + (x1 - x0) * u_lin, y)], fill=HUESO + (200,), width=4)
        xs = [x0 + (x1 - x0) * i / max(1, n - 1) for i in range(n)]
        f = fuente("SemiBold Condensed", 30)
        for i, p in enumerate(pasos):
            ti = t0 + (t1 - t0) * i / max(1, n - 1)
            if dt < ti:
                continue
            u = _eo((dt - ti) / .35)
            d.ellipse((xs[i] - 14, y - 14, xs[i] + 14, y + 14), fill=(30, 28, 26, 255), outline=HUESO + (int(255 * u),), width=4)
            lns = _partir(d, p.upper(), f, (x1 - x0) / max(1, n - 1) + 30)[:3]
            for j, ln in enumerate(lns):
                _texto(d, (xs[i], y + 52 + 36 * j), ln, f, HUESO, "mm", 255 * u, track=2)

        def chincheta(x, color, txt, tt):
            s = _pop(dt - tt, .4)
            d.line([(x, y - 20), (x, y - 20 - 120 * s)], fill=color + (255,), width=5)
            d.ellipse((x - 22 * s, y - 160 * s - 22 * s, x + 22 * s, y - 160 * s + 22 * s), fill=color + (255,))
            _texto(d, (x, y - 215 * s), txt, fuente("Bold Condensed", max(8, int(40 * s))), color, "mm", track=3)

        if dt >= mk[2]:
            chincheta(xs[recoges], GRIS, "LO RECOGES", mk[2])
        if dt >= mk[3]:
            chincheta(xs[fija], HIELO, "SE FIJA AQUÍ", mk[3])
            u = _eo((dt - mk[3]) / .6)
            xa, xb = xs[recoges], xs[recoges] + (xs[fija] - xs[recoges]) * u
            yy = y - 120
            for k in range(24):
                if k % 2:
                    continue
                q0, q1 = k / 24, (k + 1) / 24
                d.line([(xa + (xb - xa) * q0, yy - math.sin(q0 * math.pi) * 60), (xa + (xb - xa) * q1, yy - math.sin(q1 * math.pi) * 60)],
                       fill=HIELO + (220,), width=4)
            if u >= 1:
                _candado(d, xs[fija] + 50, y - 168, 50, HIELO, 255)
            if objeto:
                ob = _libre(objeto, 150, 150)
                im.alpha_composite(ob, (int(xs[fija] + 80), int(y - 120 - ob.height / 2)))
                d = ImageDraw.Draw(im)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def cascada(titulo, disparadores, mazmorras, armas, sello="SE GENERAN A LA VEZ", remate=None, ancho=1760):
    """★ NUEVO (tes_recompensas_nunca): un disparador que no tiene nada que ver lo fija TODO. disparadores = [texto] a la izquierda,
    uno por marca (0..k-1); marca k: un rayo recorre a las mazmorras = [(nombre, png)] y se encienden las cuatro A LA VEZ con el
    sello; marca k+1: de las mazmorras salen líneas a las armas = [(nombre, png, i_mazmorra)] que se congelan con candado.
    remate=(texto, i_marca)."""
    h = 900
    k = len(disparadores)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 12
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        f = fuente("SemiBold Condensed", 34)
        xl, xm, xr = M + 70, M + ancho * .40, M + ancho * .78
        ys = [M + 260 + 160 * i for i in range(k)]
        for i, txt in enumerate(disparadores):
            if dt < mk[i]:
                continue
            u = _eo((dt - mk[i]) / .35)
            activo = i == max(j for j in range(k) if dt >= mk[j]) and dt < mk[k]
            col = ORO if activo or dt >= mk[k] else HUESO
            lns = _partir(d, txt.upper(), f, ancho * .26)[:2]
            d.rounded_rectangle((xl, ys[i] - 50, xl + ancho * .28, ys[i] + 50), 18, fill=(24, 22, 20, int(235 * u)),
                                outline=col + (int(255 * u),), width=4 if activo else 2)
            for j, ln in enumerate(lns):
                _texto(d, (xl + ancho * .14, ys[i] - 17 * (len(lns) - 1) + 34 * j), ln, f, col, "mm", 255 * u, track=2)
            if i < k - 1:
                _texto(d, (xl + ancho * .14, ys[i] + 75), "O", fuente("Bold Condensed", 30), GRIS, "mm", 200 * u)
        nm = len(mazmorras)
        my = [M + 245 + (h - 455) * j / max(1, nm - 1) for j in range(nm)]
        if dt >= mk[k]:
            u = _eo((dt - mk[k]) / .5)
            xa = xl + ancho * .28
            for j in range(nm):
                d.line([(xa, M + h / 2), (xa + (xm - 40 - xa) * u, M + h / 2 + (my[j] - M - h / 2) * u)], fill=ORO + (int(220 * u),), width=4)
            for j, (nom, png) in enumerate(mazmorras):
                s = _pop(dt - mk[k] - .25, .4)
                if s <= .02:
                    continue
                w, hh = int(300 * s), int(150 * s)
                ic = _retrato(png, max(2, w), max(2, hh))
                im.alpha_composite(ic, (int(xm), int(my[j] - hh / 2)))
                d = ImageDraw.Draw(im)
                d.rounded_rectangle((xm - 3, my[j] - hh / 2 - 3, xm + w + 3, my[j] + hh / 2 + 3), 10, outline=ORO + (255,), width=4)
                _texto(d, (xm + w + 24, my[j]), nom.upper(), fuente("Bold Condensed", 34), BLANCO, "lm", 255 * min(1, s), track=2)
            fl = .6 + .4 * math.sin((dt - mk[k]) * 6)
            _texto(d, (xm + 150, M + 140), sello, fuente("Bold Condensed", 42), ORO, "mm", 255 * fl * u, track=4)
        if dt >= mk[k + 1]:
            u = _eo((dt - mk[k + 1]) / .6)
            ay = [M + 300 + 300 * i for i in range(len(armas))]
            for i, (nom, png, jm) in enumerate(armas):
                x0, y0 = xm + 600, my[jm]
                x1 = xr + 60
                d.line([(x0, y0), (x0 + (x1 - x0) * u, y0 + (ay[i] - y0) * u)], fill=HIELO + (int(230 * u),), width=4)
                if u >= .95:
                    ic = _icono(png, 320, 170)
                    im.alpha_composite(ic, (int(x1), int(ay[i] - 85)))
                    _escarcha(im, (x1, ay[i] - 85, x1 + 320, ay[i] + 85), .45 * _eo((dt - mk[k + 1] - .6) / .5), semilla=7 + i)
                    d = ImageDraw.Draw(im)
                    _candado(d, x1 + 300, ay[i] - 84, 54, HIELO, 255)
                    _texto(d, (x1 + 160, ay[i] + 118), nom.upper(), fuente("Bold Condensed", 32), HIELO, "mm", track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ================================================================== tes_parejas_nunca (17-dic-2026): 3 MG nuevos (R48)
ROSA = (226, 96, 118)


def _corazon(d, cx, cy, s, color, a, roto=0.0):
    """Corazón de ancho ≈ 2s centrado en (cx, cy); roto 0..1 = se parte en dos mitades que se separan."""
    a = int(max(0, min(255, a)))
    if a <= 0:
        return
    pts = []
    for k in range(64):
        t = 2 * math.pi * k / 64
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((x * s / 16, y * s / 16))
    if roto <= 0:
        d.polygon([(cx + x, cy + y) for x, y in pts], fill=tuple(color) + (a,), outline=(40, 10, 14, a))
        return
    sep = 14 * roto * s / 40
    for lado in (-1, 1):
        mitad = [(x, y) for x, y in pts if x * lado >= -0.01]
        mitad = sorted(mitad, key=lambda p: math.atan2(p[1], p[0] * lado))
        zz = [(0, -s * .32), (lado * s * .12, -s * .05), (-lado * s * .06, s * .2), (0, s * .62)]
        poly = mitad + zz[::-1] if lado > 0 else zz + mitad
        ang = math.radians(10 * roto * lado)
        rot = [(x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang)) for x, y in poly]
        d.polygon([(cx + lado * sep + x, cy + 6 * roto + y) for x, y in rot], fill=tuple(color) + (a,), outline=(40, 10, 14, a))


def _icono_voto(d, k, cx, cy, s, a, color=ORO):
    """0 = tienda (pila de monedas) · 1 = comida (cuenco humeante) · 2 = cama (cabecera y almohada)."""
    a = int(a)
    if k == 0:
        for j in range(3):
            _monedas(d, cx - s * .45 + j * s * .45, cy + s * .55, 2 + j, a, r=int(s * .26))
    elif k == 1:
        d.chord((cx - s * .7, cy - s * .35, cx + s * .7, cy + s * .75), 0, 180, fill=tuple(color) + (a,), outline=(90, 66, 22, a), width=3)
        d.rectangle((cx - s * .78, cy + s * .14, cx + s * .78, cy + s * .22), fill=(90, 66, 22, a))
        for j in (-1, 0, 1):                                        # vapor
            x = cx + j * s * .3
            d.line([(x, cy - s * .05), (x - s * .1, cy - s * .3), (x + s * .08, cy - s * .55), (x - s * .05, cy - s * .8)],
                   fill=HUESO + (int(a * .8),), width=4, joint="curve")
    else:
        d.rectangle((cx - s * .85, cy - s * .55, cx - s * .7, cy + s * .6), fill=(120, 86, 40, a))       # cabecera
        d.rectangle((cx - s * .7, cy + s * .05, cx + s * .85, cy + s * .35), fill=tuple(color) + (a,))   # colchón
        d.rectangle((cx + s * .72, cy + s * .2, cx + s * .85, cy + s * .6), fill=(120, 86, 40, a))
        d.rounded_rectangle((cx - s * .65, cy - s * .2, cx - s * .2, cy + s * .05), 8, fill=HUESO + (a,))  # almohada
        d.rectangle((cx - s * .15, cy - s * .08, cx + s * .85, cy + s * .08), fill=(150, 60, 60, a))      # cobija


def votos(titulo, retrato, nombre, pierde=(), remate=None, ancho=1640,
          votos_=(("TIENDA", "100 monedas al día"), ("COMIDA", "1 al día, casera"), ("CAMA", "+15 % de experiencia, 8 h"))):
    """«Los tres votos» de cada pareja: medallón con el nombre y tres tarjetas (tienda, comida, cama) que entran en las marcas 0-2.
    pierde = [(k, nota, i_marca)]: esa tarjeta se apaga a gris, le cae un candado rojo y la nota sale debajo en rojo.
    La misma regla visual en varios puestos (con su pareja y sus pérdidas): el espectador cuenta lo que le quitan."""
    h = 520 + (90 if remate else 0)
    D = 250
    cw, ch, gap = 330, 330, 34
    pierde = list(pierde)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        mx, my = M + 50, M + 130
        _pega(im, _redondo(retrato, D), mx, my, a0)
        d.ellipse((mx - 5, my - 5, mx + D + 5, my + D + 5), outline=ROSA + (int(255 * a0),), width=5)
        _corazon(d, mx + D - 30, my + D - 30, 34, ROSA, 255 * _pop(dt - .3, .4) if dt > .3 else 0)
        _texto(d, (mx + D / 2, my + D + 44), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", 255 * a0, track=2)
        x0 = mx + D + 70
        for k, (cab, sub) in enumerate(votos_):
            ak = _eo((dt - mk[k]) / .35) if k < 3 else 0
            if ak <= 0:
                continue
            x = x0 + k * (cw + gap)
            y = my - 10 + 40 * (1 - ak)
            pk = next((p for p in pierde if p[0] == k), None)
            up = _eo((dt - mk[pk[2]]) / .45) if pk and dt >= mk[pk[2]] else 0
            fondo = tuple(int(c * (1 - up) + g * up) for c, g in zip((58, 44, 30), (34, 34, 36)))
            borde = tuple(int(c * (1 - up) + g * up) for c, g in zip(ORO, (90, 90, 92)))
            d.rounded_rectangle((x, y, x + cw, y + ch), 22, fill=fondo + (int(240 * ak),), outline=borde + (int(255 * ak),), width=4)
            gris = tuple(int(c * (1 - up) + 110 * up) for c in ORO)
            _icono_voto(d, k, x + cw / 2, y + 120, 92, 255 * ak * (1 - .55 * up), gris)
            _texto(d, (x + cw / 2, y + 232), cab, fuente("Bold Condensed", 50), HUESO if up < .5 else GRIS, "mm", 255 * ak, track=3)
            _texto(d, (x + cw / 2, y + 284), sub, fuente("SemiBold Condensed", 30), HUESO if up < .5 else GRIS, "mm", 230 * ak)
            if up > 0:
                d.line((x + 24, y + ch - 24, x + 24 + (cw - 48) * up, y + 24 + (ch - 48) * (1 - up)), fill=SANGRE + (255,), width=10)
                s = 1 + .8 * (1 - _eo((dt - mk[pk[2]]) / .3))
                _candado(d, x + cw - 46, y + 46, int(62 * s), SANGRE, 255 * min(1, up * 2))
                nota = pk[1]
                f = fuente("Bold Condensed", 34)
                for j, ln in enumerate(_partir(d, nota.upper(), f, cw + 10)[:2]):
                    _texto(d, (x + cw / 2, y + ch + 34 + j * 38), ln, f, (255, 120, 104), "mm", 255 * up)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def triangulo(titulo, centro, nombre, lados, corazon_roto=None, remate=None, ancho=1700, alto=None):
    """Triángulo amoroso: TÚ (silueta dorada) a la izquierda, la pareja al centro unida por un corazón, y los que vienen «en el
    paquete» a la derecha (cada uno con su línea punteada y su rótulo). lados = [(ruta, nombre, rótulo, i_marca, rojo)].
    corazon_roto = i_marca: el corazón del centro se parte (Revyn: si se lo cuentas a Viola, ya no se casa contigo)."""
    h = alto or (600 + (90 if remate else 0) + max(0, len(lados) - 1) * 280)
    D, d2 = 260, 190

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        cy = M + 130 + (h - 130 - (90 if remate else 0)) / 2 - 20
        tx, px = M + 220, M + ancho * .5                              # tú y la pareja
        # tú: silueta dorada en medallón
        d.ellipse((tx - 110, cy - 110, tx + 110, cy + 110), fill=(40, 32, 22, int(240 * a0)), outline=ORO + (int(255 * a0),), width=5)
        d.ellipse((tx - 38, cy - 78, tx + 38, cy - 2), fill=ORO + (int(255 * a0),))
        d.pieslice((tx - 82, cy + 4, tx + 82, cy + 160), 180, 360, fill=ORO + (int(255 * a0),))
        _texto(d, (tx, cy + 150), "TÚ", fuente("Bold Condensed", 48), ORO, "mm", 255 * a0, track=4)
        # pareja
        _pega(im, _redondo(centro, D), px - D / 2, cy - D / 2, a0)
        d.ellipse((px - D / 2 - 5, cy - D / 2 - 5, px + D / 2 + 5, cy + D / 2 + 5), outline=ROSA + (int(255 * a0),), width=5)
        _texto(d, (px, cy + D / 2 + 44), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", 255 * a0, track=2)
        # lazo tú-pareja con corazón
        ul = _eo((dt - .3) / .5)
        x1 = tx + 116 + (px - D / 2 - 10 - tx - 116) * ul
        d.line((tx + 116, cy, x1, cy), fill=ROSA + (230,), width=8)
        roto = _eo((dt - mk[corazon_roto]) / .5) if corazon_roto is not None and dt >= mk[corazon_roto] else 0
        _corazon(d, (tx + px) / 2 - 40, cy - 4, 46, ROSA if roto < .5 else (150, 60, 70), 255 * _pop(dt - .6, .4) if dt > .6 else 0, roto)
        # los del paquete
        n = len(lados)
        for j, (ruta, nom, rot, i, rojo) in enumerate(lados):
            aj = _eo((dt - mk[i]) / .4)
            if aj <= 0:
                continue
            yj = cy + (j - (n - 1) / 2) * (d2 + 90) if n > 1 else cy
            xj = M + ancho - 70 - d2 / 2 - 30 * (1 - aj)
            col = SANGRE if rojo else HUESO
            # línea punteada de la pareja al extra
            xa, ya, xb, yb = px + D / 2 + 8, cy, xj - d2 / 2 - 8, yj
            seg = 22
            L = math.hypot(xb - xa, yb - ya)
            for s0 in range(0, int(L * aj), seg * 2):
                u0, u1 = s0 / L, min(L * aj, s0 + seg) / L
                d.line((xa + (xb - xa) * u0, ya + (yb - ya) * u0, xa + (xb - xa) * u1, ya + (yb - ya) * u1), fill=col + (230,), width=6)
            _pega(im, _redondo(ruta, d2), xj - d2 / 2, yj - d2 / 2, aj)
            d.ellipse((xj - d2 / 2 - 4, yj - d2 / 2 - 4, xj + d2 / 2 + 4, yj + d2 / 2 + 4), outline=col + (int(255 * aj),), width=4)
            _texto(d, (xj, yj + d2 / 2 + 30), nom.upper(), fuente("Bold Condensed", 36), HUESO, "mm", 255 * aj, track=2)
            # rótulo en placa opaca sobre la línea
            f = fuente("Bold Condensed", 32)
            mxl, myl = (xa + xb) / 2, (ya + yb) / 2 - 34
            w = _ancho_track(d, rot.upper(), f, 2) + 34
            d.rounded_rectangle((mxl - w / 2, myl - 24, mxl + w / 2, myl + 24), 10, fill=(col if rojo else (58, 44, 30)) + (int(240 * aj),))
            _texto(d, (mxl, myl), rot.upper(), f, BLANCO if rojo else ORO, "mm", 255 * aj, track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def dote(titulo, filas, total=None, remate=None, ancho=1180):
    """El recibo de la boda: un ticket de papel que se desenrolla hacia abajo; cada fila (retrato chico, concepto, precio) se
    imprime en su marca, la última puede ir en rojo; al final TOTAL con sello. filas = [(ruta|None, concepto, precio, i, rojo)];
    total = (texto, i_marca). El precio puede ser «1 moneda», «500 + Inversor» o «una vida»."""
    n = len(filas)
    fh = 112
    h = 200 + fh * n + (120 if total else 20) + (100 if remate else 0)
    PAP, TINTA = (236, 228, 206), (44, 34, 26)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 140, M + ancho - 140
        y0 = M + 108
        vis = [k for k, f_ in enumerate(filas) if dt >= mk[f_[3]]]
        hasta = y0 + 40 + fh * (len(vis))
        if total and dt >= mk[total[1]]:
            hasta += 110
        yb = y0 + 30 + (hasta - y0 - 30) * _eo(dt / .5) if dt < .5 else hasta
        # papel con borde dentado abajo
        d.rectangle((x0, y0, x1, yb), fill=PAP + (250,))
        for x in range(int(x0), int(x1), 24):
            d.polygon([(x, yb), (x + 12, yb + 14), (x + 24, yb)], fill=PAP + (250,))
        _texto(d, ((x0 + x1) / 2, y0 + 22), "· · · RECIBO DE BODA · · ·", fuente("SemiBold Condensed", 28), TINTA, "mm", 255, track=3)
        for j, k in enumerate(vis):
            ruta, con, pre, i, rojo = filas[k]
            ak = _eo((dt - mk[i]) / .3)
            y = y0 + 48 + fh * j
            col = SANGRE if rojo else TINTA
            if ruta:
                r = _retrato(ruta, 86, 86)
                _pega(im, r, x0 + 26, y + 6, ak)
            tx = x0 + (130 if ruta else 30)
            f = fuente("SemiBold Condensed", 40)
            _texto(d, (tx, y + 50), con, f, col, "lm", 255 * ak)
            fp = fuente("Bold Condensed", 46)
            _texto(d, (x1 - 30, y + 50), pre.upper(), fp, col, "rm", 255 * ak)
            wc = d.textlength(con, font=f)
            wp = d.textlength(pre.upper(), font=fp)
            for x in range(int(tx + wc + 16), int(x1 - 46 - wp), 14):           # puntitos de relleno
                d.ellipse((x, y + 52, x + 4, y + 56), fill=TINTA + (int(150 * ak),))
            if j < len(vis) - 1:
                d.line((x0 + 20, y + fh - 6, x1 - 20, y + fh - 6), fill=TINTA + (60,), width=2)
        if total and dt >= mk[total[1]]:
            yt = y0 + 48 + fh * len(vis) + 20
            d.line((x0 + 20, yt - 12, x1 - 20, yt - 12), fill=TINTA + (200,), width=4)
            u = _eo((dt - mk[total[1]]) / .3)
            _texto(d, (x0 + 30, yt + 36), "TOTAL", fuente("Bold Condensed", 50), TINTA, "lm", 255 * u, track=3)
            _sello(im, x1 - 200, yt + 38, total[0].upper(), min(1.0, (dt - mk[total[1]]) / .6), tam=46, giro=-8)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


# ================================================================== tes_builds_trampa (18-dic-2026): 4 MG nuevos (R48)
def _anillo_runas(d, cx, cy, r, a, giro=0.0, color=ORO, n=24):
    """Anillo de runas: círculo fino + muescas que giran (marco de ranura de equipo)."""
    a = int(max(0, min(255, a)))
    if a <= 0:
        return
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=tuple(color) + (a,), width=4)
    d.ellipse((cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), outline=tuple(color) + (int(a * .45),), width=2)
    for k in range(n):
        t = giro + 2 * math.pi * k / n
        r0, r1 = r - 9, r - 3 if k % 3 else r + 6
        d.line((cx + r0 * math.cos(t), cy + r0 * math.sin(t), cx + r1 * math.cos(t), cy + r1 * math.sin(t)),
               fill=tuple(color) + (int(a * (.9 if k % 3 == 0 else .55)),), width=3)


def _cifra(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s


def build(titulo, raza, piezas, total=None, remate=None, ancho=1700):
    """La FICHA DE BUILD: medallón de la raza a la izquierda; cada pieza (piedra, hechizo, objeto) entra en su marca a una
    ranura de runas que gira, unida al medallón por una veta de oro que se dibuja. total = (valor, unidad, i[, prefijo]):
    contador grande que corre de 0 al valor (p. ej. 50 POR GOLPE). piezas = [(ruta, nombre, efecto, i)] (≤ 3)."""
    n = len(piezas)
    fila = 190
    h = 150 + max(3, n) * fila + (130 if total else 20) + (90 if remate else 0)
    D = 270
    R = 76

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        y_top = M + 130
        zona = max(3, n) * fila
        mx, my = M + 70, y_top + zona / 2 - D / 2 - 20
        ruta, nom = raza
        _pega(im, _redondo(ruta, D), mx, my, a0)
        _anillo_runas(d, mx + D / 2, my + D / 2, D / 2 + 10, 255 * a0, giro=dt * .25)
        _texto(d, (mx + D / 2, my + D + 52), nom.upper(), fuente("Bold Condensed", 50), HUESO, "mm", 255 * a0, track=3)
        sx = M + 70 + D + 260                                     # centro de las ranuras
        for j, (rp, nombre, efecto, i) in enumerate(piezas):
            if dt < mk[i]:
                continue
            u = _eo((dt - mk[i]) / .45)
            cy = y_top + fila * j + fila / 2 + (zona - n * fila) / 2
            # veta de oro medallón → ranura (curva) que se dibuja
            p0 = (mx + D / 2 + (D / 2 + 14) * .9, my + D / 2 + (cy - my - D / 2) * .25)
            p2 = (sx - R - 8, cy)
            p1 = ((p0[0] + p2[0]) / 2, cy)
            pts = _bez(p0, p1, p2)
            k = max(2, int(len(pts) * u))
            d.line(pts[:k], fill=ORO + (200,), width=5, joint="curve")
            if k < len(pts):
                x, y = pts[k - 1]
                d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 236, 170, 255))
            s = _pop(dt - mk[i], .45)
            d.ellipse((sx - R, cy - R, sx + R, cy + R), fill=(28, 22, 16, int(235 * u)))
            if rp and s > .05:
                ob = _libre(rp, int(R * 1.55 * s), int(R * 1.55 * s))
                _pega(im, ob, sx - ob.width / 2, cy - ob.height / 2, u)
            _anillo_runas(d, sx, cy, R + 6, 255 * u, giro=-dt * .5 + j)
            fx = sx + R + 40 + 30 * (1 - u)
            _texto(d, (fx, cy - 26), nombre.upper(), fuente("Bold Condensed", 56), HUESO, "lm", 255 * u, track=2)
            for q, ln in enumerate(_partir(d, efecto, fuente("SemiBold Condensed", 42), ancho - (fx - M) - 60)[:2]):
                _texto(d, (fx, cy + 30 + q * 46), ln, fuente("SemiBold Condensed", 42), ORO, "lm", 235 * u)
        if total and dt >= mk[total[2]]:
            v, unidad, i = total[:3]
            pre = total[3] if len(total) > 3 else ""
            u = _eo((dt - mk[i]) / .9)
            yt = y_top + zona + 62
            separador(d, M + ancho / 2, yt - 52, ancho * .38, 255 * min(1, u * 2))
            num = _cifra(v * u) if isinstance(v, (int, float)) else str(v)
            f = fuente("Bold Condensed", int(84 * (1 + .25 * (1 - _eo((dt - mk[i] - .9) / .3))) if dt - mk[i] > .9 else 84))
            txt = (pre + " " if pre else "") + num
            wt = d.textlength(txt, font=f)
            wu = d.textlength(" " + unidad.upper(), font=fuente("Bold Condensed", 48))
            x0 = M + ancho / 2 - (wt + wu) / 2
            _texto(d, (x0, yt), txt, f, ORO, "lm", 255 * min(1, u * 3))
            _texto(d, (x0 + wt, yt + 8), " " + unidad.upper(), fuente("Bold Condensed", 48), HUESO, "lm", 255 * min(1, u * 3), track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def suma_mal(titulo, piezas, debe, da, sello="ERROR DEL JUEGO", vmax=3.5, remate=None, ancho=1600):
    """EL ERROR DE SUMA: velocímetro de velocidad de ataque (×1 → ×vmax). Cada pieza [(etiqueta, sub, objetivo, i)] entra como
    placa a la izquierda y la aguja sube con resorte a su objetivo; debe = (valor, texto, i): marca fantasma punteada «LO JUSTO»;
    da = (valor, texto, i): la aguja se pasa de largo hasta la zona roja, el dial tiembla y cae el sello."""
    h = 640 + (90 if remate else 0)
    Rg = 300

    def ang(v):                                       # ×1 a la izquierda (180°) → ×vmax a la derecha (360°)
        return math.pi + math.pi * (v - 1) / (vmax - 1)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        cx, cy = M + ancho * .64, M + 140 + Rg + 40
        tiembla = 0.0
        if dt >= mk[da[2]]:
            tiembla = 7 * math.exp(-3 * (dt - mk[da[2]])) * math.sin(55 * (dt - mk[da[2]]))
        cx += tiembla
        # zona roja (más allá de lo justo) y arco base
        bb = (cx - Rg, cy - Rg, cx + Rg, cy + Rg)
        d.arc(bb, 180, 360, fill=(70, 62, 52, int(255 * a0)), width=30)
        ar = _eo((dt - mk[debe[2]]) / .5) if dt >= mk[debe[2]] else 0
        if ar > 0:
            d.arc(bb, math.degrees(ang(debe[0])), 360, fill=SANGRE + (int(200 * ar),), width=30)
        for k in range(int((vmax - 1) / .25) + 1):    # rayitas cada ×0,25, número cada ×0,5
            v = 1 + .25 * k
            t = ang(v)
            largo = 34 if k % 2 == 0 else 18
            col = SANGRE if (ar > .5 and v > debe[0] + 1e-6) else HUESO
            d.line((cx + (Rg - 22) * math.cos(t), cy + (Rg - 22) * math.sin(t),
                    cx + (Rg - 22 - largo) * math.cos(t), cy + (Rg - 22 - largo) * math.sin(t)), fill=col + (int(255 * a0),), width=4)
            if k % 2 == 0:
                _texto(d, (cx + (Rg - 90) * math.cos(t), cy + (Rg - 90) * math.sin(t)), "×" + _cifra(v, 1 if v % 1 else 0),
                       fuente("SemiBold Condensed", 34), col, "mm", 255 * a0)
        # marca fantasma de lo justo
        if ar > 0:
            t = ang(debe[0])
            for s0 in range(0, Rg + 40, 22):
                r0, r1 = s0, min(Rg + 40, s0 + 12)
                d.line((cx + r0 * math.cos(t), cy + r0 * math.sin(t), cx + r1 * math.cos(t), cy + r1 * math.sin(t)),
                       fill=ORO + (int(230 * ar),), width=5)
            fx, fy = cx + (Rg + 70) * math.cos(t), cy + (Rg + 70) * math.sin(t)
            _texto(d, (fx, fy), debe[1].upper(), fuente("Bold Condensed", 40), ORO, "mm", 255 * ar, track=2)
        # aguja: resorte hacia el último objetivo alcanzado
        v, prev = 1.0, 1.0
        objetivos = [(p[2], p[3]) for p in piezas] + [(da[0], da[2])]
        for obj, i in objetivos:
            if dt >= mk[i]:
                v = prev + (obj - prev) * _pop(dt - mk[i], .7)
                prev = obj
        t = ang(max(1.0, min(vmax + .05, v)))
        roja = dt >= mk[da[2]]
        col = SANGRE if roja else ORO
        d.line((cx - 34 * math.cos(t), cy - 34 * math.sin(t), cx + (Rg - 40) * math.cos(t), cy + (Rg - 40) * math.sin(t)),
               fill=col + (int(255 * a0),), width=12)
        d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=(40, 32, 22, int(255 * a0)), outline=col + (int(255 * a0),), width=5)
        lect = "×" + _cifra(max(1.0, v), 2)
        _texto(d, (cx, cy + 82), lect, fuente("Bold Condensed", 96 if roja else 78), col, "mm", 255 * a0)
        _texto(d, (cx, cy + 168), "VELOCIDAD DE ATAQUE", fuente("SemiBold Condensed", 30), GRIS, "mm", 255 * a0, track=4)
        # placas de las piezas a la izquierda
        for j, (et, sub, obj, i) in enumerate(piezas):
            if dt < mk[i]:
                continue
            u = _eo((dt - mk[i]) / .4)
            x, y = M + 50 - 40 * (1 - u), M + 170 + j * 150
            d.rounded_rectangle((x, y, x + 420, y + 120), 16, fill=(58, 44, 30, int(240 * u)), outline=ORO + (int(255 * u),), width=3)
            _texto(d, (x + 24, y + 40), et.upper(), fuente("Bold Condensed", 40), HUESO, "lm", 255 * u, track=2)
            _texto(d, (x + 24, y + 88), sub, fuente("SemiBold Condensed", 34), ORO, "lm", 255 * u)
            if j:
                _texto(d, (x + 210, y - 16), "+", fuente("Bold Condensed", 52), ORO, "mm", 255 * u)
        if roja:
            _texto(d, (M + 260, M + 170 + len(piezas) * 150 + 40), da[1].upper(), fuente("Bold Condensed", 52), SANGRE, "mm",
                   255 * _eo((dt - mk[da[2]]) / .3), track=2)
            # 19-dic: fuera del arco (tapaba ×2,5/×3), abajo a la derecha de la lectura
            _sello(im, cx + Rg * 1.13, cy + 100, sello.upper(), min(1.0, (dt - mk[da[2]] - .35) / .6) if dt - mk[da[2]] > .35 else 0,
                   tam=42, giro=-10)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def filtro(titulo, entrada, capas, unidad="DE DAÑO", remate=None, ancho=1240):
    """EL MURO: una lluvia de daño (puntos rojos) cae desde «entrada» y cada capa [(etiqueta, «−80 %», resultado, i)] es una reja
    que entra en su marca y deja pasar solo lo que sobrevive (el número de debajo corre al resultado). Lo último que cae, en oro."""
    n = len(capas)
    fila = 150
    h = 150 + 150 + n * fila + 40 + (90 if remate else 0)
    NP = 90

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        cx = M + ancho * .36
        y0 = M + 150
        _texto(d, (cx, y0 + 30), _cifra(entrada), fuente("Bold Condensed", 84), SANGRE, "mm", 255 * a0)
        _texto(d, (cx, y0 + 88), unidad.upper(), fuente("SemiBold Condensed", 30), GRIS, "mm", 255 * a0, track=4)
        top, bot = y0 + 150, y0 + 150 + n * fila
        activas = [k for k, c in enumerate(capas) if dt >= mk[c[3]]]
        # gotas: cada una cae en bucle; se corta en la primera reja activa que no la deja pasar
        for j in range(NP):
            fase = (j * 0.6180339 % 1)
            x = cx - 150 + (j * 97 % 300)
            y = top - 40 + ((dt * 260 + fase * (bot - top + 80)) % (bot - top + 80))
            vivo = True
            for k in activas:
                yk = top + k * fila + 20
                deja = max(1, round(NP * capas[k][2] / entrada)) if capas[k][2] > 0 else 0
                if y > yk and j >= deja:
                    vivo = False
                    break
            if not vivo:
                continue
            ultimo = activas and j < max(1, round(NP * capas[activas[-1]][2] / entrada)) and y > top + activas[-1] * fila + 20
            col = ORO if ultimo else SANGRE
            d.ellipse((x - 6, y - 9, x + 6, y + 9), fill=col + (int(220 * a0),))
        for k, (et, pct, res, i) in enumerate(capas):
            if dt < mk[i]:
                continue
            u = _eo((dt - mk[i]) / .4)
            yk = top + k * fila + 20
            w = 380 * u
            d.rectangle((cx - w, yk - 8, cx + w, yk + 8), fill=(120, 110, 96, int(255 * u)))
            for x in range(int(cx - w), int(cx + w), 30):                 # barrotes de la reja
                d.rectangle((x, yk - 22, x + 8, yk + 22), fill=(150, 140, 122, int(255 * u)))
            _texto(d, (cx + 430, yk - 22), et.upper(), fuente("Bold Condensed", 38), HUESO, "lm", 255 * u, track=2)
            _texto(d, (cx + 430, yk + 24), pct.replace("\u2212", "-"), fuente("Bold Condensed", 44), ORO, "lm", 255 * u)
            un = _eo((dt - mk[i] - .3) / .8) if dt - mk[i] > .3 else 0
            prev = capas[k - 1][2] if k else entrada
            val = prev + (res - prev) * un
            ult = k == n - 1
            _texto(d, (cx, yk + 88), _cifra(val), fuente("Bold Condensed", 70 if ult else 56), ORO if ult else SANGRE, "mm", 255 * u)
        _remate(d, M, ancho, h, remate, dt, mk, color=ORO)
        return _salida(im, dt)
    return fn


def recarga(titulo, base, pasos=(), ciclo=None, unidad="S", remate=None, ancho=1400):
    """LA ESPERA ENTRE GRITOS: anillo de recarga de `base` segundos. Cada paso [(etiqueta, fracción, i)] arranca su tajada del
    final del anillo (se apaga a gris y se cae) y el número del centro baja. ciclo = (dura, pausa, i): en su marca el anillo se
    parte en DURA (oro) y PAUSA (rojo) y una manecilla gira sin parar (la Furia que casi nunca se apaga)."""
    h = 620 + (90 if remate else 0)
    R = 220

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        cx, cy = M + 60 + R + 20, M + 150 + R + 10
        bb = (cx - R, cy - R, cx + R, cy + R)
        resto, val = 1.0, float(base)
        caidas = []
        for et, fr, i in pasos:
            if dt >= mk[i]:
                u = _eo((dt - mk[i]) / .6)
                caidas.append((resto - fr, resto, u, dt - mk[i]))
                resto -= fr * u
                val -= base * fr * u
        d.arc(bb, -90, 270, fill=(50, 44, 36, int(255 * a0)), width=36)
        if ciclo and dt >= mk[ciclo[2]]:
            du, pa, i = ciclo
            u = _eo((dt - mk[i]) / .5)
            tot = du + pa
            fin_d = -90 + 360 * du / tot * u
            d.arc(bb, -90, fin_d, fill=ORO + (255,), width=36)
            if u > .3:
                d.arc(bb, -90 + 360 * du / tot, 270, fill=SANGRE + (int(255 * min(1, (u - .3) * 2)),), width=36)
            t = math.radians(-90 + (360 * ((dt - mk[i]) / tot * 3) % 360))   # manecilla (×3 de velocidad)
            d.line((cx, cy, cx + (R - 30) * math.cos(t), cy + (R - 30) * math.sin(t)), fill=HUESO + (230,), width=6)
            d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=HUESO + (255,))
            _texto(d, (cx + R + 60, cy - 60), f"DURA {du} {unidad}".upper(), fuente("Bold Condensed", 62), ORO, "lm", 255 * u, track=2)
            _texto(d, (cx + R + 60, cy + 30), f"PAUSA {pa} {unidad}".upper(), fuente("Bold Condensed", 62), SANGRE, "lm", 255 * u, track=2)
        else:
            d.arc(bb, -90, -90 + 360 * resto, fill=ORO + (int(255 * a0),), width=36)
            for f0, f1, u, tt in caidas:                                # tajadas que se caen
                if u >= 1 and tt > 1.2:
                    continue
                cae = max(0.0, tt - .2) ** 2 * 900
                off = (0, cae)
                bb2 = (bb[0] + off[0], bb[1] + off[1], bb[2] + off[0], bb[3] + off[1])
                al = int(255 * max(0, 1 - max(0, tt - .4) / .8))
                d.arc(bb2, -90 + 360 * f0, -90 + 360 * f1, fill=(120, 116, 110, al), width=36)
            _texto(d, (cx, cy - 10), _cifra(max(0, val)), fuente("Bold Condensed", 120), ORO if pasos and resto < .999 else HUESO, "mm", 255 * a0)
            _texto(d, (cx, cy + 74), "SEGUNDOS", fuente("SemiBold Condensed", 32), GRIS, "mm", 255 * a0, track=5)
            for j, (et, fr, i) in enumerate(pasos):
                if dt < mk[i]:
                    continue
                u = _eo((dt - mk[i]) / .4)
                x, y = cx + R + 70 + 30 * (1 - u), M + 170 + j * 118
                d.rounded_rectangle((x, y, x + 150, y + 84), 14, fill=SANGRE + (int(235 * u),))
                _texto(d, (x + 75, y + 42), "-" + _cifra(fr * 100) + " %", fuente("Bold Condensed", 46), BLANCO, "mm", 255 * u)
                _texto(d, (x + 176, y + 42), et.upper(), fuente("Bold Condensed", 40), HUESO, "lm", 255 * u, track=2)
        _remate(d, M, ancho, h, remate, dt, mk, color=ORO)
        return _salida(im, dt)
    return fn


# ================================================================== tes_nivel_mal (24-dic-2026): 6 MG nuevos (R48)
def inerte(titulo, golpe, ruta=None, nivel=(15, 100), coste=None, i_sube=1, i_fin=2, remate=None, etiqueta="Destrucción", ancho=1560):
    """EL NÚMERO QUE NO SE MUEVE: la barra de la habilidad corre de nivel[0] a nivel[1] (marcas i_sube → i_fin) mientras el blanco
    recibe un proyectil tras otro y SIEMPRE salta la misma cifra (`golpe`), que se apila en una columna idéntica por cada impacto.
    coste = (antes, después, i): placa del precio en magia que sí baja."""
    h = 600 + (130 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        # --- barra de habilidad, arriba
        u = 0.0 if dt < mk[i_sube] else max(0.0, min(1.0, (dt - mk[i_sube]) / max(.6, mk[i_fin] - mk[i_sube])))
        niv = nivel[0] + (nivel[1] - nivel[0]) * u
        bx0, bx1, by = M + 90, M + ancho - 330, M + 170
        _texto(d, (bx0, by - 34), etiqueta.upper(), fuente("Bold Condensed", 44), HUESO, "lm", 255 * a0, track=3)
        d.rounded_rectangle((bx0, by, bx1, by + 34), 17, fill=(46, 40, 32, int(255 * a0)), outline=HUESO + (int(170 * a0),), width=2)
        xf = bx0 + (bx1 - bx0) * niv / 100
        d.rounded_rectangle((bx0 + 4, by + 4, max(bx0 + 34, xf), by + 30), 13, fill=ORO + (int(255 * a0),))
        if 0 < u < 1:                                                  # brillo en la punta mientras sube
            for r, al in ((34, 60), (22, 110), (12, 220)):
                d.ellipse((xf - r, by + 17 - r, xf + r, by + 17 + r), fill=(255, 226, 150, al))
        _texto(d, (bx1 + 40, by + 14), _cifra(niv), fuente("Bold Condensed", 120), ORO, "lm", 255 * a0)
        # --- blanco que recibe proyectiles (columna izquierda)
        tx, ty = M + 330, M + 420
        per = .62
        k = int(max(0, dt - .5) / per)
        f = (max(0, dt - .5) % per) / per
        if dt > .5:
            for q in range(7):                                         # estela del proyectil
                p = max(0.0, min(1.0, f / .55) - q * .035)
                if f < .55:
                    px, py = M + 70 + (tx - 60 - M - 70) * p, ty + 30 - 30 * math.sin(math.pi * p)
                    r = 20 - q * 2.4
                    d.ellipse((px - r, py - r, px + r, py + r), fill=((255, 214, 120), (255, 150, 50), (226, 84, 24))[min(2, q // 2)] + (255 - q * 30,))
        golpe_t = (f - .55) if f >= .55 else -1
        sac = 9 * math.sin(golpe_t * 60) * (1 - golpe_t / .45) if golpe_t >= 0 and dt > .5 else 0
        if ruta:
            ob = _libre(ruta, 210, 250)
            _pega(im, ob, tx + sac - ob.width / 2, ty - ob.height / 2, a0)
        else:
            for r, c in ((100, (92, 70, 46)), (72, HUESO), (46, SANGRE), (18, HUESO)):
                d.ellipse((tx + sac - r, ty - r, tx + sac + r, ty + r), fill=tuple(c) + (int(255 * a0),))
        if golpe_t >= 0 and dt > .5:
            for q in range(9):
                an = q * .7 + k
                rr = 40 + golpe_t * 190
                d.ellipse((tx - 20 + rr * math.cos(an) - 6, ty + rr * math.sin(an) - 6, tx - 14 + rr * math.cos(an) + 6,
                           ty + rr * math.sin(an) + 6), fill=(255, 170, 70, int(255 * (1 - golpe_t / .45))))
        # --- la cifra: idéntica, impacto tras impacto (las columnas entran por la derecha del blanco)
        n = k + (1 if golpe_t >= 0 and dt > .5 else 0)
        x0, paso, base = M + 560, 104, M + 540
        cab = 8 if not coste else 5
        ver = [q for q in range(max(0, n - cab), n)]
        for j, q in enumerate(ver):
            nuevo = q == n - 1
            s = _pop((golpe_t * per) if nuevo and golpe_t >= 0 else 9, .3)
            x = x0 + j * paso
            alto = 170 * min(1.0, s)
            d.rounded_rectangle((x, base - alto, x + 78, base), 8, fill=(150, 52, 28, 255) if not nuevo else (222, 92, 34, 255))
            _texto(d, (x + 39, base - alto - 34), _cifra(golpe), fuente("Bold Condensed", 58), HUESO, "mm", 255)
        if n:
            xr = x0 + cab * paso - 20
            for x in range(int(x0 - 14), int(xr), 22):                  # la raya que nadie pasa
                d.line((x, base - 170, x + 12, base - 170), fill=ORO + (255,), width=4)
            _texto(d, (x0, base + 34), "DAÑO DE CADA GOLPE", fuente("SemiBold Condensed", 32), HUESO, "lm", 255 * a0, track=4)
        if coste and dt >= mk[coste[2]]:
            v = _eo((dt - mk[coste[2]]) / .5)
            cxp = M + ancho - 210
            d.rounded_rectangle((cxp - 150, M + 300, cxp + 150, M + 545), 20, fill=(24, 42, 70, int(245 * v)), outline=(120, 170, 230, int(255 * v)), width=4)
            _texto(d, (cxp, M + 340), "COSTE EN MAGIA", fuente("SemiBold Condensed", 34), HUESO, "mm", 255 * v, track=2)
            w2 = _eo((dt - mk[coste[2]] - .3) / .8) if dt - mk[coste[2]] > .3 else 0
            _texto(d, (cxp, M + 430), _cifra(coste[0] + (coste[1] - coste[0]) * w2), fuente("Bold Condensed", 118), (150, 200, 255), "mm", 255 * v)
            _texto(d, (cxp, M + 512), "ESTO SÍ BAJA", fuente("Bold Condensed", 38), ORO, "mm", 255 * v * min(1, w2 * 2), track=2)
        if remate and dt >= mk[remate[1]]:                              # base opaca: un subtítulo del juego no se cuela tras el remate
            d.rounded_rectangle((M + ancho * .16, M + h - 88, M + ancho * .84, M + h - 10), 24, fill=(8, 8, 10, 255))
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def _plato(d, x, y, r, a=255):
    d.ellipse((x - r, y - r * .30, x + r, y + r * .30), fill=(96, 102, 108, a), outline=(206, 212, 216, a), width=3)
    d.ellipse((x - r * .62, y - r * .17, x + r * .62, y + r * .15), fill=(140, 148, 154, a))


def monton(titulo, n, objeto="platos", unidad="ventas", i_todo=0, i_uno=1, i_fin=2, remate=None, ancho=1560):
    """TODO DE GOLPE CONTRA UNO A UNO: a la izquierda una pila de n platos cae entera y el contador marca 1; a la derecha los
    platos pasan de uno en uno y el contador corre hasta n."""
    h = 700 + (90 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        cols = ((M + ancho * .27, "TODOS JUNTOS", SANGRE), (M + ancho * .73, "DE UNO EN UNO", ORO))
        d.line((M + ancho / 2, M + 130, M + ancho / 2, M + 610), fill=HUESO + (int(120 * a0),), width=2)
        base = M + 450
        for c, (cx, rot, col) in enumerate(cols):
            i = (i_todo, i_uno)[c]
            v = _eo((dt - mk[i]) / .35) if dt >= mk[i] else 0
            if v <= 0:
                continue
            _texto(d, (cx, M + 140), rot, fuente("Bold Condensed", 52), HUESO, "mm", 255 * v, track=3)
            # mostrador
            d.rounded_rectangle((cx - 280, base + 14, cx + 280, base + 40), 8, fill=(104, 74, 44, int(255 * v)), outline=(166, 124, 78, int(255 * v)), width=3)
            if c == 0:
                cae = min(1.0, (dt - mk[i]) / .55)
                y0 = base - 340 * (1 - cae * cae)
                tamb = 5 * math.sin((dt - mk[i]) * 34) * math.exp(-4 * max(0, dt - mk[i] - .55)) if cae >= 1 else 0
                m = 24
                for q in range(m):
                    yq = y0 - q * 9.2
                    if yq > M + 205:                                    # la pila entra desde el rótulo, no por fuera del panel
                        _plato(d, cx + tamb * q / m * 2, yq, 118, int(255 * v))
                if y0 - m * 9.2 > M + 175:
                    _texto(d, (cx + 205, base - 110), f"{n}", fuente("Bold Condensed", 84), HUESO, "mm", 255 * v)
                    _texto(d, (cx + 205, base - 54), objeto.upper(), fuente("SemiBold Condensed", 34), HUESO, "mm", 255 * v, track=2)
                val = 1 if cae >= 1 else 0
                late = _pop(dt - mk[i] - .55, .35) if cae >= 1 else 0
            else:
                u = max(0.0, min(1.0, (dt - mk[i] - .2) / max(.8, mk[i_fin] - mk[i] - .2)))
                val = int(round(n * u))
                fl = (dt * 7) % 1
                for q in range(5):                                       # cinta de platos sobre el mostrador
                    p = (q + fl) / 5
                    if u < 1 or p > .5:
                        _plato(d, cx - 250 + 500 * p, base - 6, 46, int(255 * v * min(1, 5 * p, 5 * (1 - p))))
                for q in range(int(24 * u)):                              # la pila vendida, del otro lado
                    _plato(d, cx + 205, base - 26 - q * 9.2, 60, int(255 * v))
                late = 1 + .06 * math.sin(dt * 40) if 0 < u < 1 else 1
            y = base + 118
            f = fuente("Bold Condensed", max(8, int(132 * (late if val else .001) or 8)))
            if val:
                _texto(d, (cx, y), f"{val}", f, col, "mm", 255 * v)
            _texto(d, (cx, y + 82), ("venta que cuenta" if c == 0 else unidad + " que cuentan").upper(), fuente("SemiBold Condensed", 36), HUESO, "mm", 255 * v, track=3)
        _remate(d, M, ancho, h, remate, dt, mk, color=ORO)
        return _salida(im, dt)
    return fn


def esfuerzo(titulo, izq, der, veces, i_trabajo=1, i_premio=0, remate=None, ancho=1600):
    """TRABAJO CONTRA PREMIO: dos subidas de nivel cara a cara. izq/der = (rótulo, premio). En i_premio crecen las monedas del
    premio; en i_trabajo caen los bloques de piedra del uso: 1 a la izquierda, `veces` a la derecha (se apilan en muralla)."""
    h = 640 + (90 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        base = M + 480
        for c, (rot, premio) in enumerate((izq, der)):
            x0 = M + 70 + c * (ancho * .42)
            w = ancho * (.36 if c == 0 else .50)
            _texto(d, (x0, M + 140), rot.upper(), fuente("Bold Condensed", 60), HUESO, "lm", 255 * a0, track=2)
            d.line((x0, base + 4, x0 + w, base + 4), fill=(166, 124, 78, int(255 * a0)), width=6)
            m = 1 if c == 0 else veces
            if dt >= mk[i_trabajo]:
                t = dt - mk[i_trabajo]
                cols, bw, bh = 7, 66, 50
                for q in range(m):
                    tq = t - q * (1.5 / max(8, m))
                    if tq <= 0:
                        continue
                    f, k = divmod(q, cols)
                    cae = min(1.0, tq / .25)
                    x = x0 + 14 + k * (bw + 4) + (bw / 2 if f % 2 else 0)
                    y = base - (f + 1) * (bh + 3) - 220 * (1 - cae * cae)
                    g = 108 + (q * 37 % 34)
                    d.rounded_rectangle((x, y, x + bw, y + bh), 7, fill=(g, g - 6, g - 16, 255), outline=(48, 44, 38, 255), width=3)
                    d.line((x + 8, y + 8, x + bw - 14, y + 8), fill=(g + 46, g + 42, g + 30, 255), width=3)
                visto = sum(1 for q in range(m) if t > q * (1.5 / max(8, m)))
                xt = x0 + (120 if c == 0 else 560)
                _texto(d, (xt, base - 100), "×" + str(visto), fuente("Bold Condensed", 130), SANGRE if c else HUESO, "lm", 255)
                _texto(d, (xt, base - 24), "DE USO", fuente("SemiBold Condensed", 38), HUESO, "lm", 255, track=3)
            if dt >= mk[i_premio]:
                u = _eo((dt - mk[i_premio] - c * .5) / .6) if dt - mk[i_premio] > c * .5 else 0
                if u > 0:
                    _monedas(d, x0 + 40, base + 86, max(1, int(premio / 16 * u + .5)), int(255 * u), r=26)
                    _texto(d, (x0 + 90, base + 68), "+" + _cifra(premio * u), fuente("Bold Condensed", 88), ORO, "lm", 255 * u)
                    _texto(d, (x0 + 250, base + 74), "para tu nivel".upper(), fuente("SemiBold Condensed", 36), HUESO, "lm", 255 * u, track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def clases(titulo, n=5, usadas=0, i_quema=1, remate=None, ancho=1400):
    """LAS CLASES QUE NO SE GUARDAN: n velas (una por clase pagada) encendidas; en i_quema subes de nivel, un golpe de viento las
    apaga de izquierda a derecha y entran n nuevas en la fila de abajo: siguen siendo n, nunca 2n."""
    h = 560 + (90 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        base = M + 440
        t = dt - mk[i_quema]
        paso = (ancho - 200) / n
        vivas = 0
        for q in range(n):
            s = _pop(dt - .15 - q * .1, .35)
            if s <= .02:
                continue
            x = M + 100 + paso * (q + .5)
            alto = 190 * min(1.05, s)
            ap = t - q * .16                                          # segundos desde que el viento llega a esta vela
            viva = ap < 0
            vivas += viva
            d.ellipse((x - 74, base - 12, x + 74, base + 22), fill=(92, 72, 44, 255), outline=(180, 146, 92, 255), width=3)
            d.rounded_rectangle((x - 34, base - alto, x + 34, base + 4), 10, fill=(228, 214, 178, 255) if viva else (120, 114, 102, 255))
            if alto > 34:                                              # recién nacida mide ~4 px: el brillo quedaba invertido
                d.rounded_rectangle((x + 10, base - alto + 8, x + 26, base - 6), 7, fill=(198, 180, 142, 255) if viva else (92, 88, 80, 255))
            d.line((x, base - alto, x, base - alto - 16), fill=(30, 26, 22, 255), width=5)
            if viva:
                w = 4 * math.sin(dt * 9 + q * 1.7)
                y = base - alto - 14
                for r, al in ((74, 34), (52, 60)):
                    d.ellipse((x - r, y - 34 - r, x + r, y - 34 + r), fill=(255, 190, 90, al))
                d.polygon([(x - 17, y - 18), (x + w, y - 82), (x + 17, y - 18), (x, y + 2)], fill=(255, 176, 60, 255))
                d.ellipse((x - 17, y - 34, x + 17, y + 2), fill=(255, 176, 60, 255))
                d.ellipse((x - 8, y - 26, x + 8, y - 2), fill=(255, 244, 196, 255))
            elif ap < 2.2:                                              # humo que sube
                for r in range(6):
                    p = max(0, ap - r * .07)
                    yy = base - alto - 18 - p * 95
                    xx = x + 16 * math.sin(p * 5 + r + q) + p * 26
                    rr = 7 + p * 13
                    d.ellipse((xx - rr, yy - rr, xx + rr, yy + rr), fill=(200, 200, 200, int(max(0, 110 - p * 50))))
            _texto(d, (x, base + 56), f"CLASE {q + 1}", fuente("SemiBold Condensed", 34), HUESO if viva else GRIS, "mm", 255 * min(1, s), track=2)
        if t < 0:
            _texto(d, (M + ancho / 2, base + 104), "PAGADAS CON ORO, UNA A UNA", fuente("SemiBold Condensed", 36), ORO, "mm", 255 * _eo(dt / .6), track=3)
        else:
            _texto(d, (M + ancho / 2, base + 104), "SUBISTE DE NIVEL: PERDIDAS", fuente("Bold Condensed", 48), (255, 96, 80), "mm", 255 * _eo(t / .4), track=3)
        _remate(d, M, ancho, h, remate, dt, mk, color=ORO)
        return _salida(im, dt)
    return fn


def solo_base(titulo, ruta, nombre, base, extras, i_corte, remate=None, ancho=1560):
    """LO QUE CUENTA PARA APRENDER: la barra del golpe crece con cada mejora [(etiqueta, valor, i)] apilada sobre el daño base;
    en i_corte cae la cuchilla y todo lo añadido se desprende: la experiencia sale solo del tramo de fábrica."""
    h = 560 + (90 if remate else 0)
    total = base + sum(e[1] for e in extras)
    COL = ((124, 160, 206), (222, 104, 40), (150, 112, 190), (96, 160, 110))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        ob = _libre(ruta, 620, 190)
        _pega(im, ob, M + ancho / 2 - ob.width / 2, M + 118 + 6 * math.sin(dt * 1.6), a0)
        x0, W, y, H = M + 80, ancho - 160, M + 350, 92
        t = dt - mk[i_corte]
        wb = W * base / total
        cae = max(0.0, t - .3)
        x = x0 + wb
        for j, (et, v, i) in enumerate(extras):
            w = W * v / total
            if dt >= mk[i]:
                u = _eo((dt - mk[i]) / .4)
                dy = 760 * cae * cae * (1 + j * .2) if t > .3 else 0
                al = int(255 * max(0, 1 - cae * 1.1))
                if al > 0:
                    ww = w * u
                    d.rounded_rectangle((x + 3, y + dy, x + max(8, ww) - 3, y + H + dy), 10, fill=COL[j % 4] + (al,))
                    if u > .7:
                        _texto(d, (x + ww / 2, y + H / 2 + dy), et.upper(), fuente("Bold Condensed", 38), BLANCO, "mm", al, track=1)
            x += w
        d.rounded_rectangle((x0, y, x0 + wb * a0, y + H), 10, fill=ORO + (255,))
        if a0 > .8:
            f = fuente("Bold Condensed", 40)
            d.text((x0 + wb / 2, y + H / 2), "DAÑO BASE", font=f, fill=(34, 26, 14, 255), anchor="mm")
        if t >= 0:                                                       # la cuchilla
            yc = y - 160 + 262 * min(1.0, (t / .3) ** 2)
            xc = x0 + wb + 1
            d.polygon([(xc - 7, y - 150), (xc + 7, y - 150), (xc + 7, yc - 26), (xc, yc), (xc - 7, yc - 26)], fill=(236, 236, 236, 255))
            v = _eo((t - .4) / .4) if t > .4 else 0
            _texto(d, (x0, y + H + 52), "ESTO ES LO QUE ENSEÑA", fuente("Bold Condensed", 50), ORO, "lm", 255 * v, track=2)
            _texto(d, (x0 + wb + 40, y + H / 2), "EXPERIENCIA EXTRA: 0", fuente("Bold Condensed", 62), HUESO, "lm", 255 * (_eo((t - .9) / .4) if t > .9 else 0), track=2)
        else:
            _texto(d, (x0, y + H + 52), nombre.upper(), fuente("SemiBold Condensed", 40), HUESO, "lm", 255 * a0, track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def relleno(titulo, i_sube=1, queda=(.04, .22, .12), extra=None, remate=None, ancho=1500):
    """LA POCIÓN GUARDADA: las tres barras del juego (salud, magia, aguante) casi vacías, la salud latiendo; en i_sube suena el
    nivel, un aro de luz cruza el panel y las tres se llenan de golpe. extra = (texto, i): «+10 de salud»."""
    h = 500 + (90 if remate else 0)
    B = (("SALUD", (196, 38, 30)), ("MAGIA", (52, 96, 190)), ("AGUANTE", (58, 146, 74)))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        t = dt - mk[i_sube]
        for j, (rot, col) in enumerate(B):
            y = M + 150 + j * 116
            x0, x1 = M + 330, M + ancho - 90
            u = _eo((t - .15 - j * .12) / .5) if t > .15 + j * .12 else 0
            late = (.65 + .35 * abs(math.sin(dt * 5))) if (j == 0 and t < 0) else 1
            _texto(d, (x0 - 34, y + 30), rot, fuente("Bold Condensed", 54), HUESO if j or t >= 0 else (255, 110, 96), "rm", 255 * a0 * late, track=2)
            d.polygon([(x0 - 14, y + 30), (x0 + 12, y), (x1 - 12, y), (x1 + 14, y + 30), (x1 - 12, y + 60), (x0 + 12, y + 60)],
                      fill=(20, 18, 18, int(255 * a0)), outline=(196, 188, 170, int(255 * a0)))
            v = queda[j] + (1 - queda[j]) * u
            xf = x0 + 8 + (x1 - x0 - 16) * v
            c = tuple(min(255, int(k + 70 * max(0, 1 - abs(t - .5) * 2))) for k in col) if t > 0 else col
            d.rectangle((x0 + 8, y + 10, xf, y + 50), fill=c + (int(255 * a0 * late),))
            d.rectangle((x0 + 8, y + 12, xf, y + 22), fill=tuple(min(255, k + 60) for k in c) + (int(200 * a0 * late),))
        if 0 <= t < 1.1:
            r = 80 + 1100 * _eo(t / 1.1)
            cx, cy = M + ancho / 2, M + 300
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(capa).ellipse((cx - r, cy - r * .5, cx + r, cy + r * .5), outline=(255, 226, 150, int(230 * (1 - t / 1.1))), width=16)
            capa.putalpha(ImageChops.multiply(capa.getchannel("A"), im.getchannel("A")))
            im.alpha_composite(capa)
            d = ImageDraw.Draw(im)
        if extra and dt >= mk[extra[1]]:
            s = _pop(dt - mk[extra[1]], .35)
            _texto(d, (M + ancho - 110, M + 180), extra[0].upper(), fuente("Bold Condensed", max(8, int(50 * s))), BLANCO, "rm", 255, track=2)
        _remate(d, M, ancho, h, remate, dt, mk, color=ORO)
        return _salida(im, dt)
    return fn


# ================================================================== tes_seguidores_nunca (25-dic-2026): 8 MG nuevos (R48)
def tope_seguidor(numero, nombre, retrato, tope, nota=None, fijo=False, maximo=100, ancho=640):
    """LA FICHA DEL SEGUIDOR (firma del video, una por puesto): cara en medallón, nombre y una vara de nivel que sube y CHOCA con su
    tope (barra roja); tope=None = «SIN TOPE» y la vara no para. fijo=True = no sube nunca (la vara nace ya parada)."""
    D, h = 176, 236

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .35)
        cx, cy = M + 30 + D / 2, M + h / 2
        _pega(im, _cara(retrato, D, (.5, .5, 1.0)), cx - D / 2, cy - D / 2, a0)
        d.ellipse((cx - D / 2 - 5, cy - D / 2 - 5, cx + D / 2 + 5, cy + D / 2 + 5), outline=ORO + (int(255 * a0),), width=5)
        d.ellipse((cx - D / 2 - 14, cy - D / 2 - 14, cx - D / 2 + 50, cy - D / 2 + 50), fill=(20, 16, 12, 255), outline=ORO + (255,), width=3)
        _texto(d, (cx - D / 2 + 18, cy - D / 2 + 19), str(numero), fuente("Bold Condensed", 42), BLANCO, "mm", 255 * a0)
        x0, x1 = M + D + 64, M + ancho - 34
        tam = 46
        while _ancho_track(d, nombre.upper(), fuente("Bold Condensed", tam), 2) > x1 - x0 and tam > 26:
            tam -= 2
        _texto(d, (x0, M + 50), nombre.upper(), fuente("Bold Condensed", tam), BLANCO, "lm", 255 * a0, track=2)
        W, y = x1 - x0, M + 108
        lim = maximo if tope is None else tope
        u = 1.0 if fijo else _eo((dt - .45) / 1.1) if dt > .45 else 0
        v = lim * u
        d.rounded_rectangle((x0, y, x1, y + 26), 6, fill=(38, 34, 30, 255), outline=(150, 140, 120, 255), width=2)
        for k in range(1, 10):
            xk = x0 + W * k / 10
            d.line((xk, y + 18, xk, y + 25), fill=(120, 112, 98, 255), width=2)
        d.rounded_rectangle((x0 + 3, y + 3, x0 + max(8, W * v / maximo - 3), y + 23), 4, fill=ORO + (255,))
        t = dt - (.45 if fijo else 1.35)
        if tope is not None and t > 0:
            s = _pop(t, .3)
            xt = x0 + W * tope / maximo
            alto = 22 * s
            d.rectangle((xt - 5, y - alto, xt + 5, y + 26 + alto * .6), fill=SANGRE + (255,))
        etq = "SIN TOPE" if tope is None else ("NIVEL FIJO " if fijo else "TOPE: NIVEL ") + str(int(round(v if not fijo else tope)))
        _texto(d, (x0, y + 72), etq, fuente("Bold Condensed", 50), ORO if tope is None else SANGRE if t > 0 else HUESO, "lm",
               255 * _eo((dt - .3) / .3) if dt > .3 else 0, track=2)
        return _salida(im, dt)
    return fn


def _rasgado(im, k, hueco, giro):
    """Parte una imagen RGBA por una línea vertical dentada en x = k·w; devuelve las dos mitades (izq, der) ya giradas."""
    w, h = im.size
    pts = [(int(w * k + (12 if q % 2 else -12)), int(h * q / 14)) for q in range(15)]
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).polygon([(0, 0)] + pts + [(0, h)], fill=255)
    a = im.getchannel("A")
    izq, der = im.copy(), im.copy()
    izq.putalpha(ImageChops.multiply(a, m))
    der.putalpha(ImageChops.multiply(a, ImageChops.invert(m)))
    return izq.rotate(giro, resample=Image.BICUBIC, expand=True), der.rotate(-giro, resample=Image.BICUBIC, expand=True)


def cartel(retrato, lema, precio, izq, der, i_firma=0, i_rasga=1, i_cero=2, cero="CERO HECHIZOS DE ATAQUE", ancho=1300, escala=1.22):
    """EL ANUNCIO DEL MERCENARIO: papel clavado en la pared con su cara, el lema y las dos cosas que vende (izq, der); en i_firma se
    paga (monedas que caen), en i_rasga la mitad de `der` se arranca y cae, y en i_cero queda el hueco con lo que de verdad había."""
    h, PAP, TINTA = 740, (226, 210, 172), (48, 34, 22)
    guard = {}

    def papel():
        if "p" not in guard:
            W, H = 980, 610
            p = Image.new("RGBA", (W, H), PAP + (255,))
            rng = np.random.default_rng(7)
            a = np.array(p).astype(np.float32)
            r = np.array(Image.fromarray((rng.random((H // 10, W // 10)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32)
            a[..., :3] += (r[..., None] - 128) * .16
            yy, xx = np.mgrid[0:H, 0:W]
            borde = np.minimum.reduce([xx, yy, W - 1 - xx, H - 1 - yy]) / 60.0
            a[..., :3] *= (.72 + .28 * np.clip(borde, 0, 1))[..., None]
            p = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
            d = ImageDraw.Draw(p)
            _tx = lambda xy, s, f, c=TINTA: d.text(xy, s, font=f, fill=c + (255,), anchor="mm")  # noqa: E731
            _tx((W / 2, 58), "SE ALQUILA MERCENARIO", fuente("Bold Condensed", 66))
            d.line((90, 100, W - 90, 100), fill=TINTA + (255,), width=5)
            c = _cara(retrato, 250, (.5, .5, 1.0))
            p.alpha_composite(c, (W // 2 - 125, 122))
            d.ellipse((W / 2 - 129, 118, W / 2 + 129, 376), outline=TINTA + (255,), width=6)
            _tx((W / 2, 418), lema.upper(), fuente("Bold Condensed", 60), (150, 30, 22))
            d.line((W / 2, 456, W / 2, H - 24), fill=TINTA + (120,), width=3)
            _tx((W * .25, 506), izq.upper(), fuente("Bold Condensed", 82))
            _tx((W * .75, 506), der.upper(), fuente("Bold Condensed", 82))
            _tx((W * .25, 568), "INCLUIDA", fuente("SemiBold Condensed", 36))
            _tx((W * .75, 568), "INCLUIDA", fuente("SemiBold Condensed", 36))
            guard["p"] = p
        return guard["p"]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        M = 60
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        p = papel()
        px, py = (im.width - p.width) // 2, 70
        t = dt - mk[i_rasga]
        bal = 1.2 * math.sin(dt * 1.7) * math.exp(-dt * .5)
        if t <= 0:
            q = p.rotate(bal, resample=Image.BICUBIC, expand=True)
            sm = Image.new("RGBA", q.size, (0, 0, 0, 0))
            sm.putalpha(q.getchannel("A").point(lambda v: int(v * .55)).filter(ImageFilter.GaussianBlur(14)))
            im.alpha_composite(sm, (px + 12, py + 18))
            im.alpha_composite(q, (px - (q.width - p.width) // 2, max(0, py - (q.height - p.height) // 2)))
        else:
            cae = max(0.0, t - .25)
            i_, d_ = _rasgado(p, .5, 0, 2.0 * _eo(t / .4))
            im.alpha_composite(i_, (px - 10 - (i_.width - p.width) // 2, max(0, py - (i_.height - p.height) // 2)))
            y2 = py + 620 * cae * cae * 1.6
            if y2 < im.height - 4 and cae < .75:
                g = d_.rotate(-34 * cae, resample=Image.BICUBIC, expand=True)
                al = max(0.0, 1 - max(0, cae - .12) / .22)
                x2 = int(px + 30 * _eo(t / .3) + 60 * cae - (g.width - p.width) // 2)
                y3 = int(y2 - (g.height - p.height) // 2)
                caja = (max(0, -x2), max(0, -y3), min(g.width, im.width - x2), min(g.height, im.height - y3))
                if caja[2] > caja[0] and caja[3] > caja[1]:
                    _pega(im, g.crop(caja), x2 + caja[0], y3 + caja[1], al)
            if dt >= mk[i_cero]:
                s = _pop(dt - mk[i_cero], .4)
                ln = _partir(d, cero.upper(), fuente("Bold Condensed", 76), 430)
                hx = px + p.width * .5 + 34
                d.rounded_rectangle((hx, py + 150, hx + 470, py + 190 + 92 * len(ln)), 18, fill=(10, 8, 8, 240), outline=SANGRE + (255,), width=5)
                for j, l in enumerate(ln):
                    _texto(d, (hx + 235, py + 214 + 92 * j), l, fuente("Bold Condensed", max(8, int(76 * s))), BLANCO if j else SANGRE, "mm", 255, track=2)
        d.ellipse((im.width / 2 - 16 - (0 if t <= 0 else 60), py + 6, im.width / 2 + 16 - (0 if t <= 0 else 60), py + 38), fill=(92, 88, 82, 255), outline=(30, 28, 26, 255), width=3)
        if dt >= mk[i_firma]:                                              # el precio: moneda-placa que cae y sella el trato
            u = _eo((dt - mk[i_firma]) / .35)
            y = py + 250 - 260 * (1 - u)
            x = px + 130
            _monedas(d, x, y + 60, 9, int(255 * u), r=54)
            d.rounded_rectangle((x - 116, y + 74, x + 116, y + 148), 12, fill=(16, 12, 10, 245), outline=ORO + (255,), width=4)
            _texto(d, (x, y + 112), precio.upper(), fuente("Bold Condensed", 54), ORO, "mm", 255 * u, track=2)
        im = im.resize((int(im.width * escala), int(im.height * escala)), Image.LANCZOS)
        return _salida(im, dt)
    return fn


def grimorio(titulo, ruta, escuela, i_abre=0, i_cuenta=1, n=6, remate=None, ancho=1500):
    """EL LIBRO VACÍO: el menú de magia del seguidor: la escuela brilla (es su mejor habilidad), y al abrir la lista los renglones se
    pasan de página uno tras otro y todos salen en blanco; el contador de hechizos se queda en 0."""
    h = 620 + (80 if remate else 0)
    PAG, TINTA = (222, 208, 174), (58, 42, 28)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cx, y0, W, H = M + ancho * .5, M + 116, 560, 440
        u = _eo((dt - mk[i_abre]) / .6) if dt > mk[i_abre] else 0
        w = 40 + (W - 40) * u
        d.rounded_rectangle((cx - w - 16, y0 - 12, cx + w + 16, y0 + H + 14), 14, fill=(74, 40, 26, 255), outline=(30, 16, 10, 255), width=4)
        d.polygon([(cx, y0 + 12), (cx - w, y0), (cx - w, y0 + H), (cx, y0 + H - 4)], fill=PAG + (255,))
        d.polygon([(cx, y0 + 12), (cx + w, y0), (cx + w, y0 + H), (cx, y0 + H - 4)], fill=tuple(k - 10 for k in PAG) + (255,))
        for k in range(9, -1, -1):                                             # sombra del lomo (color opaco: aquí el alfa sustituye)
            q = .55 + .045 * k
            for sg in (-1, 1):
                d.line((cx + sg * k * 5, y0 + 12, cx + sg * k * 5, y0 + H - 4), fill=tuple(int(v * q) for v in PAG) + (255,), width=6)
        if u > .85:
            ob = _libre(ruta, 300, 210)
            ob = Image.merge("RGBA", [Image.new("L", ob.size, v) for v in (150, 44, 20)] + [ob.getchannel("A")])   # tinta, no blanco sobre papel
            _pega(im, ob, cx - W / 2 - ob.width / 2, y0 + 54 + 4 * math.sin(dt * 2), (u - .85) / .15)
            d.text((cx - W / 2, y0 + 300), escuela.upper(), font=fuente("Bold Condensed", 68), fill=TINTA + (255,), anchor="mm")
            d.text((cx - W / 2, y0 + 360), "SU MEJOR HABILIDAD", font=fuente("SemiBold Condensed", 38), fill=(120, 60, 24, 255), anchor="mm")
            t = dt - mk[i_abre] - .7
            for q in range(n):
                y = y0 + 58 + q * 44
                d.line((cx + 50, y + 18, cx + W - 40, y + 18), fill=TINTA + (150,), width=3)
                if t > q * .16:
                    d.text((cx + 58, y), f"{q + 1}.", font=fuente("SemiBold Condensed", 34), fill=TINTA + (255,), anchor="lm")
            if dt >= mk[i_cuenta]:
                s = _pop(dt - mk[i_cuenta], .4)
                d.text((cx + W / 2, y0 + 372), "0 HECHIZOS", font=fuente("Bold Condensed", max(8, int(86 * s))), fill=(168, 26, 20, 255), anchor="mm")
            paso = (t / .9) % 1.0                                              # la página que pasa
            if 0 < t < 2.7:
                x = cx + W * math.cos(math.pi * paso)
                al = 26 * math.sin(math.pi * paso)
                d.polygon([(cx, y0 + 12), (x, y0 - al), (x, y0 + H - al * .4), (cx, y0 + H - 4)], fill=(236, 224, 194, 236), outline=(150, 124, 84, 255))
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def borrado(titulo, retrato, nombre, objetos, i_borra=1, remate=None, ancho=1420):
    """EL INVENTARIO QUE SE REINICIA: medallón del seguidor y sus casillas llenas con TUS cosas [(ruta, nombre)]; en i_borra un barrido
    recorre la rejilla y cada objeto se deshace en ceniza que cae; queda la casilla vacía y el contador baja a 0."""
    cols = min(4, max(3, (len(objetos) + 1) // 2))
    fil = math.ceil(len(objetos) / cols)
    C, S = 236, 250
    h = 130 + fil * S + 40 + (90 if remate else 0)
    rng = np.random.default_rng(3)
    part = rng.random((len(objetos), 90, 4))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        D = 280
        cx, cy = M + 230, M + 130 + fil * S / 2 - 40
        _pega(im, _cara(retrato, D, (.5, .5, 1.0)), cx - D / 2, cy - D / 2, a0)
        d.ellipse((cx - D / 2 - 5, cy - D / 2 - 5, cx + D / 2 + 5, cy + D / 2 + 5), outline=ORO + (int(255 * a0),), width=6)
        _texto(d, (cx, cy + D / 2 + 44), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", 255 * a0, track=2)
        gx = M + ancho - 60 - cols * S
        t, quedan = dt - mk[i_borra], len(objetos)
        for q, (ruta, nom) in enumerate(objetos):
            f, c = divmod(q, cols)
            x, y = gx + c * S, M + 118 + f * S
            s = _eo((dt - .15 - q * .07) / .3) if dt > .15 + q * .07 else 0
            d.rounded_rectangle((x, y, x + C, y + C), 12, fill=(104, 96, 84, int(255 * s)), outline=(206, 190, 150, int(255 * s)), width=4)
            d.rounded_rectangle((x + 4, y + C - 54, x + C - 4, y + C - 4), 9, fill=(20, 17, 15, int(255 * s)))
            tq = t - q * .13
            viva = max(0.0, 1 - max(0, tq) / .45)
            if viva > 0:
                ob = _libre(ruta, C - 60, C - 84)
                if tq > 0:
                    ob = ob.crop((0, int(ob.height * (1 - viva)), ob.width, ob.height)) if viva * ob.height >= 2 else None
                if ob is not None:
                    _pega(im, ob, x + C / 2 - ob.width / 2, y + (C - 44) / 2 + _libre(ruta, C - 60, C - 84).height / 2 - ob.height, s)
                _texto(d, (x + C / 2, y + C - 28), nom.upper(), fuente("SemiBold Condensed", 34), BLANCO, "mm", 255 * s * viva)
            if tq > 0:
                quedan -= 1
                if tq < 1.7:
                    for a, b, e, g in part[q]:
                        r = tq - b * .4
                        if r <= 0:
                            continue
                        px = x + 34 + a * (C - 68) + 34 * r * math.sin(g * 6 + r * 3)
                        py = y + 26 + b * (C - 100) + 130 * r * r * (.4 + e)
                        z = 2 + 4 * e
                        tono = (255, 150, 60) if r < .25 else (190, 182, 172)
                        d.ellipse((px - z, py - z, px + z, py + z), fill=tono + (int(255 * max(0, 1 - r / 1.3)),))
                if tq > .5:
                    d.line((x + C / 2 - 26, y + C / 2, x + C / 2 + 26, y + C / 2), fill=(44, 38, 34, int(255 * _eo((tq - .5) / .3))), width=7)
        _texto(d, (cx, cy - D / 2 - 40), f"OBJETOS TUYOS: {quedan}", fuente("Bold Condensed", 44), SANGRE if quedan == 0 else ORO, "mm", 255 * a0, track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def voz_muda(titulo, retrato, nombre, ordenes, remate=None, ancho=1620):
    """LA VOZ QUE NO EXISTE: por cada orden tuya [(texto, i)] sale tu línea y al lado la pista de audio del seguidor, que debería
    moverse y se queda plana, con el altavoz tachado. Al final las pistas siguen planas: nadie grabó esas frases."""
    fh = 118
    h = 140 + fh * len(ordenes) + 30 + (90 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        D = 250
        cx, cy = M + 190, M + 130 + fh * len(ordenes) / 2 - 20
        _pega(im, _cara(retrato, D, (.5, .5, 1.0)), cx - D / 2, cy - D / 2, a0)
        d.ellipse((cx - D / 2 - 5, cy - D / 2 - 5, cx + D / 2 + 5, cy + D / 2 + 5), outline=ORO + (int(255 * a0),), width=6)
        _texto(d, (cx, cy + D / 2 + 42), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", 255 * a0, track=2)
        x0, x1 = M + 400, M + ancho - 70
        for q, (txt, i) in enumerate(ordenes):
            if dt < mk[i]:
                continue
            t = dt - mk[i]
            u = _eo(t / .3)
            y = M + 122 + fh * q
            d.rounded_rectangle((x0, y, x0 + 470 * u, y + 92), 14, fill=(48, 42, 34, 255), outline=(190, 176, 140, 255), width=3)
            _texto(d, (x0 + 28, y + 47), txt, fuente("SemiBold Condensed", 44), BLANCO, "lm", 255 * u)
            xa = x0 + 520
            if t > .3:
                d.rounded_rectangle((xa, y, x1, y + 92), 14, fill=(18, 16, 18, 255), outline=(96, 88, 80, 255), width=3)
                xs, xf = xa + 110, x1 - 30
                v = min(1.0, (t - .3) / 1.0)
                n = 46
                for k in range(n):
                    xk = xs + (xf - xs) * k / n
                    ruido = 34 * abs(math.sin(k * 1.7 + q) * math.sin(k * .53)) * max(0.0, 1 - (t - .3) / .22) if q == 0 else 0
                    al = 4 + ruido
                    d.rounded_rectangle((xk, y + 46 - al / 2, xk + 6, y + 46 + al / 2), 2, fill=((196, 60, 50) if k / n <= v else (84, 78, 72)) + (255,))
                xc = xs + (xf - xs) * v
                if v < 1:
                    d.line((xc, y + 10, xc, y + 82), fill=BLANCO + (255,), width=4)
                bx, by = xa + 46, y + 46
                d.polygon([(bx - 22, by - 11), (bx - 8, by - 11), (bx + 9, by - 27), (bx + 9, by + 27), (bx - 8, by + 11), (bx - 22, by + 11)], fill=HUESO + (255,))
                if v >= 1:
                    s = _eo((t - 1.3) / .25)
                    d.line((bx - 30, by + 30, bx - 30 + 60 * s, by + 30 - 60 * s), fill=(255, 70, 56, 255), width=9)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def umbral(titulo, retrato, nombre, robos, i_dispara, etiqueta="La paciencia de tu compañero", remate=None, ancho=1660):
    """LA RAYA DE LA RECOMPENSA: tubo de tu recompensa que sube con cada robo [(ruta, nombre, i)]; arriba la raya de lo que tu
    compañero aguanta. En i_dispara la pasas: su medallón se pone rojo y cruza un virote hasta TÚ."""
    h = 640 + (80 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        t = dt - mk[i_dispara]
        n = len(robos)
        x0, y0, y1 = M + 90, M + 150, M + 570
        yr = y0 + 96
        paso = (y1 - yr - 34) / n
        v = sum(paso * _eo((dt - mk[i]) / .5) for _, _, i in robos if dt > mk[i])
        if t > 0:
            v += 74 * _eo(t / .35)
        d.rounded_rectangle((x0, y0, x0 + 130, y1), 20, fill=(22, 20, 20, 255), outline=(190, 176, 140, int(255 * a0)), width=5)
        col = SANGRE if t > 0 else (206, 150, 58)
        if v > 8:
            d.rounded_rectangle((x0 + 9, y1 - 9 - v, x0 + 121, y1 - 9), 12, fill=col + (255,))
            for k in range(5):
                yy = y1 - 20 - ((dt * 40 + k * 71) % max(20, v))
                d.ellipse((x0 + 26 + k * 18, yy, x0 + 36 + k * 18, yy + 10), fill=(255, 220, 150, 150))
        _texto(d, (x0 + 65, y1 + 36), "RECOMPENSA", fuente("Bold Condensed", 40), HUESO, "mm", 255 * a0, track=1)
        d.line((x0 - 24, yr, x0 + 170, yr), fill=(255, 70, 56, int(255 * a0)), width=7)
        _texto(d, (x0 + 186, yr), etiqueta.upper(), fuente("SemiBold Condensed", 38), SANGRE, "lm", 255 * a0, track=1)
        for q, (ruta, nom, i) in enumerate(robos):
            if dt < mk[i]:
                continue
            s = _pop(dt - mk[i], .4)
            x, y = x0 + 220 + q * 220, y0 + 170
            ob = _libre(ruta, 180, 170)
            k = max(.05, s)
            ob = ob.resize((max(2, int(ob.width * k)), max(2, int(ob.height * k))), Image.BILINEAR)
            im.alpha_composite(ob, (int(x + 90 - ob.width / 2), int(y + 85 - ob.height / 2)))
            _texto(d, (x + 90, y + 206), nom.upper(), fuente("SemiBold Condensed", 34), HUESO, "mm", 255 * min(1, s))
        D = 230
        cx, cy = M + ancho - 210, M + 290
        im.alpha_composite(_cara(retrato, D, (.5, .5, 1.0)), (int(cx - D / 2), int(cy - D / 2)))
        d.ellipse((cx - D / 2 - 6, cy - D / 2 - 6, cx + D / 2 + 6, cy + D / 2 + 6), outline=(SANGRE if t > 0 else ORO) + (255,), width=10 if t > 0 else 6)
        gx, gy = x0 + 1010, y1 - 40
        if t > .5:
            d.ellipse((gx - 86, gy - 86, gx + 86, gy + 86), fill=(150, 30, 24, 255))
        d.ellipse((gx - 72, gy - 72, gx + 72, gy + 72), fill=(40, 34, 28, int(255 * a0)), outline=HUESO + (int(255 * a0),), width=5)
        _texto(d, (gx, gy), "TÚ", fuente("Bold Condensed", 72), BLANCO, "mm", 255 * a0, track=2)
        _texto(d, (cx, cy - D / 2 - 34), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", 255 * a0, track=2)
        _texto(d, (cx, cy + D / 2 + 52), ("HOSTIL" if t > .2 else "A TU LADO"), fuente("Bold Condensed", 44), SANGRE if t > .2 else ORO, "mm", 255 * a0, track=3)
        if t > .25:
            f = min(1.0, (t - .25) / .28)
            tx, ty = x0 + 1010, y1 - 40
            xa, xb = cx - D * .36, tx + 84
            xp = xa + (xb - xa) * f
            ya, yb = cy + D * .42, ty - 44
            yv = ya + (yb - ya) * f
            ang = math.atan2(yb - ya, xb - xa)
            L = 170
            p0 = (xp - L * math.cos(ang), yv - L * math.sin(ang))
            d.line((p0, (xp, yv)), fill=(214, 196, 156, 255), width=9)
            pu = lambda r, a: (xp + r * math.cos(ang + a), yv + r * math.sin(ang + a))  # noqa: E731
            d.polygon([pu(34, 0), pu(20, 2.5), pu(20, -2.5)], fill=(226, 226, 230, 255))
            for sg in (-1, 1):
                b = (p0[0] + 26 * math.cos(ang + sg * 1.9), p0[1] + 26 * math.sin(ang + sg * 1.9))
                d.line((p0, b), fill=(196, 60, 50, 255), width=8)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def ordenes(titulo, retrato, nombre, lista, remate=None, ancho=1660):
    """LAS ÓRDENES QUE REBOTAN: cada orden [(texto, i, cumple)] sale de TÚ, vuela hasta el seguidor y rebota al suelo (aspa); solo la
    que cumple entra en el medallón, que se enciende."""
    h = 640 + (80 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        D = 300
        cx, cy = M + ancho - 270, M + 300
        ok = [i for _, i, c in lista if c]
        luz = _eo((dt - mk[ok[0]] - .5) / .4) if ok and dt > mk[ok[0]] + .5 else 0
        golpe = 0.0
        for _, i, c in lista:
            r = dt - mk[i] - .5
            if 0 < r < .4:
                golpe = 14 * math.sin(r * 32) * (1 - r / .4)
        if luz > 0:
            for r in range(5):
                q = D / 2 + 10 + r * 6
                d.ellipse((cx - q, cy - q, cx + q, cy + q), outline=(255, 96, 60, int(150 * luz * (1 - r / 5))), width=9)
        im.alpha_composite(_cara(retrato, D, (.5, .5, 1.0)), (int(cx - D / 2 + golpe), int(cy - D / 2)))
        d.ellipse((cx - D / 2 - 6 + golpe, cy - D / 2 - 6, cx + D / 2 + 6 + golpe, cy + D / 2 + 6), outline=ORO + (255,), width=7)
        _texto(d, (cx, cy + D / 2 + 46), nombre.upper(), fuente("Bold Condensed", 50), HUESO, "mm", 255 * a0, track=2)
        tx, ty = M + 130, M + 300
        d.ellipse((tx - 74, ty - 74, tx + 74, ty + 74), fill=(40, 34, 28, int(255 * a0)), outline=HUESO + (int(255 * a0),), width=5)
        _texto(d, (tx, ty), "TÚ", fuente("Bold Condensed", 76), BLANCO, "mm", 255 * a0, track=2)
        f = fuente("Bold Condensed", 50)
        malas = [q for q, l in enumerate(lista) if not l[2]]
        for q, (txt, i, cumple) in enumerate(lista):
            if dt < mk[i]:
                continue
            t = dt - mk[i]
            w = _ancho_track(d, txt.upper(), f, 2) + 56
            xi, xc = tx + 100 + w / 2, cx - D / 2 - w / 2 - 6
            if t < .5:
                u = (t / .5) ** 1.4
                x, y = xi + (xc - xi) * u, ty - 60 * math.sin(math.pi * u)
            elif cumple:
                x, y = xc, ty
            else:
                u = min(1.0, (t - .5) / .55)
                k = malas.index(q)
                xf = M + 420 + k * 330
                yf = M + 520
                x = xc + (xf - xc) * u
                y = ty + (yf - ty) * u * u - 120 * math.sin(math.pi * u)
            col = (60, 128, 70) if cumple and t >= .5 else (120, 28, 24) if t >= .5 else (54, 48, 40)
            d.rounded_rectangle((x - w / 2, y - 38, x + w / 2, y + 38), 14, fill=col + (255,), outline=HUESO + (255,), width=3)
            _texto(d, (x, y), txt.upper(), f, BLANCO, "mm", 255, track=2)
            if t > 1.1 and not cumple:
                e = _eo((t - 1.1) / .2)
                d.line((x - w / 2 + 10, y, x - w / 2 + 10 + (w - 20) * e, y), fill=(255, 210, 200, 255), width=6)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def opcion_borrada(titulo, retrato, nombre, opciones, borra, i_borra, i_busca=None, remate=None, ancho=1500):
    """LA RESPUESTA QUE YA NO ESTÁ: el menú de conversación del seguidor con sus opciones; en i_borra la que importa (`borra`) se
    apaga letra por letra, el menú se cierra sobre el hueco y el cursor baja y sube buscándola."""
    fh = 92
    h = 150 + fh * len(opciones) + 40 + (90 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        a0 = _eo(dt / .4)
        D = 300
        cx, cy = M + 220, M + 130 + fh * len(opciones) / 2 - 24
        _pega(im, _cara(retrato, D, (.5, .5, 1.0)), cx - D / 2, cy - D / 2, a0)
        d.ellipse((cx - D / 2 - 5, cy - D / 2 - 5, cx + D / 2 + 5, cy + D / 2 + 5), outline=ORO + (int(255 * a0),), width=6)
        _texto(d, (cx, cy + D / 2 + 42), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", 255 * a0, track=2)
        x0, x1 = M + 450, M + ancho - 60
        t = dt - mk[i_borra]
        cierra = _eo((t - 1.0) / .5) if t > 1.0 else 0
        filas = []
        f = fuente("SemiBold Condensed", 52)
        for q, op in enumerate(opciones):
            y = M + 140 + fh * (q - (cierra if q > borra else 0))
            a = _eo((dt - .3 - .1 * q) / .3) if dt > .3 + .1 * q else 0
            if q == borra and t > 0:
                n = len(op)
                x = x0 + 46
                for k, c in enumerate(op):
                    r = t - k * .6 / n
                    if r < .4:
                        _texto(d, (x, y + 40 - (26 * max(0, r) / .4)), c, f, (255, 150, 90) if r > 0 else BLANCO, "lm", 255 * (1 - max(0, r) / .4))
                    x += d.textlength(c, font=f)
                continue
            filas.append(y)
            _texto(d, (x0 + 46, y + 40), op, f, BLANCO if q == borra else HUESO, "lm", 255 * a)
        if t <= 0 or cierra <= 0:
            yc = M + 140 + fh * borra
        else:
            yc = filas[int(abs((t - 1.4) * 2.2)) % len(filas)] if t > 1.4 else filas[0]
        u = _eo((dt - .7) / .3) if dt > .7 else 0
        d.rounded_rectangle((x0 + 26, yc + 6, x0 + 26 + (x1 - x0 - 26) * u, yc + 74), 8, outline=ORO + (int(255 * u),), width=4)
        d.polygon([(x0 - 10, yc + 24), (x0 + 12, yc + 40), (x0 - 10, yc + 56)], fill=ORO + (int(255 * u),))
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def salon(titulo, filas, maximo=100, i_fin=1, ancho=1780):
    """EL TABLERO DE TOPES (para captura de pantalla): los 15 seguidores ordenados por su tope, cara chica + barra que crece hasta su nivel;
    filas = [(ruta, nombre, tope | None, fijo)]. Dos columnas."""
    n = len(filas)
    por = math.ceil(n / 2)
    fh = 96
    h = 116 + fh * por + 20

    def fn(dt, dur, marcas):
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cw = (ancho - 90) / 2
        for q, (ruta, nom, tope, fijo) in enumerate(filas):
            c, f = divmod(q, por)
            x, y = M + 40 + c * (cw + 20), M + 112 + f * fh
            u = _eo((dt - .1 - q * .06) / .5) if dt > .1 + q * .06 else 0
            if u <= 0:
                continue
            _pega(im, _cara(ruta, 80, (.5, .5, 1.0)), x, y + 4, u)
            d.ellipse((x - 2, y + 2, x + 82, y + 86), outline=ORO + (int(255 * u),), width=3)
            _texto(d, (x + 100, y + 26), nom.upper(), fuente("SemiBold Condensed", 38), HUESO, "lm", 255 * u, track=1)
            xb, wb = x + 100, cw - 270
            d.rounded_rectangle((xb, y + 52, xb + wb, y + 74), 5, fill=(38, 34, 30, 255), outline=(120, 112, 98, 255), width=2)
            v = (maximo if tope is None else tope) / maximo
            d.rounded_rectangle((xb + 2, y + 54, xb + max(8, wb * v * u - 2), y + 72), 4, fill=(ORO if tope is None or tope >= 60 else (206, 128, 66) if tope >= 40 else SANGRE) + (255,))
            _texto(d, (x + cw - 20, y + 46), "SIN TOPE" if tope is None else str(int(tope * u + .5)) + (" FIJO" if fijo else ""),
                   fuente("Bold Condensed", 60 if tope is not None and not fijo else 42), BLANCO, "rm", 255 * u, track=1)
        return _salida(im, dt)
    return fn


# ================================================================== tes_enemigos_mal (29-dic-2026): 9 MG nuevos (R48)
_PAG, _TIN, _ROJ = (222, 206, 170), (52, 36, 24), (170, 28, 20)


def _hoja_papel(w, h, semilla=5):
    """Página de bestiario: pergamino con borde quemado e irregular (en caché). Devuelve RGBA w×h."""
    k = ("bestia", w, h, semilla)
    if k not in _arb:
        rng = np.random.default_rng(semilla)
        ru = Image.fromarray((rng.random((h // 24 + 2, w // 24 + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        ru = np.asarray(ru, np.float32) / 255
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        borde = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) + (ru - .5) * 20
        q = np.clip((borde - 6) / 46, 0, 1)[..., None]
        col = np.array((112, 74, 40), np.float32) * (1 - q) + np.array(_PAG, np.float32) * q
        col = col * (.93 + .1 * ru[..., None])
        a = np.clip((borde - 3) * 90, 0, 255)
        _arb[k] = Image.fromarray(np.dstack([np.clip(col, 0, 255), a]).astype(np.uint8), "RGBA")
    return _arb[k].copy()


def _elem(d, tipo, cx, cy, z, col):
    """Icono de elemento dibujado: fuego, hielo, rayo, veneno (z = alto en px)."""
    if tipo == "fuego":
        d.polygon([(cx, cy - z * .5), (cx + z * .16, cy - z * .16), (cx + z * .24, cy - z * .26), (cx + z * .34, cy + z * .14), (cx + z * .2, cy + z * .44),
                   (cx - z * .2, cy + z * .44), (cx - z * .34, cy + z * .14), (cx - z * .2, cy - z * .12), (cx - z * .1, cy - z * .02)], fill=col)
    elif tipo == "hielo":
        for k in range(3):
            g = math.pi / 6 + k * math.pi / 3
            c, s = math.cos(g), math.sin(g)
            d.line((cx - c * z * .48, cy - s * z * .48, cx + c * z * .48, cy + s * z * .48), fill=col, width=max(2, int(z * .1)))
            for sg in (-1, 1):
                px, py = cx + sg * c * z * .3, cy + sg * s * z * .3
                for e in (-.7, .7):
                    d.line((px, py, px + sg * math.cos(g + e) * z * .17, py + sg * math.sin(g + e) * z * .17), fill=col, width=max(2, int(z * .07)))
    elif tipo == "rayo":
        d.polygon([(cx + z * .14, cy - z * .5), (cx - z * .26, cy + z * .08), (cx - z * .02, cy + z * .08), (cx - z * .14, cy + z * .5),
                   (cx + z * .28, cy - z * .12), (cx + z * .04, cy - z * .12)], fill=col)
    else:
        d.polygon([(cx, cy - z * .5), (cx + z * .28, cy + z * .06), (cx - z * .28, cy + z * .06)], fill=col)
        d.ellipse((cx - z * .31, cy - z * .14, cx + z * .31, cy + z * .48), fill=col)


def _cabe(d, s, estilo, tam, ancho, track=0, minimo=22):
    f = fuente(estilo, tam)
    while _ancho_track(d, s, f, track) > ancho and tam > minimo:
        tam -= 2
        f = fuente(estilo, tam)
    return f


def _cara_c(ruta, D, foco, luz=1.35):
    """Como _cara pero para recortes 3D: fondo tostado claro y la figura más iluminada (las oscuras se perdían en negro)."""
    k = ("carac", ruta, D, foco)
    if k not in _arb:
        im = Image.open(ruta).convert("RGBA")
        cx, cy, z = foco
        lado = min(im.size) / max(1.0, z)
        x0 = min(max(0, cx * im.width - lado / 2), im.width - lado)
        y0 = min(max(0, cy * im.height - lado / 2), im.height - lado)
        c = im.crop((int(x0), int(y0), int(x0 + lado), int(y0 + lado))).resize((D, D), Image.LANCZOS)
        al = c.getchannel("A")
        c = Image.eval(c.convert("RGB"), lambda v: min(255, int(v * luz + 6))).convert("RGBA")
        c.putalpha(al)
        yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
        q = np.clip(1.1 - np.hypot(xx - D / 2, yy - D * .4) / D, .35, 1)[..., None]
        f = Image.fromarray((np.array((176, 146, 106), np.float32) * q).astype(np.uint8)).convert("RGBA")
        f.alpha_composite(c)
        m = Image.new("L", (D * 4, D * 4), 0)
        ImageDraw.Draw(m).ellipse((0, 0, D * 4 - 1, D * 4 - 1), fill=255)
        f.putalpha(m.resize((D, D), Image.LANCZOS))
        _arb[k] = f
    return _arb[k]


def _tu(im, x, y, r, tu, borde=HUESO, w=6):
    """Ficha TÚ: el héroe del juego en un medallón (o las letras si no hay imagen), con su rótulo TÚ debajo."""
    d = ImageDraw.Draw(im)
    if tu:
        im.alpha_composite(_cara_c(tu, 2 * r, (.52, .13, 2.5)), (int(x - r), int(y - r)))
    else:
        d.ellipse((x - r, y - r, x + r, y + r), fill=(40, 34, 28, 255))
    d.ellipse((x - r - 3, y - r - 3, x + r + 3, y + r + 3), outline=borde + (255,), width=w)
    f = fuente("Bold Condensed", max(34, int(r * .62)))
    if tu:
        d.rounded_rectangle((x - r * .5, y + r * .62, x + r * .5, y + r * 1.24), 8, fill=(18, 16, 15, 255), outline=borde + (255,), width=3)
        _texto(d, (x, y + r * .93), "TÚ", f, BLANCO, "mm")
    else:
        _texto(d, (x, y), "TÚ", f, BLANCO, "mm", track=1)


def _de_cuerpo(ruta, w, h):
    """Recorte 3D (con transparencia) ajustado a w×h, en caché; None si la imagen no viene recortada."""
    k = ("cuerpo", ruta, w, h)
    if k not in _arb:
        a = Image.open(ruta).convert("RGBA")
        if a.getchannel("A").getextrema()[0] > 20:
            _arb[k] = None
        else:
            a = a.crop(a.getchannel("A").getbbox())
            z = min(w / a.width, h / a.height)
            a = a.resize((int(a.width * z), int(a.height * z)), Image.LANCZOS)
            al = a.getchannel("A")
            a = Image.eval(a.convert("RGB"), lambda v: min(255, int(v * 1.3 + 6))).convert("RGBA")
            a.putalpha(al)
            _arb[k] = a
    return _arb[k]


def bestiario(numero, nombre, ruta, mal, bien, elem=(), foco=(.5, .3, 1.0), i_bien=0, cuerpo=None, ancho=800):
    """PÁGINA DEL BESTIARIO (firma del video, una por puesto): retrato del enemigo, lo que HACES (se escribe y se tacha en rojo) y lo que
    FUNCIONA (tinta, con palomita); abajo elem = sellos («fuego|hielo|rayo|veneno», v) con
    v = 1 le duele más, 0 normal, -1 resiste, None inmune, y/o un dato escrito (str)."""
    h, D = 366, 214
    COL = {"fuego": (188, 74, 20), "hielo": (40, 108, 160), "rayo": (120, 74, 168), "veneno": (72, 116, 34)}

    def fn(dt, dur, marcas):
        M, S0 = 40, 90 if cuerpo else 0
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M + S0), (0, 0, 0, 0))
        so = Image.new("L", im.size, 0)
        ImageDraw.Draw(so).rectangle((M + 12, M + S0 + 16, M + ancho, M + S0 + h + 6), fill=190)
        negro = Image.new("RGBA", im.size, (0, 0, 0, 255))
        negro.putalpha(so.filter(ImageFilter.GaussianBlur(14)))
        im.alpha_composite(negro)
        im.alpha_composite(_hoja_papel(ancho, h, 3 + numero), (M, M + S0))
        d = ImageDraw.Draw(im)
        x0, y0 = M + 34, M + S0 + 36
        cu = _de_cuerpo(cuerpo, 262, 330) if cuerpo else None
        if cu is not None:                                                     # la criatura entera se sale de la página por arriba
            d.ellipse((x0 - 5, y0 + 1, x0 + D + 5, y0 + D + 11), fill=(96, 74, 52, 255), outline=_TIN + (255,), width=6)
            u = _eo((dt - .1) / .35) if dt > .1 else 0
            c2 = cu if u >= 1 else cu.resize((max(2, int(cu.width * (.7 + .3 * u))), max(2, int(cu.height * (.7 + .3 * u)))), Image.BILINEAR)
            px, py = x0 + D // 2 - c2.width // 2, y0 + D + 6 - c2.height + int(3 * math.sin(dt * 2.1))
            m2 = c2.getchannel("A").point(lambda v: int(v * .75))
            so2 = Image.new("RGBA", c2.size, (0, 0, 0, 255))
            so2.putalpha(m2)
            _pega(im, so2.filter(ImageFilter.GaussianBlur(7)), max(0, px + 10), max(0, py + 10), u)
            _pega(im, c2, max(0, px), max(0, py), u)
        else:
            im.alpha_composite(_cara(ruta, D, foco), (x0, y0))
            d.ellipse((x0 - 5, y0 - 5, x0 + D + 5, y0 + D + 5), outline=_TIN + (255,), width=6)
        d.ellipse((x0 - 22, y0 - 14, x0 + 52, y0 + 60), fill=_ROJ + (255,), outline=(96, 14, 10, 255), width=4)
        d.text((x0 + 15, y0 + 24), str(numero), font=fuente("Bold Condensed", 48), fill=(255, 240, 220, 255), anchor="mm")
        x = x0 + D + (58 if cu is not None else 34)
        W = M + ancho - 34 - x
        d.text((x, y0 + 26), nombre.upper(), font=_cabe(d, nombre.upper(), "Bold Condensed", 56, W), fill=_TIN + (255,), anchor="lm")
        d.line((x, y0 + 62, x + W, y0 + 62), fill=_TIN + (255,), width=3)
        u = _eo((dt - .3) / .35) if dt > .3 else 0
        if u > 0:
            f = _cabe(d, mal, "SemiBold Condensed", 42, W)
            d.text((x, y0 + 100), mal, font=f, fill=(70, 54, 40, 255), anchor="lm")
            ta = _eo((dt - .85) / .35) if dt > .85 else 0
            if ta > 0:
                L = d.textlength(mal, font=f) + 14
                d.line((x - 7, y0 + 104, x - 7 + L * ta, y0 + 104 - 10 * ta), fill=_ROJ + (255,), width=8)
        t = dt - (marcas[i_bien] if marcas else 1.25)
        if t > 0:
            _palomita(d, x, y0 + 134, 34, min(1, t / .35), (38, 104, 40), 9)
            d.text((x + 48, y0 + 156), bien, font=_cabe(d, bien, "Bold Condensed", 46, (W - 48) * 1.0), fill=_TIN + (255,), anchor="lm")
        ye = y0 + D + 40
        paso, xq = (ancho - 68) / 4, x0
        for q, it in enumerate(elem):
            s = _pop(dt - .5 - q * .12, .35) if dt > .5 + q * .12 else 0
            if s <= 0:
                break
            if isinstance(it, str):                                              # un dato escrito en vez de un sello
                W2 = x0 + ancho - 68 - xq
                d.text((xq + 6, ye), it.upper(), font=_cabe(d, it.upper(), "Bold Condensed", 38, W2 - 12), fill=(150, 44, 10, int(255 * min(1, s))), anchor="lm")
                break
            k, v = it
            cx = xq + 32
            xq += paso
            _elem(d, k, cx, ye, 50 * s, (COL[k] if v is not None else (138, 124, 104)) + (255,))
            txt, col = {1: ("LE DUELE MÁS", (150, 44, 10)), 0: ("NORMAL", _TIN), -1: ("RESISTE", (104, 82, 60))}.get(v, ("NADA", _ROJ))
            d.text((cx + 32, ye), txt, font=_cabe(d, txt, "Bold Condensed", 32, paso - 74, minimo=20), fill=col + (255,), anchor="lm")
            if v is None:
                d.line((cx - 24, ye + 24, cx + 24, ye - 24), fill=_ROJ + (255,), width=7)
        return _salida(im, dt)
    return fn


def tablon(titulo, rutas, i_sello=0, sello="MAL", i_fin=1, remate=None, ancho=1780):
    """EL TABLÓN DE CACERÍAS (gancho): los 15 enemigos caen como páginas clavadas, una tras otra y torcidas; en i_sello un sello rojo golpea
    cada página de izquierda a derecha. rutas = [(ruta, foco)]."""
    cols = 5 if len(rutas) <= 10 else 8
    fil = math.ceil(len(rutas) / cols)
    W, H = int((ancho - 60) / cols) - 14, 268
    h = 110 + fil * (H + 14) + 20 + (84 if remate else 0)
    rng = np.random.default_rng(8)
    giros = rng.uniform(-5, 5, len(rutas))

    def carta(q):
        k = ("tablon", W, H, rutas[q])
        if k not in _arb:
            p = _hoja_papel(W, H, 20 + q)
            D = min(W - 44, H - 60)
            p.alpha_composite(_cara_c(rutas[q][0], D, rutas[q][1]), ((W - D) // 2, 34))
            dd = ImageDraw.Draw(p)
            dd.ellipse(((W - D) // 2 - 3, 31, (W + D) // 2 + 3, 37 + D), outline=_TIN + (255,), width=5)
            dd.ellipse((W / 2 - 9, 8, W / 2 + 9, 26), fill=(120, 20, 16, 255), outline=(60, 8, 6, 255), width=2)
            _arb[k] = p.rotate(giros[q], expand=True, resample=Image.BICUBIC)
        return _arb[k]

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        for q in range(len(rutas)):
            t = dt - .08 - q * .11
            if t <= 0:
                continue
            f, c = divmod(q, cols)
            en_fila = min(cols, len(rutas) - f * cols)
            x = M + (ancho - en_fila * (W + 14)) / 2 + c * (W + 14)
            y = M + 104 + f * (H + 14)
            e = 1 + .5 * (1 - _eo(t / .22))
            r = carta(q)
            if e > 1.01:
                r = r.resize((int(r.width * e), int(r.height * e)), Image.BILINEAR)
            _pega(im, r, max(0, x + W / 2 - r.width / 2), max(0, y + H / 2 - r.height / 2), min(1, t / .12))
            ts = dt - mk[i_sello] - q * .07
            if ts > 0:
                s = 1 + 1.1 * (1 - _eo(ts / .16))
                f_ = fuente("Bold Condensed", int(62 * s))
                L = ImageDraw.Draw(im).textlength(sello, font=f_)
                p = Image.new("RGBA", (int(L + 40), int(80 * s)), (0, 0, 0, 0))
                dp = ImageDraw.Draw(p)
                dp.rounded_rectangle((3, 3, p.width - 4, p.height - 4), 10, fill=(150, 18, 14, 235), outline=(255, 226, 214, 255), width=5)
                dp.text((p.width / 2, p.height / 2), sello, font=f_, fill=(255, 244, 236, 255), anchor="mm")
                p = p.rotate(-14 + giros[q], expand=True, resample=Image.BICUBIC)
                _pega(im, p, max(0, x + W / 2 - p.width / 2), max(0, y + H * .83 - p.height / 2), min(1, ts / .08))
        _remate(ImageDraw.Draw(im), M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def una_de_diez(titulo, ruta, nombre, i_cura=0, i_decima=1, i_fin=2, remate=None, foco=(.5, .3, 1.0), ancho=1560):
    """LA CURACIÓN QUE TAPA GOLPES: diez espadazos llegan en ráfaga; nueve se rompen contra el capullo verde del enemigo y pasa uno.
    Su barra de salud SUBE mientras le pegas."""
    h = 560 + (84 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        D = 290
        cx, cy = M + ancho - 280, M + 290
        cura = dt - mk[i_cura]
        if cura > 0:
            for k in range(4):
                r = D / 2 + 12 + ((dt * 40 + k * 13) % 52)
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(120, 230, 90, 255), width=8)
        im.alpha_composite(_cara(ruta, D, foco), (int(cx - D / 2), int(cy - D / 2)))
        d.ellipse((cx - D / 2 - 6, cy - D / 2 - 6, cx + D / 2 + 6, cy + D / 2 + 6), outline=((120, 230, 90) if cura > 0 else ORO) + (255,), width=9)
        _texto(d, (cx, cy + D / 2 + 98), nombre.upper(), fuente("Bold Condensed", 52), HUESO, "mm", track=2)
        v = .14 + (.62 * _eo(cura / 3.2) if cura > 0 else 0)
        bx, bw = M + 60, 640
        _texto(d, (bx, M + 140), "SU SALUD", fuente("Bold Condensed", 42), HUESO, "lm", track=2)
        d.rounded_rectangle((bx, M + 168, bx + bw, M + 208), 8, fill=(38, 30, 28, 255), outline=(190, 176, 140, 255), width=3)
        d.rounded_rectangle((bx + 4, M + 172, bx + max(16, bw * v), M + 204), 6, fill=((96, 190, 70) if cura > 0 else SANGRE) + (255,))
        t = dt - mk[i_decima]
        gx = cx - D / 2 - 120
        for q in range(10):
            tq = t + .5 - q * .13
            y = M + 256 + (q % 5) * 54 + (27 if q >= 5 else 0)
            x_i = bx + 10 + (q // 5) * 86
            if tq < 0:
                x, a = x_i, 1.0
            else:
                x, a = x_i + (gx - x_i) * min(1, tq / .22), 1.0
            pasa = q == 9
            if tq > .22 and not pasa:                                    # se rompe
                z = tq - .22
                if z < .9:
                    for w in range(5):
                        g = 2.3 + w * .42
                        px, py = gx + math.cos(g) * 190 * z, y + math.sin(g) * 150 * z * (1 if w % 2 else -1) + 160 * z * z
                        d.line((px, py, px + 20 * math.cos(g + 4 * z), py + 20 * math.sin(g + 4 * z)), fill=(216, 220, 228, int(255 * (1 - z / .9))), width=6)
                continue
            if pasa and tq > .22:
                x = gx + min(76, 260 * (tq - .22))
            col = (255, 214, 96) if pasa else (214, 218, 226)
            d.polygon([(x + 74, y), (x + 44, y - 11), (x - 6, y - 7), (x - 6, y + 7), (x + 44, y + 11)], fill=col + (255,), outline=(70, 70, 78, 255))
            d.rectangle((x - 14, y - 17, x - 6, y + 17), fill=ORO + (255,))
            d.rectangle((x - 36, y - 5, x - 14, y + 5), fill=(104, 60, 34, 255))
        if t > .9:
            s = _pop(t - .9, .35)
            _texto(d, (M + 520, M + 356), "ENTRA 1", fuente("Bold Condensed", max(8, int(112 * s))), ORO, "mm", track=2)
            _texto(d, (M + 520, M + 442), "DE CADA 10", fuente("Bold Condensed", max(8, int(60 * s))), HUESO, "mm", track=2)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def oido(titulo, ruta, nombre, pasos, remate=None, foco=(.5, .3, 1.0), tu=None, ancho=1640):
    """LO QUE OYE UN CIEGO: vista de plano. TÚ en un lado, el enemigo con los ojos vendados al otro; cada estado (etiqueta, alcance 0..1, i)
    manda ondas que llegan más o menos lejos: si lo tocan, se pone rojo; si no, sigue tranquilo."""
    h = 610 + (84 if remate else 0)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        act = None
        for et, al, i in pasos:
            if dt >= mk[i]:
                act = (et, al, dt - mk[i])
        tx, ty, ex = M + 330, M + 340, M + ancho - 300
        dist = ex - 140 - tx
        cap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cap)
        oye = False
        if act:
            al, t = act[1], act[2]
            R = (dist + 60) * al
            oye = al >= .97 and t > .55
            col = (255, 92, 70) if al >= .97 else (120, 208, 255)
            for k in range(5):
                r = (t * 620 + k * R / 5) % max(40, R)
                if t * 620 < r:
                    continue
                a = int(245 * (1 - .72 * r / R))
                g = min(48, math.degrees(math.asin(min(1, 172 / max(r, 1)))))
                dc.arc((tx - r, ty - r, tx + r, ty + r), -g, g, fill=col + (a,), width=9)
        im.alpha_composite(cap)
        d = ImageDraw.Draw(im)
        _tu(im, tx, ty, 92, tu)
        D = 268
        sx = 7 * math.sin(dt * 40) if oye else 0
        im.alpha_composite((_cara_c if ruta.endswith("_3d.png") else _cara)(ruta, D, foco), (int(ex - D / 2 + sx), int(ty - D / 2)))
        d.ellipse((ex - D / 2 - 6 + sx, ty - D / 2 - 6, ex + D / 2 + 6 + sx, ty + D / 2 + 6), outline=(SANGRE if oye else ORO) + (255,), width=12 if oye else 7)
        _texto(d, (ex, ty - D / 2 - 38), nombre.upper(), fuente("Bold Condensed", 46), HUESO, "mm", track=2)
        _texto(d, (ex, ty + D / 2 + 46), "TE OYÓ" if oye else "NO VE NADA", fuente("Bold Condensed", 48), SANGRE if oye else ORO, "mm", track=2)
        if act:
            s = _pop(act[2], .3)
            f = _cabe(d, act[0].upper(), "Bold Condensed", 60, 900)
            L = d.textlength(act[0].upper(), font=f)
            xl = M + 70
            d.rounded_rectangle((xl, M + 118, xl + L + 56, M + 196), 12, fill=(18, 16, 15, 255), outline=((255, 92, 70) if act[1] >= .97 else (120, 208, 255)) + (int(255 * min(1, s)),), width=4)
            _texto(d, (xl + 28, M + 157), act[0].upper(), f, BLANCO, "lm")
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def vuelve(titulo, ruta, nombre, i_pegas=0, i_te_vas=1, i_fuego=2, i_fin=3, remate=None, foco=(.5, .25, 1.0), ancho=1640):
    """LA VIDA QUE REGRESA: gráfica viva de la salud del trol. Le pegas y baja a escalones; te vas a descansar y sube entera; con fuego los
    escalones casi no se recuperan y llega a cero."""
    h = 620 + (84 if remate else 0)

    def curva(mk):
        a, b, c = mk[i_pegas], mk[i_te_vas], mk[i_fuego]
        P = [(a - .2, 1.0)]
        n = 4
        for k in range(n):
            t = a + (b - a) * (k + .4) / n
            P += [(t, P[-1][1]), (t + .05, P[-1][1] - .17)]
        P += [(b, P[-1][1]), (min(c - .1, b + max(1.0, (c - b) * .8)), 1.0), (c, 1.0)]
        for k in range(7):
            t = c + .25 + k * .42
            P += [(t, min(1, P[-1][1] + (.012 if k else 0))), (t + .05, max(0, P[-1][1] - .152))]
        P += [(c + 3.6, 0.0)]
        return P

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        P = curva(mk)
        t0, t1 = P[0][0], P[-1][0] + .2
        x0, x1, y0, y1 = M + 430, M + ancho - 60, M + 150, M + 520
        X = lambda t: x0 + (x1 - x0) * (t - t0) / (t1 - t0)      # noqa: E731
        Y = lambda v: y1 - (y1 - y0) * v                          # noqa: E731
        for v, s in ((1, "LLENA"), (.5, "MITAD"), (0, "MUERTO")):
            d.line((x0, Y(v), x1, Y(v)), fill=(120, 112, 98, 255), width=2)
            _texto(d, (x0 - 14, Y(v)), s, fuente("SemiBold Condensed", 34), HUESO, "rm")
        tr, v = [], 1.0
        for (ta, va), (tb, vb) in zip(P, P[1:]):
            if dt <= ta:
                break
            f = min(1, (dt - ta) / max(1e-6, tb - ta))
            v = va + (vb - va) * f
            tr.append(((X(ta), Y(va)), (X(ta + (tb - ta) * f), Y(v)), ta, vb > va + .05))
        for p, q, ta, sube in tr:
            col = (96, 200, 80) if sube else (255, 138, 40) if ta >= mk[i_fuego] else (244, 84, 66)
            d.line((p, q), fill=col + (255,), width=11)
            d.ellipse((q[0] - 5, q[1] - 5, q[0] + 5, q[1] + 5), fill=col + (255,))
        if tr:
            q = tr[-1][1]
            if dt >= mk[i_fuego] and v > 0:
                _elem(d, "fuego", q[0], q[1] - 34 - 5 * math.sin(dt * 20), 74, (255, 160, 50, 255))
            d.ellipse((q[0] - 14, q[1] - 14, q[0] + 14, q[1] + 14), fill=BLANCO + (255,))
        for i, s, c in ((i_pegas, "LE PEGAS", SANGRE), (i_te_vas, "TE VAS", (120, 220, 96)), (i_fuego, "FUEGO", (255, 160, 50))):
            if dt >= mk[i]:
                z = _pop(dt - mk[i], .3)
                _texto(d, (max(x0 + 80, X(mk[i]) + 90), y0 - 30), s, fuente("Bold Condensed", max(8, int(44 * z))), c, "mm", track=2)
        D = 264
        cx, cy = M + 170, M + 300
        im.alpha_composite(_cara(ruta, D, foco), (int(cx - D / 2), int(cy - D / 2)))
        d.ellipse((cx - D / 2 - 6, cy - D / 2 - 6, cx + D / 2 + 6, cy + D / 2 + 6), outline=(ORO if v > 0 else SANGRE) + (255,), width=8)
        _texto(d, (cx, cy + D / 2 + 46), nombre.upper(), fuente("Bold Condensed", 48), HUESO, "mm", track=2)
        _texto(d, (cx, cy + D / 2 + 98), f"{int(round(v * 100))} %", fuente("Bold Condensed", 56), BLANCO, "mm")
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def escaner(titulo, ruta, viva_=None, i_pega=0, i_hechizo=1, i_fin=2, remate=None, ancho=1560):
    """¿ESTATUA O GÁRGOLA?: dos estatuas iguales de piedra; los golpes sacan un «0»; al lanzar Trampa de alma una franja violeta las recorre:
    la primera sigue gris (PIEDRA), la segunda recupera su color y se sacude (VIVA)."""
    h = 640 + (84 if remate else 0)
    W, H = 600, 380
    def foto(ruta):
        a = Image.open(ruta).convert("RGBA")
        if (np.asarray(a.getchannel("A")) < 20).mean() > .15:                      # modelo recortado: va dentro de un nicho de cripta
            bb = a.getchannel("A").getbbox()
            a = a.crop(bb)
            k_ = min(W * .94 / a.width, H * .95 / a.height)
            a = a.resize((int(a.width * k_), int(a.height * k_)), Image.LANCZOS)
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            v = np.clip(1 - np.hypot((xx - W / 2) / W * 1.5, (yy - H * .45) / H * 1.3), 0, 1)
            n_ = Image.fromarray(np.dstack([26 + 60 * v, 30 + 62 * v, 38 + 70 * v]).astype(np.uint8)).convert("RGBA")
            ImageDraw.Draw(n_).ellipse((W * .16, H * .84, W * .84, H * 1.04), fill=(14, 16, 20, 255))
            n_.alpha_composite(a, ((W - a.width) // 2, H - a.height))
            a = n_
        a = a.convert("RGB")
        r = W / H
        w0 = min(a.width, int(a.height * r))
        color = a.crop(((a.width - w0) // 2, 0, (a.width + w0) // 2, int(w0 / r))).resize((W, H), Image.LANCZOS)
        color = Image.eval(color, lambda v: min(255, int(v * 1.5 + 10)))
        return color

    color = foto(ruta)
    g = np.asarray(color.convert("L"), np.float32)
    ru = np.random.default_rng(2).normal(0, 9, g.shape)
    gris = Image.fromarray(np.clip(np.dstack([g * .8 + 34 + ru, g * .8 + 33 + ru, g * .78 + 30 + ru]), 0, 255).astype(np.uint8))

    if viva_:
        color = foto(viva_)

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = dt - mk[i_hechizo]
        barrido = -80 + (ancho + 160) * min(1, max(0, t) / 1.5)
        for q in range(2):
            x = M + 110 + q * (W + 140)
            y = M + 124
            pasada = t > 0 and barrido > x - M + W * .8
            viva = q == 1 and pasada
            sx = int(6 * math.sin(dt * 46)) if viva else 0
            im.paste(color if viva else gris, (x + sx, y))
            borde = (178, 110, 255) if viva else (150, 146, 138)
            d.rectangle((x + sx - 5, y - 5, x + sx + W + 4, y + H + 4), outline=borde + (255,), width=9 if viva else 6)
            tp = dt - mk[i_pega] - .1
            if tp > 0 and t < 0:
                cz = Image.new("RGBA", im.size, (0, 0, 0, 0))
                dz = ImageDraw.Draw(cz)
                for k in range(6):
                    z = tp - k * .3 - q * .15
                    if 0 < z < .7:
                        _texto(dz, (x + 120 + (k * 137) % 380, y + 190 + (k * 61) % 120 - 110 * z), "0", fuente("Bold Condensed", 110), BLANCO, "mm", 255 * (1 - z / .7))
                im.alpha_composite(cz)
            if pasada:
                s = "GÁRGOLA" if viva else "SOLO PIEDRA"
                f = fuente("Bold Condensed", 60)
                L = d.textlength(s, font=f)
                d.rounded_rectangle((x + W / 2 - L / 2 - 30, y + H - 40, x + W / 2 + L / 2 + 30, y + H + 42), 12, fill=((78, 30, 130) if viva else (34, 32, 30)) + (255,), outline=borde + (255,), width=4)
                _texto(d, (x + W / 2, y + H + 1), s, f, BLANCO, "mm", track=1)
        if 0 < t < 1.5:
            cap = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(cap)
            for k in range(26):
                dc.line((M + barrido - k * 5, M + 104, M + barrido - k * 5, M + 540), fill=(170, 90, 255, int(210 * (1 - k / 26))), width=6)
            for k in range(14):
                yy = M + 110 + (k * 97 + dt * 260) % 420
                dc.ellipse((M + barrido - 8 + 26 * math.sin(k + dt * 9), yy, M + barrido + 8 + 26 * math.sin(k + dt * 9), yy + 16), fill=(226, 190, 255, 255))
            im.alpha_composite(cap)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def rebote(titulo, ruta, nombre, i_golpe=0, i_vuelve=1, i_flecha=2, i_fin=3, remate=None, foco=(.5, .2, 1.5), arma=None, tu=None, ancho=1640):
    """EL GOLPE QUE REGRESA: tu ataque poderoso vuela al enemigo, choca con su espejo y vuelve en rojo: tu barra se vacía. Con i_flecha, tres
    flechas pasan sin rebotar y baja la suya."""
    h = 600 + (84 if remate else 0)

    def filo(d, x, y, sg, col, z=1.0):
        if arma:                                                               # la espada real (su punta mira arriba a la izquierda)
            k = ("rebote", arma, sg)
            if k not in _arb:
                e = Image.open(arma).convert("RGBA")
                e = e.crop(e.getchannel("A").getbbox()).rotate(-135 if sg > 0 else 45, expand=True, resample=Image.BICUBIC)
                e = e.crop(e.getchannel("A").getbbox())
                e = e.resize((430, max(2, int(e.height * 430 / e.width))), Image.LANCZOS)
                al = e.getchannel("A")
                e = Image.blend(e, Image.new("RGBA", e.size, col + (255,)), .25 if sg > 0 else .6)
                e.putalpha(al)
                aura = Image.new("RGBA", (e.width + 80, e.height + 80), col + (0,))
                m = Image.new("L", aura.size, 0)
                m.paste(al, (40, 40))
                aura.putalpha(m.filter(ImageFilter.GaussianBlur(16)).point(lambda v: min(255, int(v * 1.7))))
                aura.alpha_composite(e, (40, 40))
                _arb[k] = aura
            e = _arb[k]
            d._image.alpha_composite(e, (max(0, int(x - e.width / 2 - sg * 60)), int(y - e.height / 2)))
            return
        pts = [(118, 0), (40, -58), (-92, -84), (-22, -26), (-60, 0), (-22, 26), (-92, 84), (40, 58)]
        d.polygon([(x + sg * a * z, y + b * z) for a, b in pts], fill=col + (255,), outline=(60, 20, 14, 255))

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        tx, ex, cy = M + 210, M + ancho - 230, M + 320
        tg, tv, tf = dt - mk[i_golpe], dt - mk[i_vuelve], dt - mk[i_flecha]
        mio = 1.0 if tv < .5 else max(.0, 1 - _eo((tv - .5) / .3))
        if tf > 0:
            mio = 1.0
        suya = 1.0 - (.27 * sum(1 for k in range(3) if tf > .45 + k * .45))
        D = 270
        _tu(im, tx, cy - 6, 108, tu, SANGRE if mio < .05 else HUESO, 12 if mio < .05 else 7)
        im.alpha_composite(_cara(ruta, D, foco), (int(ex - D / 2), int(cy - D / 2)))
        d.ellipse((ex - D / 2 - 6, cy - D / 2 - 6, ex + D / 2 + 6, cy + D / 2 + 6), outline=ORO + (255,), width=8)
        _texto(d, (ex, cy - D / 2 - 40), nombre.upper(), _cabe(d, nombre.upper(), "Bold Condensed", 46, 420), HUESO, "mm", track=1)
        for x, v, s in ((tx, mio, "TU SALUD"), (ex, suya, "SU SALUD")):
            d.rounded_rectangle((x - 160, cy + 172, x + 160, cy + 208), 8, fill=(38, 30, 28, 255), outline=(190, 176, 140, 255), width=3)
            if v > .02:
                d.rounded_rectangle((x - 156, cy + 176, x - 156 + 312 * v, cy + 204), 6, fill=(206, 44, 34, 255))
            _texto(d, (x, cy + 238), s, fuente("SemiBold Condensed", 36), HUESO, "mm", track=1)
        xe = ex - D / 2 - 60
        if tg > 0 and tf <= 0:
            f = min(1, tg / .45)
            if tv <= 0:
                if f < 1:
                    filo(d, tx + 130 + (xe - 60 - tx - 130) * f, cy, 1, (255, 216, 110))
                else:
                    filo(d, xe - 60 + 5 * math.sin(dt * 60), cy, 1, (255, 216, 110))
            elif tv < .55:
                filo(d, xe - 60 - (xe - 60 - tx - 120) * min(1, tv / .5), cy, -1, (240, 60, 44), 1.15)
            zc = tg - .45
            if zc > 0:
                br = .55 + .45 * math.sin(dt * 14) if tv < .3 else max(0, 1 - (tv - .3))
                d.arc((ex - D / 2 - 66, cy - 176, ex + D / 2 + 66, cy + 176), 122, 238, fill=(190, 226, 255, int(255 * max(.35, br))), width=16)
        if tv > .75 and tf <= 0:
            _texto(d, ((tx + ex) / 2, cy - 20), "TU PROPIO GOLPE", fuente("Bold Condensed", max(8, int(72 * _pop(tv - .75, .3)))), SANGRE, "mm", track=2)
        if tf > 0:
            for k in range(3):
                z = tf - k * .45
                if z <= 0:
                    continue
                x = tx + 130 + (ex - 70 - tx - 130) * min(1, z / .42)
                y = cy - 66 + k * 60
                d.line((x - 130, y, x, y), fill=(206, 176, 124, 255), width=9)
                d.polygon([(x + 32, y), (x - 4, y - 15), (x - 4, y + 15)], fill=(232, 232, 238, 255))
                for sg in (-1, 1):
                    d.line((x - 130, y, x - 156, y + sg * 17), fill=(196, 60, 50, 255), width=8)
            _texto(d, ((tx + ex) / 2, cy + 150), "LAS FLECHAS NO VUELVEN", fuente("Bold Condensed", 54), ORO, "mm", 255 * _eo(tf / .3), track=1)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def _dragon_plano(z):
    """Dragón visto desde arriba, mirando a la derecha (RGBA, z = largo en px, supermuestreado)."""
    k = ("dragplano", z)
    if k in _arb:
        return _arb[k]
    S = 3
    W, H = z * S, int(z * .92) * S
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cy = H / 2
    P = lambda x, y: (x * W, cy + y * W)     # noqa: E731
    CU, AL, CL = (104, 88, 72, 255), (142, 116, 86, 255), (52, 42, 34, 255)
    for s in (-1, 1):
        d.polygon([P(.60, s * .05), P(.66, s * .20), P(.60, s * .42), P(.50, s * .33), P(.42, s * .43), P(.36, s * .30), P(.27, s * .36), P(.31, s * .17), P(.38, s * .05)],
                  fill=AL, outline=CL)
        for x, y in ((.60, .42), (.42, .43), (.27, .36)):
            d.line([P(.655, s * .19), P(x, s * y)], fill=CL, width=int(W * .009))
        d.line([P(.58, s * .04), P(.66, s * .20)], fill=CU, width=int(W * .03))
        d.polygon([P(.37, s * .04), P(.33, s * .12), P(.27, s * .13), P(.31, s * .04)], fill=CU, outline=CL)
    cola = [(.40, .0, .050), (.32, .004, .042), (.24, .016, .032), (.16, .02, .023), (.09, .006, .015), (.03, -.02, .006)]
    esp = [(.62, .0, .062), (.52, .0, .074), (.44, .0, .062)] + cola
    cuello = [(.62, 0, .058), (.68, .002, .044), (.74, .004, .036), (.79, .002, .033)]
    for L in (esp, cuello):
        d.polygon([P(x, y - r) for x, y, r in L] + [P(x, y + r) for x, y, r in L[::-1]], fill=CU, outline=CL)
        for x, y, r in L:
            d.ellipse((*P(x - r, y - r), *P(x + r, y + r)), fill=CU)
    d.polygon([P(.78, -.042), P(.85, -.05), P(.955, -.018), P(.97, 0), P(.955, .018), P(.85, .05), P(.78, .042)], fill=CU, outline=CL)
    for s in (-1, 1):
        d.polygon([P(.81, s * .036), P(.72, s * .085), P(.79, s * .05)], fill=(204, 188, 156, 255), outline=CL)
        d.ellipse((*P(.862, s * .03 - .008), *P(.88, s * .03 + .008)), fill=(255, 176, 40, 255))
    for q in range(17):
        x = .76 - q * .042
        yy = 0 if x > .4 else .012
        d.polygon([P(x, yy - .009), P(x - .03, yy), P(x, yy + .009)], fill=(214, 198, 166, 255))
    _arb[k] = im.resize((W // S, H // S), Image.LANCZOS)
    return _arb[k]


def desde_arriba(titulo, i_frente=0, i_muerde=1, i_lado=2, i_fin=3, remate=None, cenital=None, tu=None, ancho=1700):
    """EL MAPA DE LA PELEA: el dragón visto desde arriba; el cono de la boca en rojo (escupe, muerde), los costados en oro y la cola avisada. Tu
    ficha entra por delante, tiembla dentro del rojo y rodea hasta el costado."""
    h = 930 + (84 if remate else 0)
    Z = 640 if cenital else 820
    fx, fy, rx, ry = (.84, 208, 116, 112) if cenital else (.60, 236, 190, 74)      # tu sitio: al costado del cuello

    def fn(dt, dur, marcas):
        mk = list(marcas) + [99] * 10
        im, M = _humo(ancho, h, titulo)
        x0, cy = M + 210, M + 512
        boca = (x0 + Z * .95, cy)
        cap = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dc = ImageDraw.Draw(cap)
        tf, tm, tl = dt - mk[i_frente], dt - mk[i_muerde], dt - mk[i_lado]
        if tf > 0:
            a = int(150 * _eo(tf / .4))
            R = 540
            dc.pieslice((boca[0] - 60 - R, cy - R, boca[0] - 60 + R, cy + R), -27, 27, fill=(214, 36, 24, a), outline=(255, 120, 96, 255), width=5)
        if tl > 0:
            a = int(140 * _eo(tl / .4))
            for s in (-1, 1):
                cx_, cy_ = x0 + Z * fx, cy + s * fy
                dc.ellipse((cx_ - rx, cy_ - ry, cx_ + rx, cy_ + ry), fill=(226, 182, 74, a), outline=(255, 226, 140, 255), width=5)
        if tm > 0:
            for k in range(26):
                u = (dt * 1.5 + k * .618) % 1
                g = math.radians(-21 + (k * k * 7 + k * 5) % 43)
                r = 40 + 420 * u
                z = 9 + 24 * u
                px, py = boca[0] - 50 + r * math.cos(g), cy + r * math.sin(g)
                dc.ellipse((px - z, py - z, px + z, py + z), fill=(255, int(214 - 130 * u), int(90 - 60 * u), 235))
        im.alpha_composite(cap)
        dr = _libre(cenital, Z, 820) if cenital else _dragon_plano(Z)
        im.alpha_composite(dr, (int(x0 + Z - dr.width), int(cy - dr.height / 2)))
        d = ImageDraw.Draw(im)
        if tf > 0:
            _texto(d, (M + ancho - 210, cy - 262), "AQUÍ ESCUPE", fuente("Bold Condensed", 50), SANGRE, "mm", 255 * _eo(tf / .3), track=1)
            _texto(d, (M + ancho - 210, cy + 262), "Y AQUÍ MUERDE", fuente("Bold Condensed", 50), SANGRE, "mm", 255 * (_eo(tm / .3) if tm > 0 else 0), track=1)
        if tl > 0:
            _texto(d, (x0 + Z * fx + rx + 130, cy + fy + 96), "TU SITIO", fuente("Bold Condensed", 56), ORO, "mm", 255 * _eo(tl / .3), track=2)
            _texto(d, (x0 + Z * .12, cy + 84), "OJO CON LA COLA", fuente("SemiBold Condensed", 38), HUESO, "mm", 255 * _eo(tl / .3), track=1)
        xa, ya = M + ancho - 250, cy
        if tf > 0:
            u = _eo(tf / .7)
            xa = M + ancho - 60 - (M + ancho - 60 - boca[0] - 150) * u
            if tm > 0:
                xa += 6 * math.sin(dt * 50)
        if tl > 0:
            u = _eo(tl / 1.1)
            g = u * math.pi / 2
            xb, yb = x0 + Z * fx, cy + fy
            xa, ya = xb + (boca[0] + 150 - xb) * math.cos(g), cy + (yb - cy) * math.sin(g)
        _tu(im, xa, ya, 62, tu, ORO if tl > .9 else BLANCO, 6)
        _remate(d, M, ancho, h, remate, dt, mk)
        return _salida(im, dt)
    return fn


def cazados(titulo, filas, ancho=1800):
    """LA HOJA PARA CAPTURA: los 15 enemigos y su clave en tres columnas sobre una sola página de pergamino; filas = [(ruta, foco, nombre, clave)]."""
    cols = 3
    por = math.ceil(len(filas) / cols)
    fh = 152
    h = 118 + fh * por + 30

    def fn(dt, dur, marcas):
        M = 30
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        im.alpha_composite(_hoja_papel(ancho, h, 40), (M, M))
        d = ImageDraw.Draw(im)
        d.text((M + ancho / 2, M + 62), titulo.upper(), font=_cabe(d, titulo.upper(), "Bold Condensed", 62, ancho - 160), fill=_ROJ + (255,), anchor="mm")
        d.line((M + 70, M + 104, M + ancho - 70, M + 104), fill=_TIN + (255,), width=3)
        cw = (ancho - 100) / cols
        for q, (ruta, foco, nom, clave) in enumerate(filas):
            t = dt - .1 - q * .07
            if t <= 0:
                continue
            c, f = divmod(q, por)
            x, y = M + 50 + c * cw, M + 122 + f * fh
            u = _eo(t / .3)
            _pega(im, _cara_c(ruta, 128, foco), x, y + 6, u)
            d.ellipse((x - 3, y + 3, x + 131, y + 137), outline=_TIN + (int(255 * u),), width=4)
            W = cw - 128 - 34
            d.text((x + 146, y + 42), f"{len(filas) - q}. {nom}".upper(), font=_cabe(d, f"{len(filas) - q}. {nom}".upper(), "Bold Condensed", 44, W), fill=_TIN + (int(255 * u),), anchor="lm")
            fc = fuente("SemiBold Condensed", 36)
            for j, ln in enumerate(_partir(d, clave, fc, W)[:2]):
                d.text((x + 146, y + 82 + 36 * j), ln, font=fc, fill=(128, 36, 14, int(255 * u)), anchor="lm")
        return _salida(im, dt)
    return fn
