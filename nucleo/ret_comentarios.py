"""¿Los comentarios en pantalla hacen que la gente se vaya? (RGC §R50, docs/analisis_comentarios_retencion.md)

Uso:  python nucleo/ret_comentarios.py <alias> [<alias> ...]      p. ej. cronicas_warcraft cronicas_tamriel

Para cada video público del canal con carpeta en videos/: baja la curva de retención completa (100 puntos), ubica los tramos
de comentarios (escenas gracias*/ag*/burla*/cr* del timeline.json y tarjetas com("ancla", id) de efectos.py) y compara la
pérdida de audiencia por minuto DENTRO de cada tramo con la de los 90 s de antes y de después. Overgear sale como control
(siempre ×4-5: si no, algo falla en la medida). Curvas en canales/metricas/ret_comentarios_<alias>.json (fuera de git).
"""
import datetime as dt
import json
import os
import re
import statistics as st
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
from nucleo import youtube as Y  # noqa: E402

PAT_ESC = re.compile(r"^(gracias|burla|ag\d|agradec|crit|criticas|cr\d|coms?_|correcciones|sem_com|comentarios)", re.I)
PAT_COM = re.compile(r"\bcom\(\s*\"([^\"]+)\"\s*,\s*([^,)]+)(?:[^)]*?dur=([\d.]+))?")


def _dur(s):
    h, m, x = (int(g or 0) for g in re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s).groups())
    return h * 3600 + m * 60 + x


def tipo(que):
    q = que.lower()
    if re.search(r"escena:(gracias|ag\d|agradec|coms_gracias)", q):
        return "GRACIAS (bloque)"
    if re.search(r"escena:(burla|cr\d|crit)", q):
        return "CRITICA+burla (bloque)"
    return "tarjeta suelta (en un punto)"


def tramos(carpeta):
    t = json.load(open(os.path.join(carpeta, "timeline.json"), encoding="utf-8"))
    esc = t.get("escenas", [])
    frases = [(fr.get("texto", "").lower(), fr["t0"], fr["t1"]) for e in esc for fr in e.get("frases", []) if "t0" in fr]
    out = [(e["t0"], e["t1"], "escena:" + e["id"]) for e in esc if PAT_ESC.match(e["id"])]
    fx = os.path.join(carpeta, "efectos.py")
    if os.path.exists(fx):
        for m in PAT_COM.finditer(open(fx, encoding="utf-8", errors="ignore").read()):
            ancla, idc, d = m.group(1).lower()[:40], m.group(2).strip().strip("\"'"), float(m.group(3) or 5.4)
            for txt, t0, t1 in frases:
                if ancla in txt:
                    out.append((t0, max(t1, t0 + d), "tarjeta:" + idc))
                    break
    out.sort()
    u = []
    for a, b, n in out:
        if u and a <= u[-1][1] + 1:
            u[-1] = (u[-1][0], max(u[-1][1], b), u[-1][2] + "," + n)
        else:
            u.append((a, b, n))
    ogs = [(e["t0"], e["t1"]) for e in esc if e["id"].startswith("overgear")]
    return u, ogs, t.get("total")


