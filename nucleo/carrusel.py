# -*- coding: utf-8 -*-
"""EL CARRUSEL de la tele (pedido del usuario, 9-dic-2026): fondo negro, giros que pasan solos y cuentan cómo va la fábrica
(sesiones de Claude, la fila de la máquina con sus tiempos de espera, cada video en obra, lo que salió hoy, el calendario y
el uso de Claude), con sonidos y, si él quiere, el Profeta platicándolo con su voz (ElevenLabs) y un resumen cada X minutos.

Lo sirve el panel (se recarga solo, no hay que reiniciarlo) y la tele lo ve por el tablero (8741):
  /v2/carrusel                    la página (nucleo/carrusel.html); ?tele=1 = es la tele (late y silencia los avisos)
  /api/v2/carrusel                los giros con sus datos y el texto que diría el Profeta (+ config y costo estimado)
  /api/v2/carrusel/config?set=…   cambia la configuración (JSON en `set`); GET porque el tablero solo deja pasar GET
  /api/v2/carrusel/voz?h=<hash>   mp3 del Profeta diciendo el texto de ese giro (respeta voz, horario y tope por hora)
  /api/v2/carrusel/salir          la tele lo cerró: se devuelven los avisos a como estaban

AVISOS MIENTRAS ESTÁ EN PANTALLA (pedido del usuario): no salen. 1) `tele.aviso`, `fab.py avisar` y el Profeta los guardan
aquí (nucleo/datos/carrusel/avisos.jsonl) y el carrusel los enseña en silencio en su cinta de abajo; 2) la tele pasa a
«no molestar» por tramos de 8 min (también CNB y lo que llegue directo a Puente TV); al salir de la app, o si deja de latir
45 s, se vuelve al modo que tenía. «Activo» = la app late cada ~20 s con la página visible.

  python fab.py carrusel tele        lo abre en la tele (app «Carrusel», com.puente.carrusel, vía Puente TV /abrir)
  python fab.py carrusel cerrar      lo quita de la tele (pantalla de inicio) y devuelve los avisos
  python fab.py carrusel pc          lo abre en el navegador de la PC (sin silenciar la tele)
  python fab.py carrusel instalar    manda D:\PuenteTV\Carrusel.apk a la tele (Puente TV /actualizar?otra=1; se confirma en la tele)
  python fab.py carrusel estado | config [clave=valor …] | costo | apagar
     config: giro_seg=20 voz=si voz_giros=novedades|siempre|nunca voz_cada=2 resumen_min=30 voz_desde=9 voz_hasta=23
             tope_mxn_hora=5 sonidos=si musica=si volumen=60 giro.claude=no …
"""
import datetime as dt
import glob
import hashlib
import json
import math
import os
import re
import sys
import threading
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
VIDEOS = os.path.join(RAIZ, "videos")
CANALES = os.path.join(RAIZ, "canales")
DATOS = os.path.join(AQUI, "datos", "carrusel")
CONF = os.path.join(DATOS, "config.json")
LATIDO = os.path.join(DATOS, "latido.json")
MODO = os.path.join(DATOS, "modo_tele.json")
AVISOS = os.path.join(DATOS, "avisos.jsonl")
HTML = os.path.join(AQUI, "carrusel.html")
GASTO = os.path.join(AQUI, "datos", "asistente", "gasto.jsonl")

PAQUETE = "com.puente.carrusel"
APK = r"D:\PuenteTV\Carrusel.apk"
VIVO_SEG = 45              # sin latido en 45 s = el carrusel ya no está en pantalla
TRAMO_MIN = 8              # «no molestar» de la tele en tramos (si todo falla, vence solo)
USD_POR_MIL = 0.04         # eleven_v4_turbo (docs/apis.md): igual en todos los planes
MXN_POR_USD = 18.0
CRED_POR_CHAR = 0.20       # cuentas Starter (turbo)

GIROS = ("hoy", "sesiones", "fila", "lineas", "videos", "hechos", "calendario", "claude", "avisos")
HISTORIAL = os.path.join(AQUI, "datos", "maquina", "historial.jsonl")   # lo escribe maquina.py: un renglón por trabajo terminado
PROYECTOS = os.path.join(DATOS, "proyectos.json")                     # 13-dic: estudios sin canal (p. ej. _ref_forsaken)
AVANCE = os.path.join(DATOS, "avance.jsonl")                            # % de cada video cada 10 min (para medir su ritmo)
DEFECTO = {
    "giro_seg": 15,             # cuánto dura cada giro
    "voz": True,                # el Profeta platica
    "voz_giros": "novedades",   # novedades = solo si ese giro cambió desde la última vez · siempre · nunca
    "voz_cada": 1,              # narra 1 de cada N giros
    "resumen_min": 30,          # resumen completo cada X min (0 = nunca)
    "voz_desde": 9, "voz_hasta": 23,   # horario en que puede hablar
    "tope_mxn_hora": 5.0,       # si en la última hora ya se gastó esto en voz nueva, calla (lo repetido es gratis)
    "sonidos": True, "volumen": 60, "musica": True,
    "giros": {g: True for g in GIROS},
}
DIAS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


# ====================================================================== archivos
def _leer(ruta, defecto=None):
    try:
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return defecto


def _escribir(ruta, d):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    tmp = ruta + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(tmp, ruta)


def config():
    c = dict(DEFECTO)
    c.update({k: v for k, v in (_leer(CONF, {}) or {}).items() if k in DEFECTO})
    c["giros"] = {**DEFECTO["giros"], **(c.get("giros") or {})}
    return c


def _acotar(c):
    c["giro_seg"] = int(min(180, max(6, int(c["giro_seg"]))))
    c["voz_cada"] = int(min(20, max(1, int(c["voz_cada"]))))
    c["resumen_min"] = int(min(240, max(0, int(c["resumen_min"]))))
    c["volumen"] = int(min(100, max(0, int(c["volumen"]))))
    c["voz_desde"] = int(min(23, max(0, int(c["voz_desde"]))))
    c["voz_hasta"] = int(min(24, max(1, int(c["voz_hasta"]))))
    c["tope_mxn_hora"] = round(float(min(200, max(0, float(c["tope_mxn_hora"])))), 2)
    if c["voz_giros"] not in ("novedades", "siempre", "nunca"):
        c["voz_giros"] = "novedades"
    return c


def guardar_config(cambios):
    c = config()
    for k, v in (cambios or {}).items():
        if k == "giros" and isinstance(v, dict):
            c["giros"].update({g: bool(x) for g, x in v.items() if g in GIROS})
        elif k in DEFECTO:
            c[k] = v
    c = _acotar(c)
    _escribir(CONF, c)
    return c


# ====================================================================== ¿está en pantalla? (lo usan tele.py y el Profeta)
def activo():
    d = _leer(LATIDO, {}) or {}
    return bool(d.get("t")) and not d.get("salio") and time.time() - d["t"] < VIVO_SEG


def guardar_aviso(titulo="", mensaje="", nivel="importante", origen="fabrica"):
    """Un aviso que llegó con el carrusel en pantalla: no sale; queda aquí y el carrusel lo enseña en silencio."""
    os.makedirs(DATOS, exist_ok=True)
    with open(AVISOS, "a", encoding="utf-8") as f:
        f.write(json.dumps(dict(t=time.time(), titulo=titulo or "", mensaje=mensaje or "", nivel=nivel, origen=origen),
                           ensure_ascii=False) + "\n")


def avisos_guardados(horas=12, maximo=12):
    out = []
    try:
        with open(AVISOS, encoding="utf-8") as f:
            for ln in f.readlines()[-200:]:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                if time.time() - d.get("t", 0) < horas * 3600:
                    out.append(d)
    except OSError:
        pass
    return out[-maximo:][::-1]


# ====================================================================== silencio de avisos en la tele
_modo_lock = threading.Lock()


def _tele():
    if AQUI not in sys.path:
        sys.path.insert(0, AQUI)
    import tele
    tele._tele = None          # la IP se vuelve a comprobar (el panel vive días)
    return tele


