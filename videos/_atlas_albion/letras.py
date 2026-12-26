# Letreros 2D sobre la toma (Ajolote, 24-dic-2026): python letras.py <toma.mp4> <salida.mp4> | --cuadros t1 t2 … (sobre cuadros de atlas/<carpeta>)
import json, math, os, subprocess, sys, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1920, 1080, 30
F = "C:/FabricaAnimaciones/nucleo/datos/fuentes_atlas/Cinzel.ttf"
def fu(tam):
    f = ImageFont.truetype(F, tam); f.set_variation_by_axes([900]); return f
cl = lambda x: max(0., min(1., x)); su = lambda x: cl(x) ** 2 * (3 - 2 * cl(x)); reb = lambda k: 1 + 2.70158 * (cl(k) - 1) ** 3 + 1.70158 * (cl(k) - 1) ** 2
ORO, CLARO, ROJO, NEG = (255, 208, 116), (255, 246, 226), (255, 92, 60), (20, 11, 5)

def rot(lineas, sep=10):                       # [(texto, tamaño, color)] -> imagen con contorno grueso y sombra
    fs = [fu(t) for _, t, _ in lineas]; bs = [f.getbbox(s, stroke_width=max(5, t // 12)) for (s, t, _), f in zip(lineas, fs)]
    w = max(b[2] - b[0] for b in bs) + 80; h = sum(b[3] - b[1] + sep for b in bs) + 80; im = Image.new("RGBA", (w, h)); y = 40
    so = Image.new("RGBA", (w, h)); d, ds = ImageDraw.Draw(im), ImageDraw.Draw(so)
    for (s, t, c), f, b in zip(lineas, fs, bs):
        x = (w - (b[2] - b[0])) // 2 - b[0]; k = max(5, t // 12)
        ds.text((x, y - b[1] + 6), s, font=f, fill=(0, 0, 0, 230), stroke_width=k + 4, stroke_fill=(0, 0, 0, 230)); d.text((x, y - b[1]), s, font=f, fill=c, stroke_width=k, stroke_fill=NEG); y += b[3] - b[1] + sep
    so = so.filter(ImageFilter.GaussianBlur(9)); so.alpha_composite(im); return so
def pega(fr, im, cx, cy, esc=1., op=1., giro=0.):
    if op <= .01 or esc <= .02: return
    if abs(esc - 1) > .002: im = im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))), Image.BICUBIC)
    if abs(giro) > .05: im = im.rotate(giro, Image.BICUBIC, expand=True)
    if op < .995: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * op)))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2); fr.paste(im, (x, y), im)
def ico(n, t):
    im = Image.open(f"{A}/iconos/{n}.png").convert("RGBA").resize((t, t), Image.LANCZOS); so = Image.new("RGBA", (t + 60, t + 60)); q = Image.new("RGBA", so.size); q.paste((0, 0, 0, 210), (30, 38), im.getchannel("A")); so.alpha_composite(q.filter(ImageFilter.GaussianBlur(10))); so.alpha_composite(im, (30, 30)); return so
def carta():                                    # la última "arma" no sale del juego: es el infiltrado de nuestra maqueta
    t = 330; im = Image.new("RGBA", (t + 80, t + 80)); d = ImageDraw.Draw(im); d.rounded_rectangle((40, 40, t + 40, t + 40), 26, fill=(28, 20, 14, 255), outline=ORO, width=9); p = A + "/atlas/infiltrado.png"
    if os.path.exists(p):
        g = Image.open(p).convert("RGB"); g = g.resize((t - 26, t - 26), Image.LANCZOS); m = Image.new("L", g.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, t - 27, t - 27), 16, fill=255); im.paste(g, (53, 53), m)
    return im
R = {}
def pieza(k, f):
    if k not in R: R[k] = f()
    return R[k]
def marca(fr, t, a, b, im, cx, cy, sal=.25, pop=.3):
    if a <= t < b: k = (t - a) / pop; pega(fr, im, cx, cy, .72 + .28 * reb(k), su((t - a) / .12) * (1 - su((t - b + sal) / sal)))
