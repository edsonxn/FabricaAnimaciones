# -*- coding: utf-8 -*-
"""Kit Face 3D: línea de tiempo APRETADA (0.3 s entre frases, 0.5 s entre escenas) desde voz/final/*.wav y voz/palabras.json.
  python nucleo/face3d/tiempos.py <v>  → codigo/tiempos.json + audio/voz_reel.wav (48 kHz mono)
`pre` de una escena = silencio antes de ella; `pausas` = {"clave": segundos} cambia el hueco DESPUÉS de esa frase."""
import json, os, sys
import numpy as np, soundfile as sf
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "videos", sys.argv[1]); sys.path.insert(0, V)
import guion  # noqa: E402
PAL = json.load(open(os.path.join(V, "voz", "palabras.json"), encoding="utf-8")); SR = 48000; t = 0.0; frases, escenas, trozos = {}, {}, []
for ie, e in enumerate(guion.ESCENAS):
    t += e.get("pre", 0.5 if ie else 0.0); t0e = t; ult = 0.3
    for i, _ in enumerate(e["frases"]):
        k = f"{e['id']}_{i}"; a, sr = sf.read(os.path.join(V, "voz", "final", k + ".wav"), dtype="float32"); a = a.mean(1) if a.ndim > 1 else a
        if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) / SR, np.arange(len(a)) / sr, a).astype(np.float32)
        d = len(a) / SR; frases[k] = {"t0": round(t, 3), "t1": round(t + d, 3), "palabras": [[w["w"].strip(".,:;¿?¡!«»\"“”"), round(t + w["s"], 3), round(t + w["e"], 3)] for w in PAL[k]["words"]]}
        trozos.append((t, a)); ult = e.get("pausas", {}).get(k, 0.3); t += d + ult
    t -= ult; escenas[e["id"]] = [round(t0e, 3), round(t, 3)]
dur = round(t + guion.ESCENAS[-1].get("post", 0.0), 2); pista = np.zeros(int(dur * SR) + SR, np.float32)
for t0, a in trozos: i = int(t0 * SR); pista[i:i + len(a)] += a
os.makedirs(os.path.join(V, "audio"), exist_ok=True); sf.write(os.path.join(V, "audio", "voz_reel.wav"), pista[:int(dur * SR)], SR)
json.dump({"frases": frases, "escenas": escenas, "dur": dur}, open(os.path.join(V, "codigo", "tiempos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# timeline.json mínimo: lo lee nucleo/lyria.py para pedir la música escena por escena
json.dump({"total": round(dur + 1.6, 2), "escenas": [{"id": k, "t0": a, "t1": b, "inicio": a, "fin": b, "dur": round(b - a, 3)} for k, (a, b) in escenas.items()]}, open(os.path.join(V, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, (a, b) in escenas.items(): print(f"{k:10s} {a:6.2f} – {b:6.2f}")
print("duración", dur)
