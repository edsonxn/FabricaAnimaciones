# Hoja de prueba de la ronda de promesas 2 (15-dic noche): un cuadro 3D por promesa corregida, en su segundo LOCAL.
# Correr dentro de la fila:  python nucleo/atlas3d/turno.py --yo fo_lugares_perturbadores "python -X utf8 videos/fo_lugares_perturbadores/atlas/_prueba_promesas.py"
import os, subprocess, sys, glob
from PIL import Image, ImageDraw, ImageFont

R = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(R, "..", "..", ".."))
DEST = os.path.join(R, "_prueba", "promesas2")
PED = {
    "T2": [14.0, 16.6, 18.6],
    "T3": [3.8, 25.9],
    "T4": [0.4, 13.6, 14.2, 15.5],
    "T5": [0.4],
    "T7": [25.0, 26.2],
    "T9": [0.4, 30.9, 32.2, 33.4],
    "T10": [4.9, 5.6, 6.5, 14.8, 21.5, 22.6, 27.1],
    "T11": [0.4, 37.8, 38.6],
}
solo = sys.argv[1:]
os.makedirs(DEST, exist_ok=True)
for tm, ts in PED.items():
    if solo and tm not in solo:
        continue
    subprocess.run([sys.executable, "-X", "utf8", os.path.join(RAIZ, "nucleo", "atlas3d", "render.py"),
                    os.path.join(R, "tomas", tm + ".json"), DEST, "--cuadros", *map(str, ts)], check=True, cwd=RAIZ)
# hoja 640x360 por cuadro, 4 columnas
fs = []
for tm, ts in PED.items():
    for t in ts:
        f = os.path.join(DEST, f"a3d_{tm}_{t:05.2f}.jpg")
        if os.path.exists(f):
            fs.append((f"{tm} {t:.1f}s", f))
cols = 4
H = Image.new("RGB", (640 * cols, 360 * ((len(fs) + cols - 1) // cols)), "black")
try:
    fu = ImageFont.truetype("arialbd.ttf", 30)
except OSError:
    fu = ImageFont.load_default()
for i, (et, f) in enumerate(fs):
    im = Image.open(f).convert("RGB").resize((640, 360))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 200, 40], fill="black")
    d.text((8, 4), et, fill="yellow", font=fu)
    H.paste(im, ((i % cols) * 640, (i // cols) * 360))
sal = os.path.join(R, "_prueba", "hoja_promesas2.jpg")
H.save(sal, quality=85)
print("HOJA", sal, len(fs))
