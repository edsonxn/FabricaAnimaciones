# -*- coding: utf-8 -*-
"""Efectos y letrero encima de la escena 1. python post_1.py _p → render/escena1_borrador.mp4 · python post_1.py ver t…"""
import json, math, os, subprocess, sys, numpy as np, cv2
from PIL import Image, ImageDraw
P = sys.argv[1] if len(sys.argv) > 1 else ""; VE = P == "ver"; TV = sys.argv[2:]; P = "_p" if VE else "" if P == "-" else P; sys.argv = sys.argv[:1] + ["-"]
sys.path[:0] = ["../../nucleo", "../../nucleo/atlas3d"]; import toma1 as T; from mg_atlas import fuente, suave; from comica_post import Efectos
W, H = 1920, 1080; C = T.COR; DUR = T.FIN; ORO = (255, 209, 0); BL = (255, 255, 255)
E1, E2, E3 = (e[0] for e in T.ERR); a_, b_ = T.CAEB; G2 = T.VOZ["g2"] + T.LEY
SAC = [(T.CAE, 28, .4), (T.VOZ["g1"] + T.VDUR["g1"] - .58, 9, .2), *[(g + .06, 10, .2) for g in T.GIROS], (G2, 12, .25), (E1, 16, .28), (E2, 16, .28), (E3, 20, .3), (a_ + .1, 12, .25), (b_ + .1, 13, .25), (T.DOBLA + .1, 14, .28), (T.CAE2, 26, .35), (T.CAEB3 + .1, 12, .25), *[(k, 15, .2) for _, _, k, _ in T.CLON[1:]], (T.TODOS + .1, 24, .35)]
EF = Efectos([("golpe", T.CAE, .26, 960, 860, .7), ("impacto", T.CAE, 960, 880), ("barrido", C[2], .16, 900, 0), ("barrido", T.GIROS[1], .16, 1100, 0), ("barrido", T.GIROS[2], .16, -1100, 0), ("lineas", G2, C[4], 900, 420, "#ffd890", .5, 430), ("destello", G2, .25, "#ffe0a0", .4), ("lineas", T.VOZ["g1"] + T.VDUR["g1"] - .6, C[2], 960, 420, "#ffffff", .35, 470), ("golpe", T.CAE2, .2, 620, 880, .5)])
_c = json.load(open("toma/e1_cams.json")); T.CAMS.update({int(k): v for k, v in _c["cams"].items()}); NOM = _c["nom"]
def letra(x, tam, c, _c={}):
    k = (x, tam, c)
    if k not in _c: f = fuente("friz", tam); b = max(3, tam // 13); a = f.getbbox(x, stroke_width=b); im = Image.new("RGBA", (a[2] - a[0] + 16, a[3] - a[1] + 16)); d = ImageDraw.Draw(im); d.text((10 - a[0], 11 - a[1]), x, font=f, fill=(0, 0, 0, 150), stroke_width=b, stroke_fill=(0, 0, 0, 150)); d.text((6 - a[0], 6 - a[1]), x, font=f, fill=c + (255,), stroke_width=b, stroke_fill=(0, 0, 0, 255)); _c[k] = im
    return _c[k]
U = lambda n: Image.open(f"exp/ui/{n}.png").convert("RGBA")
def recorta(im): return im.crop(im.split()[3].point(lambda v: 255 * (v > 40)).getbbox())
def ancho(im, w, h=None): return im.resize((int(w), int(h or im.height * w / im.width)), Image.LANCZOS)
def rot(im, x, y, s, tam, c): e = letra(s, tam, c); im.alpha_composite(e, (max(0, int(x - e.width / 2)), max(0, int(y - e.height / 2))))
K = H / 768; TX = json.load(open("exp/ui/textos.json", encoding="utf-8"))   # la interfaz del juego mide 768 de alto: todo lo de abajo va en SUS medidas (CharacterCreate.xml de Classic 1.13.2)
def pon(o, im, x, y, w, h, k=K): o.alpha_composite(im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS), (round(x * k), round(y * k)))
def orilla(o, n, x, y, w, h, e, dentro, fondo, k=K):
    "un marco del juego: ocho pedazos (izq, der, arriba, abajo y las cuatro esquinas) alrededor de un fondo"
    B = U(n); q = B.height; P = [B.crop((i * q, 0, i * q + q, q)) for i in range(8)]; l, r, t, b = dentro; c = Image.new("RGBA", o.size); ImageDraw.Draw(c).rectangle([round(v * k) for v in (x + l, y + t, x + w - r, y + h - b)], fill=fondo); o.alpha_composite(c); lado = lambda im, X, Y, W_, H_: pon(o, im, X, Y, W_, H_, k)
    for im, v, L_, f in ((P[0], x, h, 0), (P[1], x + w - e, h, 0), (P[2].rotate(-90), y, w, 1), (P[3].rotate(-90), y + h - e, w, 1)):
        n = max(1, round(q * (L_ - 2 * e) / e)); m = Image.new("RGBA", (n, q) if f else (q, n)); [m.paste(im, (j, 0) if f else (0, j)) for j in range(0, n, q)]; lado(m, x + e if f else v, v if f else y + e, L_ - 2 * e if f else e, e if f else L_ - 2 * e)
    for im, (X, Y) in zip(P[4:], ((x, y), (x + w - e, y), (x, y + h - e), (x + w - e, y + h - e))): lado(im, X, Y, e, e)
