# -*- coding: utf-8 -*-
"""Escena `tape` de fls_fricks: corta la grabación de EQMS a la narración y TAPA los nombres de jugadores
(etiquetas detectadas por su barra de vida, chat, cabecera del inventario). Deja medios/scene-NNN.mp4 y medios/cinta_049.mp4.
  python cinta.py            todas · python cinta.py 052 057   solo esas"""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import cv2
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(AQ, "_fuentes", "eqms_kadpaTqgXf4.mp4")
W, H, FPS = 1920, 1080, 30
# la grabación trae franjas negras propias: solo hay imagen de y=38 a y=1020
TODO, DER = (87, 39, 1744), (480, 39, 1000)
VALOR, DOS, DIAL = (0, 511, 700), (0, 345, 990), (640, 215, 640)
CHAT = (0, 749, 480)
# escena: [(t de salida donde empieza, segundo fuente a, b, encuadre inicial, encuadre final, chat)]   chat: bajo | alto | guardias
P = {
    "cinta_049": (386.0, 390.33, [(386.0, 52.6, 56.6, TODO, TODO, "alto")]),
    "scene-050": (390.03, 398.89, [(390.03, 55.2, 60.0, TODO, (0, 39, 1500), "bajo"), (394.6, 61.0, 64.0, (0, 39, 1500), (0, 39, 1200), "bajo")]),
    "scene-051": (398.59, 409.36, [(398.59, 64.0, 67.6, (0, 39, 1000), (0, 39, 1000), "bajo"), (402.7, 67.6, 70.2, (0, 39, 1000), VALOR, "bajo")]),
    "scene-052": (409.06, 414.73, [(409.06, 70.2, 71.6, VALOR, VALOR, "bajo"), (411.75, 71.6, 74.6, VALOR, VALOR, "bajo")]),
    "scene-053": (414.43, 425.79, [(414.43, 74.65, 76.2, VALOR, VALOR, "bajo"), (416.2, 90.0, 98.0, DOS, DOS, "bajo"), (418.6, 100.0, 109.0, DOS, DOS, "bajo"),
                                   (420.9, 114.0, 119.0, DOS, DOS, "bajo")]),
    "scene-054": (425.49, 431.27, [(425.49, 119.0, 126.0, DOS, DOS, "bajo")]),
    "scene-055": (430.97, 439.37, [(430.97, 126.0, 134.0, DOS, DOS, "bajo"), (436.5, 203.6, 206.5, DIAL, DIAL, "bajo")]),
    "scene-056": (439.07, 447.57, [(439.07, 234.0, 238.0, DIAL, DIAL, "bajo"), (443.4, 57.0, 61.6, DER, DER, "bajo")]),
    "scene-057": (447.27, 456.32, [(447.27, 380.0, 384.0, TODO, TODO, "bajo"), (451.25, 395.6, 398.4, TODO, CHAT, "guardias")]),
    "scene-058": (456.02, 462.46, [(456.02, 398.4, 398.5, CHAT, (0, 771, 440), "guardias"), (459.6, 1399.0, 1402.2, TODO, TODO, "alto")]),
    "scene-059": (462.16, 469.22, [(462.16, 1418.0, 1421.0, TODO, TODO, "alto"), (464.9, 114.6, 119.0, DOS, VALOR, "bajo")]),
}


def beis(f, x0, x1, y0=868, y1=890):
    """¿Hay un panel de banco abierto en esa franja? (pergamino claro al pie)"""
    z = f[y0:y1, x0:x1].reshape(-1, 3).mean(0)
    return z[2] > 150 and z[2] > z[0] + 25


def menu(f):
    """¿Está abierto el menú de pestañas del cofre izquierdo? Tiene pestañas con nombre de jugador."""
    z = f[180:640, 60:420].astype(int)
    return ((z[..., 2] > 235) & (z[..., 1] > 215) & (z[..., 0] > 160) & (z[..., 0] < 205)).mean() > .4


def etiquetas(f):
    """Cajas (x0,y0,x1,y1) de los nombres: encima de cada barra de vida verde o amarilla de ~68 px."""
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (22, 110, 110), (75, 255, 255))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((1, 9), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 30), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(m)
    izq = 1010 if beis(f, 540, 960, 845, 858) else 505          # dos paneles abiertos: los objetos no son etiquetas
    r = []
    for x, y, w, h, a in st[1:n]:
        if 34 <= w <= 110 and 2 <= h <= 16 and izq < x + w / 2 < 1480:
            r.append((int(x - 58), int(y - 54), int(x + max(w, 68) + 58), int(y + 14)))
    return r


