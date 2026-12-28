# -*- coding: utf-8 -*-
"""28-dic: MASTER con «Nadie Lee la Misión» bien dicho. Imagen copiada tal cual del MASTER anterior; sonido = audio/final.wav nuevo + la pantalla final de siempre.
Comprueba que la mezcla solo cambió en esa frase, guarda el MASTER viejo en salida/_MASTER_dice_li.mp4."""
import hashlib, os, subprocess, sys, numpy as np, soundfile as sf
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); sys.stdout.reconfigure(encoding="utf-8")
M, V, T, L = "salida/wow_oro_1_30_MASTER.mp4", "salida/_MASTER_dice_li.mp4", "salida/_nuevo.tmp.mp4", 1672.5
S = 48000; peor = []
with sf.SoundFile("audio/_final_dice_li.wav") as a, sf.SoundFile("audio/final.wav") as b:
    assert len(a) == len(b), (len(a), len(b))
    for i in range(0, len(a), S):
        x, y = a.read(S, dtype="float32"), b.read(S, dtype="float32"); d = 20 * np.log10(np.abs(x - y).max() + 1e-9)
        if d > -50: peor.append((i // S, round(float(d), 1)))
print("segundos que cambiaron (> -50 dB):", peor)
assert peor and all(1555 <= s <= 1560 for s, _ in peor), "cambió algo fuera de la frase"
viejo = V if os.path.exists(V) else M
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", viejo, "-i", "audio/final.wav", "-filter_complex",
    f"[1:a]atrim=0:{L},asetpts=PTS-STARTPTS[a];[0:a]atrim={L},asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]",
    "-map", "0:v:0", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", T], check=True)
h = lambda p: subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-map", "0:v:0", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True, check=True).stdout.strip()
a, b = h(viejo), h(T); print("imagen", a, b); assert a == b
if viejo == M: os.replace(M, V)
os.replace(T, M)
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,duration,nb_frames", "-of", "compact", M], capture_output=True, text=True).stdout)
for p, n in ((V, "antes"), (M, "ahora")): subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1549", "-t", "11", "-i", p, "-vn", "-b:a", "192k", f"previews/nombre_{n}.mp3"], check=True)
print("MASTER nuevo listo")