def tinta(o, x, X, Y, tam, c, k=K, centro=True):
    "letra del juego con su sombrita"
    f = fuente("friz", round(tam * k)); a = f.getbbox(x); d = ImageDraw.Draw(o); px = X * k - ((a[2] + a[0]) / 2 if centro else 0); py = Y * k - ((a[3] + a[1]) / 2 if centro else 0)
    [d.text((px + i, py + j), x, font=f, fill=(0, 0, 0, 255)) for i, j in ((1, 1), (2, 2), (-1, 0), (0, -1))]; d.text((px, py), x, font=f, fill=c + (255,))
def parrafo(o, x, X, Y, w, tam, c, tope, sangria=0):
    f = fuente("friz", round(tam * K)); L = [""]; s = sangria * K
    for p in x.split():
        if f.getlength((L[-1] + " " + p).strip()) + (s if len(L) == 1 else 0) > w * K: L.append(p)
        else: L[-1] = (L[-1] + " " + p).strip()
    for i, l in enumerate(L):
        if Y + tam * 1.18 > tope: return Y
        tinta(o, l, X + (sangria if i == 0 else 0), Y, tam, c, centro=False); Y += tam * 1.18
    return Y
ROJO = [U(f"glue-panel-button-{q}").crop((0, 0, 148, 48)) for q in ("up", "down")]
BY = .47
def boton(o, x, X, Y, w, h, tam, ap=0, k=K): pon(o, ROJO[ap], X, Y, w, h, k); tinta(o, x, X + w * .5 + ap, Y + h * BY + ap, tam, ORO, k)
def panel(ap=0, _c={}):
    "la pantalla de creación de Classic, cada pieza donde la pone el juego (ap = Aceptar apretado)"
    if ap in _c: return _c[ap]
    o = Image.new("RGBA", (W, H)); S = lambda n, X, Y, w, h, c=None: pon(o, U(n).crop(c) if c else U(n), X, Y, w, h); G = "ui-charactercreate-"; AN = W / K; q = lambda i, j: (i * 64, j * 64, i * 64 + 64, j * 64 + 64)
    # izquierda: tablero con logotipo, razas en sus estandartes, sexo, clases y cinco opciones
    S(G + "background", 25, 74, 218, 680); [S(G + "outerborder", 19, y, 224, h, c) for y, h, c in ((74, 236, (0, 0, 224, 240)), (310, 240, (0, 0, 224, 240)), (550, 210, (0, 46, 224, 256)))]; S(G + "banners", 1, 134, 256, 259); S("wow_classic-logohr", 4, 1, 258, 112, (70, 169, 437, 328))
    tinta(o, "Alianza", 79, 125, 13, ORO); tinta(o, "Horda", 179, 125, 13, ORO); luz = U("checkbuttonhilight"); luz.putalpha(luz.convert("L").point(lambda v: min(255, int(v * 1.5))))
    R = [((0, 0), (1, 0), (3, 0), (2, 0)), ((3, 1), (1, 1), (0, 1), (2, 1))]; marca = lambda X, Y: pon(o, luz, X, Y, 48, 48)
    for k in (0, 1): [S(G + "races", 61 + 94 * k, 142 + 53 * i, 48, 48, q(*c)) for i, c in enumerate(R[k])]
    marca(155, 142); tinta(o, "Orco", 179, 184, 11, ORO)
    for i in (0, 1): S(G + "iconshadow", 75 + 53 * i, 371, 64, 64); S(G + "gender", 81 + 53 * i, 377, 48, 48, q(i, 0))
    marca(81, 377); CL_ = [(55 + 52 * (i % 3), 443 + 48 * (i // 3), c) for i, c in enumerate(((0, 0), (0, 1), (2, 0), (1, 1), (3, 1)))]
    for X, Y, c in CL_: S(G + "iconshadow", X - 6, Y - 6, 64, 64); S(G + "classes", X, Y, 48, 48, (c[0] * 63.4, c[1] * 64, c[0] * 63.4 + 63, c[1] * 64 + 64))
    marca(55, 443); tinta(o, "Guerrero", 79, 485, 10, ORO)
    for i, x in enumerate(("Color de piel", "Rostro", "Peinado", "Color de pelo", "Colmillos")):
        Y = 554 + 32 * i; [S("charactercreate-labelframe", X, Y - 16, w, 64, c) for X, w, c in ((27, 25, (0, 0, 25, 64)), (52, 109, (25, 0, 103, 64)), (161, 25, (103, 0, 128, 64)))]; tinta(o, x, 106.5, Y + 13, 12, BL); S("glue-leftarrow-button-up", 169, Y, 32, 32); S("glue-rightarrow-button-up", 198, Y, 32, 32)
    boton(o, "Aleatorizar", 58, 720, 146, 30, 12)
    # derecha: facción, raza y clase, cada una con su icono en la esquina
    X = AN - 260; VERDE = (0, 255, 0)
    for Y, h, n, c, x, cu in ((20, 160, "factions", q(1, 0), "Horda", TX["FACTION_INFO_HORDE"]), (190, 260, "races", q(3, 1), "Orco", TX["RACE_INFO_ORC"]), (460, 210, "classes", q(0, 0), "Guerrero", TX["CLASS_WARRIOR"])):
        orilla(o, "textpanel-border", X, Y, 240, h, 32, (8, 4, 4, 8), (48, 13, 13, 222)); tope = Y + h - 10; tinta(o, x, X + 49, Y + 11, 16, ORO, centro=False); y = parrafo(o, cu, X + 17, Y + 31, 206, 11, BL, tope, 34)
        if n == "races": [y := parrafo(o, TX[f"ABILITY_INFO_ORC{i}"], X + 17, y + 2, 206, 10.5, ORO, tope) for i in (1, 2, 3, 4)]
        S(G + n, X - 3, Y - 8, 48, 48, c)
    boton(o, "Aceptar", AN - 210, 679, 160, 35, 14, ap); boton(o, "Volver", AN - 170, 719, 120, 30, 12); g = U("ui-rotationright-big-up"); pon(o, g.transpose(Image.FLIP_LEFT_RIGHT), 237, 718, 50, 50); pon(o, g, 268, 718, 50, 50)
    _c[ap] = o; return o
def nombre(t): L = [x for u, x in T.TEC if u <= t + 1e-3]; return L[-1] if L else ""
NG, VG = 1.9, 1.3                                                              # nombre y aviso, en su sitio pero más grandes que en el juego: se tienen que leer en un celular
def caja(im, t):
    "la cajita del nombre: abajo al centro"
    k = K * NG; o = Image.new("RGBA", (round(330 * k), round(66 * k))); orilla(o, "glue-tooltip-border", 65, 24, 200, 40, 16, (6, 5, 4, 7), (12, 12, 20, 235), k); tinta(o, "Nombre", 165, 13, 16, ORO, k); x = nombre(t); u = max([a for a, _ in T.TEC if a <= t + 1e-3], default=-9); z = 1.1 if t - u < .05 else 1
    x and tinta(o, x, 165, 43, 22 * z, BL, k)
    if (t * 2.2) % 1 < .55 or t - u < .2: a = fuente("friz", round(22 * k)).getlength(x) / 2 / k + 2 if x else 0; ImageDraw.Draw(o).rectangle([round(v * k) for v in (165 + a, 33, 166.6 + a, 53)], fill=(255, 255, 255, 255))
    im.alpha_composite(o, (int(690.7 * K - o.width / 2), int(724 * K - o.height)))
def ventana(txt, bo, ap=0, _c={}):
    "el aviso del juego: marco dorado, en el centro de la pantalla"
    if (txt, bo, ap) in _c: return _c[txt, bo, ap]
    k = K * VG; f = fuente("friz", round(24 * k)); P = txt.split(); L = [txt]
    if f.getlength(txt) > 440 * k: n = min(range(1, len(P)), key=lambda i: abs(len(" ".join(P[:i])) - len(" ".join(P[i:])))); L = [" ".join(P[:n]), " ".join(P[n:])]
    h = 34 + 30 * len(L) + (58 if bo else 22); o = Image.new("RGBA", (round(512 * k), round(h * k))); orilla(o, "ui-dialogbox-border", 0, 0, 512, h, 32, (11, 12, 12, 11), (10, 8, 10, 226), k); [tinta(o, x, 256, 38 + 30 * i, 24, ORO, k) for i, x in enumerate(L)]; bo and boton(o, "Aceptar", 146, h - 56, 220, 40, 16, ap, k)
    _c[txt, bo, ap] = o; return o
def encima(t):
    i = max(j for j in range(16) if C[j] <= t + 1e-3); im = Image.new("RGBA", (W, H))
    if i in (0, 4, 5, 7, 9, 10, 11):
        if i == 0 and t < .16: return im                                       # la pantalla aparece de golpe, ya completa
        im.paste(panel(int(any(0 <= t - e[0] + .1 < .13 for e in T.ERR) or 0 <= t - T.ACEPTA < .16)), (0, 0)); caja(im, t)
        for a, b, x, bo in [(*e, 1) for e in T.ERR] + [(*T.CREADO, 0)]:
            if a - 1e-3 <= t < b - 1e-3: v = ventana(x, bo, int(b - t < .12)); u = (t - a) / .1; e = 1.4 - .45 * u if u < 1 else .95 + .05 * min(1, (t - a - .1) / .08); v = v if abs(e - 1) < 1e-3 else v.resize((int(v.width * e), int(v.height * e)), Image.BILINEAR); im.alpha_composite(v, (int(W / 2 - v.width / 2), int(H / 2 - v.height / 2)))
        return im
    if i >= 13:
        for n, x, y, z, k in NOM:                                              # su nombre encima, como en el juego
            u = (t - k - .12) / .1 if k else 1
            if u <= 0 or (i < 15 and n not in ("Thralldos", "Thralltres")): continue
            px, py = T.pantalla(t, i, (x, y, z)); py -= {"Thrallsiete": -48, "Thrallocho": 62}.get(n, 0); e = letra(n, 58 if i == 13 else 64 if i == 14 else 48, (70, 255, 70)); v = 1.5 - .5 * min(1, u); e = e if v == 1 else e.resize((int(e.width * v), int(e.height * v)), Image.BILINEAR); py = max(e.height / 2 + 14, py)
            if e.width / 2 < px < W - e.width / 2: im.alpha_composite(e, (int(px - e.width / 2), int(py - e.height / 2)))
        return im
    return None
def sacude(f, t):
    for t0, a, d in SAC:
        k = (t - t0 + 1e-3) / d
        if 0 <= k < 1: k = a * (1 - k) ** 2; n = round((t - t0) * 30); z = 1 + k / 380; return cv2.warpAffine(f, np.float32([[z, 0, k * .5 * math.cos(n * 2.6 + 1) + W / 2 * (1 - z)], [0, z, k * math.cos(n * 3.14) + H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return f
TONO = np.array([.80 if h <= 13 else .80 + .20 * min(1, (h - 13) / 9) for h in range(256)], np.float32); GIRA = np.array([h + 4 if h <= 12 else max(h, 16) if h < 90 else h for h in range(256)], np.uint8)
def menos_rojo(f):
    "la montaña salía muy anaranjada: se le baja la fuerza solo a los rojos y naranjas (lo verde queda igual)"
    q = cv2.cvtColor(f, cv2.COLOR_RGB2HSV); q[..., 1] = (q[..., 1] * TONO[q[..., 0]]).astype(np.uint8); q[..., 0] = GIRA[q[..., 0]]; return cv2.cvtColor(q, cv2.COLOR_HSV2RGB)
def cuadro(f, t):
    f = sacude(EF(f, t), t); f = menos_rojo(f); im = encima(t)
    if t < .4: f = (f * (0 if t < .13 else .55 if .2 <= t < .26 else 1.)).astype(np.uint8)         # se prende la pantalla
    if im is not None: a = np.asarray(im); k = a[..., 3:].astype(np.uint16); f = ((a[..., :3] * k + f * (255 - k)) // 255).astype(np.uint8)
    return f
SAL = "render/escena1_borrador.mp4" if P == "_p" else "render/escena1.mp4"
def parte(k, n):
    "un pedazo del video, sin sonido"
    N = round(DUR * 30); a, b = N * k // n, N * (k + 1) // n; enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "22" if P == "_p" else "15", "-pix_fmt", "yuv420p", f"render/_e1_{k}.mp4"], stdin=subprocess.PIPE); dec = subprocess.Popen(["ffmpeg", "-v", "error", *(["-ss", f"{(a - .5) / 30:.4f}"] if a else []), "-i", f"render/e1{P}.mp4", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); f = None
    for i in range(a, b): u = dec.stdout.read(W * H * 3); f = np.frombuffer(u, np.uint8).reshape(H, W, 3) if len(u) == W * H * 3 else f; enc.stdin.write(cuadro(f, i / 30).tobytes())
    dec.kill(); enc.stdin.close(); enc.wait()
def main(n=4):
    q = [subprocess.Popen([sys.executable, "post_1.py", P or "-", "parte", str(k), str(n)]) for k in range(n)]; assert not any([p.wait() for p in q]); open("render/_e1.txt", "w").write("".join(f"file '_e1_{k}.mp4'\n" for k in range(n)))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "render/_e1.txt", "-i", "audio/mezcla1.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", SAL], check=True); print(SAL, round(DUR * 30), "cuadros")
if __name__ == "__main__":
    if VE: o = [cv2.resize(cuadro(np.full((H, W, 3), 90, np.uint8), float(t)), (640, 360)) for t in TV]; o += [o[0] * 0] * (-len(o) % 3); Image.fromarray(np.vstack([np.hstack(o[i:i + 3]) for i in range(0, len(o), 3)])).save("previews/ver.jpg")
    elif TV[:1] == ["parte"]: parte(int(TV[1]), int(TV[2]))
    else: main()
