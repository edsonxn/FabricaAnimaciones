# Rótulos pequeños y nombres del mapa sobre las tomas (Gavilán, 26-dic-2026): python rotulos.py T2a [T1 …]   render/_crudo/<T>.mp4 -> render/<T>.mp4
#   python rotulos.py --hoja T2a   los pinta sobre los cuadros sueltos de cuadros/<T>/ (para la revisión)
# Letreros grandes y cifras = Tlacuache (efectos.py). Aquí solo: nombres reales de zona sobre el mapa del juego, DRAMATIZED y el aviso de que lo del soborno es sospecha.
import glob, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); W, H, FPS = 1920, 1080, 30; F = "C:/FabricaAnimaciones/nucleo/datos/fuentes_atlas/Cinzel.ttf"
Z = json.load(open(A + "/../../_atlas_albion/mapas/zonas.json", encoding="utf8")); M = json.load(open(A + "/tomas/_marcas.json", encoding="utf8")); L = json.load(open(A + "/tomas/_lista.json", encoding="utf8"))
su = lambda x: (lambda q: q * q * (3 - 2 * q))(max(0., min(1., x))); CLARO, NEG = (255, 246, 226), (20, 11, 5); C = {}
def rot(s, t):
    if (s, t) in C: return C[s, t]
    f = ImageFont.truetype(F, t); f.set_variation_by_axes([900]); k = max(4, t // 9); b = f.getbbox(s, stroke_width=k); im = Image.new("RGBA", (b[2] - b[0] + 60, b[3] - b[1] + 60)); so = im.copy(); p = (30 - b[0], 30 - b[1])
    ImageDraw.Draw(so).text((p[0], p[1] + 4), s, font=f, fill=(0, 0, 0, 235), stroke_width=k + 4, stroke_fill=(0, 0, 0, 235)); so = so.filter(ImageFilter.GaussianBlur(6)); ImageDraw.Draw(im).text(p, s, font=f, fill=CLARO, stroke_width=k, stroke_fill=NEG); so.alpha_composite(im); C[s, t] = so; return so
def pega(fr, im, x, y, op):
    if op < .02: return
    if op < .99: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * op)))
    fr.paste(im, (int(x), int(y)), im)
def fijos(T):                                              # [(texto, desde, hasta)] arriba a la derecha
    m = M[T]; d = L[T][1] - L[T][0]; D = "DRAMATIZED"
    if T == "T3b": return [(D, .3, m["sosp"] - .1), ("SUSPECTED, NEVER PROVEN", m["sosp"], d)]
    return [(D, .3, d)] if T in ("T1", "T3a", "T4a", "T5a", "T5b", "T6") else []
def mapa(T):                                               # {ancla: (desde, hasta)} nombres reales; se van antes de que la cámara baje al suelo
    m = M[T]
    if T == "T2a": return {k: (.35 + i * .12, max(m["mata"] - 2.9, 2.6)) for i, k in enumerate(("z_2344", "z_0347", "z_3340", "z_1358", "z_4318"))}
    if T == "T2b": return {k: (m["bases"] - .1 + i * .18, m["hideouts"] - .3) for i, k in enumerate(("z_0347", "z_3340", "z_1358", "z_4356"))}
    return {}
def pinta(fr, T, t, an):
    ocup = []
    for k, (a, b) in mapa(T).items():
        q = (an or {}).get(k); o = su((t - a) / .3) * su((b - t) / .3)
        if not q or o < .02: continue
        x, y = q[0], q[1]; im = rot(Z[k[2:]]["n"], 40)
        if not (40 < x < W - 40 and 40 < y < H - 90): continue
        X = min(max(x - im.width / 2, 8), W - im.width - 8); Y = y + 2; caja = (X, Y, X + im.width, Y + im.height)
        if any(caja[0] < c[2] and c[0] < caja[2] and caja[1] < c[3] - 40 and c[1] + 40 < caja[3] for c in ocup): continue
        ocup.append(caja); d = ImageDraw.Draw(fr)
        if o > .5: d.ellipse((x - 11, y - 9, x + 11, y + 9), fill=(214, 58, 32), outline=NEG, width=4)
        pega(fr, im, X, Y, o)
    for s, a, b in fijos(T): im = rot(s, 34); pega(fr, im, W - im.width - 14, 8, .95 * su((t - a) / .3) * (1 if b >= L[T][1] - L[T][0] - .01 else su((b - t) / .3)))
def video(T):
    e, s = f"{A}/render/_crudo/{T}.mp4", f"{A}/render/{T}.mp4"; an = json.load(open(e[:-4] + ".anclas.json"))["anclas"] if os.path.exists(e[:-4] + ".anclas.json") else []
    r = subprocess.Popen(["ffmpeg", "-v", "error", "-i", e, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL); w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", s], stdin=subprocess.PIPE); n = 0
    while len(q := r.stdout.read(W * H * 3)) == W * H * 3: fr = Image.frombytes("RGB", (W, H), q); pinta(fr, T, (n + 1) / FPS, an[n] if n < len(an) else None); w.stdin.write(fr.tobytes()); n += 1
    w.stdin.close(); w.wait(); r.wait(); print(T, n, "cuadros ->", s)
if __name__ == "__main__":
    if sys.argv[1] == "--prueba":                          # sin render: solo comprueba letras y sitio sobre un fondo liso
        fr = Image.new("RGB", (W, H), (120, 130, 110)); pinta(fr, "T2a", 1.6, {k: (300 + i * 330, 260 + 130 * (i % 3)) for i, k in enumerate(mapa("T2a"))}); pinta(fr, "T3b", M["T3b"]["sosp"] + 1, {}); fr.resize((640, 360)).save(sys.argv[2])
    else: [video(T) for T in sys.argv[1:]]
