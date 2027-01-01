"""Citas del juego en el MASTER (va en turno): recorta cada una → previews/citas_audio.mp3, mide dB contra la voz y las transcribe (§R04-10)."""
import glob, os, re, subprocess
from faster_whisper import WhisperModel
V = os.path.dirname(os.path.abspath(__file__)); os.chdir(V)
M = sorted(glob.glob("salida/*_MASTER.mp4"), key=os.path.getmtime)[-1]; print(M)
C = [("mono", 120.0, 136.5), ("pap", 871.5, 890.0), ("jeb", 942.8, 962.0)]
def db(a, b): return float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-ss", str(a), "-t", str(b - a), "-i", M, "-vn", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr).group(1))
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16"); os.makedirs("audio/_citas", exist_ok=True)
for n, a, b in C:
    w = f"audio/_citas/{n}.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", M, "-vn", "-ac", "1", w], check=True)
    print(f"== {n} {a}-{b} · cita {db(a + 1, b - 1):.1f} dB · voz justo antes {db(a - 8, a):.1f} dB")
    for x in m.transcribe(w, beam_size=5, language=None if n == "mono" else "en")[0]: print(f"   {a + x.start:.1f} {x.text.strip()}")
open("audio/_citas/l.txt", "w").write("".join(f"file '{n}.wav'\n" for n, *_ in C))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "audio/_citas/l.txt", "-b:a", "160k", "previews/citas_audio.mp3"], check=True); print("previews/citas_audio.mp3 ✔")
