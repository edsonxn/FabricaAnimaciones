# -*- coding: utf-8 -*-
"""§R17/§R04-10: tras «Escúchala.» (scene-132) se oye a Sellen en la bola. Whisper en inglés sobre la MEZCLA FINAL y
nivel del tramo sin voz nuestra; el corte se suma a previews/citas_audio.mp3."""
import json, os, subprocess
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
os.chdir(os.path.dirname(os.path.abspath(__file__)))
tl = json.load(open("timeline.json", encoding="utf-8"))
FR = sorted((f["t0"], f["t1"], " ".join(w["w"] for w in f["words"])) for e in tl["escenas"] for f in e["frases"])
i = next(k for k, f in enumerate(FR) if "Escúchala" in f[2] and 1100 < f[0] < 1150)
ws = [w for e in tl["escenas"] for f in e["frases"] for w in f["words"] if 1124 < w.get("t0", w.get("s", 0)) < 1140]
print("palabras:", [(w["w"], w.get("t0", w.get("s"))) for w in ws][:12])
x, sr = sf.read("audio/final.wav", always_2d=True)
a, b = 1126.4, 1137.4
s = x[int(a * sr):int(b * sr)]
print("nivel por segundo dBFS:", [round(20 * np.log10(np.sqrt(np.mean(s[k * sr:(k + 1) * sr] ** 2)) + 1e-9), 1) for k in range(int(b - a))])
sf.write("previews/_citas/quejido.wav", x[int((a - 1.2) * sr):int((b + 1) * sr)], sr)
sf.write("previews/_citas/_q.wav", s, sr)
m = WhisperModel("medium", device="cuda", compute_type="float16")
for g in m.transcribe("previews/_citas/_q.wav", language="en", vad_filter=False)[0]:
    print(f"  OIDO {a + g.start:.1f}-{a + g.end:.1f}: {g.text}")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "previews/citas_audio.mp3", "-i", "previews/_citas/quejido.wav", "-filter_complex",
                "[0:a]aresample=48000,aformat=channel_layouts=stereo[a];[1:a]aresample=48000,aformat=channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1", "-b:a", "160k", "previews/_c.mp3"], check=True)
os.replace("previews/_c.mp3", "previews/citas_audio.mp3")
