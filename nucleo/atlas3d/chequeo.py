# -*- coding: utf-8 -*-
"""CHEQUEO AUTOMÁTICO de calidad de las tomas del Kit ATLAS 3D (2-dic-2026). Se corre ANTES de renderizar.

    python nucleo/atlas3d/chequeo.py <carpeta_tomas_json | toma.json> [--previos <carpeta> ...] [--canal <alias>]
                                     [--duracion S] [--todas] [--json] [--estrellas]

    --canal <alias> suma a --previos las carpetas atlas/tomas de TODOS los videos del canal (línea «- canal: <alias>» de
    su ESTADO.md) más videos/_kit_atlas3d/tomas: la FORMA de una escena 3D no se repite NUNCA (U7/R51), no solo en los 2
    videos anteriores.

Lee los JSON de toma (el mismo formato que consume atlas.js) y avisa, con nivel y SEGUNDO de la toma (y segundo global
del video si hay `_lista.json`), lo que rompe el estilo de «Azeroth Mapped Out» y las reglas del usuario
(docs/estilo_atlas3d.md, docs/referencia_azeroth_mapped_out.md, RGC §R51 · §R44 · §R34 · §R48):

  1. Sin desenfoque (profundidad de campo SIEMPRE) o cámara fuera de 20-45° desde la vertical. En atlas.js `incl` es la
     ELEVACIÓN sobre el horizonte (cámara.y = dist·sin(incl)): ángulo desde la vertical = 90 − incl → `incl` 45-70.
     Mientras hay 3D grande se permite rasante hasta `incl` 30 (el doc pide 34-40 al subir el diorama).
  2. RITMO: «algo nuevo ENTRA en el cuadro cada 2-4 s». AVISO con más de 4 s sin nada nuevo; ERROR con más de 6 s
     (revisión del 2-dic: antes 8 s, o 12 s si la toma tenía anclas; esa excepción se quitó porque la capa 2D no se
     veía). Cuenta como nuevo: el t0 de una capa (menos el `polvo`, que acompaña a otra), una capa que aparece (`op` o
     `sale` de < .3 a ≥ .5), una losa que sube (`elev`), un diorama o mundo que sube (`relieve`), `abre`, `crecer`, un
     modelo que echa a andar y los eventos 2D de `_eventos2d.json`. NO cuentan la cámara, los cambios de tono del mapa
     (`gris`, `oscuro`, `tinteK`, `zoom`), la luz, `noche`/`desenfoque` ni las salidas (`t1`).
     `_eventos2d.json` (en la carpeta de tomas, opcional) = lo que la capa 2D de mg_atlas mete encima de cada toma, para
     que los huecos cuenten lo que de verdad se ve: {"_tiempos": "global", "K10_guarida": [[1342.1, "rótulo GUARDAS"],
     [1345.0, "medallón ONYXIA"]]} (`"_tiempos": "local"` si van en segundos de la toma).
     Un ★ lento (capa con `estrella` que se mueve durante ≥ 80 % del hueco: «un ★ lento puede aguantar toda una cita»,
     atlas3d_gramatica.md §4) perdona los huecos de 4-6 s y baja a AVISO los más largos.
  3. 3D grande (diorama con relieve > .5, mundo real de wow.export, mapa entero en relieve ≥ 3, losa con elev > 4,
     corte) más largo de 14 s por tramo, que no vuelve al 2D al final, o que pasa del ~5 % del video (aviso 6 %, error 8 % = el tope escrito en el doc).
  4. Capa `corte` (corte lateral: plantilla PROHIBIDA, «hablas de Illidan dentro de una montaña y no era así») y tomas
     cuya composición (multiconjunto de tipos de capa + trayectoria de cámara normalizada) se parece demasiado a otra
     toma del video o de --previos. Modelos y PNJ SÍ se repiten; la FORMA de una escena 3D nunca.
  5. Texturas / glTF / GLB que no existen (atlas.js falla y la toma no se renderiza).
  6. Parámetros que la capa NO lee (typos): se comparan con los `c.xxx` que lee cada capaXxx de atlas.js (regex, también
     en los ayudantes a los que se les pasa `c`). Igual con las claves de la escena y de la cámara.
  7. Losas que suben sin brillo (glow alrededor de la zona con foco: «que el espectador sepa a qué zona ver») y más de 3
     losas arriba a la vez ≥ 0,5 s (ERROR: regla U3 del usuario; cuenta elev > .5, op > .5 y sale > .5).
  8. ★ DECLARADO (U6 / R51, revisión del 2-dic). Cada toma lleva en la escena
         "estrella": "«palabra de la voz» → objeto/acción → principio n.º"      (texto o lista de textos)
     y, si el ★ es una capa del 3D, esa capa lleva también `"estrella": "…"` (o `true`). ★ = el elemento elegido para
     ESA frase: puede reutilizar una pieza del kit en otro papel. No es lo mismo que R48 (≥ 3 piezas de CÓDIGO nuevas
     por video, en ESTADO.md § «Animaciones nuevas»). ERROR si falta; AVISO si el texto no trae la palabra entre «»,
     la flecha o el n.º de principio (1-8, estilo_atlas3d.md), o si el texto o la capa ★ (tipo + parámetros, sin
     posición ni tiempos) ya salió en esta toma, en otra del video o en --previos/--canal. Los ★ 2D (balanza, tablón,
     tarjeta-foto) se declaran igual, solo con el texto. Antes (hasta el 2-dic) se daba por bueno un TIPO de capa que no
     saliera en otra toma: no veía los ★ 2D ni los videos previos y avisaba en falso con una pieza reutilizada en otro
     papel; ahora ese tipo exclusivo solo se enseña como pista.
  9. Mapa de TESELAS como vista general: un `mapa` cuya textura es un recorte de teselas (`mapas/<rect>.jpg`, listado en
     el `_rects.json` de su carpeta; las teselas no tienen rótulos) usado como base de la toma o visto con la cámara a
     dist > 50. La vista general va en el papel / mapa ORIGINAL con sus letras gigantes (U2).
 10. Encuadre de la zona con foco: la losa con glow, en su meseta de elevación, ocupa < 35 % o > 80 % del ancho
     (objetivo 50-70 %, atlas3d_gramatica.md §3). Sobre el papel del continente o un mosaico la zona va al 15-25 %: ahí
     solo avisa por debajo del 12 % o por encima del 80 %. Se calcula con dist, incl, giro, fov y el contorno.
 11. Final de la toma: no termina con un `mapa` opaco (op ≥ .9) = no vuelve al mapa 2D ORIGINAL (U4), haya o no 3D.
 12. REGISTRO papel ↔ losas (4-dic-2026; demo Poniente: la losa de Elwynn salía sobre «DEL ESTE», una zona al norte de
     la suya). Un `mapa` con `orlaReal` dice cuánta orla trae su textura (`orla`, fracción por lado); si la textura
     `<rect>_base_orla` trae OTRA (se mide contra `<rect>_base`), atlas.js estira el papel ×(1+2·dicha)/(1+2·real) desde
     el centro y TODO lo que va en u,v (losas, banderas, puntos, rutas) cae corrido de su sitio pintado → ERROR. Igual si
     una losa usa `<otro rect>_losas` que el papel de la toma (sus u,v son las del papel) o si `_losas` y `_base` no
     miden lo mismo. Nunca se arregla subiendo/bajando la losa ni moviendo la cámara: se arregla la orla.
  + Tiempos fuera de la toma (p. ej. un `abre` que se quedó en segundos GLOBALES; ≥ 5e4 = centinela «nunca», solo
    aviso), claves de cámara incompletas o desordenadas y mapa original tapado (gris/oscuro > .5).
  Un `corte` justificado lleva `"motivo": "…"` en la capa; si es el ÚNICO corte del video baja a AVISO.
 13. MINIS QUIETOS (8-dic-2026, U21/R60): un `modelo` visible > 3 s sin actuar (anims, camina, golpes) = ERROR; el
     mismo clip en bucle > 8 s sin andar = AVISO (R57). Exentos: `"posa": "motivo"` o `"fondo": true`.
 14. SOMBRAS + SSAO (8-dic-2026, U21): toma con 3D (modelo/mundo/diorama/gltf) sin `"ambientacion"` o con
     `"sombra": false` = ERROR.
 15. REPARTO U21 del video (8-dic-2026): mapa 2D ≈ 60 % · minis ≈ 20 % · 3D grande ≤ 7 % · mesa ≈ 5 % del tiempo de
     mapa; AVISO si los minis quedan < 12 % o > 40 %.

Salida legible en español; código de salida 1 si hay algún ERROR (0 si solo hay AVISOS). `--json` = lista de mensajes.
Al final imprime la lista de ★ de cada toma (para copiarla al aviso de render); `--estrellas` imprime solo esa lista
(con `--json`, como {toma: [★…]}; código 1 si a alguna le falta).
`--previos` acepta la carpeta de tomas o la del video (busca `atlas/tomas/` o `tomas/` dentro).
Tomas cuyo nombre empieza por «_» o «prueba» se saltan (pruebas); `--todas` las incluye. Las tomas sin mapa/mundo/
diorama/corte/escritorio (retratos de modelo, G_*) solo pasan los chequeos técnicos (5, 6 y tiempos).
Solo lee: no toca los JSON, no abre navegador ni GPU.
"""
import argparse
import collections
import difflib
import json
import math
import os
import re
import sys
import time
import unicodedata
import urllib.parse

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))          # lo mismo que sirve servidor.py
ATLAS_JS = os.path.join(AQUI, "atlas.js")

# ----------------------------------------------------------------------------------------------- umbrales (ajustables)
INCL_MIN, INCL_MAX = 45.0, 70.0      # 20-45° desde la vertical (referencia: MM 35-45°, ZM 20-30°)
INCL_MIN_3D = 30.0                   # rasante permitido mientras hay 3D grande
GIRO_MAX = 40.0                      # U20/§R59: el mapa nunca de lado ni de cabeza (tomas.py escribe ±35)
INCL_HORIZONTE = 25.0                # por debajo: casi horizontal, se ve el borde/vacío → ERROR
INCL_CENITAL = 80.0                  # por encima ≥ 2 s: plano cenital = «página web», sin maqueta → ERROR
CAM_MIN_DUR = 1.0                    # s seguidos fuera de rango para avisar
DESENFOQUE_MIN = 4.0                 # px a 1080p; el doc pide 8-10 en rasante
HUECO_AVISO, HUECO_ERROR = 4.0, 6.0  # s sin nada nuevo que ENTRE (referencia: cada 2-4 s; gramática: > 5 s = relleno).
                                     # 2-dic: antes 8 s (12 con anclas); la cámara y el tono del mapa ya no cuentan
ESTRELLA_LENTA = 0.8                 # fracción del hueco que una capa ★ en movimiento debe cubrir para sostenerlo
SIM_ESTRELLA = 0.85                  # texto de ★ casi igual a otro → AVISO
DIST_GENERAL = 50.0                  # cámara más lejos que esto = vista general (no va sobre teselas sin letras)
FOCO_ZONA = (0.35, 0.80)             # zona con foco sobre mapa de zona: aviso fuera de esto (objetivo 50-70 % del ancho)
FOCO_CONTINENTE = (0.12, 0.80)       # sobre papel del continente / mosaico: la zona va al 15-25 %
MAPA_FINAL_OP = 0.9                  # la toma termina con el mapa original opaco
CENTINELA = 5e4                     # tiempos ≥ esto = «nunca» a propósito (p. ej. una luz que no se enciende)
DIORAMA_GRANDE = 0.5                 # relieve del diorama (0-1)
MAPA_RELIEVE_GRANDE = 3.0            # relieve del mapa entero (unidades sobre 100 de ancho)
LOSA_ELEV_GRANDE = 4.0               # elev de una losa (unidades): «se levanta pocos mm» en la referencia
GRANDE_TRAMO_MAX = 14.0              # referencia: cada tramo 3D dura 2-14 s y vuelve al 2D
GRANDE_VIDEO_AVISO, GRANDE_VIDEO_ERROR = 0.06, 0.08   # objetivo ~5 % del video; tope 8 % (docs/estilo_atlas3d.md U1)
LOSAS_ARRIBA_MAX = 3                 # «nunca más de 3 arriba»
SIM_TIPOS, SIM_CAM = 0.85, 0.80      # composición casi igual → AVISO
SIM_3D = 0.70                        # misma forma 3D (comparten tipo 3D grande) → ERROR
PASO = 0.1                           # s entre muestras
TIPOS_3D = ("corte", "diorama", "mundo", "relieve", "losa_alta")
META = {"tipo", "nota", "notas", "motivo", "comentario", "estrella", "poseJuego", "arena", "seguro", "crece", "relleno", "contorno"}   # claves de documentación (también las que empiezan por «_»)
# lo que NO entra en la firma de una pieza ★ (posición, orientación, tiempos): misma firma = la misma pieza configurada igual
NO_FIRMA = META | {"t0", "t1", "abre", "dur", "u", "v", "x", "y", "z", "giro", "semilla", "fase", "ancla", "centro", "de",
                   "a", "cada", "retraso"}
CONTEXTO = {"mapa", "mundo", "diorama", "corte", "escritorio"}     # sin ninguna de estas = toma auxiliar (retrato)
NO_COMPOSICION = {"polvo"}           # subproducto automático de losas y banderas: no cuenta para la composición
D_MAPA = 66.7                        # fondo aproximado del mapa (unidades) para medir desplazamientos de cámara


