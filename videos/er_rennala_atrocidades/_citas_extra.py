# -*- coding: utf-8 -*-
"""Citas que el regex de candados no agarra (p4_2 el grito del trol, p2_2 «¿Adónde huisteis?», p2b_0/p2b_1 la despedida):
Whisper sobre la MEZCLA FINAL y se suman a previews/citas_audio.mp3 (§R04-10). 20-dic."""
import json, os, subprocess
import soundfile as sf
from faster_whisper import WhisperModel
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
tl = json.load(open("timeline.json", encoding="utf-8"))
FR = sorted((f["t0"], f["t1"], " ".join(w["w"] for w in f["words"])) for e in tl["escenas"] for f in e["frases"])
CLAVES = ["grita una frase", "la frase dice así", "te despide así", "Gracias. Por nacer", "Nacerás incontables"]
x, sr = sf.read("audio/final.wav", always_2d=True)
wm = WhisperModel("medium", device="cuda", compute_type="float16")
partes = [l.split("'")[1] for l in open("previews/_citas/lista.txt") if "'" in l]
for i, (t0, t1, txt) in enumerate(FR):
    if not any(k.lower() in txt.lower() for k in CLAVES):
        continue
    fin = FR[min(i + 2, len(FR) - 1)][1]
    f = f"c{len(partes) + 1:02d}_{int(t0)}.wav"
    sf.write("previews/_citas/" + f, x[int(t0 * sr):int(fin * sr)], sr)
    segs, _ = wm.transcribe("previews/_citas/" + f, language="es", vad_filter=False)
    print(f"{t0:7.1f}-{fin:7.1f}  GUION «{txt[:90]}»\n           OÍDO  «{' '.join(s.text.strip() for s in segs)[:320]}»", flush=True)
    partes.append(f)
open("previews/_citas/lista.txt", "w").write("".join(f"file '{p}'\n" for p in partes))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "previews/_citas/lista.txt", "-ac", "2",
                "-b:a", "160k", "previews/citas_audio.mp3"], check=True)
print(len(partes), "citas → previews/citas_audio.mp3")