def latir(visible=True, pantalla=""):
    d = {"t": time.time(), "visible": bool(visible), "pantalla": pantalla[:80]}
    _escribir(LATIDO, d)
    threading.Thread(target=_asegurar_silencio, daemon=True).start()


def salir():
    _escribir(LATIDO, {"t": time.time(), "salio": True})
    threading.Thread(target=restaurar, daemon=True).start()


def _asegurar_silencio():
    if not _modo_lock.acquire(blocking=False):
        return
    try:
        st = _leer(MODO, {}) or {}
        ahora = time.time()
        if st.get("activo") and (st.get("ajeno") or ahora - st.get("puesto", 0) < (TRAMO_MIN - 3) * 60):
            return
        tele = _tele()
        if not st.get("activo"):
            m = tele.modo_tele()
            if not m:
                return
            hasta = (m.get("no_molestar_hasta") or 0) / 1000
            if m.get("modo") == "silencio" and (not hasta or hasta - ahora > 3 * 3600):
                _escribir(MODO, {"activo": True, "ajeno": True, "puesto": ahora})   # él ya lo tenía en silencio: no se toca
                return
            st = {"activo": True, "previo": {"modo": m.get("modo", "normal"), "hasta": hasta,
                                             "dejar_urgentes": m.get("dejar_urgentes", True)}}
        tele._post_json("/modo", {"modo": "silencio", "minutos": TRAMO_MIN, "dejar_urgentes": False})
        st["puesto"] = ahora
        _escribir(MODO, st)
    except (Exception, SystemExit):
        pass
    finally:
        _modo_lock.release()


def restaurar():
    with _modo_lock:
        st = _leer(MODO, {}) or {}
        if not st.get("activo"):
            return False
        try:
            if not st.get("ajeno"):
                tele = _tele()
                p = st.get("previo") or {}
                cuerpo = {"modo": p.get("modo") or "normal", "dejar_urgentes": p.get("dejar_urgentes", True)}
                if cuerpo["modo"] == "silencio" and p.get("hasta", 0) > time.time():
                    cuerpo["minutos"] = max(1, math.ceil((p["hasta"] - time.time()) / 60))
                tele._post_json("/modo", cuerpo)
        except (Exception, SystemExit):
            return False                # la tele no contesta: el tramo de 8 min vence solo; se reintenta en la vigía
        _escribir(MODO, {"activo": False, "restaurado": time.time()})
        return True


def vigilar():
    """Una vuelta de la vigía (cada 15 s, en el panel): si el carrusel dejó de latir, devuelve los avisos."""
    st = _leer(MODO, {}) or {}
    if st.get("activo") and not activo():
        restaurar()


def _vigia_en_marcha(P):
    """Un solo hilo por proceso del panel (sobrevive a las recargas de este módulo: llama siempre a la versión nueva)."""
    reg = P.__dict__ if P is not None else globals()
    if reg.get("_CARRUSEL_VIGIA"):
        return

    def bucle():
        while True:
            time.sleep(15)
            try:
                m = sys.modules.get("carrusel")
                (m or sys.modules[__name__]).vigilar()
            except Exception:
                pass
    reg["_CARRUSEL_VIGIA"] = threading.Thread(target=bucle, daemon=True, name="carrusel-vigia")
    reg["_CARRUSEL_VIGIA"].start()


# ====================================================================== datos
def _hora(ts):
    return time.strftime("%H:%M", time.localtime(ts))


def _hora_dicha(ts):
    """«las 3 y 20 de la tarde» redondeado a 5 min: el texto cambia poco y la caché de voz sirve."""
    t = dt.datetime.fromtimestamp(round(ts / 300) * 300)
    h = t.hour % 12 or 12
    parte = "de la mañana" if t.hour < 12 else ("de la tarde" if t.hour < 19 else "de la noche")
    m = "" if t.minute == 0 else (" y media" if t.minute == 30 else f" y {t.minute}")
    return f"{'la' if h == 1 else 'las'} {h}{m} {parte}"


def _min_dichos(seg):
    m = max(1, int(round(seg / 60)))
    if m < 5:
        return "un par de minutos" if m <= 2 else "unos minutos"
    if m < 60:
        return f"unos {int(round(m / 5) * 5)} minutos"
    h = m / 60
    return "como una hora" if h < 1.4 else f"como {int(round(h))} horas"


def _fecha_txt(ts):
    t = dt.datetime.fromtimestamp(ts)
    hoy = dt.date.today()
    if t.date() == hoy:
        dia = "hoy"
    elif t.date() == hoy + dt.timedelta(days=1):
        dia = "mañana"
    else:
        dia = f"{DIAS[t.weekday()]} {t.day} {MESES[t.month - 1]}"
    return f"{dia} {t:%H:%M}"


def _iso_ts(s):
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00")).timestamp()
    except (ValueError, TypeError):
        return None


def _limpio(t):
    return re.sub(r"\s+", " ", re.sub(r"[*`#|]", "", str(t or ""))).strip()


def _hablado(t):
    """Para la voz: sin «.py», guiones bajos ni rutas."""
    t = re.sub(r"\.(py|js|json|md|mp4|wav)", "", str(t or ""))
    return re.sub(r"\s+", " ", t.replace("_", " ")).strip()


_cache = {}


def _cacheado(clave, seg, fn):
    v = _cache.get(clave)
    if v and time.time() - v[0] < seg:
        return v[1]
    try:
        r = fn()
    except Exception as e:          # noqa: BLE001  un giro roto no tumba el carrusel
        r = v[1] if v else {"error": repr(e)[:200]}
    _cache[clave] = (time.time(), r)
    return r


def _canales():
    def leer():
        out = {}
        for ruta in glob.glob(os.path.join(CANALES, "*.json")):
            d = _leer(ruta)
            if isinstance(d, dict) and "publicados" in d:
                out[os.path.basename(ruta)[:-5]] = d
        return out
    return _cacheado("canales", 120, leer)


PLANTILLA_TITULO = {"", "título del video", "titulo del video"}


def _titulo_real(v, t):
    """9-dic-2026 (mario64_eliminado salió como «Título del video»): si guion.py aún trae el TITULO de la plantilla,
       se usa el encabezado del ESTADO.md («# <título> — ESTADO»), que se escribe al crear el video."""
    if str(t or "").strip().lower() not in PLANTILLA_TITULO and t != v:
        return t
    try:
        with open(os.path.join(VIDEOS, v, "ESTADO.md"), encoding="utf-8") as f:
            h = f.readline().strip()
    except OSError:
        return t or v
    h = re.sub(r"\s*[—-]+\s*ESTADO\s*$", "", h.lstrip("# ").strip())
    return h if h and not h.startswith("<") and h.lower() not in PLANTILLA_TITULO else (t or v)


def _titulos(V2):
    def leer():
        try:
            return {p["nombre"]: _titulo_real(p["nombre"], p.get("titulo")) for p in V2.P.estado_cache(30)["proyectos"]}
        except Exception:
            return {}
    return _cacheado("titulos", 120, leer)


def _obras_tituladas(obra):
    """Las obras del panel con el título arreglado (ver _titulo_real)."""
    obras = (obra or {}).get("obras") or []
    for o in obras:
        o["titulo"] = _titulo_real(o.get("video"), o.get("titulo"))
    return obras


def _masters_hoy():
    def leer():
        cero = dt.datetime.combine(dt.date.today(), dt.time()).timestamp()
        out = []
        with os.scandir(VIDEOS) as it:
            for e in it:
                if not e.is_dir() or e.name.startswith("_"):
                    continue
                for ruta in glob.glob(os.path.join(e.path, "salida", "*_MASTER.mp4")):
                    try:
                        st = os.stat(ruta)
                    except OSError:
                        continue
                    if st.st_mtime >= cero and st.st_size > 5_000_000:
                        out.append(dict(video=e.name, archivo=os.path.basename(ruta), t=st.st_mtime,
                                        gb=round(st.st_size / 1e9, 2),
                                        mini=f"/v2/mini/{e.name}/salida/miniatura.jpg?w=480"
                                        if os.path.isfile(os.path.join(e.path, "salida", "miniatura.jpg")) else None))
        return sorted(out, key=lambda x: -x["t"])
    return _cacheado("masters", 90, leer)


