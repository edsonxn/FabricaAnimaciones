"""§R04-10 / §R17 (navi_secretos): la voz CITA el «¡Hey! ¡Escucha!» de Navi y nombra «los gritos de Navi en 1998» → en esos
tramos suena el audio del juego (PISTAS de efectos.py: sfx/navi_hey.mp3 + navi_listen.mp3). Se sacan de la mezcla FINAL
(audio/final.wav) → previews/citas_audio.mp3, y Whisper en inglés sobre cada tramo debe oír «Listen» (el «Hey» también lo dice el narrador)."""
import os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# los tramos salen de las PISTAS de efectos.py (cada grito de Navi), así siguen al timeline aunque cambie
sys.path.insert(0, os.path.join("..", "..", "nucleo")); sys.path.insert(0, ".")
import secuencia_fx as SF
_p = sorted(d["de"] for d in SF.cargar().pistas if d["sfx"] in ("navi_hey", "navi_listen"))
TRAMOS = []
_encimadas = [d["de"] for d in SF.cargar().pistas if d["sfx"] == "navi_listen" and not isinstance(d.get("_ancla"), str)
              and d["de"] - max([x["de"] for x in SF.cargar().pistas if x["sfx"] == "navi_hey" and x["de"] < d["de"]] or [-9]) > 1.0]
for t in _p:
    if TRAMOS and t - TRAMOS[-1][1] < 1.0:
        continue
    TRAMOS.append((f"grito de Navi en {t:.1f} s", round(t - .05, 2), round(t + 1.3, 2)))
partes = []
for i, (n, a, b) in enumerate(TRAMOS):
    o = f"previews/_cita_{i}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-to", str(b), "-i", "audio/final.wav", o], check=True)
    partes.append(o)
# medio segundo de silencio entre tramos para que se distingan al oírlos
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", "0.6", "-i", "anullsrc=r=44100:cl=stereo",
                "previews/_cita_sil.wav"], check=True)
lst = "previews/_citas.txt"
open(lst, "w").write("".join(f"file '{os.path.basename(p)}'\nfile '_cita_sil.wav'\n" for p in partes))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "44100", "-ac", "2",
                "-b:a", "160k", "previews/citas_audio.mp3"], check=True)
# medida objetiva: ¿está el sample del juego en la mezcla FINAL? correlación normalizada del recorte (sfx/navi_*.mp3) contra
# la mezcla alrededor de su segundo (≥ 0.5 = está, se reconoce) y nivel del grito frente a la mezcla de 1 s antes
import librosa
import numpy as np
_mix, _sr = librosa.load("audio/final.wav", sr=16000, mono=True)
_smp = {n: librosa.load(f"sfx/{n}.mp3", sr=16000, mono=True)[0] for n in ("navi_hey", "navi_listen")}
_med = {}
for d in SF.cargar().pistas:
    if d["sfx"] not in _smp:
        continue
    x = _smp[d["sfx"]]
    i0 = int((d["de"] - .25) * _sr)
    w = _mix[i0:i0 + len(x) + int(.5 * _sr)]
    best = 0.0
    for k in range(0, len(w) - len(x), 40):
        seg = w[k:k + len(x)]
        c = float(np.dot(seg, x) / (np.linalg.norm(seg) * np.linalg.norm(x) + 1e-9))
        best = max(best, c)
    antes = _mix[int((d["de"] - 1.2) * _sr):int((d["de"] - .2) * _sr)]
    ahora = _mix[int(d["de"] * _sr):int(d["de"] * _sr) + len(x)]
    db = 20 * np.log10((np.sqrt((ahora ** 2).mean()) + 1e-9) / (np.sqrt((antes ** 2).mean()) + 1e-9))
    _med[round(d["de"], 2)] = (best, db)
    print(f"  {d['sfx']:12s} {d['de']:7.2f} s  correlación {best:.2f}  nivel {db:+.1f} dB frente al segundo anterior")
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
mal = 0
for (n, a, b), p in zip(TRAMOS, partes):
    segs, _ = m.transcribe(p, language="en")
    txt = " ".join(s.text.strip() for s in segs)
    # en las pausas (guion.py "pausas") el narrador calla → «hey» o «listen» solo puede ser Navi; en la cita encimada
    # (p1_3 «el ¡Escucha! de Navi») el narrador dice «Escucha», así que ahí se exige «listen»
    enc = any(abs(t0 - (a + .05)) < .01 for t0 in _encimadas)
    ok = "listen" in txt.lower() if enc else any(w in txt.lower() for w in ("hey", "listen"))
    medido = [v for t0, v in _med.items() if a - .1 <= t0 <= b]
    ok_med = bool(medido) and min(c for c, _ in medido) >= .5
    mal += not (ok or ok_med)
    print(f"{'OK ' if (ok or ok_med) else 'NO '} {n} {a}-{b}: Whisper «{txt}» · sample "
          + ", ".join(f"{c:.2f}" for c, _ in medido))
    os.remove(p)
os.remove(lst)
os.remove("previews/_cita_sil.wav")
print("previews/citas_audio.mp3", "· todas se oyen" if not mal else f"· {mal} sin oírse")
