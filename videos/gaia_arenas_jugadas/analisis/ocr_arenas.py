# OCR (rapidocr, CPU) de los cuadros a 1 fps de B y C. Correr SOLO dentro de turno.py.
# Salida: ocr/<K>.jsonl  -> {"t": seg, "b": [[x, y, w, h, texto, conf], ...]}  (coords en 1920x1080)
import json, os, sys, time
from rapidocr_onnxruntime import RapidOCR
D = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(D, "ocr"), exist_ok=True)
eng = RapidOCR(intra_op_num_threads=4, inter_op_num_threads=1)
for k in sys.argv[1:] or ["B", "C"]:
    src = os.path.join(D, "cuadros", k, "full")
    out = os.path.join(D, "ocr", k + ".jsonl")
    hechos = set()
    if os.path.exists(out):
        for ln in open(out, encoding="utf-8"):
            try:
                hechos.add(json.loads(ln)["t"])
            except Exception:
                pass
    fs = sorted(f for f in os.listdir(src) if f.endswith(".jpg"))
    t0 = time.time()
    with open(out, "a", encoding="utf-8") as fo:
        for f in fs:
            t = int(f[2:6]) - 1
            if t in hechos:
                continue
            res, _ = eng(os.path.join(src, f))
            b = []
            for box, txt, conf in res or []:
                xs = [p[0] for p in box]; ys = [p[1] for p in box]
                b.append([int(min(xs)), int(min(ys)), int(max(xs) - min(xs)), int(max(ys) - min(ys)), txt, round(float(conf), 2)])
            fo.write(json.dumps({"t": t, "b": b}, ensure_ascii=False) + "\n")
            fo.flush()
    print(k, "listo", round(time.time() - t0), "s", flush=True)
