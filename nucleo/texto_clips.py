# -*- coding: utf-8 -*-
"""Busca TEXTO QUEMADO AJENO en los clips de gameplay (subtítulos de youtuber, rótulos, títulos de otro canal) con OCR local.
13-nov-2026 (el usuario, tes_reina_loba: «el video detrás tiene texto que no debe ir» = subtítulos en inglés «and grab the tombs
key on him» bajo una pegatina). `_hoja_clips.py` solo mira 2 cuadros chicos por clip y los subtítulos van y vienen: esto mira
UN cuadro por segundo de cada clip.

22-nov-2026 (el usuario: «arréglalo»): marcaba 168 de 210 clips en wow_errores_60 y 146 de 185 en er_rykard, casi todo HUD del
propio juego (chat, medidores de daño, nombres, misión), que la regla (15) de docs/estilo_secuencia_yt.md SÍ permite: la lista
no servía y se revisaba a mano. Ahora solo cuenta el texto con forma de AJENO, por la caja que da el OCR:
  · SUBTÍTULO: centrado (centro a ≤ 15 % del medio), en el tercio de abajo, letra ≥ 3 % del alto y ancho ≥ 15 %;
  · RÓTULO: centrado y ancho (≥ 35 %) con letra ≥ 4 %, a cualquier altura;
  · TÍTULO/MARCA GRANDE: letra ≥ 6 % del alto, en cualquier sitio.
Subtítulo y rótulo piden además una FRASE (≥ 12 letras en la línea: los nombres flotantes de jugadores y PNJ son más cortos);
el título grande, ≥ 4 letras. El OCR a veces pega las palabras («andgrabthetombskeyonhim»): por eso cuenta letras, no palabras.
El HUD (letra chica, esquinas y bordes: chat, medidores, misión, minimapa) queda fuera. Confianza ≥ 0,6.
Probado el 22-nov con 18 clips de wow_errores_60 (todos marcados antes: 0 ahora) y dos controles con texto quemado a propósito
(subtítulo amarillo abajo y título grande arriba: los dos salen).

4-dic-2026 (cod_villanos_zombies: ~15 clips con subtítulos de CoD medidos a mano). El OCR SÍ los leía; los tiraba el filtro: la
letra de CoD mide 2,2-2,8 % del alto (< 3 %) y los de BOCW/BO4 van al 60-62 % (encima del tercio de abajo). Se suman:
  · HABLA: «Nombre: frase» (Soap:, Zykov:, S.A.M.:, Lydia:…) desde el 55 % hacia abajo, centrado a ≤ 20 %, letra ≥ 1,6 %,
    con ≥ 3 letras, minúsculas y puntuación de frase (o ≥ 4 palabras) tras los dos puntos. Lo que no es diálogo no pasa: «STARTED: RETAKING» (todo mayúsculas),
    «Equip: +4…» y otros rótulos de menú (lista NO_HABLA), «Cause of death:» (el nombre va en Mayúscula Inicial);
  · FRASE CHICA: sin nombre (el OCR se comió los dos puntos), centrada, ancho ≥ 20 %, ≥ 18 letras, con puntuación de frase y
    sobre todo minúsculas, y en ≥ 2 cuadros del clip (un aviso suelto del HUD dura uno);
  · AVISO de consola (trofeo/logro: «Trophy earned!», 073) en cualquier sitio, y barra de RENDIMIENTO del streamer pegada
    arriba («FPS: 292 LATENCY:», 030-033; el «FPS: 60» de WoW abajo no cuenta);
  · FRANJA: texto dentro de la franja negra de una cinemática (arriba o abajo). El OCR mide ahora las franjas de cada clip
    (`franjas` en las cajas: las dos, casi iguales, como en BOCW .169/.169 o Terminus .056/.056; las cajas viejas no las
    tienen: `--refiltrar` no puede usar esta regla, rehaz el OCR).
Y por cada clip con texto PROPONE el recorte con la regla del 30-nov: abajo = 1 − (y_min − 10 px)/H, arriba = (y_max + 10 px)/H
(a 540 px), redondeado hacia arriba a 0,005, sumando la franja negra del mismo lado si el clip la tiene (si no, al recortar abajo
la de arriba se queda: BOCW 051). Lee `SECUENCIA["recorte_por"]` de guion.py: el clip cuyo texto ya queda fuera del recorte sale
✔ y NO va a texto_clips.json (así el `chequeo` §6 solo enseña lo que se sigue viendo); los demás traen la línea lista para pegar,
con los lados que ya tuviera (logos) conservados.

    python nucleo/texto_clips.py <v> [-j 4] [--clips 12,15] [--cada 0.5]   OCR + filtro → previews/texto_clips.json (+ _cajas.json)
                                                               (9-dic: solo lee los clips nuevos o cambiados; `--de-nuevo` = todos)
    python nucleo/texto_clips.py <v> --refiltrar               re-filtra las cajas guardadas sin volver a pasar el OCR
    python nucleo/texto_clips.py <v> --sin-recorte             no mira el recorte_por de guion.py (todo lo hallado cuenta)
    python nucleo/texto_clips.py <v> --todo                    como antes: TODO el texto, HUD incluido
→ lista en pantalla de los clips con texto ajeno (segundo y lo leído) → `recorte_por` propuesto, o `bajar N --rehacer`.
`--cada 0.5` = 2 cuadros por segundo (el doble de lento): para el subtítulo que asoma solo medio segundo al final (027).
`previews/texto_clips_cajas.json` guarda todas las cajas de cada cuadro: para cambiar umbrales basta `--refiltrar` (segundos);
`previews/texto_clips_recorte.json` = recorte propuesto, el de guion.py y si ya tapa el texto, por clip."""
import functools
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONF = .6
SUB_DX, SUB_Y, SUB_H, SUB_W = .15, .66, .03, .15   # subtítulo: centrado, abajo, letra y ancho mínimos (fracción del cuadro)
ROT_W, ROT_H = .35, .04                            # rótulo centrado y ancho
GRANDE_H = .06                                     # título o marca de agua grande
FRASE, NOMBRE = 12, 4                              # letras mínimas: subtítulo/rótulo, título grande
# 4-dic-2026: letra chica de los juegos (CoD < 3 % del alto)
CHICA_H, CHICA_MAX = .016, .08                     # alto de letra chica: mínimo y máximo (más alto = otras reglas)
BANDA = .55                                        # los subtítulos van del 55 % hacia abajo (BOCW/BO4 al 60-62 %)
HABLA_DX = .20                                     # «Nombre: frase»: el nombre de color corre la línea a un lado
FRASE_CHICA, FRASE_W, FRASE_CUADROS = 18, .20, 2   # frase chica sin nombre: letras, ancho y cuadros mínimos
MARGEN = 10 / 540                                  # 10 px de margen a 540 (regla del 30-nov)
FRANJA_MIN = .03                                   # franja negra que cuenta (fracción del alto)
HABLA = re.compile(r"^[\"'«\-–— ]{0,2}([A-Z][A-Za-z.'\-]{0,18}(?: [A-Z][A-Za-z.'\-]{0,14}){0,2}) ?[:：] ?(.+)$")
NO_HABLA = {"equip", "use", "requires", "require", "durability", "completed", "started", "failed", "objective", "objectives",
            "reward", "rewards", "level", "cost", "price", "quest", "mission", "new", "item", "location", "time", "score",
            "round", "wave", "kills", "points", "ammo", "health", "resultados", "contenido", "nivel", "misión", "objetivo"}