def _publicaciones():
    """(subidos hoy, próximos 8 días programados, racha de días seguidos con estreno, estrenos este mes)."""
    hoy = dt.date.today()
    subidos, prox, dias = [], [], set()
    for alias, c in _canales().items():
        for p in c.get("publicados") or []:
            if not isinstance(p, dict):
                continue
            base = dict(canal=c.get("nombre") or alias, alias=alias, logo=c.get("logo"), video=p.get("video"),
                        titulo=_limpio(p.get("titulo")))
            if str(p.get("subido", ""))[:10] == hoy.isoformat():
                subidos.append(base)
            ts = _iso_ts(p.get("programado") or p.get("publicado"))
            if ts:
                d = dt.datetime.fromtimestamp(ts).date()
                if d <= hoy:
                    dias.add(d)
                if time.time() - 3600 < ts < time.time() + 8 * 86400:
                    prox.append(dict(base, ts=ts, cuando=_fecha_txt(ts)))
    racha, d = 0, hoy if hoy in dias else hoy - dt.timedelta(days=1)
    while d in dias:
        racha += 1
        d -= dt.timedelta(days=1)
    mes = sum(1 for x in dias if x.year == hoy.year and x.month == hoy.month)
    return subidos, sorted(prox, key=lambda x: x["ts"]), racha, mes


def _sesiones(maq):
    out = []
    for c in maq.get("claude") or []:
        if c.get("oculta") or c.get("archivada"):
            continue
        plan = [p for p in (c.get("plan") or []) if isinstance(p, (list, tuple)) and len(p) >= 2]
        hechos = sum(1 for p in plan if p[1] == "completed")
        paso = next((p[0] for p in plan if p[1] == "in_progress"), None)
        ahora = c.get("ahora_h") or []
        edo = c.get("estado") or "idle"
        if c.get("preg") or c.get("pregunta"):
            edo = "pregunta"
        out.append(dict(nombre=_limpio(c.get("nombre")) or "Sesión", carpeta=c.get("carpeta"), estado=edo,
                        desde=c.get("desde_estado"), paso=_limpio(paso), hechos=hechos, total=len(plan),
                        ahora=_limpio(ahora[1]) if len(ahora) > 1 else "", ahora_t=ahora[2] if len(ahora) > 2 else None,
                        tok_h=c.get("tok_h") or 0, ctx=c.get("ctx") or 0))
    orden = {"busy": 0, "pregunta": 1, "idle": 2}
    out.sort(key=lambda s: (orden.get(s["estado"], 3), -(s["desde"] or 0)))
    return out


def _fila(maq):
    ahora = maq.get("ahora") or time.time()
    trab = []
    for t in maq.get("trabajos") or []:
        trab.append(dict(etiqueta=t.get("etiqueta"), sub=t.get("sub"), icono=t.get("icono"), video=t.get("titulo_video"),
                         canal=t.get("canal_nombre"), progreso=t.get("progreso"), eta=t.get("eta_fin"), ini=t.get("ini"),
                         recurso=t.get("recurso"), tipo=t.get("tipo")))
    cola = []
    for t in maq.get("cola") or []:
        cola.append(dict(etiqueta=t.get("etiqueta"), sub=t.get("sub"), icono=t.get("icono"), video=t.get("titulo_video"),
                         canal=t.get("canal_nombre"), ini=t.get("ini"), fin=t.get("fin"), dur=t.get("dur"),
                         espera_desde=t.get("espera_desde"), motivo=t.get("motivo"),
                         espera_a=(t.get("espera_a") or {}).get("etiqueta"), gpu=t.get("gpu")))
    return dict(ahora=ahora, trabajos=trab, cola=cola, fin_todo=maq.get("fin_todo"),
                gpu=(maq.get("gpu") or {}).get("uso"), cpu=(maq.get("cpu") or {}).get("uso"), ram=(maq.get("ram") or {}).get("pct"))


# ====================================================================== lo que dice el Profeta
def _texto_hoy(d):
    n_obra, n_m, n_s, n_busy = d["n_obra"], len(d["masters"]), len(d["subidos"]), d["n_busy"]
    partes = [f"Hoy hay {n_obra} {'video' if n_obra == 1 else 'videos'} en la obra"]
    partes.append(f"{n_busy} {'sesión' if n_busy == 1 else 'sesiones'} de Claude trabajando" if n_busy else "ninguna sesión de Claude moviendo un dedo")
    if n_m:
        partes.append(f"{n_m} {'MASTER salido' if n_m == 1 else 'MASTERS salidos'} del horno")
    if n_s:
        partes.append(f"{n_s} {'video subido' if n_s == 1 else 'videos subidos'}")
    t = ", ".join(partes[:-1]) + " y " + partes[-1] + "."
    if d["racha"] >= 2:
        t += f" Llevamos {d['racha']} días seguidos estrenando."
    return t


def _texto_sesiones(ses):
    busy = [s for s in ses if s["estado"] == "busy"]
    preg = [s for s in ses if s["estado"] == "pregunta"]
    if not busy and not preg:
        return "Todas las sesiones de Claude están quietas. Paz absoluta, o huelga; tú dirás."
    t = []
    if busy:
        t.append(f"{len(busy)} {'sesión trabaja' if len(busy) == 1 else 'sesiones trabajan'} ahora.")
        for s in busy[:3]:
            t.append(f"{s['nombre']}: {s['paso'] or s['ahora'] or 'en lo suyo'}.")
    if preg:
        t.append(f"Y {'una sesión te espera' if len(preg) == 1 else f'{len(preg)} sesiones te esperan'} con una pregunta.")
    return " ".join(t)


def _texto_fila(f):
    trab, cola = f["trabajos"], f["cola"]
    if not trab and not cola:
        return "La máquina está libre. Ni un render en la fila; se aceptan pedidos."
    t = []
    if trab:
        p = sorted(trab, key=lambda x: (not x.get("video"), x.get("recurso") != "gpu"))[0]
        t.append(f"La máquina tiene {len(trab)} {'trabajo' if len(trab) == 1 else 'trabajos'} corriendo, el principal es "
                 f"{p['etiqueta']}" + (f" de {p['video']}" if p.get("video") else "") + ".")
    if cola:
        esp = [c for c in cola if c.get("espera_desde")]
        t.append(f"En la fila esperan {len(cola)}.")
        if esp:
            mas = min(esp, key=lambda c: c["espera_desde"])
            t.append(f"El que más lleva esperando es {mas['etiqueta']}, desde hace {_min_dichos(f['ahora'] - mas['espera_desde'])}.")
    if f.get("fin_todo") and f["fin_todo"] - time.time() > 60:
        t.append(f"Todo debería terminar hacia {_hora_dicha(f['fin_todo'])}.")
    return " ".join(t)


def _cuando_dicho(ts):
    t = dt.datetime.fromtimestamp(ts)
    hoy = dt.date.today()
    dia = ("hoy" if t.date() == hoy else "mañana" if t.date() == hoy + dt.timedelta(days=1)
           else f"el {['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo'][t.weekday()]} {t.day}")
    return f"{dia} a {_hora_dicha(ts)}"


def _texto_video(o):
    pct = int(round((o.get("progreso") or 0) * 100))
    t = f"{_limpio(o.get('titulo'))}, de {o.get('canal_nombre') or 'la fábrica'}, va al {pct} por ciento"
    if o.get("etapa_n"):
        t += f", en {o['etapa_n'].lower()}"
    t += "."
    ts = _iso_ts(o.get("sale"))
    if ts:
        t += f" Sale {_cuando_dicho(ts)}" + (", y va atrasado. Sin presión." if o.get("atrasado") else ".")
    return t


