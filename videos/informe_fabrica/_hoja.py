# -*- coding: utf-8 -*-
"""Hoja de prueba (horizontal):  python _hoja.py 0.8 2.0 3.4 ... [-f] [--out nombre] [--prov]
Dibuja esos segundos con `escenas.cuadro` y los junta en previews/<nombre>.jpg (cada cuadro a 640x360, 3 por fila).
-f guarda además cada cuadro completo en previews/c_<t>.jpg. `a:b:paso` = rango de segundos.
--prov = antes de Whisper: arma una línea de tiempo provisional con la duración de cada wav de voz/cands
(palabras repartidas por largo) en el scratchpad y la usa vía FAB_TL_PRUEBA; el timeline.json real no se toca."""
import json
import os
import re
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)


def timeline_provisional():
    import guion
    GAP = guion.GAP
    t, escenas = 0.0, []
    for e in guion.ESCENAS:
        t0 = t
        t += e.get("pre", 0.0)
        frases = []
        for i, txt in enumerate(e["frases"]):
            wav = os.path.join("voz", "cands", f"{e['id']}_{i}_s1.wav")
            d = float(subprocess.run(["C:/ffmpeg/bin/ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                                     capture_output=True, text=True).stdout)
            limpio = re.sub(r"\[[^\]]*\]", "", txt).split()
            tot = sum(len(w) + 2 for w in limpio)
            a, words = t + 0.12, []
            for w in limpio:
                b = a + (d - 0.3) * (len(w) + 2) / tot
                words.append(dict(w=w, s=round(a, 3), e=round(b, 3)))
                a = b
            frases.append(dict(key=f"{e['id']}_{i}", texto=txt, t0=round(t + 0.12, 3), t1=round(t + d - 0.18, 3), words=words))
            t += d + GAP
        t += e.get("post", 0.0)
        t = float(int(t) + 1)
        escenas.append(dict(id=e["id"], t0=t0, t1=t, frases=frases))
    tl = dict(total=t, escenas=escenas, bpm=guion.BPM)
    ruta = os.path.join(tempfile.gettempdir(), "informe_fabrica_tl_prov.json")
    json.dump(tl, open(ruta, "w", encoding="utf-8"), ensure_ascii=False)
    return ruta


if "--prov" in sys.argv:
    os.environ["FAB_TL_PRUEBA"] = timeline_provisional()

import cv2  # noqa: E402
import numpy as np  # noqa: E402

import escenas  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("-")]
full = "-f" in sys.argv
out = "hoja"
if "--out" in sys.argv:
    out = sys.argv[sys.argv.index("--out") + 1]
    args.remove(out)
ts = []
for a in args:
    if ":" in a:
        x, y, s = (float(v) for v in a.split(":"))
        ts += list(np.arange(x, y + 1e-6, s))
    else:
        ts.append(float(a))
if not ts:
    import pix
    ts = list(np.arange(0.5, pix.TOTAL, 2.5))
os.makedirs("previews", exist_ok=True)
cel = []
t0 = time.time()
for t in ts:
    im = (np.clip(escenas.cuadro(t), 0, 1) * 255).astype(np.uint8)[..., ::-1]
    if full:
        cv2.imwrite(f"previews/c_{t:07.2f}.jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 92])
    ch = cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA)
    cv2.putText(ch, f"{t:.2f}", (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 5)
    cv2.putText(ch, f"{t:.2f}", (8, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
    cel.append(ch)
while len(cel) % 3:
    cel.append(np.zeros_like(cel[0]))
filas = [np.hstack(cel[i:i + 3]) for i in range(0, len(cel), 3)]
cv2.imwrite(f"previews/{out}.jpg", np.vstack(filas), [cv2.IMWRITE_JPEG_QUALITY, 88])
print(f"{len(ts)} cuadros en {time.time() - t0:.1f} s ({(time.time() - t0) / max(1, len(ts)):.2f} s/cuadro) -> previews/{out}.jpg")
if escenas.FALTAN:
    print("anclas sin palabra (cayeron por fracción):", *escenas.FALTAN, sep="\n  ")