def tapa(f, c):
    x0, y0, x1, y1 = max(0, c[0]), max(0, c[1]), min(W, c[2]), min(H, c[3])
    if x1 - x0 < 4 or y1 - y0 < 4:
        return
    z = f[y0:y1, x0:x1]
    p = cv2.resize(cv2.resize(z, (max(1, (x1 - x0) // 26), max(1, (y1 - y0) // 26)), interpolation=cv2.INTER_AREA), (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
    m = np.zeros(z.shape[:2], np.float32)
    cv2.rectangle(m, (6, 6), (x1 - x0 - 7, y1 - y0 - 7), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
    f[y0:y1, x0:x1] = (z * (1 - m) + p * m).astype(np.uint8)


FIJAS = {"bajo": [(0, 906, 485, 1080)], "alto": [(0, 690, 500, 1080)],
         # chat abierto a los 395-399 s: se dejan limpias SOLO las líneas de los guardias
         "guardias": [(0, 690, 500, 846), (0, 871, 500, 921), (0, 948, 500, 1080)]}


def haz(k):
    t0, t1, segs = P[k]
    dst = os.path.join(AQ, "medios", k + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
    fin = [s[0] for s in segs[1:]] + [t1]
    for (ini, a, b, e0, e1, chat), hasta in zip(segs, fin):
        n = max(1, round((hasta - ini) * FPS))
        i0, i1 = int(a * FPS) - 6, int(b * FPS) + 7
        # ffmpeg y no cv2: el salto de OpenCV cayó 4 s fuera en una pasada (26-dic)
        lee = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{i0 / FPS:.4f}", "-i", SRC, "-frames:v", str(i1 - i0), "-f", "rawvideo",
                                "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        fr, cj = [], []
        for _ in range(i1 - i0):
            z = lee.stdout.read(W * H * 3)
            if len(z) < W * H * 3:
                break
            f = np.frombuffer(z, np.uint8).reshape(H, W, 3)
            cj.append(etiquetas(f)); fr.append(cv2.imencode(".jpg", f, [1, 96])[1])
        lee.wait()
        assert len(fr) >= i1 - i0 - 2, (k, a, len(fr))
        # la grabación es de noche: los tramos oscuros se aclaran con una gamma fija por tramo (v2, 26-dic)
        med = np.mean([cv2.cvtColor(cv2.imdecode(fr[j], cv2.IMREAD_REDUCED_COLOR_8), cv2.COLOR_BGR2GRAY).mean() for j in range(6, len(fr), 15)])
        g = min(1.6, max(1.0, np.log(med / 255) / np.log(84 / 255)))
        lut = (np.power(np.arange(256) / 255., 1 / g) * 255).astype(np.uint8)
        for q in range(n):
            u = q / max(1, n - 1)
            j = min(len(fr) - 1, 6 + int(round((b - a) * FPS * u)))
            f = cv2.imdecode(fr[j], 1)
            for c in {c for g in cj[max(0, j - 6):j + 7] for c in g}:
                tapa(f, c)
            for c in FIJAS[chat if chat == "guardias" else ("bajo" if beis(f, 40, 440) else "alto")]:
                tapa(f, c)
            if menu(f):
                for c in ((74, 302, 232, 336), (74, 518, 232, 608)):
                    tapa(f, c)
            # «<jugador>'s» encima de Inventory y de Army Crate: se borra entero con el fondo del panel (la mancha dejaba asomar medio nombre)
            z = np.zeros((90, W), np.uint8)
            if f[62:80, 1810:1870].reshape(-1, 3).mean(0)[2] > 150:
                z[37:59, 1626:1796] = 255
            if a > 200 and f[600:680, 60:420].reshape(-1, 3).mean(0)[2] > 150:
                z[37:59, 112:335] = 255
            if z.any():
                f[:90] = cv2.inpaint(f[:90], z, 5, cv2.INPAINT_TELEA)
            f = cv2.LUT(f, lut)          # después de tapar: beis() y menu() miran los colores originales
            s = min(1.0, u * 1.5); s = s * s * (3 - 2 * s)
            x, y, w = (e0[m] + (e1[m] - e0[m]) * s for m in range(3))
            z = W / w
            ff.stdin.write(cv2.warpAffine(f, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).tobytes())
    ff.stdin.close(); ff.wait()
    return k, round(t1 - t0, 2)


if __name__ == "__main__":
    ar = [a for a in sys.argv[1:] if a[0] != "-"]
    ks = [k for k in P if not ar or any(k.endswith(a) for a in ar)]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(haz, ks):
            print("ok", *r, flush=True)
    fu_p = os.path.join(AQ, "fuentes.json")
    fu = json.load(open(fu_p, encoding="utf-8")) if os.path.exists(fu_p) else {"_busquedas": {}}
    for k in ks:
        if k.startswith("scene"):
            fu[k] = dict(video="kadpaTqgXf4", desde=P[k][2][0][1], titulo="Grabación pública del robo a EQMS (nombres tapados)", canal="", q="")
    if "--fuentes" in sys.argv:      # aparte: `bajar` escribe el mismo archivo
        json.dump(fu, open(fu_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
