# -*- coding: utf-8 -*-
"""Escenas sin clip propio: las que tapa una toma Atlas (_copia) usan el archivo de su vecino; los retazos (< 0.7 s visibles) siguen
con el tramo final del clip anterior. Idempotente: solo crea los que faltan (--todo rehace los que creó antes, anotados en _relleno.json)."""
import json, os, shutil, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b = json.load(open("busquedas.json", encoding="utf-8")); b = b if isinstance(b, dict) else {x["id"]: x for x in b}
B = {x["id"]: x["t1"] - x["t0"] for x in json.load(open("beats.json", encoding="utf-8"))}
R = json.load(open("_relleno.json", encoding="utf-8")) if os.path.exists("_relleno.json") else {}
ids = sorted(B); m = lambda k: f"medios/{k}.mp4"
dur = lambda f: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout or 0)
if "--todo" in sys.argv:
    for k in R:
        if os.path.exists(m(k)): os.remove(m(k))
    R = {}
def pon(k, de, atras):
    """copia de `de` con la duración de k; si no alcanza se cierra con el último cuadro (solo se ve lo que no tapa el Atlas)."""
    d, n = dur(m(de)), B[k] + .15
    ini = max(0, d - n) if atras else 0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "4", "-ss", f"{ini:.2f}", "-i", m(de), "-vf", f"tpad=stop_mode=clone:stop_duration={max(0, n - d) + .2:.2f}",
                    "-t", f"{n:.2f}", "-an", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", m(k)], check=True)
    R[k] = de; print(k, "<-", de, f"{n:.1f}s", "(final)" if atras else "")
for k in ids:                                  # 1) retazos
    if b[k].get("_frase") == "retazo" and not os.path.exists(m(k)):
        prev = next((q for q in reversed(ids[:ids.index(k)]) if os.path.exists(m(q)) and q not in R), None)
        pon(k, prev, True)
for k in ids:                                  # 2) tapadas
    if "_copia" in b[k] and not os.path.exists(m(k)):
        o = b[k]["_copia"]
        if not os.path.exists(m(o)): o = next(q for q in reversed(ids[:ids.index(k)]) if os.path.exists(m(q)))
        pon(k, o, False)
json.dump(R, open("_relleno.json", "w", encoding="utf-8"), indent=1)
print("sin archivo:", [k for k in ids if not os.path.exists(m(k))])
