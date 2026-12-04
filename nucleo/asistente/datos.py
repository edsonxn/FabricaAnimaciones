"""Datos de SOLO LECTURA para el asistente de voz (el Profeta): resumen vivo + pizarras listas.

    python nucleo/asistente/datos.py resumen            el texto que lee la corteza (rápido, < 2 s)
    python nucleo/asistente/datos.py canales            suscriptores, vistas totales y de 90 días por canal
    python nucleo/asistente/datos.py videos <alias> [n] últimos n videos del canal con vistas, likes y comentarios
    python nucleo/asistente/datos.py publicaciones      próximas programadas y lo publicado en los últimos 7 días
    python nucleo/asistente/datos.py en_curso           videos con movimiento en los últimos 4 días
    python nucleo/asistente/datos.py pizarras           ids de las pizarras listas (JSON)

Nunca escribe nada: el investigador (claude -p) solo puede correr ESTE script y leer archivos.
"""
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CANALES = os.path.join(RAIZ, "canales")
METRICAS = os.path.join(CANALES, "metricas")
VIDEOS = os.path.join(RAIZ, "videos")
NO_CANAL = {"monetizacion_pendiente"}


def _leer(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _ahora():
    return dt.datetime.now(dt.timezone.utc)


def _fecha(s):
    if not s:
        return None
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00")).astimezone(dt.timezone.utc)
    except ValueError:
        try:
            return dt.datetime.strptime(str(s)[:10], "%Y-%m-%d").replace(tzinfo=dt.timezone.utc)
        except ValueError:
            return None


def _local(d):
    """Fecha en hora de CDMX (UTC-6, sin horario de verano desde 2022)."""
    return (d - dt.timedelta(hours=6)) if d else None


DIAS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def _bonita(d):
    d = _local(d)
    return f"{DIAS[d.weekday()]} {d.day}-{MESES[d.month - 1]} {d:%H:%M}" if d else "?"


def canales():
    """[{alias, nombre, subs, vistas_total, vistas_90, retencion, fecha_metricas, archivo}] de los canales con json."""
    out = []
    for ruta in sorted(glob.glob(os.path.join(CANALES, "*.json"))):
        alias = os.path.splitext(os.path.basename(ruta))[0]
        if alias in NO_CANAL:
            continue
        d = _leer(ruta)
        if not isinstance(d, dict) or "publicados" not in d:
            continue
        fila = dict(alias=alias, nombre=d.get("nombre") or alias, subs=None, vistas_total=None, vistas_90=None,
                    retencion=None, fecha_metricas=None, archivo=None)
        ms = sorted(glob.glob(os.path.join(METRICAS, f"{alias}_????-??-??.json")))
        if ms:
            m = _leer(ms[-1]) or {}
            est = m.get("estadisticas") or {}
            tv = (m.get("totales_ventana") or [{}])[0] or {}
            fila.update(subs=_int(est.get("subscriberCount")), vistas_total=_int(est.get("viewCount")),
                        vistas_90=_int(tv.get("views")), retencion=tv.get("averageViewPercentage"),
                        fecha_metricas=m.get("fecha"), archivo=os.path.relpath(ms[-1], RAIZ))
        out.append(fila)
    return out


def _int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


def videos(alias, n=10):
    ms = sorted(glob.glob(os.path.join(METRICAS, f"{alias}_????-??-??.json")))
    if not ms:
        return []
    m = _leer(ms[-1]) or {}
    vs = []
    for v in m.get("videos") or []:
        st = v.get("stats") or {}
        vs.append(dict(titulo=v.get("titulo"), id=v.get("id"), estado=v.get("estado"),
                       publicado=v.get("publicado") or v.get("programado"), vistas=_int(st.get("viewCount")),
                       likes=_int(st.get("likeCount")), comentarios=_int(st.get("commentCount"))))
    vs.sort(key=lambda v: v["publicado"] or "", reverse=True)
    return vs[:n]


def publicaciones(dias=7):
    """(proximas, recientes): programadas a futuro y salidas en los últimos `dias`, de todos los canales."""
    ahora = _ahora()
    prox, rec = [], []
    for ruta in glob.glob(os.path.join(CANALES, "*.json")):
        alias = os.path.splitext(os.path.basename(ruta))[0]
        d = _leer(ruta)
        if not isinstance(d, dict):
            continue
        for p in d.get("publicados") or []:
            if not isinstance(p, dict):
                continue
            f = _fecha(p.get("programado")) or _fecha(p.get("fecha"))
            if not f:
                continue
            fila = dict(canal=d.get("nombre") or alias, alias=alias, titulo=p.get("titulo") or p.get("video"),
                        video=p.get("video"), cuando=f)
            if f > ahora:
                prox.append(fila)
            elif (ahora - f).days < dias:
                rec.append(fila)
    def unicos(xs):
        vistos, out = set(), []
        for x in xs:
            k = (x["titulo"], x["cuando"])
            if k not in vistos:
                vistos.add(k)
                out.append(x)
        return out
    prox = unicos(sorted(prox, key=lambda x: x["cuando"]))
    rec = unicos(sorted(rec, key=lambda x: x["cuando"], reverse=True))
    return prox, rec


ESTADO_RE = re.compile(r"^(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(.*)$")


def en_curso(dias=4, maximo=14):
    """Videos cuyo ESTADO.md cambió en los últimos `dias`, con la línea de `fab.py estado` (canal · etapa · siguiente)."""
    limite = dt.datetime.now().timestamp() - dias * 86400
    recientes = {}
    for ruta in glob.glob(os.path.join(VIDEOS, "*", "ESTADO.md")):
        try:
            t = os.path.getmtime(ruta)
        except OSError:
            continue
        if t >= limite:
            recientes[os.path.basename(os.path.dirname(ruta))] = t
    if not recientes:
        return []
    try:
        txt = subprocess.run([sys.executable, os.path.join(RAIZ, "fab.py"), "estado"], cwd=RAIZ, capture_output=True,
                             text=True, encoding="utf-8", errors="replace", timeout=60).stdout
    except Exception:
        txt = ""
    lineas = {}
    for ln in txt.splitlines():
        m = ESTADO_RE.match(ln)
        if m and m.group(1) in recientes:
            lineas[m.group(1)] = dict(video=m.group(1), voz=m.group(3), mezcla=m.group(5), master=m.group(6),
                                      yt=m.group(7), resumen=m.group(8).strip())
    out = []
    for v, t in sorted(recientes.items(), key=lambda x: -x[1])[:maximo]:
        fila = lineas.get(v) or dict(video=v, resumen="")
        fila["cambio"] = dt.datetime.fromtimestamp(t).strftime("%d-%b %H:%M")
        out.append(fila)
    return out


def _n(x):
    if x is None:
        return "?"
    if x >= 1_000_000:
        return f"{x / 1_000_000:.1f} M"
    if x >= 10_000:
        return f"{x / 1000:.0f} mil"
    return f"{x:,}".replace(",", " ")


# ------------------------------------------------------------------ pizarras listas (la corteza las muestra al instante)
def pizarras():
    cs = [c for c in canales() if c["subs"] is not None]
    prox, rec = publicaciones()
    cur = en_curso()
    out = {}
    if cs:
        por_subs = sorted(cs, key=lambda c: -(c["subs"] or 0))
        out["canales_suscriptores"] = dict(tipo="barras", titulo="Suscriptores por canal",
                                           etiquetas=[c["nombre"] for c in por_subs],
                                           series=[dict(nombre="Suscriptores", valores=[c["subs"] for c in por_subs])],
                                           nota="Métricas más recientes de cada canal")
        por_90 = sorted(cs, key=lambda c: -(c["vistas_90"] or 0))
        out["canales_vistas_90d"] = dict(tipo="barras", titulo="Vistas de los últimos 90 días",
                                         etiquetas=[c["nombre"] for c in por_90],
                                         series=[dict(nombre="Vistas 90 d", valores=[c["vistas_90"] or 0 for c in por_90])],
                                         nota="YouTube Analytics, ventana de 90 días")
        out["canales_numeros"] = dict(tipo="numeros", titulo="La fábrica en números",
                                      numeros=[dict(etiqueta="Suscriptores", valor=sum(c["subs"] or 0 for c in cs)),
                                               dict(etiqueta="Vistas 90 días", valor=sum(c["vistas_90"] or 0 for c in cs)),
                                               dict(etiqueta="Vistas totales", valor=sum(c["vistas_total"] or 0 for c in cs)),
                                               dict(etiqueta="Canales medidos", valor=len(cs))])
    if prox:
        out["proximas"] = dict(tipo="lista", titulo="Próximas publicaciones",
                               items=[dict(texto=p["titulo"], detalle=f'{p["canal"]} · {_bonita(p["cuando"])}', icono="⏳")
                                      for p in prox[:10]])
    if rec:
        out["recientes"] = dict(tipo="lista", titulo="Publicado en los últimos 7 días",
                                items=[dict(texto=p["titulo"], detalle=f'{p["canal"]} · {_bonita(p["cuando"])}', icono="✔")
                                       for p in rec[:10]])
    if cur:
        out["en_curso"] = dict(tipo="lista", titulo="Videos en movimiento",
                               items=[dict(texto=c["video"], detalle=(c.get("resumen") or "")[:110], icono="⚙")
                                      for c in cur[:10]])
    return out


def resumen():
    """Texto compacto para la corteza: lo que puede contestar SIN investigar."""
    ahora = dt.datetime.now()
    partes = [f"Ahora: {DIAS[ahora.weekday()]} {ahora.day}-{MESES[ahora.month - 1]}-{ahora.year} {ahora:%H:%M} (hora de la PC)."]
    cs = canales()
    if cs:
        partes.append("CANALES (suscriptores · vistas totales · vistas 90 días · % visto medio · fecha de la medición):")
        for c in sorted(cs, key=lambda c: -(c["subs"] or 0)):
            ret = f'{c["retencion"]:.0f} %' if c["retencion"] else "?"
            partes.append(f'- {c["nombre"]} ({c["alias"]}): {_n(c["subs"])} · {_n(c["vistas_total"])} · {_n(c["vistas_90"])} · '
                          f'{ret} · {c["fecha_metricas"] or "sin métricas"}')
    prox, rec = publicaciones()
    if prox:
        partes.append("PRÓXIMAS PUBLICACIONES (hora CDMX):")
        partes += [f'- {_bonita(p["cuando"])} · {p["canal"]} · «{p["titulo"]}»' for p in prox[:10]]
    if rec:
        partes.append("PUBLICADO EN LOS ÚLTIMOS 7 DÍAS:")
        partes += [f'- {_bonita(p["cuando"])} · {p["canal"]} · «{p["titulo"]}»' for p in rec[:10]]
    cur = en_curso()
    if cur:
        partes.append("VIDEOS CON MOVIMIENTO (últimos 4 días; columna = canal · etapa · siguiente):")
        partes += [f'- {c["video"]} (cambió {c["cambio"]}): {(c.get("resumen") or "")[:160]}' for c in cur]
    return "\n".join(partes)


def _imprimir_tabla(filas, campos):
    for f in filas:
        print(" · ".join(f"{k}={f.get(k)}" for k in campos))


def main(a):
    cmd = a[0] if a else "resumen"
    if cmd == "resumen":
        print(resumen())
    elif cmd == "canales":
        _imprimir_tabla(canales(), ["alias", "nombre", "subs", "vistas_total", "vistas_90", "retencion", "fecha_metricas", "archivo"])
    elif cmd == "videos" and len(a) > 1:
        _imprimir_tabla(videos(a[1], int(a[2]) if len(a) > 2 else 10),
                        ["publicado", "titulo", "vistas", "likes", "comentarios", "estado", "id"])
    elif cmd == "publicaciones":
        prox, rec = publicaciones()
        print("PRÓXIMAS:")
        for p in prox:
            print(f'  {_bonita(p["cuando"])} · {p["canal"]} · {p["titulo"]} ({p["video"]})')
        print("ÚLTIMOS 7 DÍAS:")
        for p in rec:
            print(f'  {_bonita(p["cuando"])} · {p["canal"]} · {p["titulo"]} ({p["video"]})')
    elif cmd == "en_curso":
        for c in en_curso():
            print(f'{c["video"]} ({c["cambio"]}): {c.get("resumen", "")}')
    elif cmd == "pizarras":
        print(json.dumps(pizarras(), ensure_ascii=False, indent=1, default=str))
    else:
        print(__doc__)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
