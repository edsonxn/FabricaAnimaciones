"""la «captura de 2010» de T10: el prado de noche de la propia escena, sin nadie, con marco claro. Usa el cuadro 8.60 sacado con `tomas.py T10 --foto`."""
import os, sys
from PIL import Image, ImageOps
A = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(A, "voxel", "foto_zet_base.png")                    # base guardada una vez: el cuadro normal de T10 ya trae la foto puesta
if "--base" in sys.argv: Image.open(os.path.join(A, "..", "previews", "atlas", "T10", "a3d_T10_08.60.jpg")).save(B)
im = Image.open(B)
w, h = im.size
im = im.crop((int(w * .175), int(h * .09), int(w * .755), int(h * .735))).resize((308, 188), Image.LANCZOS)
im = Image.blend(im.convert("L").convert("RGB"), im, .55).point(lambda v: min(255, int(v * 1.6 + 8)))                  # la noche de la foto se lee
ImageOps.expand(im, 6, "#e9e4d4").save(os.path.join(A, "voxel", "foto_zet.png")); print("foto_zet.png")
