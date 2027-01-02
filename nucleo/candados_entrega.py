# -*- coding: utf-8 -*-
"""Candados de entrega (9-dic-2026, RGC §R61-23): las dos comprobaciones de la REGLA DE ORO que se saltaron con prisa
en wow_oro_60 (no hubo `promesas.md` ni `previews/citas_audio.mp3` y el video se subió igual).

  promesas(carpeta) -> lista de faltas de §R33 / §R04-2: `promesas.md` (frase, segundo, cómo se ve) + `previews/promesas_NN.jpg`
  citas(carpeta)    -> lista de faltas de §R04-10: si la voz manda escuchar algo, `previews/citas_audio.mp3` sacado de la mezcla FINAL

  nitidez(carpeta)  -> fotos en lugar de clip y recortes inflados (§R92, 1-ene-2027)
  repetidos_clip(carpeta) -> el mismo clip varias veces en todo el video (§R95, 1-ene-2027)
  atlas(carpeta)    -> los ERROR de la cuota del Kit Atlas (§R64: piso y techo por canal; 13-dic-2026)

Los usan: `fab.py <v> chequeo` (antes del render), `fab.py <v> verificar` (tras `final`) y `fab.py yt subir` (no sube sin
`--forzar`). Uso suelto: python nucleo/candados_entrega.py <video>
"""
import glob
import os
import re
import sys

# frases que piden ESCUCHAR algo concreto (no «escucha bien lo que sigue», que es muletilla: se revisa a mano si salta)
_ESCUCHAR = re.compile(r"\b(esc[uú]chal[oa]s?|esc[uú]chen(l[oa]s?)?|esc[uú]chalo|oye(l[oa])?|[oó]iganl[oa]s?|"
                       r"suena as[ií]|as[ií] suena|as[ií] se oye|se oye as[ií]|en japon[eé]s|en su idioma original|"
                       r"listen|hear (it|this|that))\b", re.I)


def _frases_guion(carpeta):
    """Texto de las frases del guion (cadenas entre comillas de guion.py; basta para buscar verbos)."""
    g = os.path.join(carpeta, "guion.py")
    if not os.path.exists(g):
        return []
    txt = open(g, encoding="utf-8").read()
    return re.findall(r'"([^"\n]{12,})"', txt)


def promesas(carpeta):
    faltas = []
    md = os.path.join(carpeta, "promesas.md")
    if not os.path.exists(md):
        faltas.append("falta promesas.md (§R33): cada frase que describe algo que se debe VER, con su segundo y cómo se ve. "
                      "Lo arma `videos/wow_bandas_9dic/_promesas.py` (cópialo al video; ~4 min de CPU, corre en paralelo)")
    elif not glob.glob(os.path.join(carpeta, "previews", "promesas_*.jpg")):
        faltas.append("promesas.md sin hoja: falta previews/promesas_NN.jpg con el cuadro real de cada promesa (§R33)")
    return faltas


_PATROCINIO = re.compile(r"overgear|cronicas10", re.I)
_ENLACE_SGY = re.compile(r"https?://\S*\.s\.gy/\S+/\d+", re.I)


def patrocinio(carpeta):
    """REGLA DE ORO (el usuario, 16-dic-2026): todo video con promo de Overgear lleva en la DESCRIPCIÓN su enlace s.gy
    (overgear.s.gy/CRONICAS/N), no solo el código: sin enlace sus vistas no cuentan para la campaña. Lo pide el guion (la voz
    nombra Overgear o el código) → youtube.json "descripcion" (y la de cada idioma) debe traer el enlace."""
    if not any(_PATROCINIO.search(f) for f in _frases_guion(carpeta)):
        return []
    yj = os.path.join(carpeta, "youtube.json")
    if not os.path.exists(yj):
        return ["la voz nombra Overgear y falta youtube.json: la descripción debe llevar su enlace s.gy (overgear.s.gy/CRONICAS/N)"]
    import json
    d = json.load(open(yj, encoding="utf-8-sig"))
    faltas = []
    if not _ENLACE_SGY.search(d.get("descripcion", "")):
        faltas.append("PROMO OVERGEAR SIN ENLACE: la voz nombra Overgear y la descripción de youtube.json no trae "
                      "http://overgear.s.gy/CRONICAS/N (regla de oro 16-dic: sin enlace sus vistas no cuentan); pide/usa el de la campaña")
    for lang, m in (d.get("idiomas") or {}).items():
        if isinstance(m, dict) and m.get("descripcion") and not _ENLACE_SGY.search(m["descripcion"]):
            faltas.append(f"PROMO OVERGEAR SIN ENLACE en la descripción de «{lang}» (youtube.json → idiomas)")
    return faltas


