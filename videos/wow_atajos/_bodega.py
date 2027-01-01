# -*- coding: utf-8 -*-
"""Baja SOLO los tramos de _tramos.txt (gameplay) → bodega/_crudo/<id>@<ini>-<fin>.mp4, un video a la vez, con PAUSA s entre videos.
Relee la lista en cada vuelta (se puede añadir sin pararlo). Termina cuando no falta nada o tras 3 «not a bot» seguidos:
ante uno, espera 16 min y prueba OTRO video (sin cookies ni rodeos).      python _bodega.py   (en segundo plano, log _bodega.log)"""
import json, os, subprocess, sys, time
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
C = "bodega/_crudo"; M = f"{C}/_meta.json"; os.makedirs(C, exist_ok=True)
meta = json.load(open(M, encoding="utf-8")) if os.path.exists(M) else {}
PAUSA = 75
FMT = "bv*[height<=1080][height>=720][vcodec^=avc1]/bv*[height<=1080][vcodec^=avc1]/b[height<=1080]"


def pendientes(malos):
    out = []
    for l in open("_tramos.txt", encoding="utf-8"):
        p = l.split("#")[0].split()
        if not p: continue
        T = [t for t in p[1:] if not os.path.exists(f"{C}/{p[0]}@{t}.mp4") and f"{p[0]}@{t}" not in malos]
        if T: out.append((p[0], T))
    return out


def baja(vid, T):
    cmd = ["yt-dlp", "--socket-timeout", "20", "-f", FMT, "-S", "res,vcodec:h264,fps", "--remux-video", "mp4", "--no-warnings", "--no-playlist",
           "--quiet", "--no-simulate", "-o", f"{C}/%(id)s@%(section_start)d-%(section_end)d.%(ext)s",
           "--print", "%(channel)s\t%(title)s\t%(duration)s\t%(height)s\t%(upload_date)s\t%(fps)s"]
    for t in T: cmd += ["--download-sections", "*" + t]
    try: r = subprocess.run(cmd + ["--", vid], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
    except subprocess.TimeoutExpired: print("LENTO", vid, flush=True); return "mal"
    if "not a bot" in (r.stderr or "") or "3436169992" in (r.stderr or "") or "403" in (r.stderr or ""):
        print("ERROR", vid, (r.stderr or "")[-300:].strip().replace("\n", " / "), flush=True); return "bot"   # 3436169992 = HTTP 403 de ffmpeg
    c, t, d, h, f, fps = ((r.stdout.strip().splitlines() or [""])[0].split("\t") + [""] * 6)[:6]
    for q in T:
        n = f"{vid}@{q}"; p = f"{C}/{n}.mp4"
        if not os.path.exists(p):   # si el video es más corto que el tramo pedido, yt-dlp recorta el final en el nombre
            a = [x for x in os.listdir(C) if x.startswith(f"{vid}@{q.split('-')[0]}-") and x.endswith(".mp4")]
            if a: os.rename(f"{C}/{a[0]}", p)
        if os.path.exists(p): meta[n] = dict(canal=c, titulo=t, dur=d, alto=h, fecha=f, fps=fps); print("ok", n, h, fps, d, c, flush=True)
        else: print("NO", n, (r.stderr or "")[-250:].strip(), flush=True)
    json.dump(meta, open(M, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return "ok"


if __name__ == "__main__":
    malos, bots, salto = set(), 0, 0
    while True:
        P = pendientes(malos)
        if not P: break
        v, T = P[salto % len(P)]; r = baja(v, T)
        if r == "bot":
            bots += 1; salto += 1; print(time.strftime("%H:%M"), "BOT", bots, v, flush=True)
            if bots >= 3: print("ALTO: tres rechazos seguidos"); break
            time.sleep(960); continue
        bots = 0; malos |= {f"{v}@{t}" for t in T}      # lo que no salió no se reintenta en esta corrida
        time.sleep(PAUSA)
    print(time.strftime("%H:%M"), "fin", flush=True)
