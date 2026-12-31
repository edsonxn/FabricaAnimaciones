"""Video para oír el reparto: cara, nombre y texto de cada voz → salida/voces_para_oir.mp4"""
import os, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from libreto import E
from audicion import CAND
A = os.path.dirname(os.path.abspath(__file__)); D = tempfile.mkdtemp(); H = Image.open(A + "/previews/reparto_p1.jpg").convert("RGB")
TXT = {l[0]: re.sub(r"\s+", " ", re.sub(r"\[.*?\]", "", l[2])).replace("★", "").strip() for e in E.values() for l in e["lineas"]}
QN = {l[0]: l[1] for e in E.values() for l in e["lineas"]}
cara = lambda c, f: H.crop((3 + 236 * c, 3 + 268 * f, 233 + 236 * c, 233 + 268 * f))
def larga(q, n=1):          # la línea más larga del personaje en la parte 1 (≤ 110 letras)
    ids = [i for i in TXT if QN[i] == q and os.path.exists(f"{A}/audio/voz/{i}.wav") and len(TXT[i]) <= 110]; return sorted(ids, key=lambda i: -len(TXT[i]))[:n]
S = []
nina = ["j5", "c12", "d8" if QN.get("d8") == "nina" else "c14"]
for k, (n, t) in enumerate([("fruna", "Opción 1 · traviesa"), ("gaby2", "Opción 2 · tierna"), ("leo", "Opción 3 · más infantil"), ("gaby", "Opción 4 · tímida")]):
    for i in nina:
        f = f"{A}/audio/casting/{i}_{n}_1.mp3"
        if os.path.exists(f): S.append((f, "VANESSA NIÑA", t, TXT[i], cara(4, 0)))
for q, nom, c in [("edwin", "EDWIN VANCLEEF", (3, 0)), ("marda", "MARDA", (2, 0)), ("hope", "HOPE", (0, 0)), ("nuevo", "NUEVO, EL TRAIDOR", (7, 0)), ("mam", "DON MAMPORRO", None), ("verde", "VERDETEZ", (6, 0)), ("tomas", "TOMÁS", (0, 1)),
                  ("gryan", "GRYAN", (2, 1)), ("sombra", "SOMBRA (EUSTAQUIO)", (3, 1)), ("olmo", "OLMO", (4, 1)), ("ines", "INÉS", (6, 1)), ("fen", "FENDREL", (7, 1))]:
    for i in larga(q, 2 if q in ("edwin", "nuevo") else 1): S.append((f"{A}/audio/voz/{i}.wav", nom, "", TXT[i], cara(*c) if c else None))
F = lambda n, s: ImageFont.truetype(f"C:/Windows/Fonts/{n}", s)
def clip(a):
    k, (aud, nom, op, txt, im) = a; L = Image.new("RGB", (1280, 720), (20, 21, 26)); d = ImageDraw.Draw(L)
    if im: L.paste(im.resize((520, 520), Image.LANCZOS), (60, 100))
    else: d.rectangle((60, 100, 580, 620), fill=(38, 40, 48)); d.text((320, 360), "falta su imagen", font=F("segoeui.ttf", 40), fill=(200, 200, 205), anchor="mm")
    y = 150; d.text((630, y), nom, font=F("segoeuib.ttf", 50), fill=(255, 214, 120)); y += 78
    if op: d.text((630, y), op, font=F("segoeuib.ttf", 40), fill=(255, 255, 255)); y += 72
    f = F("segoeui.ttf", 38); lin = ""
    for w in txt.split() + [None]:
        if w is None or d.textlength(lin + " " + w, font=f) > 590: d.text((630, y), lin.strip(), font=f, fill=(225, 226, 230)); y += 52; lin = ""
        if w: lin += " " + w
    p, o = f"{D}/{k:02d}.png", f"{D}/{k:02d}.mp4"; L.save(p)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "25", "-i", p, "-i", aud, "-af", "adelay=300:all=1,loudnorm=I=-17:TP=-2,apad=pad_dur=0.6", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "160k", "-shortest", o], check=True); return o
with ThreadPoolExecutor(4) as ex: O = list(ex.map(clip, enumerate(S)))
open(D + "/l.txt", "w").write("\n".join(f"file '{o}'" for o in O).replace("\\", "/"))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", D + "/l.txt", "-c", "copy", "-movflags", "+faststart", A + "/salida/voces_para_oir.mp4"], check=True)
for s in S: print(s[1], s[2], "|", s[3])
