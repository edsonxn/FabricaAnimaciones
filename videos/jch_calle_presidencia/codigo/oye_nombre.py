# -*- coding: utf-8 -*-
"""Compara la palabra «Amoxóchitl» en la toma vieja y la nueva: qué oye Whisper, nivel y tono frente a las frases vecinas."""
import os, numpy as np, librosa, soundfile as sf
from faster_whisper import WhisperModel
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
for n, r in (("vieja", "voz/_v1/vuelta_0_s1.wav"), ("nueva", "voz/final/vuelta_0.wav")):
    x, sr = librosa.load(os.path.join(V, r), sr=16000)
    ws = [w for s in m.transcribe(x, language="es", word_timestamps=True, beam_size=5)[0] for w in s.words]
    print(n, round(len(x) / sr, 2), "s:", "".join(w.word for w in ws))
    k0 = max(k for k, w in enumerate(ws) if w.word.strip().lower().startswith("vieron"))
    print("   final:", [(w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)) for w in ws[k0:]])
    f = x[int((ws[k0].start - .1) * sr):]; sf.write(os.path.join(V, "previews", f"final_{n}.wav"), f, sr)
    for t in (0.0, 0.3, 0.6): print("   solo el final:", [s.text for s in m.transcribe(np.pad(f, 8000), language="es", temperature=t)[0]])
    i = next((k for k, w in enumerate(ws) if w.word.strip().lower().startswith("sur")), None)
    if i is None: continue
    j = next(k for k, w in enumerate(ws) if k > i and w.word.strip().lower().startswith("san"))
    a, b = ws[i].end, ws[j].start; c = x[int(a * sr):int(b * sr)]
    sf.write(os.path.join(V, "previews", f"amoxochitl_{n}.wav"), c, sr)
    for t in (0.0, 0.4): print("   solo la palabra:", [s.text for s in m.transcribe(np.pad(c, 8000), language="es", temperature=t)[0]])
for r in ("cierres_0", "plan_0", "obras_0", "vuelta_0"):
    x, sr = librosa.load(os.path.join(V, "voz/final", r + ".wav"), sr=16000); f = librosa.pyin(x, fmin=60, fmax=350, sr=sr)[0]
    print(r, "tono", round(float(np.nanmedian(f)), 1), "Hz · nivel", round(20 * np.log10(np.sqrt((x ** 2).mean())), 1), "dB")
