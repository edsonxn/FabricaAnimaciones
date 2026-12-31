# -*- coding: utf-8 -*-
"""Cuadros reales de las tomas (dentro de turno.py): python cuadros.py obra escolta → un cuadro a la mitad de cada plano (y otro al 85 % en los de más de 2 s) y previews/r_<escena>.jpg"""
import glob, json, os, re, subprocess, sys
import sys; sys.stdout.reconfigure(encoding='utf8', errors='replace')
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../..")
def hoja(n, T, C=5, W=480, H=270):
    F = {round(float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1]), 2): f for f in glob.glob(f"{A}/previews/r_{n}/*.jpg")}; L = [(i, t, F.get(t) or min(F.values(), key=lambda f: abs(float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1]) - t))) for i, t in T]; a0 = json.load(open(f"{A}/toma/{n}.json", encoding="utf8"))["de"]; k = 0
    for p in range(0, len(L), 25):
        q = L[p:p + 25]; S = Image.new("RGB", (C * W, ((len(q) + C - 1) // C) * H)); d = ImageDraw.Draw(S)
        for j, (i, t, f) in enumerate(q): x, y = j % C * W, j // C * H; S.paste(Image.open(f).convert("RGB").resize((W, H), Image.LANCZOS), (x, y)); d.rectangle((x, y, x + 92, y + 13), fill=(0, 0, 0)); d.text((x + 3, y + 1), f"{i}  +{t - a0:.1f}", (255, 226, 150))
        S.save(f"{A}/previews/r_{n}{'_' + str(p // 25 + 1) if len(L) > 25 else ''}.jpg", quality=88)
def tiempos(n, solo=None):
    D = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); L = next(c for c in D["capas"] if c["tipo"] == "planos")["lista"]; T = []
    for i, p in enumerate(L):
        a, b = max(p["de"], D["de"]), L[i + 1]["de"] if i + 1 < len(L) else D["a"]
        if solo and i not in solo: continue
        T += [(i, round(a + (b - a) * f, 2)) for f in ((.3, .85) if b - a > 2 else (.55,))]
    return T
if __name__ == "__main__":
    X_ = A + "/mas_cuadros.txt"; mas = open(X_).read().split() if os.path.exists(X_) else []; mas and os.remove(X_)      # pedidos añadidos mientras la tanda esperaba turno
    for q in sys.argv[1:] + mas:
        n, _, s = q.partition(":"); T = tiempos(n, [int(x) for x in s.split(",")] if s else None); c = f"{A}/previews/r_{n}"; os.makedirs(c, exist_ok=True); [os.remove(f) for f in glob.glob(c + "/*.jpg")]
        r = subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f"videos/novela_vancleef/toma/{n}.json", f"videos/novela_vancleef/previews/r_{n}", "--cuadros", *[str(t) for _, t in T]], cwd=R, capture_output=True, text=True, encoding="utf8", errors="replace"); print(n, r.returncode, (r.stdout + r.stderr)[-900:] if r.returncode else (r.stdout or "")[-200:], flush=True)
        try: hoja(n, T)
        except Exception as e: print("hoja", repr(e))
    print("FIN")