def _texto_hechos(masters, subidos, titulos):
    if not masters and not subidos:
        return "Del horno todavía no sale nada hoy. Los MASTERS se están haciendo del rogar."
    t = []
    if masters:
        nombres = ", ".join(titulos.get(m["video"], m["video"]) for m in masters[:3])
        t.append(f"Hoy {'salió un MASTER' if len(masters) == 1 else f'salieron {len(masters)} MASTERS'}: {nombres}.")
    if subidos:
        t.append(f"Y se {'subió' if len(subidos) == 1 else 'subieron'} {len(subidos)} a YouTube.")
    return " ".join(t)


def _texto_calendario(prox, libres):
    prox = [p for p in prox if p["ts"] > time.time()]
    if not prox:
        return "No hay estrenos programados en los próximos días. El calendario está más vacío que la nevera un domingo."
    p = prox[0]
    t = f"El próximo estreno es {p['titulo']}, en {p['canal']}, {_cuando_dicho(p['ts'])}."
    if len(prox) > 1:
        t += f" Hay {len(prox)} estrenos en la semana."
    if libres:
        t += f" Y {len(libres)} canales tienen hueco esperando video."
    return t


def _texto_claude(tok):
    h5, sem = (tok or {}).get("h5") or {}, (tok or {}).get("sem") or {}
    t = []
    if sem.get("pct") is not None:
        t.append(f"De la semana de Claude va gastado el {int(round(sem['pct']))} por ciento")
    if h5.get("pct") is not None:
        t.append(f"y de la ventana de 5 horas el {int(round(h5['pct']))}")
    return (" ".join(t) + ".") if t else "Sin lectura del uso de Claude por ahora."


def _texto_avisos(av):
    if not av:
        return ""
    return f"Mientras veías esto llegaron {len(av)} avisos. El último: {_limpio(av[0].get('titulo'))}. {_limpio(av[0].get('mensaje'))[:160]}"


def _texto_resumen(d):
    """~25 s de voz: lo que importa y nada más."""
    t = [f"Resumen de {_hora_dicha(time.time())}.", _texto_hoy(d)]
    busy = [s for s in d["sesiones"] if s["estado"] == "busy"]
    if busy:
        t.append("Lo más movido: " + " y ".join(f"{s['nombre']}" for s in busy[:2]) + ".")
    if d["obras"]:
        o = max(d["obras"], key=lambda x: x.get("progreso") or 0)
        t.append(f"El más avanzado, {_limpio(o.get('titulo'))}, al {int(round((o.get('progreso') or 0) * 100))} por ciento.")
    f = d["fila"]
    if f.get("fin_todo") and f["fin_todo"] - time.time() > 60:
        t.append(f"La máquina se desocupa hacia {_hora_dicha(f['fin_todo'])}.")
    sig = [p for p in d["prox"] if p["ts"] > time.time()]
    if sig:
        t.append(f"Próximo estreno, {sig[0]['canal']}, {_cuando_dicho(sig[0]['ts'])}.")
    return " ".join(t)


def _clave(texto):
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()[:16]


_TEXTOS = {}     # clave → (texto, origen) de los últimos giros: /voz solo dice textos que salieron de aquí


def _con_voz(g, texto, origen):
    texto = _hablado(_limpio(texto))
    if texto:
        k = _clave(texto)
        _TEXTOS[k] = (texto, origen)
        g["voz"], g["vk"] = texto, k
    return g


def proyectos():
    """Proyectos que no son de ningún canal pero salen en el carrusel como un video en obra (13-dic-2026, el usuario:
       «agrega el proyecto al carrusel» = el estudio _ref_forsaken del Kit Atlas). `proyectos.json` = [{video, titulo,
       canal, progreso (0-1), etapa, vistazos: [globs relativos a la carpeta del video]}]."""
    out = []
    for p in _leer(PROYECTOS, []) or []:
        v = p.get("video") or ""
        car = os.path.join(VIDEOS, v)
        if not re.fullmatch(r"[\w-]+", v) or not os.path.isdir(car):
            continue
        fs = []
        for g in p.get("vistazos") or []:
            fs += [f for f in glob.glob(os.path.join(car, g)) if _tipo(f) in ("i", "v")]
        fs = sorted(set(fs), key=lambda f: -os.path.getmtime(f))[:10]
        from urllib.parse import quote
        vis = [f"/v2/mini/{quote(v)}/{quote(os.path.relpath(f, car).replace(os.sep, '/'))}?w=480" for f in fs]
        out.append(dict(video=v, titulo=p.get("titulo") or v, canal_nombre=p.get("canal") or "Estudio", logo=p.get("logo"),
                        color=p.get("color", 0), progreso=float(p.get("progreso") or 0), etapa_n=p.get("etapa") or "",
                        sale=None, atrasado=False, vistazos=vis, materiales=[], extra=True,
                        mini=os.path.relpath(fs[0], car).replace(os.sep, "/") if fs else None))
    return out


def datos(V2):
    """Todos los giros (cada uno con su texto para el Profeta) + config + costo estimado."""
    c = config()
    maq = _cacheado("maq", 8, lambda: V2._maquina().datos(0, False, False))
    obra = _cacheado("obra", 30, V2.obra_datos)
    titulos = _titulos(V2)
    ses = _sesiones(maq) if isinstance(maq, dict) else []
    fila = _fila(maq) if isinstance(maq, dict) else {"trabajos": [], "cola": []}
    obras = _obras_tituladas(obra)
    libres = (obra or {}).get("libres") or []
    masters = _masters_hoy()
    for m in masters:
        m["titulo"] = titulos.get(m["video"], m["video"])
    subidos, prox, racha, mes = _cacheado("pub", 60, _publicaciones)
    av = avisos_guardados()
    tok = (maq or {}).get("tokens") or {}
    base = dict(n_obra=len(obras), masters=masters, subidos=subidos, n_busy=sum(1 for s in ses if s["estado"] == "busy"),
                racha=racha, mes=mes, sesiones=ses, obras=obras, fila=fila, prox=prox)

    giros = []
    on = c["giros"]
    if on.get("hoy"):
        giros.append(_con_voz(dict(id="hoy", tipo="hoy", titulo="Hoy en la fábrica", n_obra=len(obras), n_masters=len(masters),
                                   n_subidos=len(subidos), n_busy=base["n_busy"], n_ses=len(ses), racha=racha, mes=mes,
                                   fin_todo=fila.get("fin_todo"), n_cola=len(fila.get("cola") or [])),
                              _texto_hoy(base), "carrusel_giro"))
    if on.get("sesiones") and ses:
        giros.append(_con_voz(dict(id="sesiones", tipo="sesiones", titulo="Sesiones de Claude", sesiones=ses[:9]),
                              _texto_sesiones(ses), "carrusel_giro"))
    if on.get("fila"):
        giros.append(_con_voz(dict(id="fila", tipo="fila", titulo="La fila de la máquina", **fila), _texto_fila(fila), "carrusel_giro"))
    _avance_anotar(obras)
    if on.get("lineas", True) and isinstance(maq, dict):
        ls = _lineas(maq, obras, titulos)
        if ls:
            giros.append(_con_voz(dict(id="lineas", tipo="lineas", titulo="Línea de tiempo de cada video", ahora=time.time(), videos=ls),
                                  _texto_lineas(ls), "carrusel_giro"))
    if on.get("videos"):
        for o in obras:
            ts = _iso_ts(o.get("sale"))
            giros.append(_con_voz(dict(id="video:" + o["video"], tipo="video", titulo=_limpio(o.get("titulo")), canal=o.get("canal_nombre"),
                                       logo=o.get("logo"), color=o.get("color"), progreso=o.get("progreso"), etapa=o.get("etapa_n"),
                                       sale=ts, sale_txt=_fecha_txt(ts) if ts else None, atrasado=o.get("atrasado"),
                                       vistazos=(o.get("vistazos") or [])[:8], materiales=o.get("materiales") or []),
                                  _texto_video(o), "carrusel_giro"))
        for o in proyectos():
            giros.append(_con_voz(dict(id="video:" + o["video"], tipo="video", titulo=_limpio(o["titulo"]), canal=o["canal_nombre"],
                                       logo=o.get("logo"), color=o.get("color"), progreso=o["progreso"], etapa=o["etapa_n"],
                                       sale=None, sale_txt=None, atrasado=False, vistazos=o["vistazos"][:8], materiales=[]),
                                  _texto_video(o), "carrusel_giro"))
    if on.get("hechos"):
        giros.append(_con_voz(dict(id="hechos", tipo="hechos", titulo="Lo que salió hoy", masters=masters[:6], subidos=subidos[:6]),
                              _texto_hechos(masters, subidos, titulos), "carrusel_giro"))
    if on.get("calendario"):
        enobra = [dict(titulo=_limpio(o.get("titulo")), canal=o.get("canal_nombre"), logo=o.get("logo"), ts=_iso_ts(o.get("sale")),
                       progreso=o.get("progreso"), atrasado=o.get("atrasado")) for o in obras if _iso_ts(o.get("sale"))]
        giros.append(_con_voz(dict(id="calendario", tipo="calendario", titulo="Próximos estrenos", prox=prox[:12], enobra=enobra,
                                   libres=[dict(canal=x.get("canal_nombre"), logo=x.get("logo"), sale=_iso_ts(x.get("sale")),
                                                atrasado=x.get("atrasado")) for x in libres[:10]]),
                              _texto_calendario(prox, libres), "carrusel_giro"))
    if on.get("claude") and tok:
        giros.append(_con_voz(dict(id="claude", tipo="claude", titulo="Uso de Claude", serie=(tok.get("serie") or [])[-60:],
                                   hora=tok.get("hora"), hoy=tok.get("hoy"), h5=tok.get("h5"), sem=tok.get("sem")),
                              _texto_claude(tok), "carrusel_giro"))
    if on.get("avisos") and av:
        giros.append(_con_voz(dict(id="avisos", tipo="avisos", titulo="Avisos guardados", avisos=av), _texto_avisos(av), "carrusel_giro"))
    resumen = _con_voz({}, _texto_resumen(base), "carrusel_resumen")
    _cache["ultimo_datos"] = (time.time(), (giros, resumen))
    return dict(t=time.time(), giros=giros, resumen=resumen, avisos=av[:6], config=c, costo=estimar(c, giros, resumen),
                voz_ok=voz_permitida(c), silencio=(_leer(MODO, {}) or {}).get("activo", False))



