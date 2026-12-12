# Compone miniatura por idioma: fondo Flow (16:9 → 1280x720) + Link niño oficial con contorno negro (receta en prompt_miniatura.md).
import sys
from PIL import Image, ImageFilter
lang = sys.argv[1]
f = Image.open(f"miniatura_ing/flow_{lang}.jpg").convert("RGB")
w, h = f.size; nh = round(w * 9 / 16)
if nh <= h:
    t = (h - nh) // 2; f = f.crop((0, t, w, t + nh))
else:
    nw = round(h * 16 / 9); l = (w - nw) // 2; f = f.crop((l, 0, l + nw, h))
f = f.resize((1280, 720), Image.LANCZOS)
L = Image.open("pegatinas/link_nino.png").convert("RGBA")
L = L.resize((round(L.width * 600 / L.height), 600), Image.LANCZOS)
a = L.split()[3]
pad = 12
A = Image.new("L", (L.width + 2 * pad, L.height + 2 * pad), 0); A.paste(a, (pad, pad))
borde = A.filter(ImageFilter.MaxFilter(11))
negro = Image.new("RGBA", A.size, (0, 0, 0, 255)); negro.putalpha(borde)
lienzo = f.convert("RGBA")
lienzo.alpha_composite(negro, (40 - pad, 130 - pad))
lienzo.alpha_composite(L, (40, 130))
lienzo.convert("RGB").save(f"salida/miniatura_{lang}.jpg", quality=92)
print("ok", lang)
