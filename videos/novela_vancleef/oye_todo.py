"""python oye_todo.py → salida/voces_capitulo.mp4: el capítulo completo en puras voces, con quién habla y qué dice, para que Edson lo oiga de corrido.
Usa audio/voz_n + _voz_n.json + _tiempos_n.json (arma_dialogo.py). Las pausas de acción de más de 2.5 s se acortan a 1.4 s y se cuenta qué pasa."""
import json, os, re, subprocess, tempfile
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A); from libreto import E, QUIEN
V = json.load(open("_voz_n.json")); T = json.load(open("_tiempos_n.json"))["voz"]; SR = 48000; S = tempfile.mkdtemp()
F = lambda n: ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", n); A_, C, t, k = [], [], 0., 0
TIT = dict(sopa="La sopa", asamblea="La asamblea", cien="Hasta cien", obra="El barco en obra", carta="La carta", despedida="La despedida", encargo="El encargo", escolta="El camino a las Minas",
           cena="La última cena", canon="El ataque", ropero="El ropero", papi="El camarote", camino="El camino", cocina="La cocina", tomas="Tomás", sopa2="Otra vez la sopa")
def tarjeta(d, esc, quien="", txt="", nota=""):
    global k
    im = Image.new("RGB", (1280, 720), (18, 16, 20)); g = ImageDraw.Draw(im); g.text((60, 44), esc, font=F(34), fill=(244, 196, 92)); y = 230
    for s, tam, col in ((quien, 40, (255, 120, 90)), (txt, 48, "white"), (nota, 34, (170, 190, 210))):
        l = ""
        for w in s.split():
            if g.textlength(l + w, font=F(tam)) > 1150: g.text((60, y), l, font=F(tam), fill=col); y += int(tam * 1.3); l = ""
            l += w + " "
        if l: g.text((60, y), l, font=F(tam), fill=col); y += int(tam * 1.6)
    im.save(f"{S}/{k:03d}.png"); C.append((k, d)); k += 1
def pon(y): A_.append(y.astype(np.float32))
def nada(d): pon(np.zeros(int(d * SR)))
for n, (e, D) in enumerate(E.items(), 1):
    L = [l for l in D["lineas"] if l[0] in T]
    if not L: print("sin voces:", e); continue
    esc = f"{n}. {TIT.get(e, e)}"; tarjeta(1.6, esc); nada(1.6)
    for i, l in enumerate(L):
        y, _ = sf.read(f"audio/voz_n/{l[0]}.wav"); d = len(y) / SR; h = T[L[i + 1][0]] - T[l[0]] - d if i < len(L) - 1 else .8; h = 1.4 if h > 2.5 else max(0, h)
        txt = re.sub(r"\[.*?\]\s*|\s*★", "", l[2]); q = QUIEN.get(l[1], l[1]).split(" (")[0]; nota = l[4] if len(l) > 4 else ""
        tarjeta(d if nota and h >= .8 else d + h, esc, q, txt)
        if nota and h >= .8: tarjeta(h, esc, "", "", nota)
        pon(y); nada(h)
y = np.concatenate(A_); sf.write(S + "/a.wav", y, SR)
open(S + "/l.txt", "w").write("".join(f"file '{i:03d}.png'\nduration {d:.4f}\n" for i, d in C) + f"file '{C[-1][0]:03d}.png'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", S + "/l.txt", "-i", S + "/a.wav", "-vf", "fps=15,format=yuv420p", "-af", "loudnorm=I=-16:TP=-1.5", "-c:v", "libx264", "-preset", "veryfast",
                "-tune", "stillimage", "-crf", "27", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", "salida/voces_capitulo.mp4"], check=True)
print("%d:%02d · %.1f MB · tarjetas %.1f s, audio %.1f s" % (len(y) / SR // 60, len(y) / SR % 60, os.path.getsize("salida/voces_capitulo.mp4") / 1e6, sum(d for _, d in C), len(y) / SR))