ARMAS = ["T8_MAIN_SWORD", "T8_2H_BOW", "T8_2H_FIRESTAFF", "T8_2H_CLAYMORE"]; T8 = [28.62, 28.84, 29.06, 29.28]; CAE = 30.18; LEMA = 30.72
# Ciudades del mapa (nombres y coordenadas de mapas/zonas.json, calibradas en calibra.py); siguen el ancla de la toma cuadro por cuadro
VENT = {"Arthur's Rest": [(0, 4.2), (6.75, 7.85)], "Merlyn's Rest": [(0, 1.5), (7.0, 7.8)], 'Bridgewatch Portal': [(6.7, 7.95), (29.4, 99)], 'Lymhurst Portal': [(7.05, 7.85)]}                                       # nombre -> [(desde, hasta)] en que se rotula
def ciudades(fr, t, an):
    for q, (x, y, *vis) in (an or {}).items():
        if not q.startswith("ciudad:"): continue
        n = q.split(":")[1]; k = max([su((t - a) / .3 + (a <= 0)) * su((b - t) / .3) for a, b in VENT.get(n, [])] + [0])
        if k <= .01 or (vis and not vis[0]): continue
        im = pieza(q, lambda: rot([(n, 44, CLARO)])); d = ImageDraw.Draw(fr); r = 13
        if k > .5: d.ellipse((x - r, y - r * .72, x + r, y + r * .72), fill=(214, 58, 32), outline=NEG, width=5); d.ellipse((x - 4, y - 3, x + 4, y + 3), fill=CLARO)
        pega(fr, im, max(im.width / 2 - 10, min(W - im.width / 2 + 10, x)), y + (44 if t < 20 else -44), 1, k)
def pinta(fr, t, an=None):
    ciudades(fr, t, an)
    marca(fr, t, .25, 3.25, pieza("a", lambda: rot([("ALBION ONLINE, 2020", 62, CLARO)])), W / 2, 958)
    marca(fr, t, 3.38, 4.92, pieza("b", lambda: rot([("1,000,000,000+ SILVER", 116, ORO), ("REPORTED VALUE", 46, CLARO)])), W / 2, 930)
    marca(fr, t, 4.98, 6.7, pieza("c", lambda: rot([("0 SWORDS DRAWN", 116, CLARO)])), W / 2, 975)
    marca(fr, t, 9.66, 11.55, pieza("d", lambda: rot([("FULL LOOT", 122, ROJO), ("DIE HERE, LOSE IT ALL", 50, CLARO)])), W / 2, 918)
    marca(fr, t, 14.3, 15.45, pieza("e", lambda: rot([("GUILD VAULT", 104, ORO)])), W / 2, 958)
    marca(fr, t, 23.55, 24.75, pieza("f", lambda: rot([("EMPTIED FROM INSIDE", 92, CLARO)])), W / 2, 958)
    if 13.7 <= t < 27.9: pega(fr, pieza("z", lambda: rot([("DRAMATIZED", 30, CLARO)])), 1770, 62, 1, .92 * su((t - 13.7) / .3) * (1 - su((t - 27.6) / .3)))
    for i, n in enumerate(ARMAS):               # cuatro armas oficiales caen; queda la que no se forja
        a = T8[i]
        if t >= a:
            k = (t - a) / .28; c = max(0, t - CAE - i * .05); pega(fr, pieza(n, lambda: ico(n, 250)), W / 2 + (i - 1.5) * 292 + (i - 1.5) * 260 * c, 300 - 60 * (1 - reb(k)) - 520 * c + 3300 * c * c, .6 + .4 * reb(k), su((t - a) / .1), (i - 1.5) * -170 * c)
    if t >= LEMA:
        k = (t - LEMA) / .34; pega(fr, pieza("ct", carta), 560, 330, .5 + .5 * reb(k), su((t - LEMA) / .1)); pega(fr, pieza("tr", lambda: rot([("TRUST", 210, ORO), ("DEADLIEST WEAPON IN ALBION", 50, CLARO)], 18)), 1190, 330, .7 + .3 * reb(k), su((t - LEMA) / .12))
if __name__ == "__main__":
    if sys.argv[1] == "--cuadros":
        os.makedirs(sys.argv[3], exist_ok=True); AN = json.load(open(sys.argv[2] + "/cuadros.anclas.json"))
        for p in glob.glob(sys.argv[2] + "/a3d_*.jpg"):
            t = float(os.path.basename(p)[:-4].split("_")[-1]); im = Image.open(p).convert("RGB").resize((W, H)); pinta(im, t, AN.get(f"{t:05.2f}")); im.save(sys.argv[3] + "/" + os.path.basename(p), quality=92)
    else:
        AN = json.load(open(sys.argv[1][:-4] + ".anclas.json"))["anclas"]
        e = subprocess.Popen(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        s = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", sys.argv[2]], stdin=subprocess.PIPE); n = 0
        while True:
            b = e.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            im = Image.frombytes("RGB", (W, H), b); pinta(im, n / FPS, AN[n] if n < len(AN) else None); s.stdin.write(im.tobytes()); n += 1
        s.stdin.close(); s.wait(); print(n, "cuadros", s.returncode)
