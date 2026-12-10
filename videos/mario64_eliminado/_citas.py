"""§R04-10: los tramos que el candado marca como «cita» (las frases con «en japonés») sacados de la mezcla FINAL
(audio/final.wav) → previews/citas_audio.mp3 + Whisper. Aquí no hay audio que «oír» (son nombres escritos en el código),
pero se comprueba que la voz dice bien «fire bubble dos», «Lethal Lava Land», «The Secret Aquarium» y «Castle Secret Stars»."""
import os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TRAMOS = [("p12_2", 67.4, 77.5), ("p7_2", 272.9, 283.5)]
partes = []
for n, a, b in TRAMOS:
    o = f"previews/_cita_{n}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-to", str(b), "-i", "audio/final.wav", o], check=True)
    partes.append(o)
lst = "previews/_citas.txt"
open(lst, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in partes))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-b:a", "160k",
                "previews/citas_audio.mp3"], check=True)
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for (n, a, b), p in zip(TRAMOS, partes):
    segs, _ = m.transcribe(p, language="es")
    print(f"{n} {a}-{b}: " + " ".join(s.text.strip() for s in segs))
    os.remove(p)
os.remove(lst)
print("previews/citas_audio.mp3")
