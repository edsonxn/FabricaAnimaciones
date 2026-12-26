"""nucleo/verificar.py en dos procesos: `voz` (Whisper sobre la mezcla, con el audio ya a 16 kHz) y `master` (desfase y hoja). `voz` lee además los diálogos del avance."""
import os, subprocess, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
sys.path[:0] = [D, os.path.join(D, "..", "..", "nucleo")]; sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
import soundfile as sf
src = open(os.path.join(D, "..", "..", "nucleo", "verificar.py"), encoding="utf-8").read(); corte = "# (2) y (3) sobre el MASTER"; ini = "# (1) inteligibilidad"
assert src.count(corte) == 1 and src.count(ini) == 1
cab, voz, master = src[:src.index(ini)], src[src.index(ini):src.index(corte)], src[src.index(corte):]
G = {"__name__": "verificar"}; exec(cab, G)
if sys.argv[1] == "voz":
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "audio/final.wav", "-ac", "1", "-ar", "16000", "avance/_16k.wav"], check=True)
    y, _ = sf.read("avance/_16k.wav", always_2d=True, dtype="float32"); os.remove("avance/_16k.wav")
    for a, b in [('y, sr = sf.read("audio/final.wav")', "sr = 48000"), ("m16 = librosa.resample(y.mean(1).astype(np.float32), orig_sr=sr, target_sr=16000)", "m16 = y[:, 0]"), ('else "float16"', 'else "int8_float16"')]:
        assert voz.count(a) == 1, a
        voz = voz.replace(a, b)
    G["y"] = y; exec(voz, G)
    segs, _ = G["wm"].transcribe(G["m16"][int(1574.0 * 16000):int(1617.4 * 16000)], language="es", beam_size=5)
    print("AVANCE se oye:", " ".join(s.text.strip() for s in segs))
else:
    exec(master, G)
