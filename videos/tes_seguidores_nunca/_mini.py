"""Baja una miniatura de Flow (URL firmada) y la deja a 1280x720 en salida/. Uso: python _mini.py <url> <salida.jpg>"""
import io, os, sys, urllib.request
from PIL import Image
url, dst = sys.argv[1], sys.argv[2]
im = Image.open(io.BytesIO(urllib.request.urlopen(url).read())).convert("RGB")
w, h = im.size; th = int(w * 9 / 16)
if th <= h:
    im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
im.resize((1280, 720), Image.LANCZOS).save(dst, quality=92)
im.resize((640, 360), Image.LANCZOS).save(os.path.join("previews", "_" + os.path.basename(dst)), quality=85)
print(dst, os.path.getsize(dst))
