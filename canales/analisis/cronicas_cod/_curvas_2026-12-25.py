"""Análisis semanal Expediente 141 / cronicas_cod (RGC §R77), 25-dic-2026: curva de 100 puntos de cada video × lo que decía la voz.
Uso: python canales/analisis/cronicas_cod/_curvas_2026-12-25.py
Lee canales/metricas/ret_comentarios_cronicas_cod.json (python nucleo/ret_comentarios.py cronicas_cod, 25-dic) + videos/<v>/timeline.json.
Mismo método que canales/analisis/kuriox/_curvas_2026-12-25.py (mediana de 3 puntos para quitar picos; pérdida en ventanas de ~20 s)
y además: pérdida por ESCENA (gancho, puesto, bisagra = primeros 6 s de cada puesto, gracias/crítica/meta, Overgear, cierre) y curva
típica del canal (mediana de los 12 videos con curva). Escribe _tabla_2026-12-25.json."""
import json, os, re, statistics as st
R = r"C:\FabricaAnimaciones"
VIDEOS = ["cod_cambios_zombies", "cod_sin_resolver", "cod_mitos_zombies", "cod_bo3_cortado", "cod_villanos_zombies",
          "cod_mandela_zombies"]
TODOS = json.load(open(os.path.join(R, "canales/metricas/ret_comentarios_cronicas_cod.json"), encoding="utf8"))
datos = {x["video"]: x for x in TODOS}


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


def nivel(c, dur, s):
    """audiencia interpolada en el segundo s"""
    ct = [(r * dur, w) for r, w in c]
    for (t0, w0), (t1, w1) in zip(ct, ct[1:]):
        if t0 <= s <= t1:
            return w0 + (w1 - w0) * (s - t0) / ((t1 - t0) or 1)
    return ct[-1][1] if s > ct[-1][0] else ct[0][1]


def timeline(v):
    t = json.load(open(os.path.join(R, "videos", v, "timeline.json"), encoding="utf8"))
    fs = []
    for e in t["escenas"]:
        for f in e.get("frases", []):
            fs.append((e["t0"] + f["t0"] if f["t0"] < e["t0"] else f["t0"], f["texto"], e["id"]))
    return t["escenas"], sorted(fs)


def texto_en(fs, s, s2):
    return " | ".join(f"[{x[2]}] {x[1][:90]}" for x in fs if s - 2 <= x[0] < s2)[:330]


def tipo_escena(i):
    i = i.lower()
    if i.startswith("intro"):
        return "gancho"
    if re.match(r"^p\d+", i):
        return "puesto"
    if re.match(r"^(gracias|ag\d|agradec)", i):
        return "gracias"
    if re.match(r"^(burla|crit|cr\d)", i):
        return "critica"
    if i.startswith("meta") or "suscr" in i:
        return "meta_subs"
    if i.startswith("overgear"):
        return "overgear"
    if i.startswith("cierre") or i.startswith("final") or i.startswith("outro"):
        return "cierre"
    return "otra"


# curva típica del canal: mediana de los 12 videos en cada 10 %
tipica = {}
for f in (.1, .2, .3, .5, .7, .9, 1.0):
    tipica[f] = st.median(en(x["curva"] if f == 1.0 else suave(x["curva"]), f) for x in TODOS)
print("CURVA TÍPICA (mediana de", len(TODOS), "videos):", {k: round(v, 3) for k, v in tipica.items()})

