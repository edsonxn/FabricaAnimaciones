# -*- coding: utf-8 -*-
"""Cuadros sueltos de fuentes de YouTube SIN bajarlas, en el segundo exacto: python _cuadros.py NOMBRE ID@seg [ID@seg ...]
→ previews/_muestras/_c_NOMBRE.jpg (3 columnas de 320x180 con «id@seg» debajo). Para comprobar el momento exacto que
dio el subtítulo antes de anotarlo en _candidatos.json (30-nov-2026, wow_ajustes_macros, subagente A FASE 1)."""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
TW, TH, COLS = 320, 180, 3
_url = {}


def url(vid):
    if vid not in _url:
        r = subprocess.run(["yt-dlp", "-f", "bv*[height<=480]/bv*[height<=720]/b", "-g", "--no-warnings",
                            f"https://www.youtube.com/watch?v={vid}"], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=ENV, timeout=120)
        _url[vid] = (r.stdout.strip().splitlines() or [None])[0]
    return _url[vid]


def cuadro(kt):
    k, (vid, t), tmp = kt
    u = url(vid)
    dest = os.path.join(tmp, f"{k}.png")
    if u:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.1f}", "-i", u, "-frames:v", "1",
                        "-vf", f"scale={TW}:{TH}", dest], capture_output=True, timeout=90)
    return os.path.exists(dest)


if __name__ == "__main__":
    nombre, pares = sys.argv[1], [(a.rsplit("@", 1)[0], float(a.rsplit("@", 1)[1])) for a in sys.argv[2:]]
    for v in {p[0] for p in pares}:
        url(v)
    tmp = tempfile.mkdtemp()
    with ThreadPoolExecutor(6) as ex:
        oks = list(ex.map(cuadro, [(k, p, tmp) for k, p in enumerate(pares)]))
    filas = (len(pares) + COLS - 1) // COLS
    im = Image.new("RGB", (TW * COLS, (TH + 14) * filas), (20, 20, 20))
    d = ImageDraw.Draw(im)
    for k, ((v, t), ok) in enumerate(zip(pares, oks)):
        x, y = (k % COLS) * TW, (k // COLS) * (TH + 14)
        if ok:
            im.paste(Image.open(os.path.join(tmp, f"{k}.png")).convert("RGB"), (x, y))
        d.text((x + 3, y + TH + 1), f"{v}@{int(t)}", fill=(200, 255, 200))
    os.makedirs(os.path.join("previews", "_muestras"), exist_ok=True)
    out = os.path.join("previews", "_muestras", f"_c_{nombre}.jpg")
    im.save(out, quality=84)
    print(out, sum(oks), "/", len(pares))
