# -*- coding: utf-8 -*-
"""De qué parte del video es cada trabajo de la Máquina, cuánto lleva el proyecto entero y para cuándo su MASTER
(30-dic-2026, el usuario: «info de qué escena o parte del video se está trabajando… una barra nueva con el porcentaje total
de ese proyecto y un aproximado de cuándo estará listo el master… información más detallada al darle click a una tarjeta»).

  donde(video, texto, tipo, progreso, real) → {t: «Escena 10 de 16 · canon», d: «cuadros de revisión · …», ids: [...]} o None
  resumen(video, p)                         → {pct, lo, hi, listo, base} para la tarjeta
  ficha(video, p)                           → lo mismo + partes, etapas y en qué se basa

La hora del MASTER NO se inventa: videos normales = horas de máquina prendida que pasaron de verdad entre esa etapa y el
primer `final` en los últimos 15 videos (historial.jsonl, del percentil 25 al 75); capítulos (los que tienen tiempos.json con
`esc`) = lo que falta por dibujar y aprobar + armado + una vuelta de revisión. Solo cuenta horas con la PC prendida.
La sesión que dirige puede poner su propio cálculo y ese manda: videos/<v>/avance.json {"master": "2026-12-31T16:00",
"master_hasta": "2026-12-31T20:00", "nota": "…"}. Se lee solo; no abre ni toca nada de los videos."""
import ast
import bisect
import collections
import glob
import json
import os
import re
import threading
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
VIDEOS = os.path.join(os.path.dirname(AQUI), "videos")
HIST = os.path.join(AQUI, "datos", "maquina", "historial.jsonl")
PRENDE, APAGA = 8.5, 22.0                                # la PC se suspende casi todas las noches
HITOS = ("voz", "seleccion", "mezcla", "montaje", "render")          # etapas con historia medida hasta el primer `final`
# lo que pesa cada etapa hasta el MASTER (≈ el tiempo que se lleva, no una entre quince)
PESOS = (("guion", "Guion", 12), ("voz", "Voz", 5), ("seleccion", "Selección de voz", 5), ("tiempo", "Línea de tiempo", 2),
         ("clips", "Clips", 13), ("atlas", "Tomas 3D", 25), ("musica", "Música", 3), ("mezcla", "Mezcla", 5),
         ("video", "Render", 18), ("final", "Final", 7), ("verificar", "Revisión", 5))
_C, _LOCK, _LEAD = {}, threading.Lock(), dict(t=0.0, v={}, h=None)


