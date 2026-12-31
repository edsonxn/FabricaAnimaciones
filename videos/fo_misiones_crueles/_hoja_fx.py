# Revisión sin timeline: anclas contra guion.py + hoja de cada pieza al 60 % (python _hoja_fx.py) → previews/_hoja_fx_N.jpg
import sys, os, re, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, "..", "..", "nucleo")]
from PIL import Image, ImageDraw
import guion, efectos as E
def nz(s):
    s = unicodedata.normalize("NFD", s.lower()); return re.sub(r"[^a-z0-9 ]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))
T = nz(" | ".join(re.sub(r"\[.*?\]", "", f) for e in guion.ESCENAS for f in e["frases"]))
fx = [f for f in E.NV + E.FX if f.get("tipo") == "mg"]; vis, L = set(), []
for f in fx:
    if id(f) not in vis: vis.add(id(f)); L.append(f)
for a in [f["en"] for f in L] + [m for f in L for m in f.get("marcas", [])] + [p["en"] for p in E.PISTAS]:
    n = T.count(nz(a))
    if n != 1: print("ANCLA", n, a)
fondo = Image.open(os.path.join(D, "pegatinas/p1_adams.png")).convert("RGBA").resize((1920, 1080)); C, R = 5, 7
for h in range(0, len(L), C * R):
    S = Image.new("RGB", (384 * C, 216 * R))
    for i, f in enumerate(L[h:h + C * R]):
        bg = fondo.copy(); d = f["dur"]; ms = [d * (.08 + .5 * k / max(1, len(f.get("marcas", [])))) for k in range(len(f.get("marcas", [])))]
        try:
            a = f["fn"](d * .72, d, ms); im = Image.fromarray(a[..., [2, 1, 0, 3]]); x, y = int(1920 * f["x"] - im.width / 2), int(1080 * f["y"] - im.height / 2)
            tmp = Image.new("RGBA", (1920, 1080)); tmp.paste(im, (x, y)); bg.alpha_composite(tmp)
            bb = tmp.getchannel("A").point(lambda v: 255 * (v > 60)).getbbox(); ib = im.getchannel("A").point(lambda v: 255 * (v > 60)).getbbox()
            if bb and ib and (bb[2] - bb[0] < ib[2] - ib[0] - 4 or bb[3] - bb[1] < ib[3] - ib[1] - 4): print("SE SALE", f["nombre"], f["en"], ib[2]-ib[0], ib[3]-ib[1])
        except Exception as e: print("ERROR", f["nombre"], repr(e))
        c = bg.convert("RGB").resize((384, 216)); ImageDraw.Draw(c).text((4, 2), f["nombre"][:44], fill=(255, 255, 0)); S.paste(c, ((i % C) * 384, (i // C) * 216))
    S.save(os.path.join(D, f"previews/_hoja_fx_{h // (C * R) + 1}.jpg"), quality=86); print("hoja", h // (C * R) + 1)
