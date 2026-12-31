"""Cuadros de revisión verticales (va dentro de turno.py): python …/cuadros.py <toma> [t …] [--hoja nombre]  → cuadros/<toma>/ y previews/tomas_<toma>[_nombre].jpg"""
import glob, json, os, subprocess, sys
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(AQ); R = os.path.dirname(os.path.dirname(V)); L = json.load(open(AQ + "/tomas/_lista.json")); EV = json.load(open(AQ + "/tomas/_eventos2d.json", encoding="utf8")); q = sys.argv[1:]; ho = ""
if "--hoja" in q: i = q.index("--hoja"); ho = "_" + q[i + 1]; del q[i:i + 2]
ns = [n for n in L if any(n.startswith(x) for x in q)] or list(L); ts0 = [float(x) for x in q if x.replace(".", "").isdigit()]
for n in ns:
    d = L[n][1] - L[n][0]; ts = ts0 or sorted({round(x, 2) for x in [.05, d - .05] + [e[0] + .25 for e in EV[n]] + [i for i in range(1, int(d) + 1)]}); ts = [t for i, t in enumerate(ts) if ts0 or i == 0 or t - ts[i - 1] > .13 or i == len(ts) - 1]; o = f"{AQ}/cuadros/{n}{ho}"; os.makedirs(o, exist_ok=True); [os.remove(f) for f in glob.glob(o + "/a3d_*.jpg")]
    r = subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f"{AQ}/tomas/{n}.json", o, "--cuadros", *map(str, ts)], cwd=R, capture_output=True, text=True, encoding="utf8", errors="replace"); f = sorted(glob.glob(o + "/a3d_*.jpg")); print(n, len(f), "cuadros", "\n".join(list(dict.fromkeys(x for x in (r.stdout + r.stderr).splitlines() if x.strip() and not x.startswith(o[:3]) and "program not valid" not in x))[:24])[:3000], flush=True)
    if f:
        c = min(6, len(f)); w, h = 330, 587; H = Image.new("RGB", (w * c, h * -(-len(f) // c)))
        for i, x in enumerate(f): im = Image.open(x).convert("RGB").resize((w, h), 1); ImageDraw.Draw(im).text((8, 8), x[-9:-4], fill="white", stroke_width=2, stroke_fill="black"); H.paste(im, (w * (i % c), h * (i // c)))
        H.save(f"{V}/previews/tomas_{n}{ho}.jpg", quality=90)
