"""Whisper sobre la mezcla FINAL del MASTER (montaje propio: `fab.py verificar` pide timeline.json).
Compara cada frase del guion con lo que se oye en su tramo y escribe analisis/citas_master.txt."""
import json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", ".."))
M = os.path.join(AQUI, "salida", "gaia_arenas_jugadas_v2_MASTER.mp4")
W = os.path.join(AQUI, "analisis", "master16k.wav")
subprocess.run(["C:/ffmpeg/bin/ffmpeg", "-v", "error", "-y", "-i", M, "-ac", "1", "-ar", "16000", W], check=True)
try:
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cuda", compute_type="int8_float16")
    segs = [(s.start, s.end, s.text) for s in m.transcribe(W, language="es", beam_size=5)[0]]
except Exception as e:
    print("faster_whisper no:", e)
    import whisper
    r = whisper.load_model("small").transcribe(W, language="es")
    segs = [(s["start"], s["end"], s["text"]) for s in r["segments"]]
json.dump(segs, open(os.path.join(AQUI, "analisis", "whisper_master.json"), "w", encoding="utf-8"), ensure_ascii=False)
txt = " ".join(t for _, _, t in segs)
from nucleo import qa
import importlib.util
_sp = importlib.util.spec_from_file_location("guion_gaia", os.path.join(AQUI, "guion.py"))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
out = []
for e in G.ESCENAS:
    for f in e["frases"]:
        ref = re.sub(r"\[[^\]]+\]\s*", "", f).strip()
        n = qa.normaliza(ref)
        # busca la ventana de igual largo en la transcripción con menor CER
        h = qa.normaliza(txt)
        best = 1.0
        L = len(n)
        for i in range(0, max(1, len(h) - L + 1), 3):
            c = qa.cer(n, h[i:i + L])
            best = min(best, c)
        out.append("%.2f  %s" % (best, ref))
open(os.path.join(AQUI, "analisis", "citas_master.txt"), "w", encoding="utf-8").write(
    "\n".join(out) + "\n\n--- transcripción ---\n" + "\n".join("%.1f-%.1f %s" % s for s in segs))
print("\n".join(out))