PUNTO = re.compile(r"[!?;…]|[.,](?!\d)")       # puntuación de frase (no el punto decimal de «14.40 bid»)
AVISO = re.compile(r"troph\w*\s*(earned|unlocked)|earned\s*a\s*troph|achievement\s*(unlocked|earned)|logro\s*(desbloq|obtenid)"
                   r"|trofeo\s*(obtenid|desbloq|ganad)", re.I)       # el aviso de la consola, no «Crimson Trophy Quill» de WoW
RENDIMIENTO = re.compile(r"(FPS|LATENCY|PACKET ?L[O0]SS)\s*[:：]", re.I)
RENDIMIENTO_Y = .12                                # la barra del streamer va pegada arriba (el «FPS: 60» de WoW abajo es del juego)
_ocr = None


def _lee(img):
    """(W, H, [[x0, y0, x1, y1, texto, conf], …]) de un cuadro."""
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr = RapidOCR()
    res, _ = _ocr(img)
    from PIL import Image
    with Image.open(img) as im:
        W, H = im.size
    cajas = []
    for caja, txt, conf in res or []:
        xs, ys = [p[0] for p in caja], [p[1] for p in caja]
        cajas.append([round(min(xs)), round(min(ys)), round(max(xs)), round(max(ys)), txt.strip(), round(float(conf), 3)])
    return W, H, cajas