def citas(carpeta):
    pide = [f for f in _frases_guion(carpeta) if _ESCUCHAR.search(f)]
    if not pide:
        return []
    if os.path.exists(os.path.join(carpeta, "previews", "citas_audio.mp3")):
        return []
    ej = "; ".join(f"«{f[:70]}»" for f in pide[:3])
    return [f"la voz manda escuchar {len(pide)} vez/veces ({ej}) y falta previews/citas_audio.mp3 sacado de la mezcla "
            f"FINAL + Whisper (§R04-10). Si es muletilla y no hay audio que oír, anótalo en promesas.md"]


def idiomas(carpeta, requeridos=None):
    """§R70 (el usuario, 11-dic-2026): todo video largo sube con su título, descripción Y MINIATURA en cada idioma al que se
    traduce (inglés obligatorio; en un canal en inglés, español). youtube.json → "idiomas": {"en": {titulo, descripcion,
    miniatura}} con el archivo de la miniatura ya hecho (Flow con el texto traducido; sin texto = la misma imagen).
    `requeridos` = idiomas a los que YouTube dobla/traduce ese canal (youtube.idiomas_canal: en-US, pt-BR, ar…): cada uno
    va en "idiomas" con el MISMO código, para que su fila exista en Studio antes de publicar y lleve su miniatura."""
    import json
    try:
        m = json.load(open(os.path.join(carpeta, "youtube.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return ["sin youtube.json"]
    if "#shorts" in m.get("titulo", "").lower():
        return []
    orig = (m.get("idioma") or "es").split("-")[0]
    idi = m.get("idiomas") or {}
    faltas = []
    req = [r for r in (requeridos or ["en"]) if r.split("-")[0] != orig] or (["es"] if orig == "en" else ["en"])
    for r in req:
        if not any(k.split("-")[0] == r.split("-")[0] for k in idi):
            faltas.append(f'youtube.json sin "idiomas" → "{r}" (título + descripción + miniatura; YouTube traduce este canal a '
                          f'{", ".join(req)}; §R70 11-dic)')
        elif r not in idi:
            print(f'  ⚠ idiomas: usa el código exacto "{r}" (el del doblaje de YouTube) para no duplicar la fila en Studio')
    otro = "es" if orig == "en" else "en"                    # §R90 (31-dic-2026): segunda voz hecha por nosotros; avisa, no frena
    sal = os.path.join(carpeta, "salida")
    if not any(re.search(rf"audio_{otro}\b.*\.m4a$", f) for f in (os.listdir(sal) if os.path.isdir(sal) else [])):
        print(f"  ⚠ §R90: falta la pista de voz en «{otro}» (python nucleo/doblaje.py {os.path.basename(os.path.abspath(carpeta))} {otro} preparar)")
    else:
        print(f"  ⚠ §R90 (1-ene): en Studio > Idiomas publica nuestra pista en «{otro}» y deja de publicar la automática de YouTube (fila «Estados Unidos»); revísalo otra vez ya público")
    for k, v in idi.items():
        if not v.get("titulo") or not v.get("descripcion"):
            faltas.append(f"idiomas[{k}] sin título o descripción traducidos")
        if not v.get("miniatura"):
            faltas.append(f'idiomas[{k}] sin "miniatura" (cada idioma traducido lleva la suya, §R70 11-dic)')
        elif not os.path.isfile(os.path.join(carpeta, v["miniatura"])):
            faltas.append(f"idiomas[{k}]: no existe {v['miniatura']} (hazla en Flow con el texto traducido)")
    return faltas


def atlas(carpeta):
    """13-dic-2026 (RGC §R64): los ERROR de la cuota del Kit Atlas (piso/techo por canal, nada en el último 30 %).
    wow_16dic salió con 4 %, wow_raros_20_50 con 1 % y wow_oro_60 con 9 % y nadie lo frenó: el informe solo imprimía."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from atlas3d import cuota
        return [f"Atlas: {t}" for n, t in cuota.revisar(carpeta) if n == "ERROR"]
    except Exception as e:
        return [f"no pude medir la cuota del Atlas ({e})"]


_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_NO_NOMBRE = set("""nos les le me te se y a al el la los las de del en con por para que quien aqui entra entro dice dijo
contesta conto cuenta escribio escribe pregunto pregunta aviso avisa reclamo reclama recuerda firma asi tambien otro otra
comento comenta corrigio corrige enojo critico critica pidio pide manda mando dejo deja tiene tenia gracias ahora luego
despues pero sigue sigues dato datos cree creia penso piensa jura juro gente seguidor amigo amiga""".split())


def _norm(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]", "", s)


def _autores():
    """id de comentario -> autor, de todos los canales/comentarios/*.json (lo que guarda `yt comentarios`)."""
    import json
    idx = {}

    def rec(o):
        if isinstance(o, dict):
            if isinstance(o.get("id"), str) and o["id"].startswith("Ug"):
                idx[o["id"]] = o.get("autor") or o.get("author") or ""
            for v in o.values():
                rec(v)
        elif isinstance(o, list):
            for v in o:
                rec(v)
    for f in glob.glob(os.path.join(_RAIZ, "canales", "comentarios", "*.json")):
        try:
            rec(json.load(open(f, encoding="utf-8")))
        except (OSError, ValueError):
            pass
    return idx


def comentarios(carpeta):
    """14-dic-2026 (RGC §R74; cocina_oculta de Kuriox): la voz nombraba y leía a Mario y en pantalla salía la tarjeta de
    Fernando (5 de 8 cruzadas). Cada tarjeta `com_<id>` de efectos.py tiene en su línea el ancla = lo que dice la voz en
    ese momento («Mario nos preguntó»): el nombre del ancla tiene que ser el AUTOR de ese id. ERROR si el nombre dicho es
    de OTRO autor del mismo video (tarjetas cruzadas); aviso si el ancla no trae un nombre que se pueda comprobar."""
    ef = os.path.join(carpeta, "efectos.py")
    if not os.path.exists(ef):
        return []
    texto = [l for l in open(ef, encoding="utf-8") if not l.lstrip().startswith("#")]
    # 16-dic-2026 (er_bayle): los ids pueden ir en constantes (`C_CARLOS, C_KIKERT = "Ugz…", "Ugy…"`) y la llamada usa la
    # variable: antes la línea de la asignación se leía como «ancla» (falsa alarma) y las tarjetas reales no se revisaban.
    _ID = r"Ug[w-z][A-Za-z0-9_-]{18,}"
    var_id = {}
    for l in texto:
        m = re.match(r"\s*([A-Za-z_][\w ,]*?)\s*=\s*(\"%s\"(?:\s*,\s*\"%s\")*)\s*$" % (_ID, _ID), l)
        if m:
            nombres_v = [n.strip() for n in m.group(1).split(",")]
            ids_v = re.findall(_ID, m.group(2))
            if len(nombres_v) == len(ids_v):
                var_id.update(zip(nombres_v, ids_v))
    lineas = []
    for l in texto:
        if re.match(r"\s*[A-Za-z_][\w ,]*=\s*\"%s\"" % _ID, l):
            continue                                          # asignación de constantes, no un uso
        idc = re.search("(%s)" % _ID, l)
        idc = idc.group(1) if idc else next((var_id[v] for v in re.findall(r"\b[A-Za-z_]\w*\b", l) if v in var_id), None)
        if idc:
            lineas.append((l, idc))
    if not lineas:
        return []
    autores = _autores()
    usos = []
    for l, idc in lineas:
        ancla = next((s for s in re.findall(r'"([^"\n]*)"', l) if s and idc not in s), "")
        usos.append((idc, ancla, _norm(autores.get(idc, "")).replace(" ", "")))
    del_video = {a for _, _, a in usos if a}
    faltas = []
    for idc, ancla, autor in usos:
        if not autor:
            faltas.append(f"comentario {idc}: no está en canales/comentarios/*.json (bájalo con `yt comentarios`); "
                          f"no se puede comprobar que la tarjeta sea la que lee la voz (§R74)")
            continue
        nombres = [t for t in _norm(ancla).split() if len(t) >= 3 and t not in _NO_NOMBRE]
        if any(t in autor for t in nombres):
            continue
        ajeno = [a for a in del_video if a != autor and any(t in a for t in nombres)]
        if ajeno:
            faltas.append(f"TARJETA CRUZADA: la voz dice «{ancla}» y en pantalla sale el comentario de @{autor} ({idc}); "
                          f"ese nombre es de @{ajeno[0]} (§R74)")
        else:
            print(f"  ⚠ comentarios: «{ancla}» → @{autor}: el ancla no trae su nombre; compruébalo a mano en fx hoja (§R74)")
    return faltas


def mide_nitidez(carpeta):
    """(segundos visibles, % de fotos movidas en lugar de clip, % de recortes con menos de 800 líneas reales), o None si el
    video no guarda sus cortes (`_corte` en fuentes.json). Lo que tapa una toma del Atlas (TAPA de _plan_clips.py) no cuenta."""
    import ast
    import json
    r = lambda n: os.path.join(carpeta, n)
    if not (os.path.exists(r("fuentes.json")) and os.path.exists(r("beats.json"))):
        return None
    F = json.load(open(r("fuentes.json"), encoding="utf-8"))
    B = {b["id"]: b for b in json.load(open(r("beats.json"), encoding="utf-8"))}
    tapa = []
    if os.path.exists(r("_plan_clips.py")):
        m = re.search(r"^TAPA\s*=\s*(\[.*?\])\s*$", open(r("_plan_clips.py"), encoding="utf-8").read(), re.M | re.S)
        try:
            tapa = ast.literal_eval(m[1]) if m else []
        except (ValueError, SyntaxError):
            pass
    alto = {}
    for g in glob.glob(r("bodega/_crudo/_meta.json")):
        for k, x in json.load(open(g, encoding="utf-8")).items():
            alto[k.split("@")[0]] = x.get("alto")
    tot = foto = infl = 0.0
    for k, x in F.items():
        if k not in B or not isinstance(x, dict) or not x.get("_corte"):
            continue
        t, fin = B[k]["t0"], B[k]["t1"]
        for c in json.loads(x["_corte"]):
            if not isinstance(c, list) or len(c) < 3:
                continue
            a, b = t, min(t + c[2], fin)
            t += c[2]
            seg = max(0, b - a) - sum(max(0, min(b, z) - max(a, y)) for y, z in tapa)
            if seg <= 0:
                continue
            vid = re.split(r"[|@]", str(c[0]))[0]      # dos formatos: «id|a|b|filtro» o [id, desde, dura, filtro]
            q = re.search(r"crop=iw\*[\d.]+:ih\*([\d.]+)", " ".join(map(str, c)))
            h = (int(alto[vid]) if str(alto.get(vid) or "").isdigit() else 1080) * (float(q[1]) if q else 1)
            tot += seg
            foto += seg * ("FOTO" in vid)
            infl += seg * ("FOTO" not in vid and h < 800)
    return (tot, 100 * foto / tot, 100 * infl / tot) if tot else None


def nitidez(carpeta):
    """1-ene-2027 (RGC §R92): wow_atajos salió con 39 % de fotos y 55 % de recortes inflados y todo «medía» 1080p."""
    try:
        m = mide_nitidez(carpeta)
    except Exception as e:
        return [f"no pude medir la nitidez de los clips ({e})"]
    if not m:
        return []
    est = os.path.join(carpeta, "ESTADO.md")                        # primeros planos de diálogo: «recortes revisados ✔: motivo»
    if os.path.exists(est) and "recortes revisados ✔" in open(est, encoding="utf-8").read():
        m = (m[0], m[1], 0)
    return ([f"Nitidez: {m[1]:.0f} % de lo visible son fotos movidas en lugar de clip (tope 5 %, §R92)"] if m[1] > 5 else []) + \
           ([f"Nitidez: {m[2]:.0f} % son recortes inflados, < 800 líneas reales (tope 25 %, §R92): usar el cuadro completo"] if m[2] > 25 else [])


def planos_visibles(carpeta):
    """[(video, desde, hasta, segundo en que sale, segundos a la vista)] de cada plano de clip; lo que tapa una toma del Atlas no cuenta."""
    import ast
    import json
    r = lambda n: os.path.join(carpeta, n)
    if not (os.path.exists(r("fuentes.json")) and os.path.exists(r("beats.json"))):
        return []
    F = json.load(open(r("fuentes.json"), encoding="utf-8"))
    tapa = []
    if os.path.exists(r("_plan_clips.py")):
        m = re.search(r"^TAPA\s*=\s*(\[.*?\])\s*$", open(r("_plan_clips.py"), encoding="utf-8").read(), re.M | re.S)
        try:
            tapa = ast.literal_eval(m[1]) if m else []
        except (ValueError, SyntaxError):
            pass
    L = []
    for b in json.load(open(r("beats.json"), encoding="utf-8")):
        x = F.get(b["id"])
        if not isinstance(x, dict) or not x.get("_corte"):
            continue
        t = b["t0"]
        for c in json.loads(x["_corte"]):
            p = str(c[0]).split("|") if isinstance(c, list) and len(c) >= 3 else []
            d = min(c[2], b["t1"] - t) if p else 0
            libre = [(t, t + d)]                                     # lo que queda a la vista tras quitar las tomas
            for y, z in tapa:
                libre = [q for u, w in libre for q in ((u, min(w, y)), (max(u, z), w)) if q[1] - q[0] > .05]
            for u, w in libre:
                if len(p) >= 3 and w - u > .3:
                    try:
                        a = float(p[1]) + float(c[1]) + u - t
                        L.append((p[0], a, a + w - u, u, w - u))
                    except ValueError:
                        pass
            t += c[2] if p else 0
    return L


def repetidos_clip(carpeta):
    """1-ene-2027 (RGC §R95): en wow_atajos el mismo cazador salía en 8 momentos (26 planos, 61 s) y nada lo avisaba.
    Falta = un tramo que sale dos veces (>= 1,5 s) o un video de relleno que vuelve en 5 o más momentos separados."""
    L = planos_visibles(carpeta)
    est = os.path.join(carpeta, "ESTADO.md")                        # un video que ES el tema de varios puestos: «clips repetidos revisados ✔: motivo»
    ok = os.path.exists(est) and "clips repetidos revisados ✔" in open(est, encoding="utf-8").read()
    m = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    out = []
    for v in dict.fromkeys(x[0] for x in L):
        V = sorted((x for x in L if x[0] == v), key=lambda x: x[3])
        for i, x in enumerate(V):
            for y in V[i + 1:]:
                c = min(x[2], y[2]) - max(x[1], y[1])
                if c >= 1.5 and y[3] - x[3] > .5:
                    out.append(f"Clip repetido: {v} {max(x[1], y[1]):.0f}-{min(x[2], y[2]):.0f} s sale en {m(x[3])} y otra vez en {m(y[3])}")
        G = []
        for x in V:
            if not G or x[3] - G[-1][1] > 20:
                G.append([x[3], x[3] + x[4]])
            G[-1][1] = x[3] + x[4]
        if len(G) >= 5 and sum(x[4] for x in V) >= 10 and not ok:
            out.append(f"Mismo video en {len(G)} momentos: {v} ({sum(x[4] for x in V):.0f} s) en {', '.join(m(g[0]) for g in G)}")
    return out


def informe(carpeta, que=("promesas", "citas", "atlas", "comentarios"), requeridos=None):
    """Imprime las faltas; devuelve cuántas hay."""
    faltas = (nitidez(carpeta) + repetidos_clip(carpeta) + patrocinio(carpeta)                                   # siempre (regla de oro 16-dic): promo sin enlace = no sube
              + (comentarios(carpeta) if "comentarios" in que else [])
              + (promesas(carpeta) if "promesas" in que else []) + (citas(carpeta) if "citas" in que else [])
              + (idiomas(carpeta, requeridos) if "idiomas" in que else []) + (atlas(carpeta) if "atlas" in que else []))
    print("\n== Candados de entrega (§R33 · §R04-10" + (" · §R70" if "idiomas" in que else "")
          + (" · §R64" if "atlas" in que else "") + ") ==")
    if not faltas:
        print("  OK promesas y citas comprobadas" + (" + idiomas con miniatura" if "idiomas" in que else "")
              + (" + cuota del Atlas" if "atlas" in que else ""))
    for f in faltas:
        print(f"  ⛔ {f}")
    return len(faltas)


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    v = sys.argv[1]
    c = v if os.path.isdir(v) else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "videos", v)
    req = None
    try:
        import youtube
        al = next((l.split("canal:")[1].split("·")[0].strip(" `*") for l in open(os.path.join(c, "ESTADO.md"), encoding="utf-8")
                   if l.startswith("- canal:")), "")
        req = youtube.idiomas_canal(al.split()[0] if al else "")
    except Exception:
        pass
    sys.exit(1 if informe(c, ("promesas", "citas", "idiomas", "atlas", "comentarios"), req) else 0)
