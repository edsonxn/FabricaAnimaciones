"""Miniatura PROVISIONAL por código (publicacion.md punto 8): Flow rechazó 4 intentos por «políticas» el 9-dic-2026
(Nano Banana 2.1 y 3, con y sin artes oficiales). Se cambia por la de Flow con `yt aplicar` antes de publicarse."""
import os, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
W, H = 1280, 720
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.0", "-i", "medios/scene-058.mp4", "-frames:v", "1",
                "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-q:v", "2", "previews/_mini_fondo.jpg"])
fondo = Image.open("previews/_mini_fondo.jpg").convert("RGB")
fondo = fondo.resize((int(W * 1.18), int(H * 1.18)), Image.LANCZOS).crop((int(W * .09), int(H * .09), int(W * .09) + W, int(H * .09) + H))  # fuera el «P1» de la esquina
fondo = fondo.filter(ImageFilter.GaussianBlur(2))
tinte = Image.new("RGB", (W, H), (60, 20, 90))
im = Image.blend(fondo, tinte, .35).convert("RGBA")


def pega(ruta, alto, x, y, giro=0):
    p = Image.open(ruta).convert("RGBA")
    p = p.resize((int(p.width * alto / p.height), alto), Image.LANCZOS).rotate(giro, expand=True, resample=Image.BICUBIC)
    sombra = Image.new("RGBA", p.size, (0, 0, 0, 0))
    sombra.putalpha(p.getchannel("A").point(lambda a: int(a * .6)))
    im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(10)), (x + 10, y + 14))
    im.alpha_composite(p, (x, y))


pega("pegatinas/big_boo.png", 470, 760, 170)
pega("pegatinas/mario.png", 560, -30, 160, giro=4)

# la llave del HUD (la misma del video), grande y brillando
import sys
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_mario64 as M
llave = M._pixeles(M._LLAVE, 300, (255, 205, 40))
brillo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(brillo).ellipse((470, 200, 830, 560), fill=(255, 220, 80, 150))
im.alpha_composite(brillo.filter(ImageFilter.GaussianBlur(60)))
lx, ly = 650 - llave.width // 2, 380 - llave.height // 2
im.alpha_composite(llave, (lx, ly))

# sello BORRADO
fs = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 74)
s = Image.new("RGBA", (420, 130), (0, 0, 0, 0))
ds = ImageDraw.Draw(s)
ds.rounded_rectangle((6, 6, 414, 124), 14, outline=(230, 30, 40, 255), width=9)
ds.text((210, 66), "BORRADO", font=fs, fill=(230, 30, 40, 255), anchor="mm")
s = s.rotate(-14, expand=True, resample=Image.BICUBIC)
im.alpha_composite(s, (650 - s.width // 2, 400 - s.height // 2))

# título
ft = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 150)
d = ImageDraw.Draw(im)
d.text((W // 2, 92), "LO BORRARON", font=ft, fill=(255, 214, 0), anchor="mm", stroke_width=12, stroke_fill=(0, 0, 0))
fp = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 46)
tw = d.textlength("MARIO 64", font=fp)
d.rounded_rectangle((W - tw - 90, H - 110, W - 30, H - 36), 37, fill=(220, 30, 30), outline=(0, 0, 0), width=5)
d.text((W - 60 - tw / 2, H - 73), "MARIO 64", font=fp, fill="white", anchor="mm")
os.makedirs("salida", exist_ok=True)
im.convert("RGB").save("salida/miniatura.jpg", quality=92)
os.remove("previews/_mini_fondo.jpg")
print("salida/miniatura.jpg")
