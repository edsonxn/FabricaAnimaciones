"""Muestra de las voces diseñadas: cara, letra de la versión y carácter → salida/voces_nuevas.mp4 (720p)"""
import os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
import librosa, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); D = tempfile.mkdtemp(); H = Image.open(A + "/previews/reparto_p1.jpg").convert("RGB")
P = [("CAPITÁN VERDETEZ", (6, 0), "Goblin tacaño y tramposo: chillón, nasal y rasposo", ["verde_1", "verde_3", "verde2_1", "verde2_3"]),
     ("DON MAMPORRO", (5, 0), "Tauren enorme que lee la lista como notario", ["mam_3", "mam_1"]), ("EDWIN VANCLEEF", (3, 0), "Albañil hecho líder: ronco, orgulloso, dolido", ["edwin_1", "edwin_2"]),
     ("NUEVO, EL TRAIDOR", (7, 0), "Flaco, nervioso, cargado de culpa", ["nuevo_3", "nuevo_2"]), ("MARDA", (2, 0), "Guerrera de taberna: rasposa y presumida", ["marda_2", "marda_3"]),
     ("HOPE", (0, 0), "Amable y demasiado tranquila", ["hope_2", "hope_3"]), ("GRYAN", (2, 1), "Capitán viejo, cansado y sin presupuesto", ["gryan_3", "gryan_1"]),
     ("SOMBRA (EUSTAQUIO)", (3, 1), "Quiere sonar misterioso y no le sale", ["sombra_3", "sombra_2"]), ("OLMO", (4, 1), "Cazador de rancho, noble y lento", ["olmo_3", "olmo_2"]),
     ("INÉS", (6, 1), "Sacerdotisa harta, como enfermera de noche", ["ines_1", "ines_3"]), ("FENDREL", (7, 1), "Mago viejito, feliz con su pan", ["fen_3", "fen_1"]), ("TOMÁS", (0, 1), "Gordito alegre y platicador", ["tomas_3", "tomas_2"])]
F = lambda n, s: ImageFont.truetype(f"C:/Windows/Fonts/{n}", s)
def clip(a):
    k, nom, c, car, let, v = a; L = Image.new("RGB", (1280, 720), (20, 21, 26)); d = ImageDraw.Draw(L); im = H.crop((3 + 236 * c[0], 3 + 268 * c[1], 233 + 236 * c[0], 233 + 268 * c[1])); L.paste(im.resize((520, 520), Image.LANCZOS), (60, 100))
    if nom == "DON MAMPORRO" and max(im.convert("L").getextrema()) - 0 and im.convert("L").resize((1, 1)).getpixel((0, 0)) < 35: d.rectangle((60, 100, 580, 620), fill=(38, 40, 48)); d.text((320, 360), "falta su imagen", font=F("segoeui.ttf", 40), fill=(200, 200, 205), anchor="mm")
    d.text((630, 150), nom, font=F("segoeuib.ttf", 48), fill=(255, 214, 120)); y = 225
    lin = ""; f = F("segoeui.ttf", 36)
    for w in car.split() + [None]:
        if w is None or d.textlength(lin + " " + w, font=f) > 590: d.text((630, y), lin.strip(), font=f, fill=(225, 226, 230)); y += 48; lin = ""
        if w: lin += " " + w
    d.rounded_rectangle((630, 420, 790, 580), 24, fill=(255, 214, 120)); d.text((710, 500), let, font=F("segoeuib.ttf", 120), fill=(20, 21, 26), anchor="mm")
    y, sr = librosa.load(f"{A}/audio/diseno/{v}.mp3", sr=44100); y, _ = librosa.effects.trim(y, top_db=38); z = librosa.effects.split(y, top_db=32, frame_length=2048, hop_length=512)
    fin = next((b for i, (_, b) in enumerate(z) if b > 5 * sr and (i == len(z) - 1 or z[i + 1][0] - b > .18 * sr)), len(y)); w, p, o = f"{D}/{k}.wav", f"{D}/{k}.png", f"{D}/{k:02d}.mp4"; sf.write(w, y[:min(len(y), fin + 3000)], sr); L.save(p)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "25", "-i", p, "-i", w, "-af", "adelay=250:all=1,loudnorm=I=-17:TP=-2,apad=pad_dur=0.5", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "160k", "-shortest", o], check=True); return o, round(fin / sr, 1)
S = [(n, c, car, "ABCD"[i], v) for n, c, car, V in P for i, v in enumerate(V)]
with ThreadPoolExecutor(4) as ex: O = list(ex.map(clip, [(k, *s) for k, s in enumerate(S)]))
open(D + "/l.txt", "w").write("\n".join(f"file '{o}'" for o, _ in O).replace("\\", "/"))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", D + "/l.txt", "-c", "copy", "-movflags", "+faststart", A + "/salida/voces_nuevas.mp4"], check=True)
print([(s[4], o[1]) for s, o in zip(S, O)])
