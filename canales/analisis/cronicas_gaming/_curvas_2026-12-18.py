"""Análisis semanal Crónicas del gaming (RGC §R77), 18-dic-2026: curva de 100 puntos de cada video × lo que decía la voz.
Uso: python canales/analisis/cronicas_gaming/_curvas_2026-12-18.py   (lee canales/metricas/ret_comentarios_cronicas_gaming.json + videos/<v>/timeline.json;
todos con carpeta y timeline)."""
import json, os, sys, datetime as dt
R = r"C:\FabricaAnimaciones"
sys.path.insert(0, os.path.join(R, "nucleo"))
VIDEOS = ["oot_borro", "mario64_eliminado", "oot_mitos_reales", "oot_remake_anadido", "oot_remake_eliminado", "majora_mask"]
datos = {x["video"]: x for x in json.load(open(os.path.join(R, "canales/metricas/ret_comentarios_cronicas_gaming.json"), encoding="utf8"))}


def suave(c):
    """quita picos de 1 punto (mediana de 3)"""
    ys = [y for _, y in c]
    out = []
    for i in range(len(ys)):
        v = sorted(ys[max(0, i - 1):i + 2])
        out.append(v[len(v) // 2])
    return [(c[i][0], out[i]) for i in range(len(c))]


def en(c, f):
    return min(c, key=lambda p: abs(p[0] - f))[1]


def frases(v):
    t = json.load(open(os.path.join(R, "videos", v, "timeline.json"), encoding="utf8"))
    fs = []
    for e in t["escenas"]:
        for f in e.get("frases", []):
            fs.append((e["t0"] + f["t0"] if f["t0"] < e["t0"] else f["t0"], f["texto"], e["id"]))
    return sorted(fs)


def texto_en(fs, s, s2):
    return " | ".join(f"[{x[2]}] {x[1][:90]}" for x in fs if s - 2 <= x[0] < s2)[:330]


def goma():
    import youtube as Y
    cid = Y.resolver_canal("kuriox")
    hoy = dt.date.today().isoformat()
    r = Y._reporte(cid, "2026-07-01", hoy, dimensions="elapsedVideoTimeRatio", metrics="audienceWatchRatio",
                   filters="video==BXen_8Px3-4")
    return [(x["elapsedVideoTimeRatio"], x["audienceWatchRatio"]) for x in r if "elapsedVideoTimeRatio" in x]


tabla = []
for v in VIDEOS:
    if v == "goma_azul":
        c, dur, fs, vis, pct = goma(), 246, None, 313804, 55.3
    else:
        x = datos[v]
        c = x["curva"] if isinstance(x["curva"], list) else json.loads(x["curva"])
        dur = float(x["duracion"])
        tot = x["totales"] if isinstance(x["totales"], dict) else eval(x["totales"])
        vis, pct = tot["views"], tot["averageViewPercentage"]
        fs = frases(v)
    c = suave(c)
    f30, f60 = 30 / dur, 60 / dur
    fila = dict(v=v, dur=dur, vis=vis, pct=pct, s30=en(c, f30), m1=en(c, f60), p25=en(c, .25), p50=en(c, .5), p75=en(c, .75), p95=en(c, .95))
    tabla.append(fila)
    print(f"\n### {v}  {int(dur//60)}:{int(dur%60):02d}  vistas={vis}  %visto={pct:.1f}")
    print("  30s={s30:.3f} 1min={m1:.3f} 25%={p25:.3f} 50%={p50:.3f} 75%={p75:.3f} 95%={p95:.3f}".format(**fila))
    # pérdida por minuto en ventanas de ~5 % (o 20 s si el video es largo)
    paso = max(1, round(20 / dur * 100))
    tramos = []
    for i in range(1, len(c) - paso):
        a, b = c[i], c[i + paso]
        s0, s1 = a[0] * dur, b[0] * dur
        if s0 < 25:          # el gancho se mide aparte
            continue
        if b[0] > .93:       # pantalla final aparte
            continue
        ppm = (a[1] - b[1]) * 100 / ((s1 - s0) / 60)
        tramos.append((ppm, s0, s1))
    tramos.sort(reverse=True)
    vistos = []
    def solapa(s0):
        return any(abs(s0 - w) < 25 for w in vistos)
    print("  peores tramos (pp/min):")
    n = 0
    for ppm, s0, s1 in tramos:
        if solapa(s0): continue
        vistos.append(s0); n += 1
        txt = texto_en(fs, s0, s1) if fs else ""
        print(f"   {int(s0//60)}:{int(s0%60):02d}-{int(s1//60)}:{int(s1%60):02d}  {ppm:5.1f}  {txt}")
        if n == 4: break
    print("  mejores tramos (pp/min):")
    n = 0; vistos2 = []
    for ppm, s0, s1 in sorted(tramos):
        if any(abs(s0 - w) < 25 for w in vistos2): continue
        vistos2.append(s0); n += 1
        txt = texto_en(fs, s0, s1) if fs else ""
        print(f"   {int(s0//60)}:{int(s0%60):02d}-{int(s1//60)}:{int(s1%60):02d}  {ppm:5.1f}  {txt}")
        if n == 3: break
    if fs:
        print("  gancho (0-30 s):", texto_en(fs, 0, 30)[:330])
json.dump(tabla, open(os.path.join(R, "canales/analisis/cronicas_gaming/_tabla_2026-12-18.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
