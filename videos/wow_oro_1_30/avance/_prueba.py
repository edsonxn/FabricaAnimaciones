import os, sys; sys.path[:0] = [".", "../../nucleo"]
from PIL import Image
import mg_atlas as A
_D = os.getcwd(); s = open("efectos.py", encoding="utf8").read()
exec(s[s.index("_ARTE ="):s.index("_AV = ")]); exec(s[s.index("def _ficha_canal"):s.index("_tb = T(\"Estrenamos")])
import subprocess
subprocess.run("ffmpeg -v error -y -ss 31 -i ../novela_ermitano/render/plaza.mp4 -frames:v 1 avance/_f1.png && ffmpeg -v error -y -ss 45 -i ../novela_ermitano/render/choza2.mp4 -frames:v 1 avance/_f2.png", shell=True)
f1, f2 = (Image.open(f"avance/_f{i}.png").convert("RGBA") for i in (1, 2)); h = Image.new("RGB", (1920, 1080))
for i, (b, g) in enumerate([(f1, lambda im: _canal(im, .2, 8)), (f1, lambda im: _canal(im, .45, 8)), (f1, lambda im: (_canal(im, 3.4, 8), A.sello(im, 1, (960, 200), texto="ENLACE EN LA DESCRIPCIÓN", dur=3, color=(176, 128, 30), giro=-3, tam=.9), A.sello(im, 1, (960, 330), texto="¿PARA QUIÉN ERAN?", dur=2.4, giro=3, tam=.9))), (f2, lambda im: _marca(im, 5, 44))]):
    c = Image.new("RGBA", (1920, 1080)); g(c); x = b.copy(); x.alpha_composite(c); h.paste(x.convert("RGB").resize((960, 540)), (i % 2 * 960, i // 2 * 540))
h.save("avance/_prueba.jpg")