def _json(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _mmss(s):
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def _cache(clave, seg, fn):
    c = _C.get(clave)
    if c and time.time() - c[0] < seg:
        return c[1]
    v = fn()
    _C[clave] = (time.time(), v)
    return v


# ---------------------------------------------------------------------- la forma del video: escenas y capítulos
def _forma(video):
    """{clase: capitulo|normal, esc: [{id, n, nombre, a, b}], total} o None."""
    d = os.path.join(VIDEOS, video)
    if not re.fullmatch(r"[\w\-]+", video or "") or not os.path.isdir(d):
        return None
    t = _json(os.path.join(d, "tiempos.json"))
    if isinstance(t, dict) and isinstance(t.get("esc"), dict):
        notas = {}
        try:                                             # la nota de cada escena está en su libreto: esc("canon", "nota…", …)
            for n in ast.walk(ast.parse(open(os.path.join(d, "libreto.py"), encoding="utf-8").read())):
                if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "esc" and len(n.args) > 1 and \
                        all(isinstance(x, ast.Constant) for x in n.args[:2]):
                    notas[n.args[0].value] = str(n.args[1].value)
        except (OSError, SyntaxError):
            pass
        L = [dict(id=k, n=i, nombre=k, nota=notas.get(k, ""), a=v[0], b=v[1]) for i, (k, v) in enumerate(t["esc"].items(), 1)]
        return dict(clase="capitulo", esc=L, total=L[-1]["b"] if L else 0)
    t = _json(os.path.join(d, "timeline.json"))
    if not isinstance(t, dict) or not t.get("escenas"):
        return dict(clase="normal", esc=[], total=0)
    caps = []                                            # los nombres bonitos salen de los capítulos de YouTube, si ya están
    y = _json(os.path.join(d, "youtube.json")) or {}
    for m in re.finditer(r"^(\d+):(\d\d)\s+(.+)$", str(y.get("descripcion") or ""), re.M):
        caps.append((int(m[1]) * 60 + int(m[2]), m[3].strip()))
    L = []
    for i, e in enumerate(t["escenas"], 1):
        a, b, k = float(e.get("t0") or 0), float(e.get("t1") or 0), str(e.get("id"))
        cap = next((c[1] for c in caps if abs(c[0] - a) <= 2.5), None)
        m = re.fullmatch(r"p(\d+)", k)
        L.append(dict(id=k, n=i, a=a, b=b, nota="", nombre=cap or ("Gancho" if k in ("intro", "gancho") else f"Punto {m[1]}" if m
                                                                 else k.replace("_", " ").capitalize())))
    return dict(clase="normal", esc=L, total=float(t.get("total") or 0))


def forma(video):
    return _cache(("forma", video), 60, lambda: _forma(video)) if video else None


def _en(f, s):
    return next((e for e in f["esc"] if e["a"] <= s < e["b"]), None)


# ---------------------------------------------------------------------- de qué parte es un trabajo
def donde(video, texto, tipo, progreso=None, real=False):
    f, texto = forma(video), texto or ""
    if not f or not f["esc"]:
        return None
    n = len(f["esc"])
    if f["clase"] == "capitulo":
        hay = [e for e in f["esc"] if re.search(rf"(?<![A-Za-z0-9])(?:tr_|t\d+_|f_)?{re.escape(e['id'])}(?![A-Za-z0-9])", texto)]
        que = ""
        if re.search(r"post\.py\s+arma", texto):
            return dict(t="Capítulo completo", d="armándolo escena por escena" + (": va en " + " y ".join(e["nombre"] for e in hay[:3]) if hay else ""),
                        ids=[e["id"] for e in hay])
        if re.search(r"post\.py\s+mezcla", texto):
            return dict(t="Capítulo completo", d="mezclando voces, música y sonidos", ids=[])
        if "--cuadros" in texto:
            que = "cuadros sueltos para revisar, no es el dibujo final"
        elif re.search(r"post\.py\s+trozo", texto):
            que = "la escena con su sonido"
        elif tipo == "render3d":
            que = "dibujo de la escena"
        if not hay:
            return None
        if len(hay) > 1:
            return dict(t=f"Escenas {', '.join(e['nombre'] for e in hay[:4])}" + ("…" if len(hay) > 4 else ""), d=que, ids=[e["id"] for e in hay])
        e = hay[0]
        return dict(t=f"Escena {e['n']} de {n} · {e['nombre']}", d=" · ".join(x for x in (que, f"{_mmss(e['a'])} a {_mmss(e['b'])} del video") if x), ids=[e["id"]])
    lista = _tomas(video)[0]
    hay = [k for k in lista if re.search(rf"(?<![A-Za-z0-9]){re.escape(k)}(?![A-Za-z0-9])", texto)]
    if hay and tipo in ("render3d", "ffmpeg", "reescalar"):
        k = hay[0]
        a, b = lista[k]
        e = _en(f, a + .5)
        return dict(t=f"Toma 3D {k}" + (f" · {e['nombre']}" if e else ""), ids=[e["id"]] if e else [],
                    d=("cuadros sueltos para revisar · " if "--cuadros" in texto else "") + f"{_mmss(a)} a {_mmss(b)} del video")
    m = re.search(r"--(?:tramo|rehacer)\s+([\d.]+)[-:,\s]+([\d.]+)", texto)
    if m:
        e = _en(f, float(m[1]))
        return dict(t=e["nombre"] if e else "Un tramo", d=f"solo el tramo {_mmss(float(m[1]))} a {_mmss(float(m[2]))}", ids=[e["id"]] if e else [])
    if tipo in ("render", "montaje", "final", "mezcla", "verificar", "seleccion", "voz", "idioma"):
        if real and progreso and tipo in ("render", "montaje", "voz", "seleccion", "idioma"):
            s = progreso * f["total"]
            e = _en(f, s)
            if e:
                return dict(t=f"Va por: {e['nombre']}", d=f"≈ {_mmss(s)} de {_mmss(f['total'])}", ids=[e["id"]])
        return dict(t="Video completo", d=f"{n} partes · {_mmss(f['total'])}", ids=[])
    return None


# ---------------------------------------------------------------------- qué está hecho
def _tomas(video):
    """({toma: [a, b]}, {las ya dibujadas})."""
    def lee():
        b = os.path.join(VIDEOS, video, "atlas")
        L = _json(os.path.join(b, "tomas", "_lista.json"))
        L = {k: v for k, v in L.items() if isinstance(v, list) and len(v) == 2} if isinstance(L, dict) else {}
        hechas = {k for k in L if any(os.path.getsize(x) > 5e5 for c in ("final*", "render") for x in glob.glob(os.path.join(b, c, f"{k}*.mp4")))}
        return L, hechas
    return _cache(("tomas", video), 45, lee)


def _capitulo(video, f):
    """Estado de cada escena de un capítulo: sin dibujar · dibujada · aprobada (según el ESTADO.md de su sesión)."""
    d = os.path.join(VIDEOS, video)
    ids = [e["id"] for e in f["esc"]]
    cerr, van, notas = set(), 0, []
    try:
        for ln in open(os.path.join(d, "ESTADO.md"), encoding="utf-8"):
            for m in re.finditer(rf"(\d+) de {len(ids)}\b", ln):
                if re.search(r"CERRAD|✔|van", ln):
                    van = max(van, int(m[1]))
            m = re.search(r"(.*?)\bCERRADAS?\b", ln)
            if m:
                cerr |= {x for x in re.findall(r"`(\w+)`", m[1]) if x in ids}
            m = re.search(r"FINAL ✔", ln)
            if m:
                cerr |= {x for x in re.findall(r"`(\w+)`", ln[:m.start()])[-1:] if x in ids}
    except OSError:
        pass
    E, faltan_nombre = [], max(0, van - len(cerr))
    for e in f["esc"]:
        r = os.path.join(d, "render", e["id"] + ".mp4")
        ok = os.path.isfile(r) and os.path.getsize(r) > 1e6
        E.append(dict(e, estado="aprobada" if e["id"] in cerr else "dibujada" if ok else "falta"))
    van = max(van, len(cerr))
    if faltan_nombre:
        notas.append(f"su sesión cuenta {van} aprobadas; {faltan_nombre} sin nombre en su registro")
    return E, van, notas


def _master(video, f):
    d = os.path.join(VIDEOS, video, "salida")
    L = [x for x in glob.glob(os.path.join(d, "*_MASTER.mp4")) if os.path.getsize(x) > 5e6]
    return max((os.path.getmtime(x) for x in L), default=None)


# ---------------------------------------------------------------------- cuánto tardaron los anteriores
def _lead_calc():
    act, V = set(), collections.defaultdict(lambda: collections.defaultdict(list))
    try:
        with open(HIST, "rb") as fh:                     # de un jalón: leer por pedacitos dentro del panel tardaba minutos
            todo = fh.read()
        for ln in todo.splitlines():
            if b'"claude"' in ln:                        # la mitad del archivo son turnos de Claude: aquí no cuentan
                continue
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            act.update((int(r["ini"] // 600), int(r["fin"] // 600)))
            if r.get("video") and r["tipo"] in HITOS + ("final",) and r["dur"] > 20:
                V[r["video"]][r["tipo"]].append((r["fin"], r["dur"], bool(r.get("parcial"))))
    except OSError:
        return {}, []
    act = sorted(act)
    horas = lambda a, b: (bisect.bisect_right(act, int(b // 600)) - bisect.bisect_left(act, int(a // 600))) / 6   # noqa: E731
    fin = {v: min((x[0] for x in t["final"] if x[1] > 60 and not x[2]), default=None) for v, t in V.items() if "final" in t}
    ult = sorted((v for v, x in fin.items() if x and x < time.time() - 3600), key=lambda v: -fin[v])[:15]
    L = {}
    for h in HITOS:
        x = sorted(horas(min(q[0] for q in V[v][h]), fin[v]) for v in ult if V[v].get(h) and min(q[0] for q in V[v][h]) < fin[v])
        if len(x) >= 5:
            L[h] = (x[len(x) // 4], x[3 * len(x) // 4], len(x))
    return L, act


def _lead():
    """Se calcula en otro hilo (lee 10 MB de historial) y se guarda 3 h."""
    if time.time() - _LEAD["t"] > 10800 and not (_LEAD["h"] and _LEAD["h"].is_alive()):
        def va():
            try:
                _LEAD["v"] = _lead_calc()
            except Exception as e:                       # noqa: BLE001
                _LEAD["err"] = f"{type(e).__name__}: {e}"
            _LEAD["t"] = time.time()
        _LEAD["h"] = threading.Thread(target=va, daemon=True, name="maquina-proyecto")
        _LEAD["h"].start()
    return _LEAD["v"] or ({}, [])


def _suma(t, horas):
    """t + horas de trabajo, saltándose la noche (la PC se suspende)."""
    while horas > 0:
        l = time.localtime(t)
        dia = time.mktime((l.tm_year, l.tm_mon, l.tm_mday, 0, 0, 0, 0, 0, -1))
        a, b = dia + PRENDE * 3600, dia + APAGA * 3600
        if t >= b:
            t = time.mktime((l.tm_year, l.tm_mon, l.tm_mday + 1, 0, 0, 0, 0, 0, -1)) + PRENDE * 3600
            continue
        t = max(t, a)
        q = min(horas, (b - t) / 3600)
        t, horas = t + q * 3600, horas - q
    return t


def _titulo(video):
    """La primera línea de su ESTADO.md (los capítulos no tienen guion.py y el panel no les sabe el nombre)."""
    try:
        with open(os.path.join(VIDEOS, video, "ESTADO.md"), encoding="utf-8") as f:
            return re.sub(r"^#+\s*|[*`]", "", f.readline()).strip()[:90] or None
    except OSError:
        return None


def _iso(s):
    try:
        return time.mktime(time.strptime(str(s)[:16], "%Y-%m-%dT%H:%M"))
    except ValueError:
        return None


# ---------------------------------------------------------------------- el proyecto entero
def _ficha(video, p):
    f = forma(video)
    if not f:
        return None
    ahora, base, notas = time.time(), "", []
    master = _master(video, f)
    p = p or {}
    if f["clase"] == "capitulo":
        E, van, notas = _capitulo(video, f)
        n = len(E)
        dib = sum(e["estado"] != "falta" for e in E)
        etapas = [dict(id="voz", nombre="Historia y voces", pr=1.0, det=f"{n} escenas", peso=20),
                  dict(id="dibujo", nombre="Escenas dibujadas", pr=dib / n, det=f"{dib} de {n}", peso=45),
                  dict(id="ok", nombre="Escenas aprobadas", pr=min(1, van / n), det=f"{van} de {n}", peso=20),
                  dict(id="master", nombre="Armado y MASTER", pr=1.0 if master else 0.0, det="listo" if master else "falta", peso=15)]
        partes, falta = E, (n - dib) * 1.5 + (n - van) * .4
        lo, hi = falta * .6 + 1.0, falta * 1.6 + 5.0
        base = ("Ya tiene todas las escenas aprobadas. Falta " if van >= n else f"Falta aprobar {n - van} de {n} escenas, ") + f"el armado con su sonido (≈ 1 h) y verlo completo y corregir (de 1 a 4 h, a ojo: solo hay un capítulo anterior)."
    else:
        et, tomas = p.get("etapas") or {}, _tomas(video)
        pr = lambda k: 1.0 if (et.get(k) or {}).get("estado") in ("listo", "omitido") else float((et.get(k) or {}).get("progreso") or 0)   # noqa: E731
        etapas = []
        for k, nom, peso in PESOS:
            if k == "atlas":
                if tomas[0]:
                    etapas.append(dict(id=k, nombre=nom, pr=len(tomas[1]) / len(tomas[0]), det=f"{len(tomas[1])} de {len(tomas[0])} dibujadas", peso=peso))
                continue
            q = ("flow" if "flow" in et else "beats") if k == "clips" else k
            if q in et and (et[q] or {}).get("estado") != "omitido":
                etapas.append(dict(id=k, nombre=nom, pr=pr(q), det=(et[q] or {}).get("detalle") or "", peso=peso))
        partes = [dict(e, estado="") for e in f["esc"]]
        L, act = _lead()
        hecho = {e["id"] for e in etapas if e["pr"] >= 1}
        hito = "render" if "video" in hecho else "mezcla" if "mezcla" in hecho else "seleccion" if "seleccion" in hecho else "voz" if "voz" in hecho else None
        lo = hi = None
        if hito in L:
            lo, hi, n = L[hito]
            nom = dict(render="el render", mezcla="la mezcla", seleccion="la voz ya seleccionada", voz="la voz")[hito]
            base = f"En los últimos {n} videos, de {nom} al MASTER pasaron entre {lo:.0f} y {hi:.0f} horas con la PC prendida." if hi >= 2 else f"En los últimos {n} videos, de {nom} al MASTER pasó menos de 2 horas."
            if tomas[0] and len(tomas[1]) < len(tomas[0]):
                notas.append(f"Faltan {len(tomas[0]) - len(tomas[1])} tomas 3D: lo más probable es que se vaya a la hora de más tarde.")
        else:
            base = "Todavía no graba su voz: es muy pronto para calcular la hora." if not hito else "Leyendo cuánto tardaron los anteriores…" if not L else "Aún no hay suficientes videos parecidos para calcular la hora."
    peso = sum(e["peso"] for e in etapas) or 1
    pct = 1.0 if master else min(.99, sum(e["pr"] * e["peso"] for e in etapas) / peso)
    r = dict(video=video, clase=f["clase"], titulo=p.get("titulo") or _titulo(video), pct=round(pct, 3), listo=master, lo=None, hi=None, fuente="calculo", lead=[bool(_LEAD["v"]), _LEAD.get("err")],
             total=f["total"], etapas=etapas, partes=partes, notas=notas, base=base)
    a = _json(os.path.join(VIDEOS, video, "avance.json"))
    m1 = _iso(a.get("master")) if isinstance(a, dict) else None
    if master:
        r["base"] = "El MASTER ya está hecho."
    elif m1 and (_iso(a.get("master_hasta")) or m1) > ahora:
        r.update(lo=m1, hi=_iso(a.get("master_hasta")) or m1, fuente="sesion", base=str(a.get("nota") or "Lo calculó la sesión que dirige el video.")[:300])
    elif lo is not None:
        r.update(lo=round(_suma(ahora, lo)), hi=round(_suma(ahora, hi)))
    return r


def ficha(video, p=None):
    if not video:
        return None
    with _LOCK:
        return _cache(("ficha", video), 30 if _LEAD["v"] else 5, lambda: _ficha(video, p))


def resumen(video, p=None):
    r = ficha(video, p)
    return {k: r[k] for k in ("pct", "lo", "hi", "listo", "fuente")} if r and (r["partes"] or r["etapas"]) else None


if __name__ == "__main__":
    import sys
    _LEAD.update(v=_lead_calc(), t=time.time())
    print("horas hasta el final:", {k: tuple(round(x, 1) for x in v) for k, v in _LEAD["v"][0].items()})
    for v in sys.argv[1:] or ["novela_vancleef", "fo_misiones_crueles", "wow_premios_ocultos"]:
        r = _ficha(v, None)
        h = lambda t: time.strftime("%d-%b %H:%M", time.localtime(t)) if t else None                        # noqa: E731
        print(v, r and dict(pct=r["pct"], lo=h(r["lo"]), hi=h(r["hi"]), listo=h(r["listo"]), et=[(e["nombre"], round(e["pr"], 2), e["det"]) for e in r["etapas"]],
                           partes=[(e["nombre"], e["estado"]) for e in r["partes"]][:18], base=r["base"], notas=r["notas"]))
    print(donde("novela_vancleef", "nucleo/atlas3d/render.py videos/novela_vancleef/toma/_t54_canon.json x --cuadros 414.7", "render3d"))
    print(donde("novela_vancleef", "post.py arma ffmpeg render/asamblea.mp4 render/cien.mp4", "ffmpeg"))
    print(donde("fo_misiones_crueles", "render.py videos/fo_misiones_crueles/atlas/tomas/T3.json", "render3d"))
    print(donde("fo_misiones_crueles", "fab.py fo_misiones_crueles video", "render", .42, True))
