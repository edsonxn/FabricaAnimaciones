"""Hoja de una escena entera para revisar ojos: regenera las tomas y saca un cuadro por plano → previews/oj<N>.jpg. python exp/ojos_hoja.py 2 4 5"""
import sys, subprocess, re, os, importlib; from PIL import Image, ImageDraw; sys.path[:0] = ["."]; N = sys.argv[1:]; sys.argv = ["x"]; env = dict(os.environ, W="640", PYTHONIOENCODING="utf-8")
for n in N:
    m = importlib.import_module(f"toma{n}"); C = m.COR if n == "3" else m.C; TOM = m.TOM if n == "3" else m.S.TOM; ims = []; pre = "" if n == "3" else f"e{n}"
    for x, (i, j) in TOM.items():
        r = subprocess.run([sys.executable, f"toma{n}.py", x, "540"], capture_output=True, text=True, encoding="utf-8", env=env)
        if r.returncode: print(n, x, r.stderr[-900:]); continue
        ts = [C[k] + (C[k + 1] - C[k]) * .62 for k in range(i, j)]; f = f"previews/_oj{n}{x}.jpg"; r = subprocess.run([sys.executable, "exp/mira.py", f"toma/{pre}{x}_p.json", f, *map(str, ts)], capture_output=True, text=True, encoding="utf-8", env=env)
        if not os.path.exists(f): print(n, x, (r.stdout + r.stderr)[-900:]); continue
        im = Image.open(f); c = min(3, len(ts)); w = im.width // c; h = w * 9 // 16
        for q, t in enumerate(ts): z = im.crop((q % c * w, q // c * h, q % c * w + w, q // c * h + h)); ImageDraw.Draw(z).text((8, 6), f"{n}.{i + q}  {t:.1f}", fill="white", stroke_width=2, stroke_fill="black"); ims.append(z)
        im.close(); os.remove(f)
    c = 5; o = Image.new("RGB", (384 * c, 216 * -(-len(ims) // c))); [o.paste(z.resize((384, 216)), (384 * (q % c), 216 * (q // c))) for q, z in enumerate(ims)]; o.save(f"previews/oj{n}.jpg", quality=90); print("hoja", n, len(ims), flush=True)