# ================================================================================================ lectura de atlas.js
class Kit:
    """Lo que atlas.js sabe leer: parámetros por tipo de capa, claves animables, claves de escena y de cámara."""

    def __init__(self, ruta=ATLAS_JS):
        self.js = open(ruta, encoding="utf-8").read()
        self.funcs = self._funciones(self.js)
        self.tipo_func = self._despacho()
        self.params = {t: self._lee(f, self.funcs[f][0][0] if self.funcs[f][0] else "c") | {"tipo"}
                       for t, f in self.tipo_func.items() if f in self.funcs}
        anim = set(re.findall(r"claves\(\s*c\.(\w+)", self.js))
        # la flecha pasa `c.dy` por una variable (`alto`) y toma() de tomas.py convierte estas como claves
        self.animables = anim | {"dy", "relieve", "elev", "sale", "op", "gris", "tinteK", "intensidad", "zoom", "oscuro"}
        self.anim_escena = set(re.findall(r"claves\(\s*E\.(\w+)", self.js)) | {"noche", "desenfoque"}
        esc = {k for k in re.findall(r"(?<![\w.$])E\.(\w+)", self.js) if not k.startswith("_")}
        self.escena = esc | {"ancho", "alto", "de", "a", "capas", "camara", "anclas", "anclasXYZ"}
        cam = set()
        if "camaraEn" in self.funcs:
            b = self.funcs["camaraEn"][1]
            cam |= set(re.findall(r"C\('(\w+)'", b)) | set(re.findall(r"(?<![\w.$])[qab]\.(\w+)", b))
        if "sueloSuave" in self.funcs:
            cam |= set(re.findall(r"(?<![\w.$])k\.(\w+)", self.funcs["sueloSuave"][1]))
        self.camara = (cam - {"length", "map", "slice", "push", "forEach"}) | {"t", "u", "v", "dist", "incl", "giro"}

    @staticmethod
    def _funciones(js):
        """{nombre: ([parámetros], cuerpo)} de las funciones de nivel superior (el estilo del archivo: cierran con «}» en
        la columna 0; las de una línea traen sus llaves balanceadas)."""
        out, lineas, i = {}, js.split("\n"), 0
        cab = re.compile(r"^(?:async\s+)?function\s+(\w+)\s*\(([^)]*)\)\s*\{")
        while i < len(lineas):
            m = cab.match(lineas[i])
            if not m:
                i += 1
                continue
            params = [p.split("=")[0].strip() for p in m.group(2).split(",") if p.strip()]
            if lineas[i].count("{") <= lineas[i].count("}"):
                out[m.group(1)] = (params, lineas[i])
                i += 1
                continue
            j = i + 1
            while j < len(lineas) and not re.match(r"^\}\s*;?\s*(//.*)?$", lineas[j]):
                j += 1
            out[m.group(1)] = (params, "\n".join(lineas[i:j + 1]))
            i = j + 1
        return out

    def _despacho(self):
        tipos = {}
        for linea in self.js.split("\n"):
            m = re.search(r"c\.tipo\s*===\s*'(\w+)'", linea)
            if not m or "capas" in linea:
                continue
            f = re.search(r"(capa\w+)\(c\)", linea)
            nombre = f.group(1) if f else "capa" + "".join(p.capitalize() for p in m.group(1).split("_"))
            tipos.setdefault(m.group(1), nombre)
        return tipos

    def _lee(self, func, param, prof=0, visto=None):
        visto = visto or set()
        if (func, param) in visto or func not in self.funcs:
            return set()
        visto.add((func, param))
        cuerpo = self.funcs[func][1]
        p = re.escape(param)
        claves = set(re.findall(rf"(?<![\w.$]){p}\s*\??\.\s*([A-Za-z_$][\w$]*)", cuerpo))
        claves |= set(re.findall(rf"(?<![\w.$]){p}\s*\[\s*['\"](\w+)['\"]\s*\]", cuerpo))
        if prof < 3:                                   # ayudantes que reciben `c` (texturaBandera(c), colgarAdjuntos(obj, c)…)
            for m in re.finditer(r"(?<![\w.$])([A-Za-z_]\w*)\s*\(([^()]*)\)", cuerpo):
                nom, args = m.group(1), [a.strip() for a in m.group(2).split(",")]
                if nom != func and nom in self.funcs and param in args:
                    hp = self.funcs[nom][0]
                    k = args.index(param)
                    if k < len(hp):
                        claves |= self._lee(nom, hp[k], prof + 1, visto)
        return claves


# ================================================================================================ interpolación (= atlas.js)
def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def clamp(x, a=0.0, b=1.0):
    return min(max(x, a), b)