# ====================================================================== línea de tiempo por video (10-dic-2026)
# «Una barrita por cada video: lo que ya se hizo y a qué hora, qué hace ahora, cuánto le falta, a qué hora empieza lo
# siguiente de la cola y más o menos cuándo queda el video, según lo que ha generado y lo que está tardando.»
def _historial(horas=20):
    """Trabajos terminados de las últimas `horas` (solo los de un video), del final de historial.jsonl."""
    desde, out = time.time() - horas * 3600, []
    try:
        with open(HISTORIAL, "rb") as f:
            f.seek(0, 2)
            n = f.tell()
            f.seek(max(0, n - 3 * 2 ** 20))
            crudo = f.read().decode("utf-8", "replace").splitlines()[1:]
    except OSError:
        return out
    for ln in crudo:
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if r.get("video") and (r.get("fin") or 0) >= desde and r.get("tipo") != "claude":
            out.append(r)
    return out


def _sub_ok(t):
    """Sin rutas ni basura de comandos en pantalla."""
    t = _limpio(t or "")
    return "" if (not t or "\\" in t or ":/" in t or len(t) > 70) else t


def _bloques(regs, hueco=240):
    """Junta los trabajos seguidos del mismo tipo (las 30 tomas de un lote = un bloque)."""
    out = []
    for r in sorted(regs, key=lambda r: r.get("ini") or 0):
        b = out[-1] if out else None
        if b and b["tipo"] == r.get("tipo") and (r.get("ini") or 0) - b["fin"] < hueco:
            b["fin"] = max(b["fin"], r.get("fin") or b["fin"])
            b["n"] += 1
            sb = _sub_ok(r.get("sub"))
            if sb and len(b["subs"]) < 3 and sb not in b["subs"]:
                b["subs"].append(sb)
            continue
        out.append(dict(tipo=r.get("tipo"), etiqueta=_limpio(r.get("etiqueta")), icono=r.get("icono") or "⚙️",
                        ini=r.get("ini") or 0, fin=r.get("fin") or 0, n=1, subs=[_sub_ok(r.get("sub"))] if _sub_ok(r.get("sub")) else []))
    return out


def _avance_anotar(obras):
    """Un renglón por video cada 10 min (o al cambiar su %): de ahí sale su ritmo."""
    ult = _cache.setdefault("av_ult", {})
    if not ult:
        for r in _avance_leer(48):
            ult[r["v"]] = (r["t"], r["p"])
    ahora, nuevos = time.time(), []
    for o in obras:
        v, p = o.get("video"), o.get("progreso")
        if not v or p is None:
            continue
        t0, p0 = ult.get(v, (0, None))
        if ahora - t0 >= 600 or (p0 is not None and abs(p - p0) >= 0.01 and ahora - t0 >= 120):
            ult[v] = (ahora, p)
            nuevos.append(json.dumps(dict(t=round(ahora), v=v, p=round(p, 4))))
    if nuevos:
        os.makedirs(DATOS, exist_ok=True)
        with open(AVANCE, "a", encoding="utf-8") as f:
            f.write("\n".join(nuevos) + "\n")


def _avance_leer(horas=12):
    desde, out = time.time() - horas * 3600, []
    try:
        for ln in open(AVANCE, encoding="utf-8"):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if r.get("t", 0) >= desde:
                out.append(r)
    except OSError:
        pass
    return out


def _ritmo(v, p, avance):
    """(%/h, hora estimada de 100 %) con lo que avanzó en las últimas horas; None si aún no hay con qué medir."""
    ahora = time.time()
    pts = [r for r in avance if r["v"] == v and r["t"] <= ahora - 1200]
    if p is None or not pts:
        return None, None
    viejo = min(pts, key=lambda r: r["t"])
    horas = (ahora - viejo["t"]) / 3600
    if horas < 0.33 or p <= viejo["p"]:
        return (0.0 if horas >= 0.33 else None), None
    r = (p - viejo["p"]) / horas
    return r, ahora + (1 - p) / r * 3600 if p < 1 else ahora


def _lineas(maq, obras, titulos):
    regs = _cacheado("hist", 30, _historial)
    avance = _cacheado("avance", 60, lambda: _avance_leer(12))
    por_obra = {o["video"]: o for o in obras if o.get("video")}
    vids = list(por_obra)
    for t in (maq.get("trabajos") or []) + (maq.get("cola") or []):
        if t.get("video") and t["video"] not in vids:
            vids.append(t["video"])
    out = []
    for v in vids:
        o = por_obra.get(v, {})
        ahora_ = [dict(etiqueta=_limpio(t.get("etiqueta")), sub=_sub_ok(t.get("sub")), icono=t.get("icono") or "⚙️",
                       ini=t.get("ini"), fin=t.get("eta_fin"), progreso=t.get("progreso"))
                  for t in maq.get("trabajos") or [] if t.get("video") == v]
        cola = [dict(etiqueta=_limpio(t.get("etiqueta")), sub=_sub_ok(t.get("sub")), icono=t.get("icono") or "⏳",
                     ini=t.get("ini"), fin=t.get("fin"))
                for t in maq.get("cola") or [] if t.get("video") == v]
        hechos = _bloques([r for r in regs if r.get("video") == v])
        if not (ahora_ or cola or hechos or o):
            continue
        fins = [x["fin"] for x in ahora_ + cola if x.get("fin")]
        p = o.get("progreso")
        ritmo, eta = _ritmo(v, p, avance)
        out.append(dict(video=v, titulo=_limpio(o.get("titulo") or titulos.get(v) or v), canal=o.get("canal_nombre"),
                        logo=o.get("logo"), color=o.get("color"), progreso=p, etapa=o.get("etapa_n"),
                        sale=_iso_ts(o.get("sale")), hechos=hechos[-14:], ahora=ahora_, cola=cola[:8],
                        siguiente=(cola[0] if cola else None), fila_fin=max(fins) if fins else None,
                        ritmo=ritmo, eta=eta))
    # primero lo que se mueve
    out.sort(key=lambda x: (not x["ahora"], not x["cola"], -(x["hechos"][-1]["fin"] if x["hechos"] else 0)))
    return out[:5]


