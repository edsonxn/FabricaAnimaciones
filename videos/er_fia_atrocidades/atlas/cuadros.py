# -*- coding: utf-8 -*-
"""Cuadros de revisión pre-render (§R78): cada 2 s + marcas de la toma → previews/_camara/<Tn>/ y <Tn>_hoja.jpg (con el HUD si se puede).
  python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/cuadros.py T1_cabeza [--cada 2] [--t 1 3.5 …]" """
import json, math, os, subprocess, sys, time
os.environ.setdefault("FI_MUESTRAS", "16")
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(A); RAIZ = os.path.abspath(os.path.join(V, "..", "..")); sys.path.insert(0, A)
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]; ts = None; cada = 2.0
if "--t" in a: i = a.index("--t"); ts = [float(x) for x in a[i + 1:]]; a = a[:i]
if "--cada" in a: i = a.index("--cada"); cada = float(a[i + 1]); del a[i:i + 2]
subprocess.run([sys.executable, "-X", "utf8", os.path.join(A, "tomas.py")], check=True, cwd=RAIZ); F = ImageFont.truetype("arialbd.ttf", 22)
if "T2_pasillo" in a and not os.path.exists(os.path.join(A, "_mini", "ascua_raices.jpg")):      # aprovecha el turno: los cuadros limpios de miniatura van primero (28-dic, pedido de Tlacuache)
    subprocess.run([sys.executable, "-X", "utf8", os.path.join(A, "mini.py")], cwd=RAIZ); subprocess.run([sys.executable, "-X", "utf8", os.path.join(A, "tomas.py")], check=True, cwd=RAIZ)
def con_hud(n, o, p, t, g0):      # la hoja enseña los rótulos de la toma (28-dic): el revisor pedía ver «quién es quién»
    im = Image.open(p).convert("RGB")
    try:
        import cv2, numpy as np, hud as H
        an = json.load(open(os.path.join(o, "cuadros.anclas.json")))[f"{t:05.2f}"]; hs = [h for h in H.HUD.get(n, []) if h["tipo"] != "zona"]
        if hs: im = Image.fromarray(cv2.cvtColor(np.ascontiguousarray(H.cuadro(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR), an, g0 + t, hs)), cv2.COLOR_BGR2RGB))
    except Exception as e: print("hoja sin HUD:", n, t, repr(e)[:120])
    return im
for n in a:
    j = os.path.join(A, "tomas", n + ".json"); d = json.load(open(j, encoding="utf-8")); dur = d["a"]; g0 = json.load(open(os.path.join(A, "tomas", "_lista.json")))[n][0]
    v = [(x - g0, y - g0) for x, y, _ in json.load(open(os.path.join(A, "tomas", "_ventanas.json"), encoding="utf-8")).get(n, [])]
    T = ts or [t for t in [round(.4 + k * cada, 2) for k in range(int((dur - .4) / cada) + 1)] + [round(dur - .1, 2)] if not any(x + .1 < t < y - .1 for x, y in v)]
    o = os.path.join(V, "previews", "_camara", n); os.makedirs(o, exist_ok=True); t0 = time.time()
    subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", j, o, "--cuadros"] + [str(t) for t in T], cwd=RAIZ, check=True)
    C = 3; f = math.ceil(len(T) / C); h = Image.new("RGB", (640 * C, 360 * f))
    for k, t in enumerate(T):
        p = os.path.join(o, f"a3d_{n}_{t:05.2f}.jpg")
        if os.path.exists(p): im = con_hud(n, o, p, t, g0).resize((640, 360), Image.LANCZOS); ImageDraw.Draw(im).text((8, 6), f"{t:g} s", fill="white", stroke_width=2, stroke_fill="black", font=F); h.paste(im, (k % C * 640, k // C * 360))
    h.save(os.path.join(V, "previews", "_camara", n + "_hoja.jpg"), quality=90); print(n, len(T), "cuadros", f"{time.time() - t0:.0f} s", flush=True)