def suave(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def es_claves(k):
    return (isinstance(k, list) and len(k) >= 1 and all(isinstance(p, (list, tuple)) and len(p) == 2 and _num(p[0])
                                                        and _num(p[1]) for p in k))


def claves(k, t, defecto=0.0):
    """[[t, v], …] con suavizado por tramo; número suelto = constante (igual que claves() de atlas.js)."""
    if k is None:
        return defecto
    if _num(k):
        return float(k)
    if not es_claves(k):
        return defecto
    if t <= k[0][0]:
        return k[0][1]
    for i in range(len(k) - 1):
        (a, va), (b, vb) = k[i], k[i + 1]
        if t <= b:
            return va + (vb - va) * suave((t - a) / max(b - a, 1e-6))
    return k[-1][1]


def curva_mono(ts, ys, t):
    n = len(ts)
    if n == 1 or t <= ts[0]:
        return ys[0]
    if t >= ts[-1]:
        return ys[-1]
    d = [(ys[i + 1] - ys[i]) / max(ts[i + 1] - ts[i], 1e-6) for i in range(n - 1)]
    m = [0.0] * n
    for i in range(1, n - 1):
        if d[i - 1] * d[i] <= 0:
            continue
        h0, h1 = ts[i] - ts[i - 1], ts[i + 1] - ts[i]
        w1, w2 = 2 * h1 + h0, h1 + 2 * h0
        m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    i = 0
    while i < n - 2 and t > ts[i + 1]:
        i += 1
    h = ts[i + 1] - ts[i]
    s = (t - ts[i]) / h
    s2, s3 = s * s, s * s * s
    return ((2 * s3 - 3 * s2 + 1) * ys[i] + (s3 - 2 * s2 + s) * h * m[i] + (-2 * s3 + 3 * s2) * ys[i + 1]
            + (s3 - s2) * h * m[i + 1])


CAMPOS_CAM = {"u": .5, "v": .5, "dist": 40.0, "incl": 55.0, "giro": 0.0, "fov": 35.0, "sobre": 0.0}
# `sobre` (15-dic-2026): atlas.js mira a suelo(u, v) + sobre; aquí el suelo no se conoce y todo (dy de las capas incluido) se
# mide desde él, así que `sobre` es la altura del objetivo en el mismo marco que los dy (la `y` absoluta sigue sin medirse)


def camara_en(K, t, curva=True):
    if curva and len(K) > 2:
        ts = [k["t"] for k in K]
        return {f: curva_mono(ts, [k.get(f, d) if _num(k.get(f)) else d for k in K], t) for f, d in CAMPOS_CAM.items()}
    i = 0
    while i < len(K) - 2 and t > K[i + 1]["t"]:
        i += 1
    a, b = K[i], K[min(i + 1, len(K) - 1)]
    s = 0.0
    if b["t"] > a["t"]:
        x = (t - a["t"]) / (b["t"] - a["t"])
        s = clamp(x) if b.get("lineal") else suave(x)
    out = {}
    for f, d in CAMPOS_CAM.items():
        va = a.get(f, d) if _num(a.get(f)) else d
        vb = b.get(f, d) if _num(b.get(f)) else d
        out[f] = va + (vb - va) * s
    return out


def tramos(muestras, cond, paso=PASO):
    """[(t0, t1)] seguidos donde cond(t) es cierto."""
    out, ini = [], None
    for t in muestras:
        if cond(t):
            ini = t if ini is None else ini
        elif ini is not None:
            out.append((ini, t - paso))
            ini = None
    if ini is not None:
        out.append((ini, muestras[-1]))
    return out


# ================================================================================================ la toma
NIVELES = ("ERROR", "AVISO")


class Toma:
    def __init__(self, ruta, datos, g0=None):
        self.ruta, self.d, self.g0 = ruta, datos, g0
        self.nombre = os.path.splitext(os.path.basename(ruta))[0]
        self.a = float(datos.get("a", 0) or 0)
        self.de = float(datos.get("de", 0) or 0)
        self.capas = [c for c in datos.get("capas", []) if isinstance(c, dict)]
        self.cam = [k for k in datos.get("camara", []) if isinstance(k, dict)]
        self.tipos = collections.Counter(c.get("tipo") for c in self.capas)
        self.aux = not (set(self.tipos) & CONTEXTO)
        self.msgs = []
        self.muestras = [round(self.de + i * PASO, 3) for i in range(int(round((self.a - self.de) / PASO)) + 1)] or [0.0]
        self.cam_ok = False
        self.grande = {}          # t → [etiquetas 3D grande activas]
        self.etiquetas_3d = set()
        self.activos_3d = set()   # (tipo, recurso) del escenario 3D

    def msg(self, nivel, t, texto, t2=None):
        self.msgs.append(dict(toma=self.nombre, nivel=nivel, t=None if t is None else round(t, 2),
                              t2=None if t2 is None else round(t2, 2), texto=texto))


def _mmss(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"


def fmt_t(toma, t, t2=None):
    if t is None:
        return "toda la toma"
    loc = f"t={t:.1f}" + (f"-{t2:.1f}" if t2 is not None and abs(t2 - t) > .05 else "") + " s"
    if toma is not None and toma.g0 is not None:
        g = toma.g0 + t
        loc += f" (global {_mmss(g)}" + (f"-{_mmss(toma.g0 + t2)}" if t2 is not None and abs(t2 - t) > .05 else "") + ")"
    return loc


# ================================================================================================ chequeos por toma
def ch_parametros(toma, kit):
    """(6) parámetros que la capa no lee, tipos desconocidos, claves de escena y de cámara que atlas.js ignora."""
    def sugerir(k, conocidas):
        s = difflib.get_close_matches(k, sorted(conocidas), n=1, cutoff=.75)
        return s[0] if s else None

    de_modulos = _tipos_modulos(toma.d.get("modulos"))
    for i, c in enumerate(toma.capas):
        tipo = c.get("tipo")
        t0 = c.get("t0") if _num(c.get("t0")) else None
        if tipo in de_modulos:
            continue                                      # capa de un módulo propio (E.modulos, p. ej. Kit NFL): sus parámetros los lee él
        if tipo not in kit.params:
            s = sugerir(str(tipo), kit.params)
            toma.msg("ERROR", t0, f"capa #{i} tipo «{tipo}» desconocido: atlas.js la IGNORA"
                     + (f" (¿«{s}»?)" if s else f" (tipos: {', '.join(sorted(kit.params))})"))
            continue
        conocidas = kit.params[tipo]
        for k in c:
            if k in conocidas or k in META or k.startswith("_"):
                continue
            s = sugerir(k, conocidas)
            if s:
                toma.msg("ERROR", t0, f"{tipo} #{i}: «{k}» no lo lee {kit.tipo_func.get(tipo, 'atlas.js')} (¿typo de «{s}»?): no hace nada")
            else:
                toma.msg("AVISO", t0, f"{tipo} #{i}: «{k}» no lo lee atlas.js (no hace nada). Lee: {', '.join(sorted(conocidas - {'tipo'}))}")
    for k in toma.d:
        if k in kit.escena or k in META or k.startswith("_"):
            continue
        s = difflib.get_close_matches(k, sorted(kit.escena), n=1, cutoff=.75)
        toma.msg("ERROR" if s else "AVISO", None, f"clave de escena «{k}» que atlas.js no lee" + (f" (¿«{s[0]}»?)" if s else ""))
    vistos = set()
    for j, q in enumerate(toma.cam):
        for k in q:
            if k in kit.camara or k in META or k.startswith("_") or k in vistos:
                continue
            vistos.add(k)
            s = difflib.get_close_matches(k, sorted(kit.camara), n=1, cutoff=.75)
            toma.msg("ERROR" if s else "AVISO", q.get("t") if _num(q.get("t")) else None,
                     f"clave de cámara «{k}» que camaraEn no lee" + (f" (¿«{s[0]}»?)" if s else ""))


def _tipos_modulos(urls):
    """tipos de capa que registran los módulos de E.modulos (`export function registrar` → `return { tipo: fn, … }`)."""
    tipos = set()
    for u in urls or []:
        f = _resolver(u)
        if not f or not os.path.exists(f):
            continue
        # el return que solo lleva «tipo: función» (los de funciones internas del módulo, con métodos o valores sueltos, no cuentan)
        m = re.search(r"export\s+function\s+registrar[\s\S]*?return\s*(\{\s*(?:\w+\s*:\s*\w+\s*,?\s*)+\})", open(f, encoding="utf-8").read())
        if m:
            tipos |= set(re.findall(r"(\w+)\s*:", m.group(1)))
        else:                                         # funciones escritas ahí mismo: el último «return {» de registrar, claves «tipo: async c => …»
            j = open(f, encoding="utf-8").read().rpartition("\n  return {")[2] if "export function registrar" in open(f, encoding="utf-8").read() else ""
            tipos |= set(re.findall(r"(\w+)\s*:\s*async\s+c\s*=>", j))
    return tipos


def _resolver(ruta):
    """ruta como la pide el navegador → archivo en disco (None = remota, no se comprueba)."""
    r = urllib.parse.unquote(ruta.split("?")[0].split("#")[0])
    if re.match(r"^[a-z]+://", r, re.I) or r.startswith("data:"):
        return None
    if r.startswith("/zam/"):
        return None                                   # puente a wow.zamimg.com con caché (servidor.py)
    if r.startswith("/"):
        return os.path.join(RAIZ, *r.lstrip("/").split("/"))
    return os.path.normpath(os.path.join(AQUI, *r.split("/")))       # relativa a atlas.html


EXT = (".jpg", ".jpeg", ".png", ".webp", ".glb", ".gltf", ".ktx2", ".hdr", ".bin", ".json")
GRAVE = {("mapa", "textura"), ("mapa", "altura"), ("mapa", "foco"), ("losa", "textura"), ("diorama", "textura"),
         ("diorama", "pintura"), ("diorama", "altura"), ("modelo", "gltf"), ("mundo", "gltf")}


def ch_archivos(toma, cache):
    """(5) texturas y modelos que no existen. Los que atlas.js carga con await sin respaldo tumban la toma → ERROR."""
    def existe(ruta):
        if ruta not in cache:
            p = _resolver(ruta)
            ok = True if p is None else os.path.exists(p)
            if ok and p and p.lower().endswith(".gltf"):          # .gltf con buffers/imágenes aparte
                try:
                    g = json.load(open(p, encoding="utf-8"))
                    for x in g.get("buffers", []) + g.get("images", []):
                        u = x.get("uri")
                        if u and not u.startswith("data:") and not os.path.exists(os.path.join(os.path.dirname(p), urllib.parse.unquote(u))):
                            ok = False
                except (OSError, ValueError):
                    ok = False
            cache[ruta] = ok
        return cache[ruta]

    def recorre(x, tipo, i, clave, t0, dentro_de=None):
        if isinstance(x, dict):
            for k, v in x.items():
                recorre(v, tipo, i, k if dentro_de is None else dentro_de, t0, dentro_de)
        elif isinstance(x, list):
            for v in x:
                recorre(v, tipo, i, clave, t0, clave if isinstance(v, dict) else dentro_de)
        elif isinstance(x, str) and (x.lower().split("?")[0].endswith(EXT) or clave in ("textura", "gltf", "altura", "pintura", "foco", "aguaMapa")):
            if not existe(x):
                grave = (tipo, clave) in GRAVE and dentro_de is None
                extra = "" if grave else " (tiene respaldo o es opcional: sale sin él)"
                toma.msg("ERROR" if grave else "AVISO", t0, f"{tipo} #{i}.{clave}: NO EXISTE {x}{extra}")

    for i, c in enumerate(toma.capas):
        t0 = c.get("t0") if _num(c.get("t0")) else None
        recorre({k: v for k, v in c.items() if k != "tipo"}, c.get("tipo"), i, None, t0)


def ch_tiempos(toma, kit):
    """Tiempos fuera de la toma: la capa nunca se ve (o se quedó en segundos GLOBALES: toma() solo convierte t0/t1/t y
    las claves que conoce)."""
    a = toma.a

    def revisa(valor, donde, t_de_capa=None, es_inicio=True):
        if not _num(valor) or not es_inicio:
            return
        if valor >= CENTINELA:                         # 1e6 (menos el inicio global de la toma): «nunca» a propósito
            toma.msg("AVISO", t_de_capa, f"{donde} = {valor:.0f}: valor centinela, NUNCA actúa en esta toma (si sobra, quítala)")
        elif valor > a + .01:
            glob = valor > max(2 * a, a + 30)
            toma.msg("ERROR" if glob else "AVISO", t_de_capa,
                     f"{donde} = {valor:.2f} s está FUERA de la toma (0-{a:.1f})"
                     + (": parece segundo GLOBAL sin pasar a local" if glob else ": nunca se ve"))
        elif valor < -5:
            toma.msg("AVISO", None, f"{donde} = {valor:.2f} s (muy negativo: ¿se restó dos veces el inicio de la toma?)")

    for i, c in enumerate(toma.capas):
        tipo = c.get("tipo")
        revisa(c.get("t0"), f"{tipo} #{i}.t0")
        revisa(c.get("abre"), f"{tipo} #{i}.abre")
        if isinstance(c.get("crecer"), list) and c["crecer"]:
            revisa(c["crecer"][0], f"{tipo} #{i}.crecer[0]")
        if isinstance(c.get("camina"), list) and c["camina"] and isinstance(c["camina"][0], list):
            revisa(c["camina"][0][0], f"{tipo} #{i}.camina (primer tiempo)")
        for k, v in c.items():
            if k in kit.animables and es_claves(v) and len(v) > 1:
                revisa(min(p[0] for p in v), f"{tipo} #{i}.{k} (primera clave)")
    for k in kit.anim_escena:
        v = toma.d.get(k)
        if es_claves(v) and len(v) > 1:
            revisa(min(p[0] for p in v), f"escena.{k} (primera clave)")


def ch_camara_basica(toma):
    """claves de cámara completas y ordenadas (si no, curvaMono divide entre cero y la cámara sale NaN)."""
    if not toma.cam:
        toma.msg("ERROR", None, "la toma no tiene claves de cámara")
        return False
    ok = True
    for j, q in enumerate(toma.cam):
        falta = [f for f in ("t", "u", "v", "dist", "incl") if not _num(q.get(f))]
        if falta:
            toma.msg("ERROR", q.get("t") if _num(q.get("t")) else None, f"clave de cámara #{j} sin {', '.join(falta)}")
            ok = False
    if ok:
        ts = [q["t"] for q in toma.cam]
        for j in range(1, len(ts)):
            if ts[j] <= ts[j - 1]:
                toma.msg("ERROR", ts[j], f"claves de cámara desordenadas o repetidas (#{j - 1} t={ts[j - 1]} → #{j} t={ts[j]})")
                ok = False
        if ts[0] > .05:
            toma.msg("AVISO", 0, f"la primera clave de cámara está en t={ts[0]}: antes la cámara está congelada")
    return ok


def actividad_3d(toma):
    """(3) qué 3D grande hay en cada muestra."""
    for t in toma.muestras:
        act = []
        for c in toma.capas:
            tipo = c.get("tipo")
            if tipo == "corte":
                act.append(("corte", json.dumps(c.get("montana"))))
            elif tipo == "diorama":
                if claves(c.get("relieve"), t, 0) > DIORAMA_GRANDE and claves(c.get("op"), t, 1) > .5:
                    act.append(("diorama", c.get("pintura") or json.dumps(c.get("caja"))))
            elif tipo == "mundo":
                rel = 1.0 if c.get("relieve") is None else claves(c.get("relieve"), t, 1)
                if claves(c.get("op"), t, 1) > .5 and rel > .5:
                    act.append(("mundo", c.get("gltf")))
            elif tipo == "mapa":
                if "mundo" not in toma.tipos and claves(c.get("relieve"), t, 0) >= MAPA_RELIEVE_GRANDE and claves(c.get("op"), t, 1) > .5:
                    act.append(("relieve", c.get("textura")))
            elif tipo == "losa":
                if (claves(c.get("elev"), t, 0) > LOSA_ELEV_GRANDE and claves(c.get("op"), t, 1) > .5
                        and claves(c.get("sale"), t, 1) > .5):
                    act.append(("losa_alta", json.dumps(c.get("poligono"))))
        toma.grande[t] = act
        for e in act:
            toma.etiquetas_3d.add(e[0])
            toma.activos_3d.add(e)


def ch_camara(toma):
    """(1) desenfoque y ángulo de la cámara."""
    d = toma.d.get("desenfoque")
    # 22-dic-2026 (gaia_arenas_jugadas): la capa `pro` trae lente de cine (profundidad de campo óptica): `lente.apertura` la enciende
    ap = next((c["lente"].get("apertura") for c in toma.capas if c.get("tipo") == "pro" and isinstance(c.get("lente"), dict)), None)
    optica = ap is not None and max(claves(ap, t, 0) for t in toma.muestras) >= .5
    if (d is None or (_num(d) and d <= .05)) and optica:
        pass
    elif d is None or (_num(d) and d <= .05):
        toma.msg("ERROR", None, "SIN desenfoque: la referencia usa profundidad de campo SIEMPRE → \"desenfoque\": 8 (8-10 en rasante)")
    elif es_claves(d) or _num(d):
        apag = tramos(toma.muestras, lambda t: claves(d, t, 0) <= .05)
        for a, b in apag:
            if b - a >= CAM_MIN_DUR:
                toma.msg("AVISO", a, "desenfoque apagado (0) en este tramo", b)
        mx = max(claves(d, t, 0) for t in toma.muestras)
        if 0.05 < mx < DESENFOQUE_MIN:
            toma.msg("AVISO", None, f"desenfoque máximo {mx:.1f} px: muy débil (8-10 en rasante)")
    if not toma.cam_ok or "corte" in toma.tipos:
        return                                            # el corte ya es ERROR; su cámara es de lado por fuerza
    curva = toma.d.get("curva") is not False
    gir = [((camara_en(toma.cam, t, curva)["giro"] + 180) % 360) - 180 for t in toma.muestras]
    gk = [((q["giro"] + 180) % 360) - 180 for q in toma.cam if _num(q.get("giro"))]
    peor = max([abs(g) for g in gir + gk] or [0])
    # 20-dic-2026 (gaia_arenas_jugadas): una toma que NACE de un cuadro del juego (`poseJuego`: true, la cámara abre y cierra
    # con la pose resuelta de la captura) y no lleva papel (`mapa`) no tiene «norte arriba» que respetar: el giro lo manda el juego
    # 22-dic-2026: `arena`: true = la toma ENTERA pasa dentro de una arena 3D (docs/estilo_atlas3d.md §15), sin papel que girar
    es_arena = toma.d.get("arena") is True and "mapa" not in toma.tipos and "mundo" in toma.tipos
    exenta = es_arena or (toma.d.get("poseJuego") is True and "mapa" not in toma.tipos)
    if peor > GIRO_MAX and exenta:
        toma.msg("AVISO", None, f"giro {peor:.0f}° permitido: toma con " + ("`arena`" if es_arena else "`poseJuego` (abre y cierra con la pose de la captura)") + " y sin mapa de papel")
    elif peor > GIRO_MAX:                                 # U20 / RGC §R59 (8-dic-2026)
        toma.msg("ERROR", None, f"mapa GIRADO {peor:.0f}° (máx ±{GIRO_MAX:g}°): el mapa va SIEMPRE en su orientación original, "
                 f"norte arriba; girar un poco sí, de lado o de cabeza nunca (se confunde)")
    incl = {t: camara_en(toma.cam, t, curva)["incl"] for t in toma.muestras}

    def fuera(t):
        i = incl[t]
        lo = INCL_MIN_3D if toma.grande.get(t) else INCL_MIN
        return i < lo or i > INCL_MAX

    for a, b in tramos(toma.muestras, fuera):
        if b - a + PASO < CAM_MIN_DUR:
            continue
        seg = [incl[t] for t in toma.muestras if a <= t <= b]
        lo, hi = min(seg), max(seg)
        tapa_fondo = any(c.get("tipo") == "ambiente" and (c.get("cielo") or c.get("niebla")) for c in toma.capas)
        # 15-dic-2026 (mc_herobrine): la zona VOXEL que ya brotó cuenta como 3D para el rasante (§11.1: «cámara a ras mirando
        # arriba», el mundo de bloques llena el cuadro hasta el cielo); deja de contar cuando se hunde (`hunde`)
        vox = [c for c in toma.capas if c.get("tipo") == "voxel"]

        def con_vox(t):
            return any(t >= float(c.get("sube0") or 0) and t < float(c.get("hunde") or 1e9) for c in vox)
        con_3d = all(toma.grande.get(t) or con_vox(t) for t in toma.muestras if a <= t <= b and incl[t] < INCL_HORIZONTE)
        if lo < INCL_HORIZONTE and con_3d and tapa_fondo:
            # 15-dic-2026 (director, choque con §R73 ingrediente 6 «cámara a ras que mira ARRIBA»): con 3D grande y un
            # `ambiente` con cielo o niebla que tapa el fondo, el rasante es de diseño → AVISO; sin eso sigue siendo ERROR
            toma.msg("AVISO", a, f"rasante §R73 (incl {lo:.0f}): comprobar en cuadros que no se ve el borde ni el vacío", b)
        elif lo < INCL_HORIZONTE:
            toma.msg("ERROR", a, f"cámara casi HORIZONTAL (incl {lo:.0f} = {90 - lo:.0f}° desde la vertical): se ve el borde y el "
                     f"vacío; va entre 20 y 45° (incl 45-70)", b)
        elif hi > INCL_CENITAL and b - a >= 2.0:
            toma.msg("ERROR", a, f"plano CENITAL (incl {hi:.0f} = {90 - hi:.0f}° desde la vertical) {b - a:.1f} s: se ve plano, "
                     f"como página web; inclínala a 20-45° (incl 45-70)", b)
        elif hi > INCL_MAX:
            toma.msg("AVISO", a, f"cámara muy cenital (incl hasta {hi:.0f} = {90 - hi:.0f}° desde la vertical); la referencia va a "
                     f"20-45° (incl 45-70)", b)
        elif any(toma.grande.get(t) for t in toma.muestras if a <= t <= b):
            toma.msg("AVISO", a, f"cámara demasiado rasante aun con 3D grande (incl {lo:.0f} = {90 - lo:.0f}° desde la vertical); "
                     f"con 3D se permite hasta incl {INCL_MIN_3D:g} (el doc pide 34-40 al subir)", b)
        else:
            toma.msg("AVISO", a, f"cámara rasante sin 3D grande (incl {lo:.0f} = {90 - lo:.0f}° desde la vertical); en 2D va a "
                     f"20-45° (incl 45-70)", b)


def subidas(v, bajo, alto):
    """tiempos en que unas claves [[t, x], …] pasan de ≤ bajo a ≥ alto (con histéresis): el instante en que empieza a subir."""
    if not es_claves(v):
        return []
    out, abajo, t_ini = [], v[0][1] <= bajo, v[0][0]
    for t, x in v:
        if x <= bajo:
            abajo, t_ini = True, t
        elif x >= alto and abajo:
            out.append(t_ini)
            abajo = False
    return out


def eventos(toma, kit=None):
    """[(t, qué)] de lo que ENTRA en el cuadro (2-dic, revisión): t0 de una capa (menos el polvo, que acompaña a otra), una
    capa que aparece (op/sale de < .3 a ≥ .5), una losa que sube (elev), un diorama/mundo que sube (relieve), abre, crecer,
    un modelo que empieza a caminar y los eventos 2D de `_eventos2d.json`. NO cuentan la cámara, el tono del mapa (gris,
    oscuro, tinteK, zoom), la luz, la noche, el desenfoque ni las salidas: con eso una toma «se movía» sin enseñar nada."""
    ev = []
    for c in toma.capas:
        tipo = c.get("tipo")
        if _num(c.get("t0")) and tipo not in NO_COMPOSICION:
            ev.append((c["t0"], f"entra {tipo}"))
        if _num(c.get("abre")):
            ev.append((c["abre"], f"{tipo} se abre"))
        # piezas con su propio instante (marcas de equis_tesoro, iconos, puntos de rumor_dlg…): cada una ENTRA (11-dic)
        for k in ("marcas", "iconos", "puntos", "items"):
            for q in c.get(k) or []:
                if isinstance(q, dict) and _num(q.get("t")):
                    ev.append((q["t"], f"entra {tipo} ({k})"))
                elif isinstance(q, dict) and _num(q.get("t0")):       # marcas de anillo_razas: una placa se enciende
                    ev.append((q["t0"], f"{tipo}: se enciende ({k})"))
        if tipo == "lazo_mara":                                       # tes_parejas_nunca (17-dic): cada lazo con trampa revienta
            ev += [(q["rompe"], f"{tipo}: revienta") for q in c.get("items") or [] if isinstance(q, dict) and _num(q.get("rompe"))]
        if tipo in ("tramos_gemelos", "colmillo_medidor", "reloj_tramos", "pedestal_recarga", "balanza_monedas", "clones_arco"):
            for k in ("funde", "recarga"):                            # tes_recompensas_nunca (16-dic): lo que entra dentro de la ★
                if _num(c.get(k)):
                    ev.append((c[k], f"{tipo}: {k}"))
            for k in ("oro", "salto"):
                q = c.get(k)
                if isinstance(q, list) and len(q) >= 2 and _num(q[1]):
                    ev.append((q[1], f"{tipo}: {k}"))
            for k in ("fantasma", "fijo", "veces"):
                q = c.get(k)
                if isinstance(q, list) and len(q) >= 2 and _num(q[1]):
                    ev.append((q[1], f"{tipo}: {k}"))
            for k in ("sectores", "lados", "fichas"):
                ev += [(q["t"], f"{tipo}: {k}") for q in c.get(k) or [] if isinstance(q, dict) and _num(q.get("t"))]
            for k in ("llena", "gasta"):
                q = c.get(k)
                if isinstance(q, list) and q and isinstance(q[0], list):
                    ev.append((q[0][0], f"{tipo}: {k}"))
        if tipo == "tragaperras":                                     # el rodillo frena / gira a lo loco (16-dic)
            ev += [(q[0], f"{tipo}: frena") for q in c.get("paradas") or [] if isinstance(q, list) and _num(q[0])]
            ev += [(q[0], f"{tipo}: gira") for q in c.get("rapido") or [] if isinstance(q, list) and _num(q[0])]
        if tipo == "etiquetas_nivel" and _num(c.get("revela")):       # las etiquetas se voltean (16-dic)
            ev.append((c["revela"], f"{tipo}: se voltean"))
        if tipo == "escalera_niveles" and isinstance(c.get("ficha"), dict):      # la ficha TU NIVEL sale y se para (16-dic)
            ev += [(c["ficha"][k], f"{tipo}: ficha {k}") for k in ("t0", "t1") if _num(c["ficha"].get(k))]
        if tipo == "contador_hielo":                                  # tes_recompensas_nunca (16-dic): se congela, grieta, fantasma
            ev += [(c[k], f"{tipo}: {k}") for k in ("congela", "grieta") if _num(c.get(k))]
            if isinstance(c.get("fantasma"), list) and len(c["fantasma"]) > 1 and _num(c["fantasma"][1]):
                ev.append((c["fantasma"][1], f"{tipo}: fantasma"))
        for k in ("mordida", "tc", "lunas"):                          # pasaporte_dlg, cara_cita, circulo_lobo (11-dic)
            if _num(c.get(k)):
                ev.append((c[k], f"{tipo}: {k}"))
        if isinstance(c.get("cara"), dict) and _num(c["cara"].get("t0")):
            ev.append((c["cara"]["t0"], f"entra {tipo} (cara)"))
        if tipo == "monedas_dlg" and isinstance(c.get("cuenta"), list):  # la pila cambia de rumbo (sube / se desploma)
            cu = c["cuenta"]
            ev += [(cu[0][0], f"{tipo}: la pila arranca")] if len(cu) > 1 and cu[1][1] != cu[0][1] else []
            ev += [(cu[i][0], f"{tipo}: la pila cambia") for i in range(1, len(cu) - 1)
                   if (cu[i][1] - cu[i - 1][1]) * (cu[i + 1][1] - cu[i][1]) <= 0 and cu[i][1] != cu[i - 1][1]]
        for q in c.get("figuras") or []:                  # retratos_dlg: cada medallón entra y cambia de estado
            if isinstance(q, dict) and _num(q.get("t0")):
                ev.append((q["t0"], f"entra {tipo} (figura)"))
                ev += [(q[k], f"{tipo}: figura {k}") for k in ("cura", "garra", "tacha") if _num(q.get(k))]
                ev += [(t, f"{tipo}: figura a gris") for t in subidas(q.get("gris"), .3, .5)]
        if tipo == "rumor_dlg" and _num(c.get("t0")) and isinstance(c.get("origen"), list):
            ou, ov = c["origen"][:2]; vel = c.get("vel") or 16      # el globo brota cuando llega el frente (atlas.js)
            for q in c.get("puntos") or []:
                if isinstance(q, dict) and not _num(q.get("t")) and _num(q.get("u")):
                    ev.append((c["t0"] + math.hypot((q["u"] - ou) * 100, (q["v"] - ov) * 75) / vel, "brota globo rumor_dlg"))
        if isinstance(c.get("crecer"), list) and c["crecer"] and _num(c["crecer"][0]):
            ev.append((c["crecer"][0], f"{tipo} crece"))
        cam = c.get("camina")
        if isinstance(cam, list):
            quieto = True
            for p, q in zip(cam, cam[1:]):
                if not (isinstance(p, list) and isinstance(q, list) and len(p) == 3 and len(q) == 3):
                    continue
                anda = p[1:] != q[1:]
                if anda and quieto:
                    ev.append((p[0], f"{tipo} echa a andar"))
                quieto = not anda
        for k in ("op", "sale"):
            ev += [(t, f"aparece {tipo} ({k})") for t in subidas(c.get(k), .3, .5)]
        if tipo == "cartel_mc":                              # mc_farlands (19-dic): cada línea del letrero se escribe
            ev += [(t, f"{tipo}: se escribe una línea") for t in c.get("revela") or [] if _num(t)]
            if _num(c.get("aparece")):
                ev.append((c["aparece"], f"{tipo}: brota"))
        if tipo == "ente_mc" and isinstance(c.get("mira"), list) and c["mira"] and _num(c["mira"][0]):
            ev.append((c["mira"][0], f"{tipo}: voltea a la cámara"))
        if tipo == "ente_mc":                                # mc_herobrine (15-dic): se arma, se encienden los ojos, se aplana
            for k in ("materializa", "aplana"):
                if isinstance(c.get(k), list) and c[k] and _num(c[k][0]):
                    ev.append((c[k][0], f"{tipo}: {k}"))
            ev += [(t, f"{tipo}: se encienden los ojos") for t in subidas(c.get("ojos"), .3, .5)]
        if tipo == "voxel":                                  # cambios HORNEADOS en la malla (pop/fuera de mundos.py, 15-dic):
            for q in c.get("_horneados") or []:              # [[t, "qué"]] declarados por la toma (túnel, pirámide, hojas…)
                if isinstance(q, list) and len(q) == 2 and _num(q[0]):
                    ev.append((q[0], f"voxel: {q[1]}"))
        if tipo == "cuadro_mc":                              # el cuadro se abre como puerta / brillan los ojos
            ev += [(t, f"{tipo}: se abre") for t in subidas(c.get("gira"), 10, 60)]
            ev += [(t, f"{tipo}: brillan los ojos") for t in subidas(c.get("ojos"), .5, 1.5)]
        if tipo == "destellos_mc":                           # cada par de píxeles que se enciende
            for q in c.get("puntos") or []:
                if isinstance(q, dict):
                    ev += [(t, f"{tipo}: se enciende") for t in subidas(q.get("op"), .3, .5)]
        if tipo == "particulas_mc":                          # estallidos con su instante (poof, explosión, brillo); no el ambiente
            for q in c.get("grupos") or []:
                if isinstance(q, dict) and q.get("clase") in ("humo", "explosion", "brillo", "chispa", "corazon") and _num(q.get("t0")):
                    ev.append((q["t0"], f"{tipo}: {q['clase']}"))
        if tipo == "losa":
            ev += [(t, "sube losa") for t in subidas(c.get("elev"), .3, .5)]
        if tipo in ("diorama", "mundo"):
            ev += [(t, f"sube {tipo}") for t in subidas(c.get("relieve"), .2, .5)]
    ev += [(t, f"2D: {q}") for t, q in getattr(toma, "ev2d", [])]
    return sorted((t, q) for t, q in ev if toma.de - .01 <= t <= toma.a + .01)


def tramos_activos(c, a):
    """[(t0, t1)] en que una capa se está moviendo: claves que cambian, camina, `dur` desde t0, `cada` (repite) hasta t1."""
    out = []
    for k, v in c.items():
        if es_claves(v):
            out += [(p[0], q[0]) for p, q in zip(v, v[1:]) if abs(q[1] - p[1]) > 1e-6]
    cam = c.get("camina")
    if isinstance(cam, list):
        out += [(p[0], q[0]) for p, q in zip(cam, cam[1:]) if isinstance(p, list) and isinstance(q, list)
                and len(p) == 3 and len(q) == 3 and p[1:] != q[1:]]
    t0 = c.get("t0") if _num(c.get("t0")) else 0.0
    if _num(c.get("dur")):
        out.append((t0, t0 + c["dur"]))
    if _num(c.get("cada")):
        out.append((t0, c["t1"] if _num(c.get("t1")) else a))
    return out


def cubierto(tramos_, t1, t2):
    """fracción de (t1, t2) cubierta por la unión de los tramos."""
    seg = sorted((max(a, t1), min(b, t2)) for a, b in tramos_ if b > t1 and a < t2)
    tot, fin = 0.0, t1
    for a, b in seg:
        if b > fin:
            tot += b - max(a, fin)
            fin = b
    return tot / max(t2 - t1, 1e-6)


def ch_huecos(toma, kit=None):
    """(2) más de 4 s sin nada nuevo que ENTRE en el cuadro (AVISO); más de 6 s, ERROR. Sin excepción por tener anclas:
    la capa 2D cuenta solo si está en `_eventos2d.json`. Un ★ lento que se mueve todo el hueco lo baja a AVISO."""
    ev = eventos(toma, kit)
    # VENTANAS de clip real (U13, atlas/tomas/_ventanas.json; 9-dic fo_commonwealth_despues): dentro la toma no está en
    # pantalla (se ve el clip), así que su borde cuenta como cambio de cuadro y lo de dentro no se mide.
    vent = getattr(toma, "vent", [])
    ev = sorted(ev + [(a, "sale al clip real (ventana)") for a, _ in vent] + [(b, "vuelve del clip real") for _, b in vent])
    puntos = [(toma.de, "inicio de la toma")] + ev + [(toma.a, "fin de la toma")]
    anclas = bool(toma.d.get("anclas") or toma.d.get("anclasXYZ") or any(c.get("ancla") for c in toma.capas))
    pista = (" · si la capa 2D anclada mete algo aquí, anótalo en `_eventos2d.json` para que cuente"
             if anclas and not getattr(toma, "ev2d", None) else "")
    lentas = [(i, c) for i, c in enumerate(toma.capas) if c.get("estrella")]
    for (t1, q1), (t2, q2) in zip(puntos, puntos[1:]):
        h = t2 - t1
        if h <= HUECO_AVISO or any(va - .05 <= t1 and t2 <= vb + .05 for va, vb in vent):
            continue
        sostiene = next((f"{c.get('tipo')} #{i}" for i, c in lentas
                         if cubierto(tramos_activos(c, toma.a), t1, t2) >= ESTRELLA_LENTA), None)
        if sostiene and h <= HUECO_ERROR:
            continue                                   # 4-6 s sostenidos por un ★ lento: vale («aguanta toda una cita»)
        nivel = "ERROR" if h > HUECO_ERROR and not sostiene else "AVISO"
        txt = f"{h:.1f} s sin nada nuevo que entre ({q1} → {q2}); la referencia mete algo cada 2-4 s (> {HUECO_ERROR:g} s = ERROR)"
        if sostiene:
            txt += f" · lo sostiene el ★ lento {sostiene}: comprueba que aguanta"
        toma.msg(nivel, t1, txt + pista, t2)


def ch_grande(toma):
    """(3) 3D grande: tramos > 14 s, que no vuelve al 2D, y el corte (4)."""
    tr = tramos(toma.muestras, lambda t: bool(toma.grande.get(t)))
    total = 0.0
    for a, b in tr:
        dur = min(b - a + PASO, toma.a - a)
        total += dur
        etis = sorted({e[0] for t in toma.muestras if a <= t <= b for e in toma.grande[t]})
        if dur > GRANDE_TRAMO_MAX and etis != ["corte"]:          # el corte ya es ERROR por sí mismo
            arena = toma.d.get("arena") is True and "mapa" not in toma.tipos and etis == ["mundo"]   # §15: no hay papel al que volver
            toma.msg("AVISO" if arena else "ERROR", a, ("EXCEPCIÓN `arena`: " if arena else "") + f"3D grande ({', '.join(etis)}) {dur:.1f} s seguidos: la referencia lo usa 2-14 s y vuelve al mapa 2D "
                     f"ORIGINAL; para ubicar, nunca 3D", b)
    if len(tr) > 1 and total > GRANDE_TRAMO_MAX and "corte" not in toma.tipos:
        toma.msg("AVISO", tr[0][0], f"{len(tr)} tramos de 3D grande que suman {total:.1f} s en una sola toma: el 3D es el remate, "
                 f"no el plano base", tr[-1][1])
    if tr and toma.a - tr[-1][1] < PASO * 1.5 and "corte" not in toma.tipos:
        etis = sorted({e[0] for e in toma.grande[toma.muestras[-1]]})
        toma.msg("AVISO", tr[-1][0], f"la toma TERMINA en 3D ({', '.join(etis)}): al alejarse debe volver al mapa 2D ORIGINAL con su "
                 f"textura (relieve → 0 / op del mundo → 0)", toma.a)
    if "mundo" in toma.tipos and "mapa" not in toma.tipos:
        toma.msg("AVISO", None, "mundo real SIN capa «mapa» debajo: no puede volver al mapa 2D original al alejarse")
    for c in toma.capas:
        if c.get("tipo") == "mapa" and "mundo" not in toma.tipos:
            mx = max(claves(c.get("relieve"), t, 0) for t in toma.muestras)
            if mx >= MAPA_RELIEVE_GRANDE:
                ts = [t for t in toma.muestras if claves(c.get("relieve"), t, 0) >= MAPA_RELIEVE_GRANDE]
                toma.msg("AVISO", ts[0], f"el mapa ENTERO sube en relieve (hasta {mx:.1f}): la vista general va en papel PLANO "
                         f"original; solo la zona de la que se habla sube (losa con glow o diorama)", ts[-1])
    toma.seg_3d = total
    n_corte = toma.tipos.get("corte", 0)
    if n_corte:
        toma.msg("ERROR", None, f"capa «corte» (corte lateral de montaña) ×{n_corte}: PLANTILLA PROHIBIDA (R51). Solo si la voz habla "
                 f"de algo que de verdad está DENTRO de una montaña, y con una forma nueva; si no: mapa original + losa/diorama + "
                 f"elementos propios")


def ch_losas(toma):
    """(7) losas que suben sin glow; más de 3 arriba a la vez."""
    for i, c in enumerate(toma.capas):
        if c.get("tipo") != "losa":
            continue
        elevs = [claves(c.get("elev"), t, 0) for t in toma.muestras]
        if max(elevs) <= .3:
            continue
        t_sube = next(t for t, e in zip(toma.muestras, elevs) if e > .3)
        if max(elevs) > LOSA_ELEV_GRANDE:
            toma.msg("AVISO", t_sube, f"losa #{i} sube a {max(elevs):.1f} (> {LOSA_ELEV_GRANDE:g}): en la referencia se levanta «pocos mm» "
                     f"(1.3-2.6); tan alta cuenta como 3D grande")
        if c.get("brillo") is False:
            toma.msg("ERROR", t_sube, f"losa #{i} sube SIN brillo (brillo: false): la zona con foco lleva glow alrededor")
            continue
        bk = max(claves(c.get("brilloK"), t, 1) for t, e in zip(toma.muestras, elevs) if e > .3)
        if bk < .3:
            toma.msg("ERROR", t_sube, f"losa #{i} sube con el glow casi apagado (brilloK {bk:.2f})")
        if _num(c.get("brilloAncho")) and c["brilloAncho"] < .8:
            toma.msg("AVISO", t_sube, f"losa #{i}: brilloAncho {c['brilloAncho']} = halo casi invisible (2.2 por defecto)")
        col = c.get("brillo")
        if isinstance(col, str) and re.match(r"^#[0-9a-fA-F]{6}$", col):
            r, g, b = (int(col[k:k + 2], 16) / 255 for k in (1, 3, 5))
            if max(r, g, b) < .35:
                toma.msg("AVISO", t_sube, f"losa #{i}: brillo {col} muy oscuro (el halo es aditivo: oscuro = no brilla)")
    # una losa con `sale` ≤ .002 se oculta sola (atlas.js): solo cuenta la que está arriba, visible y saliendo
    arriba = tramos(toma.muestras, lambda t: sum(1 for c in toma.capas if c.get("tipo") == "losa"
                                                 and claves(c.get("elev"), t, 0) > .5 and claves(c.get("op"), t, 1) > .5
                                                 and claves(c.get("sale"), t, 1) > .5) > LOSAS_ARRIBA_MAX)
    for a, b in arriba:
        if b - a + PASO >= .5:
            toma.msg("ERROR", a, f"más de {LOSAS_ARRIBA_MAX} losas arriba a la vez: hunde las de la idea anterior (U3: máximo 3, "
                     f"una zona con foco)", b)


def _tam_img(p, cache):
    """(ancho, alto) de una imagen en disco, o None."""
    if p not in cache:
        try:
            from PIL import Image
            with Image.open(p) as im:
                cache[p] = im.size
        except Exception:                                 # noqa: BLE001 — sin PIL o imagen ilegible: no se mide
            cache[p] = None
    return cache[p]


def ch_registro(toma, cache):
    """(12) el papel y las losas en el MISMO registro u,v: orla declarada = orla real de la textura; losas del mismo rect."""
    tam = {}
    norm = lambda p: os.path.normcase(os.path.normpath(p))
    prefijos = {}                                         # prefijo <rect> del papel → índice de la capa
    for i, c in enumerate(toma.capas):
        if c.get("tipo") != "mapa" or not isinstance(c.get("textura"), str):
            continue
        p = _resolver(c["textura"])
        if not p or not os.path.exists(p):
            continue                                      # remota o ausente (ch_archivos ya lo dice)
        m = re.match(r"^(.*)_base(_orla)?(\.[a-z0-9]+)$", p, re.I)
        if m:
            prefijos[norm(m.group(1))] = i
        if not c.get("orlaReal"):
            continue
        dicha = c.get("orla") or 0
        if not (m and m.group(2)):
            toma.msg("AVISO", None, f"mapa #{i}: orlaReal con una textura que no se llama <rect>_base_orla: no puedo medir "
                                    f"su orla real (debe ser exactamente \"orla\": {dicha:g})")
            continue
        base = m.group(1) + "_base" + m.group(3)
        so, sb = _tam_img(p, tam), (_tam_img(base, tam) if os.path.exists(base) else None)
        if not (so and sb):
            toma.msg("AVISO", None, f"mapa #{i}: no encuentro {os.path.basename(base)} para medir la orla real de "
                                    f"{os.path.basename(p)} (debe ser exactamente \"orla\": {dicha:g})")
            continue
        rx, ry = (so[0] / sb[0] - 1) / 2, (so[1] / sb[1] - 1) / 2
        if abs(rx - dicha) > .01 or abs(ry - dicha) > .01:
            k = (1 + 2 * dicha) / (1 + 2 * rx)
            toma.msg("ERROR", None, f"mapa #{i}: {os.path.basename(p)} trae orla {rx:.2f} por lado ({so[0]} px contra {sb[0]} "
                                    f"de la base) pero la capa dice \"orla\": {dicha:g}: atlas.js estira el papel ×{k:.2f} desde "
                                    f"el centro y las losas, banderas y puntos caen CORRIDOS de su zona pintada. Pon "
                                    f"\"orla\": {rx:.2f} (o mídela de la textura); no lo compenses con la losa ni la cámara")
    if not prefijos:
        return
    for i, c in enumerate(toma.capas):
        if c.get("tipo") != "losa" or not isinstance(c.get("textura"), str):
            continue
        p = _resolver(c["textura"])
        m = re.match(r"^(.*)_losas(\.[a-z0-9]+)$", p or "", re.I)
        if not m or not os.path.exists(p):
            continue
        if norm(m.group(1)) not in prefijos:
            papel = toma.capas[next(iter(prefijos.values()))].get("textura")
            toma.msg("ERROR", None, f"losa #{i}: su textura {os.path.basename(p)} es de OTRO rect que el papel de la toma "
                                    f"({os.path.basename(str(papel))}): las u,v de la losa son las del papel y su dibujo sale "
                                    f"corrido. Usa <rect del papel>_losas")
            continue
        base = m.group(1) + "_base" + m.group(2)
        sl, sb = _tam_img(p, tam), (_tam_img(base, tam) if os.path.exists(base) else None)
        if sl and sb and abs(sl[0] / sl[1] - sb[0] / sb[1]) > .005:
            toma.msg("ERROR", None, f"losa #{i}: {os.path.basename(p)} ({sl[0]}×{sl[1]}) no tiene la proporción de "
                                    f"{os.path.basename(base)} ({sb[0]}×{sb[1]}): no cubre el mismo rect que el papel")


def ch_mapa_original(toma):
    """el mapa original (con sus letras gigantes) no se tapa: la referencia casi no lo oscurece."""
    for i, c in enumerate(toma.capas):
        if c.get("tipo") != "mapa" or "mundo" in toma.tipos:
            continue
        for k, lim, txt in (("gris", .5, "gris"), ("oscuro", .5, "oscuro")):
            if c.get(k) is None:
                continue
            for a, b in tramos(toma.muestras, lambda t: claves(c.get(k), t, 0) > lim):
                if b - a >= 2:
                    toma.msg("AVISO", a, f"mapa {txt} > {lim} durante {b - a:.1f} s: el mapa ORIGINAL casi no se ve (la referencia "
                             f"solo lo baja un poco con viñeta y desenfoque)", b)
        if c.get("op") is not None:
            for a, b in tramos(toma.muestras, lambda t: claves(c.get("op"), t, 1) < .3):
                if b - a >= 1 and "diorama" not in toma.tipos:
                    toma.msg("AVISO", a, "el mapa original desaparece (op < .3) sin mundo ni diorama que lo sustituya", b)


def camaras(toma):
    """{t: cámara} de cada muestra (caché en la toma)."""
    if getattr(toma, "_cams", None) is None:
        curva = toma.d.get("curva") is not False
        toma._cams = {t: camara_en(toma.cam, t, curva) for t in toma.muestras} if toma.cam_ok else {}
    return toma._cams


_RECTS = {}


def es_tesela(ruta):
    """textura = recorte de teselas del mapa mundial (sin rótulos): su nombre está en el `_rects.json` de su carpeta."""
    if not isinstance(ruta, str):
        return False
    p = _resolver(ruta)
    if not p:
        return False
    f = os.path.join(os.path.dirname(p), "_rects.json")
    if f not in _RECTS:
        try:
            r = leer_json(f) if os.path.exists(f) else {}
            _RECTS[f] = set(r) if isinstance(r, dict) else set()
        except (OSError, ValueError):
            _RECTS[f] = set()
    return os.path.splitext(os.path.basename(p))[0] in _RECTS[f]


def es_continente(ruta):
    """papel del continente (`atlas/papel/<rect>_base.jpg`) o mosaico de región: la zona va al 15-25 % del ancho."""
    if not isinstance(ruta, str):
        return False
    r = ruta.replace("\\", "/").lower()
    nom = os.path.splitext(os.path.basename(r))[0]
    return "/papel/" in r or nom.endswith("_base") or nom.endswith("_papel") or "mosaico" in nom


def ch_teselas(toma):
    """(9) el recorte de teselas (sin letras) como base de la toma o en vista general (dist > 50): U2."""
    cams = camaras(toma)
    primero = next((i for i, c in enumerate(toma.capas) if c.get("tipo") == "mapa"), None)
    for i, c in enumerate(toma.capas):
        if c.get("tipo") != "mapa" or not es_tesela(c.get("textura")):
            continue
        lejos = [(a, b) for a, b in tramos(toma.muestras, lambda t: claves(c.get("op"), t, 1) > .5
                                           and cams.get(t, {}).get("dist", 0) > DIST_GENERAL) if b - a + PASO >= 1]
        if i != primero and not lejos:
            continue
        por = []
        if i == primero:
            por.append("es la BASE de la toma")
        if lejos:
            por.append(f"se ve con la cámara a dist > {DIST_GENERAL:g} ({sum(b - a for a, b in lejos):.1f} s: vista general)")
        nom = os.path.basename(str(c["textura"]))
        toma.msg("AVISO", lejos[0][0] if lejos else None,
                 f"mapa #{i} = recorte de TESELAS «{nom}» (sin rótulos) y {' y '.join(por)}: la vista general va en el papel / "
                 f"mapa ORIGINAL con sus letras gigantes (`PAPEL()` → `<rect>_base.jpg`, U2); las teselas solo como cara "
                 f"de las losas, relieve o detalle de cerca", lejos[0][1] if lejos else None)


_DIMS = {}


def dims_textura(ruta):
    """(ancho, alto) de una textura sin decodificarla (solo la cabecera)."""
    if ruta not in _DIMS:
        p = _resolver(ruta) if isinstance(ruta, str) else None
        dims = None
        if p and os.path.exists(p):
            try:
                from PIL import Image
                Image.MAX_IMAGE_PIXELS = None
                with Image.open(p) as im:
                    dims = im.size
            except Exception:
                dims = None
        _DIMS[ruta] = dims
    return _DIMS[ruta]


def proyectar(puntos, cam, prof, aspecto):
    """[(x, y)] en coordenadas normalizadas del cuadro (-1..1) de puntos (u, v, altura) con la cámara de atlas.js
    (camaraEn): objetivo en ((u-.5)·100, 0, (v-.5)·prof); cámara a dist con incl sobre el horizonte y giro; fov vertical.
    Comprobado contra K10_guarida.mp4 (14 s: la sala ocupa ≈ 37 % del ancho; esto da 36,5 %)."""
    i, g = math.radians(cam["incl"]), math.radians(cam["giro"])
    tx, tz, d = (cam["u"] - .5) * 100, (cam["v"] - .5) * prof, cam["dist"]
    ty = cam.get("sobre") or 0.0
    cx, cy, cz = tx + d * math.cos(i) * math.sin(g), ty + d * math.sin(i), tz + d * math.cos(i) * math.cos(g)
    f = (-math.cos(i) * math.sin(g), -math.sin(i), -math.cos(i) * math.cos(g))
    r = (math.cos(g), 0.0, -math.sin(g))
    s = (r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0])     # arriba del cuadro = r × f
    tv = math.tan(math.radians(cam.get("fov", 35) or 35) / 2)
    out = []
    for u, v, y in puntos:
        rx, ry, rz = (u - .5) * 100 - cx, y - cy, (v - .5) * prof - cz
        zc = rx * f[0] + ry * f[1] + rz * f[2]
        if zc > .5:
            out.append(((rx * r[0] + rz * r[2]) / (zc * tv * aspecto), (rx * s[0] + ry * s[1] + rz * s[2]) / (zc * tv)))
    return out


def ancho_en_cuadro(puntos, cam, prof, aspecto):
    """fracción del ANCHO del cuadro que ocupan unos puntos (u, v, altura); puede pasar de 1 (se sale del cuadro)."""
    xs = [x for x, _ in proyectar(puntos, cam, prof, aspecto)]
    return (max(xs) - min(xs)) / 2 if len(xs) > 1 else None


def en_cuadro(pol, elev, cam, prof, aspecto):
    """el centro del contorno cae dentro del cuadro."""
    cu, cv = sum(p[0] for p in pol) / len(pol), sum(p[1] for p in pol) / len(pol)
    q = proyectar([(cu, cv, elev)], cam, prof, aspecto)
    return bool(q) and abs(q[0][0]) <= 1 and abs(q[0][1]) <= 1


def ch_encuadre(toma):
    """(10) la zona con foco (losa con glow arriba) ocupa el 50-70 % del ancho sobre mapa de zona (15-25 % sobre el papel
    del continente). Se mide en la meseta de elevación de cada losa y solo mientras su centro está en cuadro: «demasiado
    grande» con la losa sola (nunca baja del tope); «demasiado chica» con todas las losas arriba y en cuadro a la vez
    (un grupo de zonas puede ser el protagonista; una sublosa cuenta con su losa madre)."""
    cams = camaras(toma)
    mapas = [c for c in toma.capas if c.get("tipo") == "mapa"]
    if not cams or not mapas:
        return
    dm = dims_textura(mapas[-1].get("textura"))           # atlas.js: D = 100 · alto / ancho de la (última) textura de mapa
    prof = 100.0 * dm[1] / dm[0] if dm and dm[0] else D_MAPA
    aspecto = (toma.d.get("ancho") or 1920) / (toma.d.get("alto") or 1080)
    continente = es_continente(mapas[0].get("textura"))
    lo, hi = FOCO_CONTINENTE if continente else FOCO_ZONA
    def pol_ok(c):
        return [p for p in c.get("poligono") or [] if isinstance(p, (list, tuple)) and len(p) >= 2 and _num(p[0]) and _num(p[1])]

    losas = [(i, c) for i, c in enumerate(toma.capas) if c.get("tipo") == "losa" and isinstance(c.get("poligono"), list)
             and len(pol_ok(c)) > 2 and c.get("brillo") is not False]

    def arriba(c, t):
        return claves(c.get("elev"), t, 0) > .3 and claves(c.get("op"), t, 1) > .5 and claves(c.get("sale"), t, 1) > .5

    for i, c in losas:
        visibles = [t for t in toma.muestras if claves(c.get("op"), t, 1) > .5 and claves(c.get("sale"), t, 1) > .5]
        if not visibles:
            continue
        emax = max(claves(c.get("elev"), t, 0) for t in visibles)
        if emax <= .3:
            continue
        meseta = [t for t in visibles if claves(c.get("elev"), t, 0) >= .9 * emax and t in cams
                  and en_cuadro(pol_ok(c), claves(c.get("elev"), t, 0), cams[t], prof, aspecto)]
        if len(meseta) * PASO < .5:
            continue
        sola, grupo = [], []
        for t in meseta:
            x = ancho_en_cuadro([(p[0], p[1], claves(c.get("elev"), t, 0)) for p in pol_ok(c)], cams[t], prof, aspecto)
            if x is not None:
                sola.append(x)
            pts = [(p[0], p[1], claves(o.get("elev"), t, 0)) for _, o in losas if arriba(o, t)
                   and en_cuadro(pol_ok(o), claves(o.get("elev"), t, 0), cams[t], prof, aspecto) for p in pol_ok(o)]
            x = ancho_en_cuadro(pts, cams[t], prof, aspecto)
            if x is not None:
                grupo.append(x)
        if not sola:
            continue
        plano = "papel del continente / mosaico: 15-25 %" if continente else "mapa de zona: 50-70 %"
        if grupo and max(grupo) < lo:
            toma.msg("AVISO", meseta[0], f"losa #{i} (zona con foco) ocupa como mucho el {max(grupo):.0%} del ancho ({plano}): "
                     f"acerca la cámara (dist) para que se lea", meseta[-1])
        elif min(sola) > hi:
            toma.msg("AVISO", meseta[0], f"losa #{i} (zona con foco) ocupa al menos el {min(sola):.0%} del ancho ({plano}): se sale "
                     f"del cuadro y se pierde el contexto; aleja la cámara", meseta[-1])


# (12) TODO lo que entra se VE en cuadro (8-dic-2026, RGC §R58 punto 9; el usuario: «verificar que los efectos y objetos,
# textos etc. se vean en pantalla, porque muchas veces quedan fuera de cámara»). Cada capa con (u, v) se proyecta con la
# cámara de la toma mientras está viva: textos y tarjetas con su caja completa, sellos/novas con su radio, modelos y
# banderas con su alto. ERROR si el centro queda FUERA del cuadro ≥ 40 % de su vida o en toda su entrada; ERROR si la caja de
# un texto/tarjeta queda CORTADA (margen 5 %) más de 0,5 s fuera de su entrada y salida; AVISO si el resto se corta > 1 s.
MARGEN_CUADRO = .9                    # |x|,|y| normalizados (-1..1): 5 % del cuadro por lado
SIN_PUNTO = {"mapa", "losa", "polvo", "luz", "ambiente", "niebla", "nieve", "arboles", "diorama", "ruta", "flecha",
             "huellas", "luces", "zarpas", "peones", "fuego", "huevos"}
TEXTOS = {"letrero", "tooltip"}
TRANSITORIOS = {"sello"}             # viven `dur` (+ su desvanecido) si no traen t1


def _caja_letrero(c):
    """(alto, medio ancho) en coordenadas normalizadas de alto (fracción de 2) del rótulo de atlas.js (capaLetrero)."""
    PX, SUB = 64, 36
    texto, sub = str(c.get("texto") or ""), str(c.get("sub") or "")
    # márgenes de cada estilo [izq, der, arriba, abajo] = MARGEN_LETRERO de atlas.js (8-dic-2026)
    m = {"placa": (0, 0, 0, 22), "pergamino": (34, 34, 0, 0), "mision": (10, 10, 0, 0), "piedra": (8, 8, 6, 6),
         "runa": (6, 6, 0, 0), "cinta": (64, 64, 0, 16), "cartel": (10, 54, 0, 0), "tinta": (6, 6, 8, 18),
         "oro": (0, 0, 0, 0), "planta": (0, 0, 0, 0)}.get(c.get("estilo") or "placa", (0, 0, 0, 22))
    h_px = PX * 1.15 + (SUB * 1.3 if sub else 0) + 30 + m[2] + m[3] + 8
    w_px = max(len(texto) * .74 * PX, len(sub) * .6 * SUB) + 60 + m[0] + m[1] + 8
    hf = (c.get("px") or 28) / 1080 * (h_px / PX)
    return 2 * hf, hf * w_px / h_px


_ALTO_GLB = {}


def _alto_glb(ruta):
    """alto (eje Y) del .glb en sus unidades, leído de los min/max de los accesores POSITION (sin cargar la malla)."""
    if ruta not in _ALTO_GLB:
        h = None
        p = _resolver(ruta) if isinstance(ruta, str) else None
        if p and os.path.exists(p):
            try:
                import struct
                with open(p, "rb") as f:
                    cab = f.read(20)
                    g = json.loads(f.read(struct.unpack("<I", cab[12:16])[0]))
                ys = [(a["min"][1], a["max"][1]) for a in g.get("accessors", []) if len(a.get("min") or []) == 3]
                h = max(b for _, b in ys) - min(a for a, _ in ys) if ys else None
            except (OSError, ValueError, KeyError, struct.error):
                h = None
        _ALTO_GLB[ruta] = h
    return _ALTO_GLB[ruta]


def _puntos_capa(c, prof, cam):
    """puntos (u, v, altura) que deben verse de la capa; para textos, None (se mide aparte)."""
    u, v = c["u"], c["v"]
    tipo = c.get("tipo")
    dy = c.get("dy") if _num(c.get("dy")) else 0.0
    g = math.radians(cam["giro"])
    ru, rv = math.cos(g) / 100.0, -math.sin(g) / prof          # vector «derecha» de la cámara en (u, v)
    if tipo in ("sello", "nova"):
        r = float(c.get("radio") or 2)
        return [(u + r / 100, v, 0), (u - r / 100, v, 0), (u, v + r / prof, 0), (u, v - r / prof, 0)]
    if tipo == "lamina":
        a = float(c.get("ancho") or 6) / 2
        return [(u + a / 100, v + a / prof, dy), (u - a / 100, v - a / prof, dy), (u + a / 100, v - a / prof, dy), (u - a / 100, v + a / prof, dy)]
    if tipo in ("modelo", "bandera"):
        h = float(c.get("alto") or 3)
        # 15-dic-2026 (fo_lugares_perturbadores T2): un modelo con `escala` y sin `alto` (utilería del juego a escala REAL,
        # p. ej. una bandera de 0,1 u) medía «3 u» aquí y salía FUERA de cuadro con la cámara a 1 u: se mide su .glb
        if not c.get("alto") and not c.get("ancho") and _num(c.get("escala")) and c.get("gltf"):
            hg = _alto_glb(c["gltf"])
            if hg:
                h = hg * float(c["escala"]) * float(c.get("estiraY") or 1)
        return [(u, v, dy), (u, v, dy + h), (u + ru * h * .4, v + rv * h * .4, dy + h * .5), (u - ru * h * .4, v - rv * h * .4, dy + h * .5)]
    if tipo == "tooltip":
        h = float(c.get("alto") or 3.6)
        dy = c.get("dy") if _num(c.get("dy")) else 3.0
        lin = [str(x[0]) for x in c.get("lineas") or [] if x] + [str(c.get("titulo") or "")]
        w = h * max(1.0, max(len(x) for x in lin) * 23 / (76 + 62 + len(lin) * 62)) / 2
        return [(u + ru * w, v + rv * w, dy), (u - ru * w, v - rv * w, dy), (u + ru * w, v + rv * w, dy + h), (u - ru * w, v - rv * w, dy + h)]
    h = float(c.get("alto") or c.get("tam") or 0) if _num(c.get("alto") or c.get("tam")) else 0.0
    return [(u, v, dy), (u, v, dy + h)] if h else [(u, v, dy)]


def _vida(c, toma):
    t0 = c.get("t0") if _num(c.get("t0")) else toma.de
    if _num(c.get("t1")):
        t1 = c["t1"]
    elif c.get("tipo") in TRANSITORIOS and _num(c.get("dur")):
        t1 = t0 + c["dur"] + .4
    else:
        t1 = toma.a
    return max(t0, toma.de), min(t1, toma.a)


def ch_fuera_de_cuadro(toma):
    cams = camaras(toma)
    mapas = [c for c in toma.capas if c.get("tipo") == "mapa"]
    if not cams or not mapas:
        return
    dm = dims_textura(mapas[-1].get("textura"))
    prof = 100.0 * dm[1] / dm[0] if dm and dm[0] else D_MAPA
    aspecto = (toma.d.get("ancho") or 1920) / (toma.d.get("alto") or 1080)
    for i, c in enumerate(toma.capas):
        tipo = c.get("tipo")
        if tipo in SIN_PUNTO or not (_num(c.get("u")) and _num(c.get("v"))):
            continue
        if c.get("decorado"):        # 16-dic-2026: la CIUDAD entera de un diorama (rodea a la cámara: no es un objeto a encuadrar)
            continue
        t0, t1 = _vida(c, toma)
        vivos = [t for t in toma.muestras if t0 <= t <= t1 and t in cams and claves(c.get("op"), t, 1) > .3]
        if len(vivos) * PASO < .3:
            continue
        entrada = [t for t in vivos if t < t0 + min(1.0, (t1 - t0) / 2)]
        fuera, cortado = [], []
        for t in vivos:
            cam = cams[t]
            if tipo == "letrero":
                q = proyectar([(c["u"], c["v"], c.get("dy") if _num(c.get("dy")) else 3.0)], cam, prof, aspecto)
                if not q:
                    fuera.append(t); continue
                x, y = q[0]
                alto, medio = _caja_letrero(c)
                medio_x = medio / aspecto
                if abs(x) > 1 or abs(y) > 1:
                    fuera.append(t)
                if abs(x) + medio_x > MARGEN_CUADRO or y + alto > MARGEN_CUADRO or y < -MARGEN_CUADRO:
                    cortado.append(t)
                continue
            cc = c
            K_ = c.get("camina")
            if tipo == "modelo" and isinstance(K_, list) and K_ and all(isinstance(p, list) and len(p) >= 3 for p in K_):
                # 15-dic-2026: el modelo que camina ([[t, u, v], …], como atlas.js) se mide donde está en t, no en su u, v de salida
                j = 0
                while j < len(K_) - 2 and t > K_[j + 1][0]:
                    j += 1
                a_, b_ = K_[j], K_[min(j + 1, len(K_) - 1)]
                x_ = clamp((t - a_[0]) / (b_[0] - a_[0])) if b_[0] > a_[0] else 0.0
                cc = dict(c, u=a_[1] + (b_[1] - a_[1]) * x_, v=a_[2] + (b_[2] - a_[2]) * x_)
            pts = _puntos_capa(cc, prof, cam)
            q = proyectar(pts, cam, prof, aspecto)
            cq = proyectar([pts[0]], cam, prof, aspecto)
            if not cq or abs(cq[0][0]) > 1 or abs(cq[0][1]) > 1:
                fuera.append(t)
            if len(q) < len(pts) or any(abs(x) > MARGEN_CUADRO or abs(y) > MARGEN_CUADRO for x, y in q):
                cortado.append(t)
        nombre = f"{tipo} #{i}" + (f" «{c.get('texto') or c.get('titulo')}»" if c.get("texto") or c.get("titulo") else "")
        vida = len(vivos)
        if fuera and (len(fuera) >= .4 * vida or (entrada and all(t in fuera for t in entrada))):
            toma.msg("ERROR", fuera[0], f"{nombre} queda FUERA de cuadro {len(fuera) / vida:.0%} de su vida"
                     + (" y no se ve entrar" if entrada and all(t in fuera for t in entrada) else "")
                     + ": muévelo a donde mira la cámara o lleva la cámara hacia él (R58-9)", fuera[-1])
            continue
        medio = [t for t in cortado if t0 + .45 <= t <= t1 - .4]
        if tipo in TEXTOS and len(medio) * PASO > .5:
            toma.msg("ERROR", medio[0], f"{nombre} sale CORTADO por el borde del cuadro {len(medio) * PASO:.1f} s (margen 5 %): "
                     f"un texto cortado no se lee (R58-9)", medio[-1])
        elif len(medio) * PASO > 1.0:
            toma.msg("AVISO", medio[0], f"{nombre} se sale del cuadro {len(medio) * PASO:.1f} s (margen 5 %) (R58-9)", medio[-1])


def ch_final_mapa(toma):
    """(11) la toma termina en el mapa 2D ORIGINAL opaco (U4: «al alejarse vuelve al mapa 2D ORIGINAL con su textura»)."""
    fin = toma.muestras[-1]
    mapas = [(i, c) for i, c in enumerate(toma.capas) if c.get("tipo") == "mapa"]
    if not mapas:
        toma.msg("AVISO", fin, "la toma termina SIN capa «mapa»: no vuelve al mapa 2D ORIGINAL (U4)")
        return
    vivas = [(i, c, claves(c.get("op"), fin, 1)) for i, c in mapas
             if (not _num(c.get("t0")) or c["t0"] <= fin) and (not _num(c.get("t1")) or c["t1"] >= fin - .05)]
    if not any(op >= MAPA_FINAL_OP for _, _, op in vivas):
        estado = ", ".join(f"mapa #{i} op {op:.2f}" for i, _, op in vivas) or "ningún mapa visible"
        toma.msg("AVISO", fin, f"la toma no termina en el mapa ORIGINAL opaco ({estado}; hace falta op ≥ {MAPA_FINAL_OP:g}): "
                 f"al alejarse vuelve al mapa 2D original con su textura (U4), haya o no 3D")


# ---------------------------------------------------------------- U19/U21 (8-dic-2026): minis que actúan + sombras/SSAO
MINI_QUIETO_ERROR = 3.0              # s con un mini visible sin hacer nada (U21: «los minis ACTÚAN, nunca posan»)
MINI_BUCLE_AVISO = 8.0               # s del mismo clip en bucle sin andar (R57: «sin bucles feos»)
RE_POSA = re.compile(r"stand|idle|reposo|ready|^0$", re.I)
RE_MUERE = re.compile(r"death|dead|muer", re.I)
TIPOS_SOMBRA = {"modelo", "mundo", "diorama"}
RE_PERSONAJE = re.compile(r"/(creature|character|npc[^/]*)/", re.I)   # wow.export: criaturas, personajes y PNJ


def es_mini(c):
    """Un `modelo` que es un PERSONAJE (criatura, raza, PNJ) o que trae animación; la utilería (doodads, WMO) no."""
    return c.get("tipo") == "modelo" and bool(RE_PERSONAJE.search(str(c.get("gltf", "")).replace("\\", "/"))
                                              or any(k in c for k in ("anim", "anims", "camina", "golpes")))


def _f(x, defecto):
    return float(x) if _num(x) else defecto


def ch_minis(toma):
    """(13) U19/U21 · R57 (8-dic-2026, «minis que actúan, nunca posan»): un `modelo` visible más de 3 s seguidos sin
    hacer nada = ERROR. Cuenta como actuar: entrar (1 s), un tramo de `anims` con clip que no sea de reposo (todo el
    tramo; uno de reposo cuenta 0,8 s como gesto), andar (`camina` que cambia de lugar) y cada `golpes` (0,6 s). Un
    `anim` único que no es de reposo actúa toda la toma, pero en bucle más de 8 s sin andar es AVISO. Tras un clip de
    muerte el cuerpo ya no cuenta. Solo personajes (`es_mini`: criatura/raza/PNJ o con animación); la utilería no.
    Exentos: capa con `"posa": "motivo"` o `"fondo": true` (adorno lejano)."""
    for i, c in enumerate(toma.capas):
        if not es_mini(c) or c.get("posa") or c.get("fondo"):
            continue
        a0 = max(toma.de, _f(c.get("t0"), toma.de))
        a1 = min(toma.a, _f(c.get("t1"), toma.a))
        if a1 - a0 <= MINI_QUIETO_ERROR:
            continue
        base = os.path.basename(str(c.get("gltf", "?")))
        if es_claves(c.get("op")):                       # se desvanece: deja de contar cuando op < .3
            vis = [s for s in toma.muestras if a0 <= s <= a1 and claves(c.get("op"), s, 1) >= .3]
            if not vis:
                continue
            a0, a1 = vis[0], vis[-1]
            if a1 - a0 <= MINI_QUIETO_ERROR:
                continue
        actua, fin = [(a0, a0 + 1.0)], a1
        an = c.get("anims")
        if isinstance(an, list) and an:
            ts = sorted((q for q in an if isinstance(q, list) and q and _num(q[0])), key=lambda q: q[0])
            for j, q in enumerate(ts):
                nom = str(q[1]) if len(q) > 1 else "0"
                sig = ts[j + 1][0] if j + 1 < len(ts) else a1
                if RE_MUERE.search(nom):
                    fin = min(fin, q[0] + 1.5)
                    actua.append((q[0], q[0] + 1.5))
                elif RE_POSA.search(nom):
                    actua.append((q[0], q[0] + .8))
                else:
                    actua.append((q[0], sig))
        else:
            nom = str(c.get("anim", 0))
            if not RE_POSA.search(nom):
                actua.append((a0, a1))
                if a1 - a0 > MINI_BUCLE_AVISO and not c.get("camina"):
                    toma.msg("AVISO", a0, f"modelo #{i} ({base}) repite «{nom}» en bucle {a1 - a0:.1f} s sin andar: "
                             "usa `anims` con varias acciones (Start→Loop→End, R57)", a1)
        cam = c.get("camina")
        if isinstance(cam, list):
            for p, q in zip(cam, cam[1:]):
                if isinstance(p, list) and isinstance(q, list) and len(p) == 3 and len(q) == 3 and p[1:] != q[1:]:
                    actua.append((p[0], q[0]))
        actua += [(tg, tg + .6) for tg in (c.get("golpes") or []) if _num(tg)]
        actua.sort()
        cursor = a0
        for x, y in actua:
            if x - cursor > MINI_QUIETO_ERROR and cursor < fin:
                toma.msg("ERROR", cursor, f"modelo #{i} ({base}) QUIETO {min(x, fin) - cursor:.1f} s: los minis ACTÚAN la frase "
                         "(golpean, hablan, cargan, caminan, caen), nunca posan (U21/R60; si es adorno lejano: \"fondo\": true)",
                         min(x, fin))
            cursor = max(cursor, y)
        if fin - cursor > MINI_QUIETO_ERROR:
            toma.msg("ERROR", cursor, f"modelo #{i} ({base}) QUIETO {fin - cursor:.1f} s al final: los minis ACTÚAN, nunca posan "
                     "(U21/R60)", fin)


def ch_ambientacion(toma):
    """(14) U21/R60 (8-dic-2026, «tienen sombra y más ambientación»; «el SSAO que usaste creo que no va»): toda toma con
    3D de verdad (`modelo`, `mundo`, `diorama`, o capa con `gltf`/`modelos`) lleva `"ambientacion"` (SSAO + bruma +
    sol cálido) y no apaga la sombra (`"sombra": false`). La mesa (`escritorio`) trae sus propias sombras."""
    if "escritorio" in toma.tipos:
        return
    con3d = [c for c in toma.capas if c.get("tipo") in TIPOS_SOMBRA or c.get("gltf") or c.get("modelos")]
    if not con3d:
        return
    tipos = ", ".join(sorted({str(c.get("tipo")) for c in con3d}))
    if not toma.d.get("ambientacion"):
        toma.msg("ERROR", None, f"toma con 3D ({len(con3d)} capas: {tipos}) SIN «ambientacion»: sin SSAO ni bruma se ve plano "
                 "(U21) → \"ambientacion\": true y sol bajo \"sol\": [-70, 34, -45]")
    if toma.d.get("sombra") is False:
        toma.msg("ERROR", None, "«sombra»: false en una toma con 3D: la referencia tiene sombras siempre (U21)")


# ================================================================================================ chequeos del video
def ch_reparto_video(tomas, duracion):
    """(15) U21/R60: reparto del tiempo de las tomas de mapa (referencia: ≈ 60 % mapa 2D con placas · ≈ 20 % minis 3D
    actuando · ≤ 7 % mundo 3D · ≈ 5 % mesa · el resto, clip en ventana). Minis = algún `modelo` visible sin 3D grande.
    AVISO si los minis quedan por debajo del 12 % o por encima del 40 % del tiempo de mapa."""
    seg_minis = seg_mapa = seg_mesa = seg_3d = 0.0
    for t in tomas:
        if t.aux:
            continue
        mods = [c for c in t.capas if es_mini(c)]
        mesa = "escritorio" in t.tipos
        for s in t.muestras[:-1]:
            if t.grande.get(s):
                seg_3d += PASO
            elif mesa:
                seg_mesa += PASO
            elif any(_f(c.get("t0"), -1e9) <= s <= _f(c.get("t1"), 1e9) for c in mods):
                seg_minis += PASO
            else:
                seg_mapa += PASO
    total = seg_minis + seg_mapa + seg_mesa + seg_3d
    if not total:
        return []
    p = lambda x: f"{x:.0f} s = {x / total:.0%}"
    txt = (f"reparto U21 de las tomas de mapa ({total:.0f} s): mapa 2D {p(seg_mapa)} (≈ 60 %) · minis {p(seg_minis)} (≈ 20 %) · "
           f"3D grande {p(seg_3d)} (≤ 7 %) · mesa {p(seg_mesa)} (≈ 5 %)")
    if duracion:
        txt += f" · tomas de mapa = {total / duracion:.0%} del video (el resto, clips y tarjetas)"
    pm = seg_minis / total
    nivel = "AVISO" if pm < .12 or pm > .40 else "INFO"
    return [dict(toma="(video)", nivel=nivel, t=None, t2=None, texto=txt)]


def firma(toma):
    """composición: tipos de capa (peso 1 + log2 n, sin el polvo automático) + trayectoria de cámara normalizada."""
    tipos = {t: 1 + math.log2(n) for t, n in toma.tipos.items() if t not in NO_COMPOSICION and t}
    tray = []
    if toma.cam_ok and toma.a > 0:
        curva = toma.d.get("curva") is not False
        c0 = camara_en(toma.cam, toma.de, curva)
        for k in range(24):
            q = camara_en(toma.cam, toma.de + (toma.a - toma.de) * k / 23, curva)
            disp = math.hypot((q["u"] - c0["u"]) * 100, (q["v"] - c0["v"]) * D_MAPA) / max(c0["dist"], 1)
            tray.append((q["incl"], q["giro"] - c0["giro"], math.log(max(q["dist"], .1) / max(c0["dist"], .1)), disp))
    return tipos, tray


def sim_tipos(a, b):
    ks = set(a) | set(b)
    den = sum(max(a.get(k, 0), b.get(k, 0)) for k in ks)
    return sum(min(a.get(k, 0), b.get(k, 0)) for k in ks) / den if den else 0.0


def sim_cam(a, b):
    if not a or not b:
        return 0.0
    d = sum((abs(p[0] - q[0]) / 20 + abs(p[1] - q[1]) / 45 + abs(p[2] - q[2]) / .6 + abs(p[3] - q[3]) / 1.0) / 4
            for p, q in zip(a, b)) / len(a)
    return max(0.0, 1 - d)


def ch_similitud(tomas, previos):
    """(4) composición casi igual a otra toma del video o de --previos; misma forma 3D → ERROR."""
    firmas = {id(t): firma(t) for t in tomas + previos}
    for i, t in enumerate(tomas):
        if t.aux:
            continue
        ft = firmas[id(t)]
        candidatas = [(o, "") for o in tomas[:i] if not o.aux] + [(o, " (previo)") for o in previos if not o.aux]
        hallazgos = []
        for o, etiqueta in candidatas:
            fo = firmas[id(o)]
            st, sc = sim_tipos(ft[0], fo[0]), sim_cam(ft[1], fo[1])
            comun3d = t.etiquetas_3d & o.etiquetas_3d
            mismo_recurso = {x for x in t.activos_3d & o.activos_3d if x[0] != "losa_alta"}
            if (comun3d and st >= SIM_3D and sc >= SIM_3D) or (mismo_recurso and sc >= SIM_3D):
                que = sorted({x[0] for x in mismo_recurso} or comun3d)
                hallazgos.append(("ERROR", st, sc, o.nombre + etiqueta,
                                  f"misma FORMA de escena 3D ({', '.join(que)}) que {o.nombre}{etiqueta}"))
            elif mismo_recurso:
                hallazgos.append(("AVISO", st, sc, o.nombre + etiqueta,
                                  f"mismo escenario 3D ({', '.join(sorted({x[0] for x in mismo_recurso}))}) que {o.nombre}{etiqueta}: si "
                                  f"la voz vuelve al mismo lugar, cámbiale la forma (encuadre, corte, luz, elemento propio)"))
            elif st >= SIM_TIPOS and sc >= SIM_CAM:
                hallazgos.append(("AVISO", st, sc, o.nombre + etiqueta, f"composición casi igual a {o.nombre}{etiqueta}"))
            elif comun3d and sc >= SIM_CAM:
                hallazgos.append(("AVISO", st, sc, o.nombre + etiqueta,
                                  f"el mismo tipo de 3D grande ({', '.join(sorted(comun3d))}) con un encuadre parecido al de "
                                  f"{o.nombre}{etiqueta}: dale otra forma (otro recurso 3D, otro movimiento, otro elemento propio)"))
        hallazgos.sort(key=lambda h: (h[0] != "ERROR", -(h[1] + h[2])))
        for nivel, st, sc, _, texto in hallazgos[:3]:
            t.msg(nivel, None, f"{texto} (tipos {st:.0%}, cámara {sc:.0%})")


FORMATO_ESTRELLA = "«palabra de la voz» → objeto/acción → principio n.º"


def estrellas(toma):
    """(textos, índices de capas ★) declarados: `estrella` de la escena (texto o lista) y `estrella` de las capas."""
    textos, capas = [], []
    e = toma.d.get("estrella")
    for x in (e if isinstance(e, list) else [e]):
        if isinstance(x, str) and x.strip():
            textos.append(x.strip())
    for i, c in enumerate(toma.capas):
        x = c.get("estrella")
        if isinstance(x, str) and x.strip():
            capas.append(i)
            if x.strip() not in textos:
                textos.append(x.strip())
        elif x is True:
            capas.append(i)
    return textos, capas


def _norm(s):
    s = "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(ch))
    return " ".join(re.sub(r"[^\w\s]", " ", s).split())


def firma_pieza(c):
    """tipo + parámetros escalares, sin posición, orientación ni tiempos: misma firma = la misma pieza configurada igual."""
    par = []
    for k, v in sorted(c.items()):
        if k in NO_FIRMA or k.startswith("_") or isinstance(v, (list, dict)):
            continue
        par.append((k, round(v, 2) if _num(v) else v))
    return (c.get("tipo"), tuple(par))


def ch_estrellas(tomas, previos):
    """(8) cada toma declara su ★ (U6/R51): ERROR si falta; AVISO si el formato está incompleto o si el texto o la capa ★
    ya salieron en esta toma, en otra del video o en las previas. El tipo de capa exclusivo de la toma es solo una pista."""
    uso = collections.Counter()
    for t in tomas:
        if not t.aux:
            uso.update(set(t.tipos))
    decl = {id(t): estrellas(t) for t in tomas + previos}
    for k, t in enumerate(tomas):
        t.propias = sorted(x for x in t.tipos if x and uso[x] == 1 and x not in NO_COMPOSICION)
        textos, capas_e = decl[id(t)]
        t.estrellas = textos
        if t.aux:
            continue
        if not textos:
            pista = (f" Tipos que solo salen en esta toma: {', '.join(t.propias)} (¿alguno es el ★? un tipo exclusivo NO basta)."
                     if t.propias else " Ningún tipo de capa es exclusivo de esta toma.")
            t.msg("ERROR", None, f"sin ★ declarado: añade a la toma \"estrella\": \"{FORMATO_ESTRELLA}\" (U6/R51: un elemento propio "
                  f"por toma, sacado de la frase; puede ser una pieza 2D o reutilizar una pieza en otro papel)." + pista)
            continue
        for s in textos:
            falta = []
            if not re.search(r"«[^»]+»|“[^”]+”|\"[^\"]+\"", s):
                falta.append("la palabra de la voz entre «»")
            if "→" not in s and "->" not in s:
                falta.append("la flecha → con el objeto/acción")
            if not re.search(r"principio\D{0,8}[1-8]\b|\bP[1-8]\b", s, re.I):
                falta.append("el n.º de principio (1-8)")
            if falta:
                t.msg("AVISO", None, f"★ “{s}” sin {', '.join(falta)}: formato \"{FORMATO_ESTRELLA}\"")
        # el texto ya salió: en esta toma, en otra del video o en las previas
        otras = [(o, "") for o in tomas if o is not t] + [(o, " (previo)") for o in previos]
        for j, s in enumerate(textos):
            n = _norm(s)
            if any(difflib.SequenceMatcher(None, n, _norm(x)).ratio() >= SIM_ESTRELLA for x in textos[:j]):
                t.msg("AVISO", None, f"★ “{s}” repetido dentro de la toma")
                continue
            mejor = max(((difflib.SequenceMatcher(None, n, _norm(x)).ratio(), o.nombre + et, x)
                         for o, et in otras for x in decl[id(o)][0]), default=None)
            if mejor and mejor[0] >= SIM_ESTRELLA:
                t.msg("AVISO", None, f"★ “{s}” casi igual al de {mejor[1]} (“{mejor[2]}”, {mejor[0]:.0%}): cada frase pide su ★")
        # la capa ★ (tipo + parámetros) ya salió
        for i in capas_e:
            fi = firma_pieza(t.capas[i])
            iguales = [f"{t.nombre} #{j}" for j, o in enumerate(t.capas) if j not in capas_e and firma_pieza(o) == fi]
            iguales += [f"{o.nombre}{et}" for o, et in otras if any(firma_pieza(x) == fi for x in o.capas)]
            if iguales:
                t.msg("AVISO", t.capas[i].get("t0") if _num(t.capas[i].get("t0")) else None,
                      f"la capa ★ {t.capas[i].get('tipo')} #{i} es la MISMA pieza (tipo + parámetros) que en "
                      f"{', '.join(sorted(set(iguales))[:4])}: reutilizar la pieza vale si cambia de papel y de forma (U6/U7); "
                      f"cámbiale algo que la haga de ESTA frase")


def ch_grande_video(tomas, duracion):
    total = sum(getattr(t, "seg_3d", 0) for t in tomas)
    en_tomas = sum(t.a - t.de for t in tomas if not t.aux)
    if not total:
        return []
    out = []
    if duracion:
        p = total / duracion
        nivel = "ERROR" if p > GRANDE_VIDEO_ERROR else "AVISO" if p > GRANDE_VIDEO_AVISO else None
        txt = f"3D grande: {total:.1f} s = {p:.1%} del video ({_mmss(duracion)}); objetivo ~5 % («el 3D no debe ser siempre, solo cuando sea necesario»)"
        out.append(dict(toma="(video)", nivel=nivel or "INFO", t=None, t2=None, texto=txt))
    else:
        out.append(dict(toma="(video)", nivel="INFO", t=None, t2=None,
                        texto=f"3D grande: {total:.1f} s de {en_tomas:.1f} s en tomas (sin duración del video: usa --duracion)"))
    return out


# ================================================================================================ carga
def leer_json(ruta, intentos=3):
    for k in range(intentos):
        try:
            return json.load(open(ruta, encoding="utf-8"))
        except ValueError:
            if k == intentos - 1:
                raise
            time.sleep(.4)                             # otro flujo puede estar escribiéndolo


def es_prueba(nombre):
    return nombre.startswith("_") or nombre.lower().startswith("prueba")


def carpeta_tomas(carpeta):
    """la carpeta del video también vale: si no es una carpeta de tomas (sin `_lista.json`), busca atlas/tomas/ o tomas/."""
    if not os.path.isdir(carpeta) or os.path.exists(os.path.join(carpeta, "_lista.json")):
        return carpeta
    for sub in (("atlas", "tomas"), ("tomas",)):
        p = os.path.join(carpeta, *sub)
        if os.path.isdir(p):
            return p
    return carpeta


def cargar_eventos2d(base, tomas, avisos):
    """`_eventos2d.json` (carpeta de tomas o la de arriba) → toma.ev2d = [(t local, qué)]: lo que la capa 2D de mg_atlas
    mete encima. {"_tiempos": "global" (por defecto) | "local", "<toma>": [[t, "qué"], …]}."""
    ruta = next((p for p in (os.path.join(base, "_eventos2d.json"), os.path.join(os.path.dirname(base), "_eventos2d.json"))
                 if os.path.exists(p)), None)
    if not ruta:
        return
    try:
        d = leer_json(ruta)
    except (OSError, ValueError) as e:
        avisos.append(dict(toma="_eventos2d", nivel="AVISO", t=None, t2=None, texto=f"no se pudo leer {ruta} ({e})"))
        return
    if not isinstance(d, dict):
        return
    glob = str(d.get("_tiempos", "global")).lower() != "local"
    por = {t.nombre: t for t in tomas}
    for nom, evs in d.items():
        t = por.get(nom)
        if nom.startswith("_") or t is None or not isinstance(evs, list):
            continue
        if glob and t.g0 is None:
            avisos.append(dict(toma=nom, nivel="AVISO", t=None, t2=None,
                               texto="_eventos2d.json en segundos GLOBALES pero la toma no está en _lista.json: no se cuentan"))
            continue
        t.ev2d = [(float(e[0]) - (t.g0 if glob else 0), str(e[1]) if len(e) > 1 else "evento 2D")
                  for e in evs if isinstance(e, (list, tuple)) and e and _num(e[0])]


def cargar(carpeta, todas, avisos):
    """tomas de una carpeta (o un archivo suelto) + ventanas globales de _lista.json + eventos 2D de _eventos2d.json."""
    carpeta = carpeta_tomas(carpeta)
    if os.path.isfile(carpeta):
        archivos, base = [carpeta], os.path.dirname(carpeta)
    else:
        base = carpeta
        archivos = sorted(os.path.join(carpeta, f) for f in os.listdir(carpeta) if f.lower().endswith(".json"))
    lista = {}
    if os.path.exists(os.path.join(base, "_lista.json")):
        try:
            lista = leer_json(os.path.join(base, "_lista.json"))
        except ValueError:
            lista = {}
    tomas, saltadas = [], []
    for f in archivos:
        nom = os.path.splitext(os.path.basename(f))[0]
        if nom in ("_lista", "_eventos2d") or (es_prueba(nom) and not todas and len(archivos) > 1):
            if nom not in ("_lista", "_eventos2d"):
                saltadas.append(nom)
            continue
        try:
            d = leer_json(f)
        except (OSError, ValueError) as e:
            avisos.append(dict(toma=nom, nivel="AVISO", t=None, t2=None, texto=f"no se pudo leer ({e}); ¿se está escribiendo?"))
            continue
        if not isinstance(d, dict) or "capas" not in d:
            continue
        g = lista.get(nom)
        tomas.append(Toma(f, d, g[0] if isinstance(g, list) and g and _num(g[0]) else None))
    tomas.sort(key=lambda t: (t.g0 is None, t.g0 or 0, [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", t.nombre)]))
    cargar_eventos2d(base, tomas, avisos)
    vp = os.path.join(base, "_ventanas.json")
    if os.path.exists(vp):
        try:
            V = leer_json(vp)
        except ValueError:
            V = {}
        for t in tomas:
            if t.g0 is not None and isinstance(V.get(t.nombre), list):
                t.vent = [(float(w[0]) - t.g0, float(w[1]) - t.g0) for w in V[t.nombre] if isinstance(w, list) and len(w) >= 2]
    return tomas, saltadas


def duracion_video(carpeta):
    d = carpeta if os.path.isdir(carpeta) else os.path.dirname(carpeta)
    for _ in range(4):
        p = os.path.join(d, "timeline.json")
        if os.path.exists(p):
            try:
                tl = leer_json(p)
                if _num(tl.get("total")):
                    return float(tl["total"])
            except (OSError, ValueError):
                pass
        d = os.path.dirname(d)
    return None


KIT_EJEMPLO = os.path.join(RAIZ, "videos", "_kit_atlas3d", "tomas")


def previos_canal(alias):
    """carpetas atlas/tomas de TODOS los videos del canal (línea «- canal: <alias>» al principio de su ESTADO.md) + las del
    video de ejemplo del kit. La FORMA de una escena 3D no se repite NUNCA (U7/R51), ni en el video ni entre videos."""
    out, vids = [], os.path.join(RAIZ, "videos")
    for v in sorted(os.listdir(vids)):
        est, tom = os.path.join(vids, v, "ESTADO.md"), os.path.join(vids, v, "atlas", "tomas")
        if not (os.path.isdir(tom) and os.path.exists(est)):
            continue
        try:
            cab = open(est, encoding="utf-8", errors="replace").read(4000)
        except OSError:
            continue
        if re.search(rf"^\s*-\s*canal:\s*`?{re.escape(alias)}\b", cab, re.M):
            out.append(tom)
    if os.path.isdir(KIT_EJEMPLO):
        out.append(KIT_EJEMPLO)
    return out


# ================================================================================================ main
def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description="Chequeo de calidad de las tomas del Kit Atlas 3D (antes de renderizar).")
    ap.add_argument("tomas", help="carpeta con los JSON de toma (o un .json suelto: se compara con sus hermanos)")
    ap.add_argument("--previos", nargs="+", action="extend", default=[], help="carpetas de tomas de videos anteriores")
    ap.add_argument("--canal", help="alias del canal: suma a --previos las atlas/tomas de todos sus videos + videos/_kit_atlas3d/tomas")
    ap.add_argument("--duracion", type=float, help="duración del video en s (si no, timeline.json → total)")
    ap.add_argument("--todas", action="store_true", help="incluye las tomas _prueba* / prueba*")
    ap.add_argument("--json", action="store_true", help="salida JSON (lista de mensajes)")
    ap.add_argument("--estrellas", action="store_true", help="solo la lista de ★ de cada toma (para el aviso de render)")
    arg = ap.parse_args()

    if not os.path.exists(arg.tomas):
        print(f"ERROR: no existe {arg.tomas}")
        return 2
    arg.tomas = carpeta_tomas(arg.tomas)              # la carpeta del video también vale (→ atlas/tomas)
    kit = Kit()
    if not kit.params:
        print("ERROR: no pude leer los tipos de capa de atlas.js")
        return 1
    sueltos = []
    solo = None
    if os.path.isfile(arg.tomas):
        solo = os.path.splitext(os.path.basename(arg.tomas))[0]
        tomas, saltadas = cargar(os.path.dirname(os.path.abspath(arg.tomas)), arg.todas, sueltos)
        if solo not in [t.nombre for t in tomas]:
            extra, _ = cargar(arg.tomas, True, sueltos)
            tomas += extra
    else:
        tomas, saltadas = cargar(arg.tomas, arg.todas, sueltos)
    if arg.canal:
        propia = os.path.abspath(arg.tomas if os.path.isdir(arg.tomas) else os.path.dirname(os.path.abspath(arg.tomas)))
        cv = [os.path.abspath(p) for p in arg.previos] + [propia]
        arg.previos += [p for p in previos_canal(arg.canal) if os.path.abspath(p) not in cv]
    previos, rutas_video = [], {os.path.abspath(t.ruta) for t in tomas}
    for p in arg.previos:
        pv, _ = cargar(p, False, [])
        previos += [t for t in pv if os.path.abspath(t.ruta) not in rutas_video]   # la misma carpeta no es «previo»
    duracion = arg.duracion or duracion_video(arg.tomas)

    cache = {}
    for t in tomas + previos:
        t.cam_ok = bool(t.cam) and all(_num(q.get(f)) for q in t.cam for f in ("t", "u", "v", "dist", "incl")) and \
            all(b["t"] > a["t"] for a, b in zip(t.cam, t.cam[1:]))
        if not t.aux:
            actividad_3d(t)
    for t in tomas:
        ch_parametros(t, kit)
        ch_archivos(t, cache)
        ch_registro(t, cache)
        ch_tiempos(t, kit)
        ch_camara_basica(t)
        if t.aux:
            continue
        ch_camara(t)
        ch_huecos(t, kit)
        ch_grande(t)
        ch_losas(t)
        ch_mapa_original(t)
        ch_teselas(t)
        ch_encuadre(t)
        ch_fuera_de_cuadro(t)
        ch_final_mapa(t)
        ch_minis(t)
        ch_ambientacion(t)
    for t in previos:
        if not t.aux:
            t.seg_3d = 0
    ch_similitud(tomas, previos)
    ch_estrellas(tomas, previos)
    mostradas_e = [t for t in tomas if not t.aux and (solo is None or t.nombre == solo)]
    if arg.estrellas:                                  # solo la lista de ★ (para el aviso de render)
        if arg.json:
            print(json.dumps({t.nombre: t.estrellas for t in mostradas_e}, ensure_ascii=False, indent=1))
        else:
            for t in mostradas_e:
                print(f"{t.nombre}: {' · '.join(t.estrellas) if t.estrellas else 'FALTA ★'}")
        return 1 if any(not t.estrellas for t in mostradas_e) else 0
    video = ch_grande_video(tomas, duracion) + ch_reparto_video(tomas, duracion) + sueltos
    # corte justificado: un solo corte en el video con `motivo` baja a AVISO
    cortes = [t for t in tomas if t.tipos.get("corte")]
    if len(cortes) == 1 and any(c.get("tipo") == "corte" and isinstance(c.get("motivo"), str) and c["motivo"].strip()
                                for c in cortes[0].capas):
        for m in cortes[0].msgs:
            if m["texto"].startswith("capa «corte»"):
                m["nivel"] = "AVISO"
                m["texto"] += " · justificado con «motivo» (único corte del video)"

    mostradas = [t for t in tomas if solo is None or t.nombre == solo]
    # con una toma suelta, lo del video entero se muestra pero no cuenta para el código de salida
    todos = [m for t in mostradas for m in t.msgs] + ([m for m in video if m["nivel"] in NIVELES] if solo is None else [])
    n_err = sum(1 for m in todos if m["nivel"] == "ERROR")
    n_av = sum(1 for m in todos if m["nivel"] == "AVISO")
    if arg.json:
        print(json.dumps(todos, ensure_ascii=False, indent=1))
        return 1 if n_err else 0

    print(f"CHEQUEO ATLAS 3D · {os.path.abspath(arg.tomas)}")
    print(f"  {len(tomas)} tomas" + (f" · previos: {len(previos)} tomas de {', '.join(arg.previos)}" if previos else "")
          + (f" · video {_mmss(duracion)}" if duracion else "") + (f" · saltadas (pruebas): {', '.join(saltadas)}" if saltadas else ""))
    por_toma = {t.nombre: t for t in tomas}
    for t in mostradas:
        cab = f"\n── {t.nombre} · {t.a - t.de:.1f} s"
        if t.g0 is not None:
            cab += f" · global {_mmss(t.g0)}-{_mmss(t.g0 + t.a)}"
        if t.aux:
            cab += " · auxiliar (sin mapa: solo chequeos técnicos)"
        else:
            cab += f" · 3D grande {getattr(t, 'seg_3d', 0):.1f} s"
            cab += f" · ★ {len(t.estrellas)}" if getattr(t, "estrellas", None) else " · SIN ★"
            if getattr(t, "propias", None):
                cab += f" · tipos exclusivos: {', '.join(t.propias)}"
        print(cab)
        if not t.msgs:
            print("   OK")
        for nivel in NIVELES:
            ms = sorted((m for m in t.msgs if m["nivel"] == nivel), key=lambda m: (m["t"] is not None, m["t"] or 0))
            for m in ms:
                print(f"   {nivel:5}  {fmt_t(por_toma.get(m['toma']), m['t'], m['t2'])}: {m['texto']}")
    if video:
        print("\n── video" + (" (informativo: con una toma suelta no cuenta para el resumen)" if solo else ""))
        for m in video:
            print(f"   {m['nivel']:5}  {m['toma'] + ': ' if m['toma'] != '(video)' else ''}{m['texto']}")
    if mostradas_e:
        print("\n── ★ de cada toma (cópialo al aviso de render: `python fab.py avisar \"…\"`; solo la lista: --estrellas)")
        for t in mostradas_e:
            print(f"   {t.nombre}: {' · '.join(t.estrellas) if t.estrellas else 'FALTA ★ (ERROR)'}")
    try:   # RGC §R64 (9-dic-2026): Atlas ≤ 30 % (Expediente 141: 10 %), cargado al inicio, nada en el último 30 %
        import cuota
        _base = arg.tomas if os.path.isdir(arg.tomas) else os.path.dirname(arg.tomas)
        n_err += cuota.informe(os.path.dirname(os.path.dirname(os.path.abspath(_base))))
    except Exception as e:  # noqa: BLE001
        print(f"(no pude revisar la cuota del Atlas: {e})")
    print(f"\nRESUMEN: {len(mostradas)} tomas · {n_err} ERROR · {n_av} AVISO → "
          + ("NO renderizar hasta corregir los ERROR" if n_err else "listo para renderizar (revisa los AVISO)"))
    print("Huecos: cuentan solo lo que ENTRA en el cuadro (la cámara y el tono del mapa no); la capa 2D de mg_atlas cuenta si "
          "está en `_eventos2d.json`. Forma repetida: modelos y PNJ se repiten; la FORMA de la escena 3D (escenario, corte, "
          "composición, encuadre) nunca (R51).")
    print("No lo ve este chequeo (míralo en el cuadro final, `fx hoja`): las letras del mapa original (U2; aquí solo se avisa "
          "del recorte de teselas), caras en las tarjetas (R44), ícono en cada punto del mapa (U8), que lo que dice la voz se "
          "vea (R34), que el ★ de verdad cuente ESA frase, ≥ 3 animaciones nuevas del video (R48, en ESTADO.md).")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