def _texto_lineas(ls):
    vivos = [x for x in ls if x["ahora"] or x["cola"]]
    if not vivos:
        return "Ningún video tiene trabajo en la máquina ahorita; las barras están quietas."
    t = []
    for x in vivos[:3]:
        nom = _hablado(x["titulo"])[:60]
        a = x["ahora"][0]["etiqueta"].lower() if x["ahora"] else "esperando turno"
        f = f"{nom}: {a}"
        if x["fila_fin"]:
            f += f"; su fila termina a {_hora_dicha(x['fila_fin'])}"
        if x["eta"] and x["progreso"] is not None and x["progreso"] < 1:
            f += f", y al ritmo de hoy queda completo {_cuando_dicho(x['eta'])}"
        t.append(f + ".")
    return " ".join(t)


# ====================================================================== explorar: clips del Atlas y todo lo de un video
EXT_V, EXT_I, EXT_A = (".mp4", ".webm", ".m4v"), (".jpg", ".jpeg", ".png", ".webp", ".gif"), (".wav", ".mp3", ".ogg", ".m4a", ".flac")


def _tipo(n):
    e = os.path.splitext(n)[1].lower()
    return "v" if e in EXT_V else "i" if e in EXT_I else "a" if e in EXT_A else None


def _portada(v):
    """Imagen de la tarjeta del video (9-dic-2026: fo_commonwealth_despues salía como 📁 porque la miniatura de Flow aún
       no existe): miniatura → otra imagen de salida/ → un cuadro del MASTER → la hoja/preview más reciente → None."""
    car = os.path.join(VIDEOS, v)
    sal = os.path.join(car, "salida")
    try:
        es = [e for e in os.scandir(sal) if e.is_file()]
    except OSError:
        es = []
    imgs = sorted((e for e in es if _tipo(e.name) == "i" and e.stat().st_size > 5000),
                  key=lambda e: (0 if e.name.lower().startswith("miniatura") else 1 if "mini" in e.name.lower() else 2, -e.stat().st_mtime))
    if imgs:
        return "salida/" + imgs[0].name
    for e in es:
        if e.name.endswith("_MASTER.mp4") and e.stat().st_size > 1_000_000:
            return "salida/" + e.name
    for sub in ("previews", "img", "pegatinas"):
        try:
            ps = [e for e in os.scandir(os.path.join(car, sub)) if e.is_file() and e.name.lower().endswith((".jpg", ".jpeg", ".png"))
                  and e.stat().st_size > 20000 and not e.name.startswith(("com_", "_"))]
        except OSError:
            continue
        if ps:
            return sub + "/" + max(ps, key=lambda e: e.stat().st_mtime).name
    return None


def _ids_youtube():
    """{video: id de YouTube} de canales/*.json → publicados (lo que ya se subió)."""
    def leer():
        out = {}
        for ruta in glob.glob(os.path.join(os.path.dirname(VIDEOS), "canales", "*.json")):
            try:
                d = json.load(open(ruta, encoding="utf-8"))
            except (OSError, ValueError):
                continue
            for p in (d.get("publicados") or []) if isinstance(d, dict) else []:
                if isinstance(p, dict) and p.get("video") and p.get("id"):
                    out.setdefault(p["video"], p["id"])
        return out
    return _cacheado("ids_yt", 120, leer)


def _master_falta(v, maq):
    """Si salida/ no tiene MASTER, una tarjeta que diga por qué (9-dic-2026: el usuario abrió salida mientras la fábrica
       rehacía el MASTER y no vio nada): se está rehaciendo (con su trabajo y hora) / está en YouTube pero se borró del
       disco (limpiar --publicados) / aún no se renderiza."""
    sal = os.path.join(VIDEOS, v, "salida")
    try:
        nombres = os.listdir(sal)
    except OSError:
        nombres = []
    if any(n.endswith("_MASTER.mp4") and ".tmp" not in n for n in nombres):
        return None
    previo = next((n for n in nombres if n.endswith("_video_previo.mp4")), None)
    trab = [t for t in ((maq or {}).get("trabajos") or []) if t.get("video") == v]
    cola = [t for t in ((maq or {}).get("cola") or []) if t.get("video") == v]
    if trab or previo or any(n.endswith(".tmp.mp4") for n in nombres):
        t = (trab or [{}])[0]
        eta = t.get("eta_fin")
        txt = "La fábrica está rehaciendo el MASTER" + (f": {t.get('etiqueta')}" if t.get("etiqueta") else "") + \
              (f" · {int(round((t.get('progreso') or 0) * 100))} %" if t.get("progreso") else "") + \
              (f" · este paso acaba ≈ {dt.datetime.fromtimestamp(eta).strftime('%H:%M')}" if eta else "") + \
              (f" · luego {len(cola)} en fila" if cola else "") + ". Vuelve a entrar cuando termine."
        return dict(n="MASTER en camino", t="x", m=int(time.time()), txt=txt, estado="rehaciendo")
    yid = _ids_youtube().get(v, "")
    if yid:
        return dict(n="MASTER borrado del disco", t="x", m=int(time.time()), estado="borrado",
                    txt=f"Ya está en YouTube ({yid}); el MASTER se borró para liberar disco (limpiar --publicados). "
                        "Se ve en YouTube o se rehace con `final`.")
    if cola:
        return dict(n="MASTER en la fila", t="x", m=int(time.time()), estado="fila",
                    txt=f"Aún no hay MASTER: {len(cola)} trabajo(s) de este video esperan en la fila de la máquina.")
    return dict(n="Sin MASTER todavía", t="x", m=int(time.time()), estado="sin",
                txt="Este video aún no llega al render final.")


def _lista_videos(V2):
    obra = _cacheado("obra", 30, V2.obra_datos) or {}
    titulos = _titulos(V2)
    out, vistos = [], set()
    for o in _obras_tituladas(obra):
        vistos.add(o["video"])
        out.append(dict(video=o["video"], titulo=_limpio(o.get("titulo")), canal=o.get("canal_nombre"), logo=o.get("logo"),
                        progreso=o.get("progreso"), obra=True, mini=_portada(o["video"])))
    for o in proyectos():
        if o["video"] not in vistos:
            vistos.add(o["video"])
            out.append(dict(video=o["video"], titulo=_limpio(o["titulo"]), canal=o["canal_nombre"], logo=o.get("logo"),
                            progreso=o["progreso"], obra=True, mini=o.get("mini")))
    otros, ocultos = [], _ocultos()
    for n in os.listdir(VIDEOS):
        car = os.path.join(VIDEOS, n)
        if n in vistos or n.startswith("_") or n in ocultos or not os.path.isfile(os.path.join(car, "guion.py")):
            continue
        try:
            m = max(os.path.getmtime(os.path.join(car, x)) for x in ("ESTADO.md", "guion.py") if os.path.exists(os.path.join(car, x)))
        except ValueError:
            continue
        otros.append((m, n))
    for m, n in sorted(otros, reverse=True)[:40]:
        out.append(dict(video=n, titulo=_limpio(titulos.get(n) or n), m=int(m), obra=False, mini=_portada(n)))
    return out


def _ocultos():
    """18-dic (Edson): videos de prueba que ya no salen en el carrusel ni en la app del cel (Explorar y Clips del Atlas).
    Lista en nucleo/datos/carrusel/ocultos.json; las carpetas que empiezan con «_» (estudios del kit) ya se saltan solas."""
    try:
        return set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos", "carrusel", "ocultos.json"), encoding="utf-8")))
    except (OSError, ValueError):
        return set()