def _franjas_de(img):
    """(arriba, abajo): alto de la franja negra de cinemática en un cuadro, en fracción del alto; None si el cuadro es casi negro.
    Una fila es de franja si ≥ 60 % de sus píxeles son negros (las letras de un subtítulo dentro de la franja no llegan al 40 %);
    la franja acaba donde empiezan 4 filas seguidas con imagen."""
    import numpy as np
    from PIL import Image
    with Image.open(img) as im:
        g = np.asarray(im.convert("L"), dtype=np.uint8)
    if g.mean() < 18:                       # fundido a negro: no dice nada de las franjas
        return None
    negro = (g < 24).mean(axis=1) >= .6
    H = len(negro)

    def borde(filas):
        for i in range(len(filas) - 3):
            if not filas[i:i + 4].any():
                return i
        return len(filas)
    return round(borde(negro) / H, 3), round(borde(negro[::-1]) / H, 3)


def _palabras(lineas):
    return [w for l in lineas for w in re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñ']{3,}", l)]


def _letras(t):
    return len(re.findall(r"[A-Za-zÁÉÍÓÚÑÜáéíóúñü]", t))


def _minusculas(t):
    n = _letras(t)
    return n and sum(ch.islower() for ch in t) / n


def _habla(t):
    """True si la línea es «Nombre: frase» de un diálogo (no un rótulo de menú «Equip: …», «STARTED: …», «Market Price: Not
    Available»): nombre de ≥ 2 letras y, tras los dos puntos, ≥ 3 letras con minúsculas y puntuación de frase o ≥ 4 palabras."""
    m = HABLA.match(t)
    if not m:
        return False
    nombre, resto = m.group(1), m.group(2)
    return (_letras(nombre) >= 2 and nombre.split()[0].lower().strip(".") not in NO_HABLA and _letras(resto) >= 3
            and any(ch.islower() for ch in resto) and (bool(PUNTO.search(resto)) or len(resto.split()) >= 4))


def _forma(c, W, H, franjas=None):
    """'grande' | 'subtitulo' | 'rotulo' | 'habla' | 'aviso' | 'rendimiento' | 'franja' | 'frase' (pide ≥ 2 cuadros) |
    None (HUD, nombres flotantes u otro texto chico/de borde)."""
    x0, y0, x1, y1, txt = c[:5]
    w, h = (x1 - x0) / W, (y1 - y0) / H
    cx, cy = (x0 + x1) / 2 / W, (y0 + y1) / 2 / H
    n = _letras(txt)
    if "<" in txt or ">" in txt:  # título de PNJ/mascota/hermandad bajo el nombre flotante («<Goldbond's Minion>»): es del juego
        return None
    if h >= GRANDE_H and n >= NOMBRE:
        return "grande"
    centrado = abs(cx - .5) <= SUB_DX
    if centrado and cy >= SUB_Y and h >= SUB_H and w >= SUB_W and n >= FRASE:
        return "subtitulo"
    if centrado and w >= ROT_W and h >= ROT_H and n >= FRASE:
        return "rotulo"
    if h < CHICA_H or h > CHICA_MAX:
        return None
    if AVISO.search(txt):
        return "aviso"
    if RENDIMIENTO.search(txt) and cy <= RENDIMIENTO_Y:
        return "rendimiento"
    if franjas and n >= NOMBRE:          # dentro de la franja negra de una cinemática: arriba o abajo
        fa, fb = franjas
        if (fa >= FRANJA_MIN and y1 <= (fa + .01) * H) or (fb >= FRANJA_MIN and y0 >= (1 - fb - .01) * H):
            return "franja"
    if cy < BANDA:
        return None
    if abs(cx - .5) <= HABLA_DX and _habla(txt):
        return "habla"
    if (centrado and w >= FRASE_W and n >= FRASE_CHICA and PUNTO.search(txt) and _minusculas(txt) >= .6):
        return "frase"
    return None


def _pegadas(m, cajas, H):
    """Las líneas pegadas a una marcada que el filtro no vio, UN paso y hacia fuera del medio: encima de un subtítulo (su
    1.ª línea sin «Nombre:») o debajo de un aviso de arriba (el nombre del trofeo, 073). Solo cambian el recorte."""
    out, ya = [], {tuple(c[:4]) for c in m}
    for b in m:
        if b[6] not in ("subtitulo", "habla", "frase", "aviso", "franja"):
            continue
        h, abajo = b[3] - b[1], (b[1] + b[3]) / 2 / H >= .5
        for c in cajas:
            if c[5] < .5 or tuple(c[:4]) in ya or not .7 <= (c[3] - c[1]) / max(h, 1) <= 1.4:
                continue
            solape = min(b[2], c[2]) - max(b[0], c[0])
            hueco = b[1] - c[3] if abajo else c[1] - b[3]     # la de encima (abajo del cuadro) o la de debajo (arriba)
            if solape >= .3 * min(b[2] - b[0], c[2] - c[0]) and -.3 * h <= hueco <= .8 * h:
                out.append(list(c[:6]) + ["linea"])
                ya.add(tuple(c[:4]))
    return out


def _marcadas(info):
    """[(segundo, [cajas marcadas])] de un clip: las cajas de texto ajeno con su forma en c[6]."""
    W, H, fr = info["W"], info["H"], info.get("franjas")
    por = []
    for s, cajas in info["cuadros"]:
        m = [list(c[:6]) + [f] for c in cajas if c[5] >= CONF for f in [_forma(c, W, H, fr)] if f]
        por.append((s, m + _pegadas(m, cajas, H)))
    frase = sum(1 for _, m in por if any(c[6] == "frase" for c in m))
    if frase < FRASE_CUADROS:            # la frase chica sin nombre vale solo si se repite (un aviso del HUD dura un cuadro)
        por = [(s, [c for c in m if c[6] != "frase"]) for s, m in por]
    return [(s, m) for s, m in por if any(c[6] != "linea" for c in m)]   # una línea pegada sola no marca el cuadro


def filtrar(info, todo=False):
    """[(segundo, [líneas]), …] de los cuadros con texto ajeno, a partir de las cajas guardadas de un clip."""
    if todo:
        out = []
        for s, cajas in info["cuadros"]:
            lineas = [c[4] for c in cajas if c[5] >= CONF]
            if len(_palabras(lineas)) >= 2:
                out.append((s, lineas))
        return out
    return [(s, [c[4] for c in m]) for s, m in _marcadas(info)]


def _arriba5(x):
    return math.ceil(round(x, 4) * 200) / 200 if x > 0 else 0


def recorte(info, marcadas=None):
    """(izq, arriba, der, abajo) que deja fuera el texto ajeno del clip: abajo = 1 − (y_min − 10 px)/H, arriba = (y_max + 10 px)/H;
    si se recorta, también la franja negra de ese lado (que no se quede media franja en el cuadro)."""
    H = info["H"]
    marcadas = _marcadas(info) if marcadas is None else marcadas
    arriba = abajo = 0.0
    for _, m in marcadas:
        for c in m:
            if (c[1] + c[3]) / 2 / H >= .5:
                abajo = max(abajo, 1 - (c[1] / H - MARGEN))
            else:
                arriba = max(arriba, c[3] / H + MARGEN)
    fa, fb = info.get("franjas") or (0, 0)
    if arriba or abajo:
        if fa >= FRANJA_MIN:
            arriba = max(arriba, fa + .005)
        if fb >= FRANJA_MIN:
            abajo = max(abajo, fb + .005)
    return (0, _arriba5(arriba), 0, _arriba5(abajo))


def _visible(c, rec, W, H):
    """¿La caja sigue (aunque sea en parte) dentro del cuadro tras el recorte (izq, arriba, der, abajo)?"""
    i, a, d, b = rec
    return not (c[3] <= a * H or c[1] >= (1 - b) * H or c[2] <= i * W or c[0] >= (1 - d) * W)


def recortes_guion(v):
    """{clip: (izq, arriba, der, abajo)} y el recorte general de SECUENCIA en videos/<v>/guion.py ({} y 0 si no se puede leer)."""
    ruta = os.path.join(RAIZ, "videos", v, "guion.py")
    if not os.path.exists(ruta):
        return {}, 0.0
    import contextlib
    import io
    import runpy
    antes, carpeta = os.getcwd(), os.path.dirname(ruta)
    try:   # desde la carpeta del video, como lo corre secuencia.py (el guion puede leer archivos o importar cosas de ahí)
        os.chdir(carpeta)
        sys.path.insert(0, carpeta)
        with contextlib.redirect_stdout(io.StringIO()):
            sec = runpy.run_path(ruta).get("SECUENCIA") or {}
    except Exception as e:  # noqa: BLE001 — sin el guion solo se pierde el ✔ de los ya tapados
        print(f"(no pude leer el recorte_por de {ruta}: {e}; todo lo hallado cuenta)")
        return {}, 0.0
    finally:
        os.chdir(antes)
        if sys.path and sys.path[0] == carpeta:
            sys.path.pop(0)
    return dict(sec.get("recorte_por") or {}), float(sec.get("recorte_clip") or 0.0)


def _tupla(r):
    return tuple(float(x) for x in r) if isinstance(r, (list, tuple)) else (float(r),) * 4


def clip(ruta, cada=1.0):
    """(nombre, {W, H, n, cada, franjas, cuadros: [[segundo, cajas], …]}) — solo guarda los cuadros con algo leído."""
    info = {"W": 960, "H": 540, "n": 0, "cada": cada, "franjas": None, "cuadros": []}
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", ruta, "-vf", f"fps={1 / cada:g},scale=960:-2", "-q:v", "3",
                        os.path.join(tmp, "c_%04d.jpg")], check=False)
        fotos = sorted(os.listdir(tmp))
        info["n"] = len(fotos)
        franjas = []
        for f in fotos:
            W, H, cajas = _lee(os.path.join(tmp, f))
            info["W"], info["H"] = W, H
            fr = _franjas_de(os.path.join(tmp, f))
            if fr:
                franjas.append(fr)
            if cajas:
                s = (int(f[2:6]) - 1) * cada
                info["cuadros"].append([int(s) if cada == 1 else round(s, 2), cajas])
    if franjas:   # mediana por lado: una escena oscura no inventa franja. Una cinemática trae las DOS franjas, casi iguales
        # (BOCW .169/.169, Terminus .056/.056); una sola abajo es suelo oscuro (BO4 013: 0/.056) y > 30 % es de noche
        fa, fb = [sorted(x[k] for x in franjas)[len(franjas) // 2] for k in (0, 1)]
        info["franjas"] = [fa, fb] if FRANJA_MIN <= min(fa, fb) and max(fa, fb) <= .3 and abs(fa - fb) <= .03 else [0, 0]
    info["mtime"] = os.path.getmtime(ruta)   # 9-dic: para saltarlo la próxima vez si el clip no cambió
    return os.path.basename(ruta)[:-4], info


def _al_dia(info, ruta, t_cajas, cada):
    """¿Las cajas guardadas de este clip siguen valiendo? Mismo `cada`, con franjas medidas y el clip sin cambiar desde que se
    leyó (`mtime` guardado; las cajas de antes del 9-dic no lo traen: valen si el clip es anterior al archivo de cajas)."""
    if not info or info.get("cada", 1.0) != cada or "franjas" not in info:
        return False
    m = os.path.getmtime(ruta)
    return abs(info["mtime"] - m) < 1e-3 if "mtime" in info else m < t_cajas


def _guarda(cajas, ruta):
    tmp = ruta + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cajas, f, ensure_ascii=False)
    os.replace(tmp, ruta)


def main():
    a = sys.argv[1:]
    v = a[0]
    j = int(a[a.index("-j") + 1]) if "-j" in a else 4
    cada = float(a[a.index("--cada") + 1]) if "--cada" in a else 1.0
    todo = "--todo" in a
    prev = os.path.join(RAIZ, "videos", v, "previews")
    ruta_cajas = os.path.join(prev, "texto_clips_cajas.json")
    if "--refiltrar" in a:
        cajas = json.load(open(ruta_cajas, encoding="utf-8"))
        if not any("franjas" in i for i in cajas.values()):
            print("(cajas de antes del 4-dic: sin franjas medidas; la regla FRANJA y la franja del recorte no se aplican)")
    else:
        med = os.path.join(RAIZ, "videos", v, "medios")
        clips = sorted(f for f in os.listdir(med) if f.startswith("scene-") and f.endswith(".mp4"))
        if "--clips" in a:
            quiero = {f"scene-{int(x):03d}.mp4" for x in a[a.index("--clips") + 1].split(",")}
            clips = [c for c in clips if c in quiero]
        try:  # se conservan las cajas de los clips que no se vuelven a leer
            cajas = json.load(open(ruta_cajas, encoding="utf-8"))
            t_cajas = os.path.getmtime(ruta_cajas)
        except (OSError, ValueError):
            cajas, t_cajas = {}, 0
        if "--clips" not in a:
            # 9-dic-2026 (wow_oro_60: el `chequeo` §6 tardó ~40 min releyendo los 186 clips tras rehacer unos cuantos): sin --clips
            # solo se leen los clips nuevos o cambiados; `--de-nuevo` = todos. Las cajas de clips que ya no están se tiran.
            cajas = {k: i for k, i in cajas.items() if k + ".mp4" in clips}
            if "--de-nuevo" not in a:
                clips = [c for c in clips if not _al_dia(cajas.get(c[:-4]), os.path.join(med, c), t_cajas, cada)]
        for c in clips:   # lo que se relee pierde sus cajas viejas: un guardado parcial nunca las da por buenas
            cajas.pop(c[:-4], None)
        os.makedirs(prev, exist_ok=True)
        print(f"OCR: {len(clips)} clips por leer ({len(cajas)} ya leídos y sin cambios)", file=sys.stderr, flush=True)
        with ProcessPoolExecutor(j) as ex:
            for k, (nombre, info) in enumerate(ex.map(functools.partial(clip, cada=cada),
                                                      [os.path.join(med, c) for c in clips]), 1):
                cajas[nombre] = info
                print(f"  OCR {k}/{len(clips)} {nombre}", file=sys.stderr, flush=True)
                if k % 10 == 0:   # guardado parcial: si se corta, lo leído no se pierde
                    _guarda(cajas, ruta_cajas)
        _guarda(cajas, ruta_cajas)
    sal = os.path.join(prev, "texto_clips.json")
    if todo:
        res = {k: h for k in sorted(cajas) for h in [filtrar(cajas[k], True)] if h}
        for k, h in res.items():
            print(f"⚠ {k}: texto en {len(h)} s → " + " | ".join(" / ".join(l) for _, l in h[:3])[:160], flush=True)
        json.dump(res, open(sal, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"\n{len(res)} de {len(cajas)} clips con texto (TODO, HUD incluido) → {sal}")
        return
    actuales, general = ({}, 0.0) if "--sin-recorte" in a else recortes_guion(v)
    res, prop, tapados, sugerir = {}, {}, [], []
    for nombre in sorted(cajas):
        info = cajas[nombre]
        marc = _marcadas(info)
        if not marc:
            continue
        W, H = info["W"], info["H"]
        rec = recorte(info, marc)
        act = _tupla(actuales[nombre]) if nombre in actuales else (_tupla(general) if general else None)
        vis = [(s, [c for c in m if _visible(c, act, W, H)]) for s, m in marc] if act else marc
        vis = [(s, m) for s, m in vis if m]
        ys = [c[1] / H for _, m in marc for c in m]
        prop[nombre] = {"recorte": rec, "actual": act, "tapado": not vis, "formas": sorted({c[6] for _, m in marc for c in m}),
                        "y": [round(min(ys), 3), round(max(c[3] / H for _, m in marc for c in m), 3)],
                        "texto": " / ".join(c[4] for c in marc[0][1])[:120]}
        if not vis:
            tapados.append(nombre)
            continue
        res[nombre] = [(s, [c[4] for c in m]) for s, m in vis]
        print(f"⚠ {nombre}: texto en {len(vis)} s → " + " | ".join(" / ".join(c[4] for c in m) for _, m in vis[:3])[:150]
              + f"  [{', '.join(prop[nombre]['formas'])}]", flush=True)
        sugerir.append(nombre)
    json.dump(res, open(sal, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(prop, open(os.path.join(prev, "texto_clips_recorte.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if tapados:
        print(f"\n✔ {len(tapados)} clips con texto ajeno ya tapado por el recorte_por de guion.py: " + ", ".join(t[6:] for t in tapados))
    print(f"\n{len(res)} de {len(cajas)} clips con texto ajeno a la vista (subtítulos, diálogos «Nombre:», rótulos, títulos, "
          f"avisos; el HUD no cuenta) → {sal}")
    if not sugerir:
        return
    print("\nrecorte_por propuesto (abajo = 1 − (y_min − 10 px)/H; arriba = y_max + 10 px; franja negra incluida; "
          "conserva los lados que ya tenía):")
    malos = []
    for k in sugerir:
        p = prop[k]
        r = tuple(max(x, y) for x, y in zip(p["recorte"], p["actual"] or (0, 0, 0, 0)))
        txt = " ".join(f"{x:g}" if x else "0" for x in r).replace(" ", ", ")
        aviso = ""
        if r[1] + r[3] > .45:
            malos.append(k)
            aviso = "  ⚠ > 45 % del alto: mejor otra fuente"
        print(f'        "{k}": ({txt}),   # «{p["texto"][:60]}» (y {p["y"][0]:.3f}-{p["y"][1]:.3f}){aviso}')
    if malos:
        print("rehacer: python fab.py", v, "bajar", ",".join(str(int(k[6:])) for k in malos if k[6:].isdigit()),
              "--rehacer  (o cambiar la fuente)")


if __name__ == "__main__":
    main()
