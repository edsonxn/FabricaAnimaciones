"""Regla 10: extrae del MASTER las citas de audio que la voz manda escuchar, Whisper + nivel, y las junta en previews/citas_audio.mp3.
Uso: python videos/er_marika_atrocidades/_citas_master.py   (CPU, para no chocar con la GPU)"""
import subprocess, glob, os, re
V = os.path.dirname(os.path.abspath(__file__))
FF = r"C:\ffmpeg\bin\ffmpeg.exe"
import sys
master = sys.argv[1] if len(sys.argv) > 1 else glob.glob(os.path.join(V, "salida", "*_MASTER.mp4"))[0]
# (nombre, inicio, fin, lo que se espera oír) — segundos de la mezcla (audio/mezcla) = MASTER
CITAS = [("s_dios_maldito", 16.5, 29.2, "I need to do better than this. This will never kill a god... It needs to slay a bloody god."),
         ("s_dectus", 366.0, 384.6, "The Erdtree governs all. The choice is thine..."),
         ("s_ansbach", 670.8, 686.0, "The Tower of Shadow houses a divine gateway... A god we know all too well."),
         ("s_cornamentado", 745.2, 751.9, "The Erdtree is my people's enemy. By Marika long betrayed. Set aflame."),
         ("s_plegaria", 1111.0, 1128.9, "your divinity, have mercy and grant me forgiveness... Queen Marika."),
         ("s_ella_lo_desea", 1177.8, 1192.1, "The demigods and their god, Queen Marika herself, wishes it so."),
         ("s_roderika", 1242.2, 1253.0, "slay the god Marika who cursed us all.")]
prev = os.path.join(V, "previews"); os.makedirs(prev, exist_ok=True)
from faster_whisper import WhisperModel
wm = WhisperModel("large-v3", device="cpu", compute_type="int8")
partes = []
for n, a, b, esp in CITAS:
    w = os.path.join(prev, f"_cita_{n}.wav")
    subprocess.run([FF, "-y", "-v", "error", "-ss", str(a), "-to", str(b), "-i", master, "-vn", "-ac", "1", "-ar", "16000", w], check=True)
    r = subprocess.run([FF, "-hide_banner", "-i", w, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    segs, _ = wm.transcribe(w, language="en", beam_size=5, vad_filter=False)
    txt = " ".join(s.text.strip() for s in segs)
    print(f"{n:12s} {a:7.1f}-{b:7.1f}  {lufs[-1] if lufs else '?'} LUFS  Whisper: «{txt}»  (esperado: {esp})")
    partes.append(w)
lst = os.path.join(prev, "_citas.txt")
with open(lst, "w") as f:
    for p in partes:
        f.write(f"file '{p}'\n")
subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-b:a", "160k", os.path.join(prev, "citas_audio.mp3")], check=True)
print("→", os.path.join(prev, "citas_audio.mp3"))
