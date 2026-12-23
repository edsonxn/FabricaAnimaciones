# -*- coding: utf-8 -*-
"""Hoja de contacto de las arenas del kit: una vista aérea y una a ras por arena (SIEMPRE dentro de turno.py).
    python nucleo/atlas3d/arenas_hoja.py [clave ...] [--solo-hoja]     → videos/_kit_atlas3d/arenas/<clave>_{aerea,ras}.jpg + hoja_arenas.jpg"""
import glob, json, os, shutil, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from arenas import ARENAS, Arena, MODULOS, RAIZ
from PIL import Image, ImageDraw, ImageFont
SAL = RAIZ + "/videos/_kit_atlas3d/arenas"; TMP = SAL + "/_tmp"


# lo que cambia la foto de la hoja (no el kit): aérea = [distancia yd, inclinación], ras = [giro, distancia yd]
AEREA = dict(nagrand=[70, 58], filospada=[90, 62], carniceria=[150, 45], mugambala=[85, 55], robodromo=[105, 48])
RAS = dict(maldraxxus=[330, 34], tolviron=[70, 26], carniceria=[250, 50])


def toma(k):
    A = Arena(k); d = A.d; cx, cz = d["centro"]; g = 225; L, inc = AEREA.get(k, [95, 42]); gr, cerca = RAS.get(k, [250, 32])
    capas = [A.mundo()]
    if d.get("busca"):
        capas.append(A.luces(max=8, radio=80))
    capas += [dict(tipo="ambiente", cielo=dict(arriba="#1b2c4a", abajo="#a9b6c4", nubes=True)),
              dict(tipo="pro", muestras=8, ao=.65, aoRadio=.35, color=dict(exposicion=1.25, sat=1.05, contraste=1.06, vineta=.2), bloom=dict(k=.4, umbral=.88))]
    cam = [A.cam(0, cx, cz, L, inc, g, 40), A.cam(1, cx, cz, L, inc, g, 40), A.cam(1.01, cx, cz, cerca, 13, gr, 46), A.cam(2, cx, cz, cerca, 13, gr, 46)]
    return dict(ancho=1280, alto=720, fps=30, de=0, a=2, calidad="aaa", modulos=MODULOS, nearAuto=True, near=.05, arena=True, relleno=.45, contorno=.3, luz=1.7, fondo="#8fa0b4",
                sol=[-60, 48, -40], sombra=dict(min=5), capas=capas, camara=cam)


def hoja():
    F = lambda n: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", n)
    ks = [k for k in ARENAS if os.path.exists(f"{SAL}/{k}_aerea.jpg")]; W, H, C = 480, 270, 2
    im = Image.new("RGB", (C * (2 * W + 12), ((len(ks) + C - 1) // C) * (H + 40)), "#14161b"); d = ImageDraw.Draw(im)
    for i, k in enumerate(ks):
        x, y = (i % C) * (2 * W + 12), (i // C) * (H + 40)
        d.text((x + 8, y + 7), f"{ARENAS[k].get('nombre', k)}  ·  {k}", font=F(21), fill="#ffe9a0")
        for j, v in enumerate(("aerea", "ras")):
            im.paste(Image.open(f"{SAL}/{k}_{v}.jpg").resize((W, H), Image.LANCZOS), (x + j * W, y + 38))
    im.save(SAL + "/hoja_arenas.jpg", quality=88); print("hoja", len(ks), "arenas", im.size)


if __name__ == "__main__":
    os.makedirs(SAL, exist_ok=True); ks = [a for a in sys.argv[1:] if not a.startswith("--")] or list(ARENAS)
    for k in ks if "--solo-hoja" not in sys.argv else []:
        D = f"{TMP}/{k}"; shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
        json.dump(toma(k), open(D + "/toma.json", "w", encoding="utf-8"), ensure_ascii=False)
        r = subprocess.run([sys.executable, AQUI + "/render.py", D + "/toma.json", D, "--cuadros", "0.5", "1.5"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        open(D + "/log.txt", "w", encoding="utf-8").write(r.stdout + r.stderr); js = sorted(glob.glob(D + "/a3d_*.jpg"))
        if len(js) == 2:
            for j, v in zip(js, ("aerea", "ras")):
                shutil.copy(j, f"{SAL}/{k}_{v}.jpg")
            print(k, "ok", flush=True)
        else:
            print(k, "FALLÓ", (r.stdout + r.stderr)[-400:], flush=True)
    hoja()