def bajar(alias):
    c = json.load(open(os.path.join(RAIZ, "canales", f"{alias}.json"), encoding="utf-8"))
    cid, hoy, res, vistos = c["canal_id"], dt.date.today().isoformat(), [], set()
    for p in c.get("publicados", []):
        v, vid = p.get("video"), p.get("id")
        carpeta = os.path.join(RAIZ, "videos", v or "-")
        if not v or not vid or vid in vistos or not os.path.exists(os.path.join(carpeta, "timeline.json")):
            continue
        vistos.add(vid)
        it = Y.api(cid, "GET", "/videos", params=dict(part="snippet,status,contentDetails", id=vid)).get("items", [])
        if not it or it[0]["status"]["privacyStatus"] != "public" or _dur(it[0]["contentDetails"]["duration"]) < 120:
            continue
        pub = it[0]["snippet"]["publishedAt"][:10]
        curva = Y._reporte(cid, pub, hoy, metrics="audienceWatchRatio", dimensions="elapsedVideoTimeRatio", filters=f"video=={vid}")
        if not curva or "error" in curva[0]:
            continue
        tot = Y._reporte(cid, pub, hoy, metrics="views,averageViewPercentage,comments,subscribersGained", filters=f"video=={vid}")
        tr, ogs, total = tramos(carpeta)
        res.append(dict(video=v, id=vid, duracion=_dur(it[0]["contentDetails"]["duration"]), timeline_total=total,
                        totales=tot[0] if tot else {}, tramos=tr, overgear=ogs,
                        curva=[(r["elapsedVideoTimeRatio"], r["audienceWatchRatio"]) for r in curva]))
    os.makedirs(os.path.join(RAIZ, "canales", "metricas"), exist_ok=True)
    json.dump(res, open(os.path.join(RAIZ, "canales", "metricas", f"ret_comentarios_{alias}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return res


def medir(videos):
    filas = []
    for v in videos:
        dur = v["duracion"]
        tl = v["timeline_total"] or dur
        ct = [(r * dur, w) for r, w in v["curva"]]

        def nivel(t):
            for (t0, w0), (t1, w1) in zip(ct, ct[1:]):
                if t0 <= t <= t1:
                    return w0 + (w1 - w0) * (t - t0) / (t1 - t0 or 1)
            return ct[-1][1] if t > ct[-1][0] else ct[0][1]

        def perdida(a, b):
            wa = nivel(a)
            return (wa - nivel(b)) / wa * 100 / ((b - a) / 60) if wa > 0 else 0

        ocupado = [(a, b) for a, b, _ in v["tramos"]] + [tuple(x) for x in v["overgear"]]

        def base(a, b):
            L = []
            for s, e in ((a - 90, a), (b, b + 90)):
                s, e = max(s, 60), min(e, tl - 45)
                if e - s >= 30 and not any(s < y and e > x and (x, y) != (a, b) for x, y in ocupado):
                    L.append(perdida(s, e))
            return st.mean(L) if L else None

        items = [(a, b, tipo(n), n) for a, b, n in v["tramos"]] + [(a, b, "OVERGEAR (control)", "overgear") for a, b in v["overgear"]]
        for a, b, t, n in items:
            bl = base(a, b) if a >= 60 and b <= tl - 45 and b - a >= 8 else None
            if bl is None or bl <= 0.3:
                continue
            c = perdida(a, b)
            filas.append(dict(video=v["video"], a=a, b=b, tipo=t, que=n, x=c / bl, extra=(c - bl) * (b - a) / 60))
    return filas


def informe(filas):
    print("\n--- por tipo (pérdida por minuto vs los 90 s de alrededor; 1.0 = igual)")
    for t in sorted({f["tipo"] for f in filas}):
        L = [f for f in filas if f["tipo"] == t]
        print(f"  {t:30} n={len(L):3}  x{st.median(f['x'] for f in L):5.2f}  peores x1.5+: {sum(f['x'] > 1.5 for f in L)}/{len(L)}"
              f"  mejores que alrededor: {sum(f['x'] < 1 for f in L)}/{len(L)}")
    com = [f for f in filas if "OVER" not in f["tipo"]]
    print("\n--- por posición")
    for nom, lo, hi in (("0-5 min", 0, 300), ("5-12 min", 300, 720), ("12+ min", 720, 1e9)):
        L = [f for f in com if lo <= f["a"] < hi]
        if L:
            print(f"  {nom:10} n={len(L):3}  x{st.median(f['x'] for f in L):5.2f}")
    por_v = {}
    for f in com:
        por_v[f["video"]] = por_v.get(f["video"], 0) + f["extra"]
    print("\n--- % de audiencia perdida DE MÁS por los comentarios, por video (negativo = ganaron)")
    for v, x in sorted(por_v.items(), key=lambda kv: -kv[1]):
        print(f"  {v:36} {x:+6.1f} %")
    if por_v:
        print(f"  mediana {st.median(por_v.values()):+.1f} %")
    print("\n--- los 8 tramos que más gente echaron (revisar su texto en el timeline)")
    for f in sorted(com, key=lambda f: -f["extra"])[:8]:
        print(f"  {f['video']:30} {f['a'] / 60:5.1f}-{f['b'] / 60:5.1f} min  x{f['x']:5.2f}  {f['que'][:60]}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    todas = []
    for alias in sys.argv[1:]:
        vids = bajar(alias)
        print(f"{alias}: {len(vids)} videos públicos con curva")
        todas += medir(vids)
    informe(todas)
