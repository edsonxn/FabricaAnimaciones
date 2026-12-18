# -*- coding: utf-8 -*-
"""Recorta rótulos quemados / logos de los clips ya bajados (§R71: de YouTube solo metraje puro).
Por video fuente, una caja (x0, y0, x1, y1) en fracciones de la imagen que SE QUEDA; se reescala a 1920x1080.
- TNECD (Morristown): rótulos blancos abajo al centro (y ≈ .70-.80) → se queda la parte de arriba.
- CNN: logo «CNN» abajo a la derecha → se corta borde derecho e inferior.
- How It's Made (6FXS): marca de agua arriba a la derecha → se queda abajo a la izquierda.
- Noticieros (Nixqz): barra abajo → arriba.
- Comerciales (CUJa marca abajo-der · pNWT logos en esquinas · brYw logo de canal): centro.
Se anota cada clip hecho en medios/_recortes.json para no recortar dos veces. Uso: python _recortes.py [--rehacer]"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CAJA = {
    "YEM5eG7w8pc": (.17, .0, .83, .66),
    "k3p7R280caw": (.03, .02, .87, .86),
    "6FXS_4Hwdwo": (.0, .16, .84, 1.0),
    "NixqzS9bgu8": (.12, .0, .88, .76),
    "CUJa0oGZJNc": (.04, .04, .86, .86),
    "pNWT8gnFkts": (.12, .10, .88, .86),
    "brYwwjtVslI": (.08, .08, .92, .92),
    "gsa_Q-7MIdc": (.13, .0, .87, 1.0),        # 4:3 con franjas + logo «The Smoking Hat» abajo-izq al inicio
    "Rm6HgDpd1VU": (.02, .02, .90, .87),       # sello redondo del canal abajo-der
    "dWxrY8pkUXE": (.0, .19, .78, 1.0),        # «NORDEN» arriba-der
    "euPx7K2ULrE": (.0, .0, .84, .86),         # «CITUS KALIX» abajo-der
    "ob3bMBRyhBE": (.12, .0, .88, .76),        # barra del noticiero
}
CAJA_BEAT = {"scene-008": (.22, .0, .87, .80)}   # aquí el logo del canal sale grande abajo-izq
fu = json.load(open(os.path.join(AQUI, "fuentes.json"), encoding="utf-8"))
rj = os.path.join(AQUI, "medios", "_recortes.json")
hechos = json.load(open(rj, encoding="utf-8")) if os.path.exists(rj) else {}
for k, v in sorted(fu.items()):
    if not k.startswith("scene-") or v.get("video") not in CAJA:
        continue
    ruta = os.path.join(AQUI, "medios", k + ".mp4")
    firma = f"{v['video']}@{v['desde']}"
    if not os.path.exists(ruta) or (hechos.get(k) == firma and "--rehacer" not in sys.argv):
        continue
    x0, y0, x1, y1 = CAJA_BEAT.get(k, CAJA[v["video"]])
    tmp = ruta[:-4] + "_rec.mp4"
    vf = f"crop=iw*{x1 - x0:.3f}:ih*{y1 - y0:.3f}:iw*{x0:.3f}:ih*{y0:.3f},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", ruta, "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", tmp], capture_output=True, text=True)
    if r.returncode:
        print(k, "FALLÓ", r.stderr[-200:])
        continue
    os.replace(tmp, ruta)
    hechos[k] = firma
    print(k, v["video"], "recortado", (x0, y0, x1, y1))
json.dump(hechos, open(rj, "w", encoding="utf-8"), indent=1)