def _atlas(maximo=90):
    out, ocultos = [], _ocultos()
    for n in os.listdir(VIDEOS):
        if n.startswith("_") or n in ocultos:   # 18-dic (Edson): pruebas y estudios del kit (_ref_forsaken, _atlas_*) fuera del carrusel
            continue
        for sub in ("atlas/render", "atlas/final"):
            car = os.path.join(VIDEOS, n, *sub.split("/"))
            try:
                es = [e for e in os.scandir(car) if e.is_file() and _tipo(e.name) == "v" and "_tmp" not in e.name]
            except OSError:
                continue
            for e in es:
                st = e.stat()
                if st.st_size < 20000:
                    continue
                out.append(dict(video=n, r=sub + "/" + e.name, n=os.path.splitext(e.name)[0], m=int(st.st_mtime), b=st.st_size,
                                final=sub.endswith("final")))
    out.sort(key=lambda x: -x["m"])
    return out[:maximo]


def _explorar(V2, v):
    car = os.path.join(VIDEOS, v)
    if not re.fullmatch(r"[\w-]+", v or "") or not os.path.isdir(car):
        return dict(error="video desconocido")
    grupos = []
    # voces, en el orden del guion y con su texto
    try:
        textos = json.load(open(os.path.join(car, "voz", "textos.json"), encoding="utf-8"))
    except (OSError, ValueError):
        textos = {}
    try:
        wavs = {os.path.splitext(e.name)[0]: e for e in os.scandir(os.path.join(car, "voz", "final")) if _tipo(e.name) == "a"}
    except OSError:
        wavs = {}
    if wavs:
        orden = [k for k in textos if k in wavs] + sorted(k for k in wavs if k not in textos)
        grupos.append(dict(id="voz", nombre="Voces", items=[dict(n=k, r="voz/final/" + wavs[k].name, t="a", m=int(wavs[k].stat().st_mtime),
                                                                     txt=re.sub(r"\[[^\]]*\]\s*", "", textos.get(k, ""))[:220]) for k in orden]))
    try:
        rec = V2.recursos(v)
    except Exception:  # noqa: BLE001 — el explorador no se cae por un archivo raro
        rec = {}
    for g in rec.get("grupos") or []:
        its = [dict(n=i["n"], r=i["r"], t=i["t"], m=i["m"]) for i in g.get("items") or [] if i.get("t") in ("v", "i", "a")
               and not os.path.splitext(i["n"])[1].lower() in (".mov",)]
        if its:
            grupos.append(dict(id=g["id"], nombre=g["nombre"], items=its))
    try:
        falta = _master_falta(v, _cacheado("maq", 8, lambda: V2._maquina().datos(0, False, False)))
    except Exception:  # noqa: BLE001
        falta = None
    if falta:
        sal = next((g for g in grupos if g["id"] == "salida"), None)
        if sal is None:
            grupos.append(dict(id="salida", nombre="salida", items=[]))
            sal = grupos[-1]
        previo = [n for n in (os.listdir(os.path.join(car, "salida")) if os.path.isdir(os.path.join(car, "salida")) else [])
                  if n.endswith("_video_previo.mp4")]
        sal["items"][:0] = [falta] + [dict(n="MASTER anterior (sin el audio nuevo)", r="salida/" + p, t="v",
                                           m=int(os.path.getmtime(os.path.join(car, "salida", p)))) for p in previo]
    # lo que más se quiere ver, primero
    peso = lambda g: (0 if g["id"] == "salida" else 1 if g["id"].startswith("atlas") else 2 if g["id"] == "voz" else
                      3 if g["id"].startswith(("clips", "medios")) else 4 if g["id"].startswith("previews") else 5)
    grupos.sort(key=peso)
    return dict(video=v, titulo=_limpio(_titulo_real(v, _titulos(V2).get(v))), grupos=grupos)

# ====================================================================== voz y costo
def _gasto_reciente(seg=3600, prefijo="carrusel"):
    """(caracteres cobrados, frases cobradas, frases de caché) del carrusel en los últimos `seg`."""
    chars = nuevas = cache = 0
    lim = dt.datetime.fromtimestamp(time.time() - seg).isoformat(timespec="seconds")
    try:
        with open(GASTO, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 400_000))
            lineas = f.read().decode("utf-8", "replace").splitlines()[1:]
    except OSError:
        return 0, 0, 0
    for ln in lineas:
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if not str(d.get("origen", "")).startswith(prefijo) or d.get("t", "") < lim or d.get("error"):
            continue
        if d.get("cache"):
            cache += 1
        else:
            nuevas += 1
            chars += d.get("chars", 0)
    return chars, nuevas, cache


def gasto_hoy():
    hoy = dt.date.today().isoformat()
    usd = 0.0
    chars = 0
    try:
        with open(GASTO, encoding="utf-8") as f:
            for ln in f:
                if '"carrusel' not in ln or hoy not in ln:
                    continue
                d = json.loads(ln)
                if str(d.get("t", "")).startswith(hoy) and not d.get("cache") and not d.get("error"):
                    usd += d.get("usd", 0)
                    chars += d.get("chars", 0)
    except (OSError, ValueError):
        pass
    return dict(chars=chars, usd=round(usd, 4), mxn=round(usd * MXN_POR_USD, 2))


def voz_permitida(c=None):
    c = c or config()
    if not c["voz"]:
        return False
    h = dt.datetime.now().hour
    a, b = c["voz_desde"], c["voz_hasta"]
    return (a <= h < b) if a < b else (h >= a or h < b)


def estimar(c, giros=None, resumen=None):
    """Lo que costaría en una hora con esta configuración. Lo repetido sale de la caché (gratis): solo se cobra el texto
    que cambió. La fracción «nueva» se mide en la última(s) hora(s) de uso; sin historial se supone 0,35."""
    if not c["voz"]:
        return dict(mxn_h=0, usd_h=0, cred_h=0, chars_h=0, narr_h=0, res_h=0, max_mxn_h=0, hoy=gasto_hoy(),
                    nota="Voz apagada: el carrusel no gasta nada en ElevenLabs.")
    largos = [len(g.get("voz") or "") for g in (giros or []) if g.get("voz")]
    ch_giro = (sum(largos) / len(largos)) if largos else 170
    ch_res = len((resumen or {}).get("voz") or "") or 520
    n_giros = max(1, len(giros or []) or 7)
    vueltas_h = 3600 / c["giro_seg"]
    narr_h = 0 if c["voz_giros"] == "nunca" else vueltas_h / c["voz_cada"]
    ch_med, nuevas, cache = _gasto_reciente(3 * 3600, "carrusel_giro")
    p_nuevo = (nuevas / (nuevas + cache)) if nuevas + cache >= 12 else 0.35
    if c["voz_giros"] == "novedades":
        # solo se dice lo que cambió: lo que suena son justo las frases nuevas, como mucho una vez por giro y por cambio
        narr_nuevas = min(narr_h, n_giros * 6) * p_nuevo
    else:
        narr_nuevas = narr_h * p_nuevo
    res_h = (60 / c["resumen_min"]) if c["resumen_min"] else 0
    chars_h = narr_nuevas * ch_giro + res_h * ch_res * 0.95
    chars_max = narr_h * ch_giro + res_h * ch_res
    usd = chars_h * USD_POR_MIL / 1000
    tope_chars = c["tope_mxn_hora"] / MXN_POR_USD / USD_POR_MIL * 1000 if c["tope_mxn_hora"] else 0
    return dict(mxn_h=round(min(usd * MXN_POR_USD, c["tope_mxn_hora"] or 1e9), 2), usd_h=round(usd, 3),
                cred_h=int(min(chars_h, tope_chars or 1e12) * CRED_POR_CHAR), chars_h=int(chars_h),
                narr_h=int(round(narr_h)), res_h=round(res_h, 1), p_nuevo=round(p_nuevo, 2),
                max_mxn_h=round(min(chars_max * USD_POR_MIL / 1000 * MXN_POR_USD, c["tope_mxn_hora"] or 1e9), 2),
                hoy=gasto_hoy(),
                nota=f"≈ {round(narr_h)} narraciones y {round(res_h, 1)} resúmenes por hora; lo repetido no se cobra")


