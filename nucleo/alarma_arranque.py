"""Alarma de ARRANQUE: avisa si un video largo recién publicado va muy por debajo del primer día normal de su canal.

Por qué así (12-dic-2026): la API de YouTube Analytics NO entrega impresiones ni CTR («query not supported» con
videoThumbnailImpressions*), y el CTR solo se ve en Studio. Lo más cercano que sí da la API es el ARRANQUE:
vistas del video a las 20-48 h contra la MEDIA de vistas del día 0 + día 1 de los últimos 8 largos del canal.
Si va a menos del 35 % → `fab.py avisar` para revisar CTR en Studio y cambiar miniatura/título en la hora
(Gaming y Kuriox, 11-dic: CTR 1,0-1,2 % y nadie lo vio hasta el análisis).

Uso:
  python nucleo/alarma_arranque.py              # revisa todos los canales con canal_id y avisa
  python nucleo/alarma_arranque.py --seco       # solo imprime, no avisa ni guarda
  python nucleo/alarma_arranque.py --canal kuriox
Estado y bases en canales/metricas/arranque.json. Coste: ~3 unidades de Data API por canal + Analytics (gratis).
"""
import argparse, datetime as dt, json, re, statistics, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "nucleo"))
import youtube as Y  # noqa: E402
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ESTADO = RAIZ / "canales" / "metricas" / "arranque.json"
UMBRAL = 0.35          # fracción de la mediana del primer día por debajo de la cual se avisa
EDAD_MIN, EDAD_MAX = 20, 48   # horas desde la publicación en las que se juzga
MIN_SEG = 180          # largos: más de 3 min (Shorts fuera)


def _seg(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def _videos(cid, n=15):
    ch = Y.api(cid, "GET", "/channels", params=dict(part="contentDetails", id=cid))["items"][0]
    up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    items = Y.api(cid, "GET", "/playlistItems", params=dict(part="contentDetails", playlistId=up, maxResults=n)).get("items", [])
    ids = [i["contentDetails"]["videoId"] for i in items]
    if not ids:
        return []
    vs = Y.api(cid, "GET", "/videos", params=dict(part="snippet,status,statistics,contentDetails", id=",".join(ids))).get("items", [])
    out = []
    for v in vs:
        if v["status"].get("privacyStatus") != "public" or _seg(v["contentDetails"]["duration"]) <= MIN_SEG:
            continue
        pub = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
        out.append(dict(id=v["id"], titulo=v["snippet"]["title"], pub=pub, vistas=int(v["statistics"].get("viewCount", 0))))
    return sorted(out, key=lambda x: x["pub"], reverse=True)


def _dia01(cid, vid, pub):
    """Vistas del día de publicación + el siguiente (días del Pacífico, como Analytics)."""
    d0 = (pub - dt.timedelta(hours=8)).date()
    filas = Y._reporte(cid, d0.isoformat(), (d0 + dt.timedelta(days=1)).isoformat(),
                       metrics="views", dimensions="day", filters=f"video=={vid}")
    if filas and "error" in filas[0]:
        return None
    return sum(int(f.get("views", 0)) for f in filas)


def revisar(alias, d, est, seco):
    cid = d.get("canal_id")
    if not cid:
        return []
    ahora = dt.datetime.now(dt.timezone.utc)
    try:
        vids = _videos(cid)
    except Exception as e:  # canal sin token o 401: se salta sin romper la ronda
        print(f"  {alias}: sin acceso ({str(e)[:80]})")
        return []
    ce = est.setdefault(alias, {"base": {}, "avisados": []})
    viejos = [v for v in vids if (ahora - v["pub"]).total_seconds() > 4 * 86400][:8]
    for v in viejos:
        if v["id"] not in ce["base"]:
            n = _dia01(cid, v["id"], v["pub"])
            if n is not None:
                ce["base"][v["id"]] = n
    base = [ce["base"][v["id"]] for v in viejos if v["id"] in ce["base"]]
    if len(base) < 3:
        print(f"  {alias}: base insuficiente ({len(base)} videos)")
        return []
    med = statistics.mean(base)  # media, no mediana: en Radio Yermo varios arrancaron en 0 y explotaron días después
    alertas = []
    for v in vids:
        h = (ahora - v["pub"]).total_seconds() / 3600
        if not (EDAD_MIN <= h <= EDAD_MAX) or v["id"] in ce["avisados"]:
            continue
        esperado = med * min(1.0, h / 36)
        r = v["vistas"] / esperado if esperado else 1
        linea = f"  {alias}: «{v['titulo'][:50]}» {v['vistas']} vistas a las {h:.0f} h · normal ≈ {esperado:.0f} ({r:.0%})"
        print(linea)
        if r < UMBRAL:
            alertas.append(f"{alias}: {v['titulo'][:60]} va al {r:.0%} de su primer día normal "
                           f"({v['vistas']} vistas en {h:.0f} h). Revisar CTR en Studio y cambiar miniatura o título.")
            if not seco:
                ce["avisados"].append(v["id"])
    return alertas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--canal")
    a = ap.parse_args()
    est = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}
    alertas = []
    for f in sorted((RAIZ / "canales").glob("*.json")):
        if a.canal and f.stem != a.canal:
            continue
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(d, dict) and d.get("canal_id") and "publicados" in d:
            alertas += revisar(f.stem, d, est, a.seco)
    if not a.seco:
        est["_ultima"] = dt.datetime.now().isoformat(timespec="minutes")
        ESTADO.write_text(json.dumps(est, ensure_ascii=False, indent=1), encoding="utf-8")
    for t in alertas:
        print("ALERTA", t)
        if not a.seco:
            subprocess.run([sys.executable, str(RAIZ / "fab.py"), "avisar", t], cwd=RAIZ)
    if not alertas:
        print("sin alertas de arranque")


if __name__ == "__main__":
    main()
