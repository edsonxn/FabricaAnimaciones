"""Cita del juego en el MASTER (va en turno): la recorta → previews/citas_audio.mp3, mide dB contra la voz y la transcribe (§R04-10)."""
import glob, os, re, subprocess
from faster_whisper import WhisperModel
V = os.path.dirname(os.path.abspath(__file__)); os.chdir(V)
M = sorted(glob.glob("salida/*_MASTER.mp4"), key=os.path.getmtime)[-1]; print(M)
C = [("gideon", 922.0, 937.5)]
def db(a, b): return float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-ss", str(a), "-t", str(b - a), "-i", M, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr)[1])
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16"); os.makedirs("audio/_citas", exist_ok=True)
for n, a, b in C:
    w = f"audio/_citas/{n}.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", M, "-vn", "-ac", "1", w], check=True)
    print(f"== {n} {a}-{b} · cita {db(928.2, 935):.1f} dB · voz justo antes {db(916, 924):.1f} dB")
    for l in ("en", None):
        for x in m.transcribe(w, beam_size=5, language=l)[0]: print(f"   [{l}] {a + x.start:.1f} {x.text.strip()}")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "audio/_citas/gideon.wav", "-b:a", "160k", "previews/citas_audio.mp3"], check=True); print("previews/citas_audio.mp3 ✔")