def _voz_mod():
    import importlib.util
    m = sys.modules.get("asistente_voz_carrusel")
    if m:
        return m
    if AQUI not in sys.path:
        sys.path.insert(0, AQUI)
    spec = importlib.util.spec_from_file_location("asistente_voz_carrusel", os.path.join(AQUI, "asistente", "voz.py"))
    m = importlib.util.module_from_spec(spec)
    sys.modules["asistente_voz_carrusel"] = m
    spec.loader.exec_module(m)
    return m


def voz_mp3(k):
    """(código, mp3 o mensaje). Lo ya dicho (caché) siempre suena; lo nuevo respeta voz, horario y el tope por hora."""
    par = _TEXTOS.get(k)
    if not par:
        return 404, "texto desconocido"
    texto, origen = par
    c = config()
    if not voz_permitida(c):
        return 204, "voz apagada o fuera de horario"
    V = _voz_mod()
    limpio = V.limpiar(texto)
    en_cache = os.path.exists(os.path.join(V.CACHE, hashlib.sha1(f"{V.VOZ_ID}|{V.MODELO}|{limpio}".encode("utf-8")).hexdigest()[:20] + ".mp3"))
    if not en_cache and c["tope_mxn_hora"]:
        chars, _, _ = _gasto_reciente(3600)
        if chars * USD_POR_MIL / 1000 * MXN_POR_USD + len(limpio) * USD_POR_MIL / 1000 * MXN_POR_USD > c["tope_mxn_hora"]:
            return 429, "tope por hora alcanzado"
    mp3 = V.decir(texto, origen=origen)
    return (200, mp3) if mp3 else (503, "ElevenLabs no contestó")


# ====================================================================== rutas (las llama panel_v2.get)
def get(h, ruta, arg, V2):
    _vigia_en_marcha(getattr(V2, "P", None))

    def js(d, codigo=200):
        h._enviar(codigo, json.dumps(d, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
    if ruta.rstrip("/") == "/v2/carrusel":
        return h._enviar(200, open(HTML, "rb").read(), "text/html; charset=utf-8", cache="no-cache")
    if ruta == "/api/v2/carrusel" and arg("ver"):            # explorar (va por la ruta que el tablero ya deja pasar)
        ver = arg("ver")
        if ver == "videos":
            return js(dict(videos=_cacheado("lista_videos", 30, lambda: _lista_videos(V2))))
        if ver == "atlas":
            return js(dict(clips=_cacheado("atlas", 20, _atlas), titulos=_titulos(V2)))
        if ver == "explorar":
            return js(_explorar(V2, arg("video", "")))
        return js(dict(error="ver desconocido"), 400)
    if ruta == "/api/v2/carrusel":
        if arg("tele") == "1":
            latir(arg("visible", "1") == "1", arg("p", ""))
        return js(datos(V2))
    if ruta == "/api/v2/carrusel/config":
        if arg("set"):
            try:
                return js(dict(ok=True, config=guardar_config(json.loads(arg("set")))))
            except (ValueError, TypeError) as e:
                return js(dict(ok=False, error=str(e)), 400)
        return js(dict(ok=True, config=config()))
    if ruta == "/api/v2/carrusel/costo":
        c = config()
        if arg("con"):
            try:
                c = _acotar({**c, **{k: v for k, v in json.loads(arg("con")).items() if k in DEFECTO and k != "giros"}})
            except (ValueError, TypeError):
                pass
        v = _cache.get("ultimo_datos")
        return js(estimar(c, *(v[1] if v else ([], None))))
    if ruta == "/api/v2/carrusel/voz":
        codigo, r = voz_mp3(arg("h"))
        if codigo == 200:
            return h._enviar(200, r, "audio/mpeg", cache="max-age=86400")
        return h._enviar(codigo, r.encode("utf-8") if codigo != 204 else b"", "text/plain; charset=utf-8")
    if ruta == "/api/v2/carrusel/salir":
        salir()
        return js(dict(ok=True))
    return h._enviar(404, b"", "text/plain")


# ====================================================================== línea de comandos (fab.py carrusel …)
def _valor(v):
    lv = v.lower()
    if lv in ("si", "sí", "true", "on", "1"):
        return True
    if lv in ("no", "false", "off", "0"):
        return False if lv != "0" else 0
    try:
        return int(v)
    except ValueError:
        try:
            return float(v)
        except ValueError:
            return v


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    cmd = argv[0] if argv else "estado"
    if cmd in ("tele", "abrir", "activar", "prender"):
        tele = _tele()
        try:
            tele._post_json("/abrir", {"paquete": PAQUETE})
            print("Carrusel abierto en la tele. Atrás en el control para salir; los avisos vuelven solos al salir.")
        except SystemExit as e:
            print(f"No se pudo abrir en la tele: {e}. ¿Está instalada la app? → python fab.py carrusel instalar")
            sys.exit(4)
    elif cmd in ("cerrar", "quitar"):
        tele = _tele()
        try:
            tele._post_json("/inicio", {})
        except SystemExit:
            pass
        restaurar()
        _escribir(LATIDO, {"t": time.time(), "salio": True})
        print("Carrusel fuera de la tele; avisos devueltos a su modo.")
    elif cmd == "pc":
        import webbrowser
        webbrowser.open("http://127.0.0.1:8765/v2/carrusel")
    elif cmd == "instalar":
        import requests
        tele = _tele()
        ip, _ = tele.tele()
        with open(APK, "rb") as f:
            r = requests.post(f"http://{ip}:{tele.PUERTO}/actualizar?otra=1&pc=fabrica", data=f,
                              headers={"Content-Type": "application/octet-stream"}, timeout=120)
        print(r.text)
        print("Si Android lo pide, confirma «Instalar» en la tele con el control.")
    elif cmd == "config":
        cambios = {}
        for par in argv[1:]:
            if "=" not in par:
                continue
            k, v = par.split("=", 1)
            if k.startswith("giro.") and k[5:] in GIROS:
                cambios.setdefault("giros", {})[k[5:]] = _valor(v) not in (False, 0)
            else:
                cambios[k] = _valor(v)
        c = guardar_config(cambios) if cambios else config()
        print(json.dumps(c, ensure_ascii=False, indent=1))
        e = estimar(c)
        print(f"Costo estimado: ≈ {e['mxn_h']} MXN/h ({e.get('cred_h', 0)} créditos/h) · máx {e['max_mxn_h']} MXN/h · {e['nota']}")
    elif cmd == "costo":
        c = config()
        e = estimar(c)
        print(json.dumps(e, ensure_ascii=False, indent=1))
    elif cmd == "apagar":
        print("Avisos de la tele devueltos a su modo." if restaurar() else "No había nada que devolver (o la tele no contestó).")
        _escribir(LATIDO, {"t": time.time(), "salio": True})
    else:
        lat = _leer(LATIDO, {}) or {}
        st = _leer(MODO, {}) or {}
        print(f"Carrusel en pantalla: {'sí' if activo() else 'no'}"
              + (f" (último latido {_hora(lat['t'])})" if lat.get("t") else ""))
        print(f"Avisos de la tele silenciados por el carrusel: {'sí' if st.get('activo') else 'no'}"
              + (f" (modo previo: {st.get('previo', {}).get('modo')})" if st.get("activo") and st.get("previo") else ""))
        c = config()
        e = estimar(c)
        print(f"Giro: {c['giro_seg']} s · voz: {'sí' if c['voz'] else 'no'} ({c['voz_giros']}, 1 de cada {c['voz_cada']}) · "
              f"resumen cada {c['resumen_min'] or '—'} min · horario {c['voz_desde']}-{c['voz_hasta']} h · tope {c['tope_mxn_hora']} MXN/h")
        print(f"Costo estimado: ≈ {e['mxn_h']} MXN/h · hoy van {e['hoy']['mxn']} MXN")
        print(f"Avisos guardados (12 h): {len(avisos_guardados())}")


if __name__ == "__main__":
    main(sys.argv[1:])