tabla, por_tipo = [], {}
for v in VIDEOS:
    x = datos[v]
    c = suave(x["curva"])
    dur = float(x["duracion"])
    tot = x["totales"]
    vis, pct = tot["views"], tot["averageViewPercentage"]
    esc, fs = timeline(v)
    f30, f60 = 30 / dur, 60 / dur
    fila = dict(v=v, id=x["id"], dur=dur, vis=vis, pct=pct, subs=tot.get("subscribersGained"),
                s30=en(c, f30), m1=en(c, f60), p10=en(c, .1), p25=en(c, .25), p50=en(c, .5), p75=en(c, .75), p90=en(c, .9),
                p95=en(c, .95), p100=en(x["curva"], 1.0), p90_crudo=en(x["curva"], .9))
    # pérdida por escena (pp/min); bisagra = primeros 6 s de cada puesto
    escenas = []
    for e in esc:
        a, b = e["t0"], min(e["t1"], dur)
        if b - a < 4:
            continue
        ppm = (nivel(c, dur, a) - nivel(c, dur, b)) * 100 / ((b - a) / 60)
        tp = tipo_escena(e["id"])
        escenas.append(dict(id=e["id"], tipo=tp, a=round(a, 1), b=round(b, 1), ppm=round(ppm, 1)))
        por_tipo.setdefault(tp, []).append(ppm)
        if tp == "puesto" and a > 45:
            bb = min(a + 6, b)
            bis = (nivel(c, dur, a - 4) - nivel(c, dur, bb)) * 100 / ((bb - a + 4) / 60)
            por_tipo.setdefault("bisagra (-4 s a +6 s)", []).append(bis)
    fila["escenas"] = escenas
    gancho_fin = max([e["b"] for e in escenas if e["tipo"] == "gancho"] or [40])
    fila["gancho_fin"] = gancho_fin
    fila["en_fin_gancho"] = round(nivel(c, dur, gancho_fin), 3)
    fila["cierre_pierde_%"] = round((1 - fila["p100"] / fila["p90_crudo"]) * 100, 1)  # el punto 1.0 sin suavizar (la mediana de 3 lo infla)
    tabla.append(fila)
    print(f"\n### {v} ({x['id']})  {int(dur // 60)}:{int(dur % 60):02d}  vistas={vis}  %visto={pct:.1f}  subs={fila['subs']}")
    print("  30s={s30:.3f} 1min={m1:.3f} 10%={p10:.3f} 25%={p25:.3f} 50%={p50:.3f} 75%={p75:.3f} 90%={p90:.3f} 100%={p100:.3f}".format(**fila),
          f" fin del gancho ({gancho_fin:.0f}s)={fila['en_fin_gancho']}  último 10 % se come {fila['cierre_pierde_%']} %")
    paso = max(1, round(20 / dur * 100))
    tramos = []
    for i in range(1, len(c) - paso):
        a, b = c[i], c[i + paso]
        s0, s1 = a[0] * dur, b[0] * dur
        if s0 < 25 or b[0] > .93:   # gancho y pantalla final aparte
            continue
        tramos.append(((a[1] - b[1]) * 100 / ((s1 - s0) / 60), s0, s1))
    for titulo, orden, cuantos in (("peores", True, 5), ("mejores", False, 4)):
        print(f"  {titulo} tramos (pp/min):")
        vistos, n = [], 0
        for ppm, s0, s1 in sorted(tramos, reverse=orden):
            if any(abs(s0 - w) < 25 for w in vistos):
                continue
            vistos.append(s0); n += 1
            print(f"   {int(s0 // 60)}:{int(s0 % 60):02d}-{int(s1 // 60)}:{int(s1 % 60):02d}  {ppm:5.1f}  {texto_en(fs, s0, s1)}")
            if n == cuantos:
                break
    print("  gancho (0-30 s):", texto_en(fs, 0, 30)[:400])
    print("  escenas:", " ".join(f"{e['id']}={e['ppm']}" for e in escenas))

print("\n--- pérdida por TIPO de escena (mediana pp/min, los", len(VIDEOS), "videos)")
for tp, L in sorted(por_tipo.items(), key=lambda kv: -st.median(kv[1])):
    print(f"  {tp:24} n={len(L):3}  mediana {st.median(L):5.1f}  media {st.mean(L):5.1f}")
json.dump(dict(tipica={str(k): round(v, 4) for k, v in tipica.items()},
               por_tipo={k: dict(n=len(L), mediana=round(st.median(L), 2)) for k, L in por_tipo.items()},
               videos=tabla),
          open(os.path.join(R, "canales/analisis/cronicas_cod/_tabla_2026-12-25.json"), "w", encoding="utf8"),
          ensure_ascii=False, indent=1)
