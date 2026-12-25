# -*- coding: utf-8 -*-
"""Baja los clips con UNA petición por video fuente (todos sus tramos juntos) y margen de 1.5 s antes / 2.5 s después en `medios_crudos/`;
luego corta cada beat en local, así un corrimiento de décimas no vuelve a pedir nada a YouTube. Si pide verificación NO se esquiva: espera
60 min y sigue (máx. 12 esperas); 7 min entre videos. Uso: python _bajar_lote.py [--cortar] (solo cortar lo ya bajado; --todo recorta también lo que ya está)"""
import json, os, re, subprocess, sys, time
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [".", "../../nucleo"]
ANTES, DESPUES = 1.5, 2.5
CR = "medios_crudos"; os.makedirs(CR, exist_ok=True); os.makedirs("medios", exist_ok=True)
idx = lambda: json.load(open(f"{CR}/indice.json", encoding="utf-8")) if os.path.exists(f"{CR}/indice.json") else []
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip() or 0)


def pedidos():
    b = json.load(open("busquedas.json", encoding="utf-8")); B = {x["id"]: x["t1"] - x["t0"] + .3 for x in json.load(open("beats.json", encoding="utf-8"))}
    return {k: (v["url"][-11:], v["desde"], B[k]) for k, v in b.items() if "_copia" not in v and v["_frase"] != "retazo"}


def crudo(vid, desde, L):
    return next((c for c in idx() if c["video"] == vid and c["a"] <= desde + .01 and c["b"] >= desde + L + .4 and os.path.exists(c["ruta"])), None)


def cortar(todo=False):
    fu = json.load(open("fuentes.json", encoding="utf-8")) if os.path.exists("fuentes.json") else {}
    b = json.load(open("busquedas.json", encoding="utf-8")); T0 = {x["id"]: x["t0"] for x in json.load(open("beats.json", encoding="utf-8"))}
    for k, (vid, desde, L) in pedidos().items():
        f = f"medios/{k}.mp4"; c = crudo(vid, desde, L); ini = fin = 0
        if not c:                                      # basta con que cubra lo visible; lo que tapa el Atlas se rellena con el cuadro del borde
            p, q = (x - T0[k] for x in b[k]["_ver"])
            c = next((x for x in idx() if x["video"] == vid and x["a"] <= desde + p + .1 and x["b"] >= desde + q + .15 and os.path.exists(x["ruta"])), None)
            if c:
                ini, fin = max(0, c["a"] - desde - .4), max(0, desde + L - c["b"] + .4)
        if not c or (os.path.exists(f) and not (todo and (fu.get(k, {}).get("video") != vid or abs(fu.get(k, {}).get("desde", -9) - desde) > .05 or dur(f) < L - .1))):
            continue
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-threads", "4", "-ss", f"{max(0, desde - c['a'] + .4):.2f}", "-i", c["ruta"], "-t", f"{L:.3f}", "-an", "-vf",
                            "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30" + (f",tpad=start_duration={ini:.2f}:start_mode=clone:stop_duration={fin + .2:.2f}:stop_mode=clone" if ini or fin else ""), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", f], capture_output=True, text=True)
        if r.returncode or dur(f) < .9 * L:
            print(k, "CORTE MALO", r.stderr[-120:], flush=True); os.path.exists(f) and os.remove(f); continue
        fu[k] = dict(video=vid, desde=desde, titulo="(fijado a mano)", canal="", q="")
    if todo:                                           # cortes nuestros de OTRO tramo o video: fuera, para que se bajen los buenos (se regeneran de medios_crudos/)
        P = pedidos()
        for k in list(fu):
            f = f"medios/{k}.mp4"
            if os.path.exists(f) and (k not in P or fu[k]["video"] != P[k][0] or abs(fu[k]["desde"] - P[k][1]) > .05):
                os.remove(f); print("fuera, era de otro tramo:", k); del fu[k]
    json.dump(fu, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def bajar():
    esperas = 0; time.sleep(3600 if "--reposo" in sys.argv else 0); malos = defaultdict(int)
    while True:
        P = defaultdict(list)
        for k, (vid, desde, L) in pedidos().items():
            if not os.path.exists(f"medios/{k}.mp4") and not crudo(vid, desde, L) and malos[vid] < 2:
                P[vid].append((max(0, round(desde - ANTES, 1)), round(desde + L + DESPUES, 1), k))
        if not P:
            break
        vid, tr = max(P.items(), key=lambda x: len(x[1]))          # primero el video que resuelve más escenas
        sec = [x for a, z, _ in tr for x in ("--download-sections", f"*{a}-{z}")]
        fmt = "bv*[height<=1080][height>=720][vcodec^=avc1]/bv*[height<=1080][height>=720]"
        hls = "/".join(p.replace("[height<=", "[protocol^=m3u8][height<=", 1) for p in fmt.split("/"))
        t = int(time.time()); err = ""
        for f_ in (fmt, hls):
            r = subprocess.run(["yt-dlp", f"https://www.youtube.com/watch?v={vid}", "-f", f_, *sec, "-o", f"{CR}/{vid}_{t}_%(section_start)s.%(ext)s", "--no-warnings", "--quiet", "--no-playlist"],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            err = " ".join(l for l in r.stderr.splitlines() if "ERROR" in l)[:160]
            if r.returncode == 0 or "not a bot" in r.stderr:
                break
        I = idx(); n = 0
        for i, (a, z, k) in enumerate(tr, 1):
            f = next((f"{CR}/{x}" for x in os.listdir(CR) if (m := re.match(re.escape(f"{vid}_{t}_") + r"([\d.]+)\.(mp4|webm|mkv)$", x)) and abs(float(m[1]) - a) < .06), None)
            d = dur(f) if f else 0
            if d >= .85 * (z - a) or (d and d >= z - a - DESPUES):
                I.append(dict(video=vid, a=a, b=round(a + d, 1), ruta=f)); n += 1
        json.dump(I, open(f"{CR}/indice.json", "w", encoding="utf-8"), indent=1)
        print(vid, f"{n}/{len(tr)}", err, flush=True)
        if "not a bot" in r.stderr:
            esperas += 1
            if esperas > 12:
                print("12 esperas: paro"); break
            time.sleep(3600); continue
        if n < len(tr):
            malos[vid] += 1
        cortar(); time.sleep(420)


if __name__ == "__main__":
    if "--cortar" not in sys.argv:
        bajar()
    cortar("--todo" in sys.argv)
    print("faltan:", *[k for k in pedidos() if not os.path.exists(f"medios/{k}.mp4")])
