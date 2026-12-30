"""Baja cada video fuente COMPLETO una sola vez a bodega/<id>.mp4 (uno a la vez, con pausa) y para en seco si YouTube
pide «not a bot». Después _cortar.py saca de ahí los clips de cada beat sin volver a tocar YouTube.
  python _bodega.py id1 id2 ...      (tope por video: 25 min; los largos se bajan por tramo con id@ini-fin)"""
import contextlib, json, os, subprocess, sys, time
from _uno import uno
D = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(D, "bodega"); M = os.path.join(B, "_meta.json")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
meta = json.load(open(M, encoding="utf-8")) if os.path.exists(M) else {}
TOPE = 6.0e9   # C: anda justo: la bodega de este video no pasa de 6 GB
for a in sys.argv[1:]:
    if sum(os.path.getsize(os.path.join(B, f)) for f in os.listdir(B)) > TOPE * .97:
        print("TOPE de 6 GB", flush=True); break
    if os.path.exists(os.path.join(B, "PARAR")):
        print("parado", flush=True); break
    vid, _, tr = a.partition("@")
    n = vid + ("@" + tr if tr else "")
    if os.path.exists(os.path.join(B, n + ".mp4")):
        continue
    # 24-dic: https da 403; por partes (HLS) baja bien
    fmt = "bv*[protocol^=m3u8][height<=1080][height>=720][vcodec^=avc1]/bv*[protocol^=m3u8][height<=1080]/b[protocol^=m3u8][height<=1080]"
    cmd = ["yt-dlp", f"https://www.youtube.com/watch?v={vid}", "-f", fmt, "-S", "res,vcodec:h264,fps", "--remux-video", "mp4", "-o", os.path.join(B, n + ".%(ext)s"),
           "-N", "4", "--no-warnings", "--no-playlist", "--quiet", "--no-simulate", "--print", "%(channel)s\t%(title)s\t%(duration)s\t%(height)s\t%(upload_date)s"]
    cmd += ["--download-sections", "*" + tr] if tr else ["--match-filter", "duration<=1300"]
    with (uno() if tr else contextlib.nullcontext()):   # los tramos los baja ffmpeg
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if "not a bot" in (r.stderr or ""):
        print("ALTO: YouTube pide comprobar que no es un robot; se espera.", flush=True); sys.exit(3)
    if not os.path.exists(os.path.join(B, n + ".mp4")):
        print("NO", n, (r.stdout or "").strip(), (r.stderr or "")[-200:].strip(), flush=True)
    else:
        c, t, d, h, f = ((r.stdout.strip().splitlines() or [""])[0].split("\t") + [""] * 5)[:5]
        meta[n] = dict(canal=c, titulo=t, dur=d, alto=h, fecha=f)
        json.dump(meta, open(M, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("ok", n, h, d, c, "|", t, round(os.path.getsize(os.path.join(B, n + ".mp4")) / 1e6), "MB", flush=True)
    time.sleep(8)   # 24-dic: despacio, para no volver a toparnos con el aviso
